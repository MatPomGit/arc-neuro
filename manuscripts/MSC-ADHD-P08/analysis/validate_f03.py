"""Paired synthetic comparison, fixed design; no empirical data."""
import argparse
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import platform
import os
import re
import sys
import warnings
from collections import Counter
import numpy as np
import scipy
import statsmodels
from simulate import generate, stream
from estimators import impute, design, fit_glmm, fit_gee, standardized, resample

# Independent screening seed; historical R=24 evidence remains pinned to its SHA.
PLAN = dict(seed=20261204, scenarios=['null_complete','null_mar','null_mnar','mcar','base','mnar'],
            rep=4, m=2, b=19, b_small=9, m_stability=5, min_success=.9,
            bias_limit=.02, coverage_range=[.90,.98], type_I_limit=.10,
            mcse_limit=.02, wilson_half_width_limit=.02, mi_difference_limit=.01,
            bootstrap_difference_limit=.02,
            methods=['glmm_re','gee_re','gee_no_re'])


def fit(y, data, method):
    n=len(y); base=y[:,0].mean(axis=1)
    x=design(data['arm'][:,None,None],np.arange(2)[None,:,None],base[:,None,None],
             data['stratum'][:,None,None],data['forms'][:,1:,None],
             np.arange(8)[None,None,:],data['forms'][:,0,None,None]).reshape(n,16,-1)
    post=y[:,1:].reshape(n,16)
    beta,sigma=fit_glmm(x,post) if method=='glmm_re' else fit_gee(x,post)
    return standardized(beta,sigma,base,data['stratum'],data['forms'][:,0])[0]


def points(data, rng, m, *, plan=None, diagnostics=None, phase='point'):
    plan = PLAN if plan is None else plan
    draws = {k: [] for k in plan['methods']}
    for _ in range(m):
        seed = int(rng.integers(0, 2**63))
        for k in draws:
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always')
                try:
                    y = impute(data, np.random.default_rng(seed), shared_re=k != 'gee_no_re')
                    value = float(fit(y, data, k))
                    if not np.isfinite(value):
                        raise RuntimeError('nonfinite estimate')
                    draws[k].append(value)
                except (RuntimeError, ValueError, np.linalg.LinAlgError) as exc:
                    draws[k].append(np.nan)
                    if diagnostics is not None:
                        diagnostics[k]['errors'][f'{phase}: {type(exc).__name__}: {exc}'] += 1
            if diagnostics is not None:
                for w in caught:
                    diagnostics[k]['warnings'][f'{phase}: {w.category.__name__}: {w.message}'] += 1
    return {k: np.asarray(v) for k, v in draws.items()}


def case_configs(config, plan=None):
    plan = PLAN if plan is None else plan
    cases = {c['name']: {**config['defaults'], **c} for c in config['cases']}
    cases['null_mar'] = {**cases['base'], 'name': 'null_mar', 'effect': 0.}
    return [cases[name] for name in plan['scenarios']]


def bootstrap_kinds(plan, j):
    """Legacy domains are preserved unless the qualification plan opts in."""
    if not 0 <= j < plan["b"]:
        raise ValueError("invalid bootstrap index")
    if plan.get("rng_domains") == "disjoint_v1":
        if plan["b"] > 10000:
            raise ValueError("bootstrap exceeds disjoint RNG domains")
        return 10000+j, 20000+j
    return 1000+j, 2000+j


def dataset_sha256(data):
    """Hash the exact array inputs to the estimator, not just missingness."""
    h = hashlib.sha256()
    for key in sorted(data):
        a = np.asarray(data[key])
        if a.dtype.hasobject:
            raise ValueError("object arrays have no deterministic byte encoding")
        a = np.ascontiguousarray(a)
        header = json.dumps([key, a.dtype.str, list(a.shape)], separators=(",", ":")).encode()
        raw = a.tobytes(order="C")
        for part in (header, raw):
            h.update(len(part).to_bytes(8, "big"))
            h.update(part)
    return h.hexdigest()


def one(job):
    cfg, i, *optional = job
    plan = optional[0] if optional else PLAN
    name = cfg['name']; seed = plan['seed']; m = plan['m']; b = plan['b']
    # Common random numbers within effect families; only missingness differs.
    family = 'null' if cfg['effect'] == 0 else 'alternative'
    data, truth, _ = generate(cfg, stream(seed, family, i, 0))
    diag = {k: {'errors': Counter(), 'warnings': Counter()} for k in plan['methods']}
    centers = points(data, stream(seed, family, i, 1), plan['m_stability'],
                     plan=plan, diagnostics=diag, phase='point')
    boots = {k: [] for k in centers}
    early = {k: [] for k in centers}
    for j in range(b):
        resample_kind, impute_kind = bootstrap_kinds(plan, j)
        sampled = resample(data, stream(seed, family, i, resample_kind))
        d = points(sampled, stream(seed, family, i, impute_kind), m,
                   plan=plan, diagnostics=diag, phase='bootstrap')
        for k in d:
            if np.isfinite(d[k]).all():
                value = float(d[k].mean())
                boots[k].append(value)
                if j < plan['b_small']:
                    early[k].append(value)
    rows = []
    clean = lambda v: float(v) if np.isfinite(v) else None
    for k in centers:
        e = float(centers[k][:m].mean()); stable = float(centers[k].mean())
        success = np.isfinite(e) and len(boots[k]) >= max(2, np.ceil(plan['min_success']*b))
        small_success = len(early[k]) >= max(2, np.ceil(plan['min_success']*plan['b_small']))
        lo, hi = np.quantile(boots[k], [.025, .975]) if success else (np.nan, np.nan)
        sl, sh = np.quantile(early[k], [.025, .975]) if small_success else (np.nan, np.nan)
        rows.append(dict(scenario=name, rep=i, method=k, truth=float(truth[0]),
                         estimate=clean(e), lo=clean(lo), hi=clean(hi), stable=clean(stable),
                         small_lo=clean(sl), small_hi=clean(sh), bootstrap_ok=len(boots[k]),
                         bootstrap_small_ok=len(early[k]), success=bool(success),
                         missing=float(np.isnan(data['y']).mean()),
                         point_imputation_failures=int((~np.isfinite(centers[k])).sum()),
                         bootstrap_failures=b-len(boots[k]),
                         errors=dict(diag[k]['errors']), warnings=dict(diag[k]['warnings'])))
    if plan.get("dataset_fingerprint"):
        fingerprint = dataset_sha256(data)
        for row in rows:
            row["dataset_sha256"] = fingerprint
    return rows


def wilson_half_width(p, n, z=1.959963984540054):
    if n < 1 or not 0 <= p <= 1:
        raise ValueError('invalid proportion or denominator')
    return z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)


def aggregate_diagnostics(rows):
    result = dict(point_imputation_failures=0, bootstrap_failures=0,
                  errors=Counter(), warnings=Counter())
    for row in rows:
        for key in ('point_imputation_failures', 'bootstrap_failures'):
            result[key] += row.get(key, 0)
        for key in ('errors', 'warnings'):
            result[key].update(row.get(key, {}))
    return {**result, 'errors': dict(result['errors']),
            'warnings': dict(result['warnings'])}


def run_metadata(source_commit):
    if not re.fullmatch(r'[0-9a-f]{40}', source_commit):
        raise ValueError('source_commit must be a full Git commit SHA')
    return dict(source_commit=source_commit,
                thread_environment={k: os.environ.get(k) for k in (
                    'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
                    'BLIS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS')})


def reserve_output(path):
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    # Exclusive reservation prevents cooperating runners from racing.
    lock = path / '.u03-run'
    with lock.open('x'):
        pass
    if any((path / name).exists() for name in
           ('replicates.json', 'summary.json', 'manifest.json')):
        raise FileExistsError('U03 output already exists; choose a fresh directory')
    return path


def summarize(rows, *, plan=None, start=0, stop=None):
    plan = PLAN if plan is None else plan
    stop = plan['rep'] if stop is None else stop
    if not 0 <= start < stop <= plan['rep']:
        raise ValueError('invalid replication range')
    expected = {(c, i, m) for c in plan['scenarios'] for i in range(start, stop)
                for m in plan['methods']}
    keys = [(x['scenario'], x['rep'], x['method']) for x in rows]
    if len(set(keys)) != len(keys):
        raise ValueError('duplicate method-replication rows')
    if set(keys) != expected:
        raise ValueError('missing or unexpected method-replication rows')
    full = start == 0 and stop == plan['rep']
    out = []
    def verdict(ok):
        return 'PASS' if ok else 'FAIL'
    for case in plan['scenarios']:
        for method in plan['methods']:
            allr = [x for x in rows if x['scenario']==case and x['method']==method]
            rs = [x for x in allr if x['success']]; n = len(rs); total = len(allr)
            criteria = {'success_rate': verdict(n/total >= plan['min_success'])}
            if not n:
                out.append(dict(scenario=case, method=method, success=0, total=total,
                                complete_plan=full, diagnostics=aggregate_diagnostics(allr),
                                criteria=criteria, decision='FAIL' if full else 'PARTIAL'))
                continue
            err = np.array([x['estimate']-x['truth'] for x in rs])
            cover = float(np.mean([x['lo']<=x['truth']<=x['hi'] for x in rs]))
            reject = float(np.mean([x['lo']>0 or x['hi']<0 for x in rs]))
            shift = [abs(x['stable']-x['estimate']) for x in rs if x['stable'] is not None]
            bshift = [max(abs(x['small_lo']-x['lo']), abs(x['small_hi']-x['hi']))
                      for x in rs if x.get('small_lo') is not None and x.get('small_hi') is not None]
            mcse = float(np.sqrt(cover*(1-cover)/n))
            half = float(wilson_half_width(cover,n))
            null = all(abs(x['truth']) < 1e-9 for x in allr)
            criteria.update(bias=verdict(abs(err.mean())<=plan['bias_limit']),
                            coverage=verdict(plan['coverage_range'][0]<=cover<=plan['coverage_range'][1]),
                            type_I=verdict(reject<=plan['type_I_limit']) if null else 'NOT_APPLICABLE',
                            mcse=verdict(mcse<=plan['mcse_limit']),
                            wilson_precision=verdict(half<=plan['wilson_half_width_limit']),
                            mi_stability=(verdict(np.mean(shift)<=plan['mi_difference_limit']) if len(shift)==n else 'NOT_VERIFIED'),
                            bootstrap_stability=(verdict(np.mean(bshift)<=plan['bootstrap_difference_limit']) if len(bshift)==n else 'NOT_VERIFIED'))
            # Screening thresholds are descriptive, never automatic estimator selection.
            substantive = ('success_rate','bias','coverage','type_I','mi_stability','bootstrap_stability')
            decision = ('PARTIAL' if not full else
                        'FAIL' if any(criteria[k]=='FAIL' for k in substantive) else
                        'NOT_VERIFIED' if any(v in ('FAIL','NOT_VERIFIED') for v in criteria.values()) else
                        'REVIEW_REQUIRED')
            out.append(dict(scenario=case, method=method, success=n, total=total,
                            complete_plan=full, bias=float(err.mean()), rmse=float(np.sqrt((err**2).mean())),
                            coverage=cover, rejection=reject, rejection_kind='type_I' if null else 'power',
                            mcse_bias=float(err.std(ddof=1)/np.sqrt(n)) if n>1 else None,
                            mcse_coverage=mcse, mcse_rejection=float(np.sqrt(reject*(1-reject)/n)),
                            wilson_half_width=half, mi_shift=float(np.mean(shift)) if shift else None,
                            mi_valid=len(shift), bootstrap_shift=float(np.mean(bshift)) if bshift else None,
                            bootstrap_stability_valid=len(bshift),
                            bootstrap_ok=sum(x['bootstrap_ok'] for x in allr),
                            bootstrap_total=total*plan['b'], diagnostics=aggregate_diagnostics(allr),
                            criteria=criteria, decision=decision))
    return out


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--out',required=True); ap.add_argument('--workers',type=int,default=3); ap.add_argument('--start',type=int,default=0); ap.add_argument('--stop',type=int,default=PLAN['rep']); ap.add_argument('--source-commit',required=True); args=ap.parse_args()
    if not 0 <= args.start < args.stop <= PLAN['rep']: ap.error('invalid replication range')
    config=json.loads(Path(__file__).with_name('config.json').read_text())
    jobs=[(c,i) for c in case_configs(config) for i in range(args.start,args.stop)]
    metadata=run_metadata(args.source_commit)
    out=reserve_output(args.out)
    rows=[]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for rs in pool.map(one,jobs): rows.extend(rs)
    with (out/'replicates.json').open('x', encoding='utf-8') as f: f.write(json.dumps(rows,separators=(',',':'),allow_nan=False)+'\n')
    summary=summarize(rows, start=args.start, stop=args.stop)
    with (out/'summary.json').open('x', encoding='utf-8') as f: f.write(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    files=['tasks.py','simulate.py','estimators.py','validate_f03.py','config.json']
    manifest=dict(**metadata,synthetic=True,plan=PLAN,replication_range=[args.start,args.stop],workers=args.workers,python=sys.version,platform=platform.platform(),numpy=np.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__,sources={k:hashlib.sha256(Path(__file__).with_name(k).read_bytes()).hexdigest() for k in files},artifacts={k:hashlib.sha256((out/k).read_bytes()).hexdigest() for k in ['summary.json','replicates.json']})
    with (out/'manifest.json').open('x', encoding='utf-8') as f: f.write(json.dumps(manifest,indent=2)+'\n')
    print(f'{len(rows)} method-replication rows')

if __name__=='__main__':main()
