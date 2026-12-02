"""Paired synthetic comparison, fixed design; no empirical data."""
import argparse
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import platform
import sys
import warnings
import numpy as np
import scipy
import statsmodels
from simulate import generate, stream
from estimators import impute, design, fit_glmm, fit_gee, standardized, resample

PLAN = dict(seed=20261203, scenarios=['null_complete','base','mnar'],
            rep=24, m=2, b=39, m_stability=5, min_success=.9,
            bias_limit=.02, coverage_range=[.90,.98], type_I_limit=.10,
            mcse_limit=.02, mi_difference_limit=.01,
            methods=['glmm_re','gee_re','gee_no_re'])


def fit(y, data, method):
    n=len(y); base=y[:,0].mean(axis=1)
    x=design(data['arm'][:,None,None],np.arange(2)[None,:,None],base[:,None,None],
             data['stratum'][:,None,None],data['forms'][:,1:,None],
             np.arange(8)[None,None,:],data['forms'][:,0,None,None]).reshape(n,16,-1)
    post=y[:,1:].reshape(n,16)
    beta,sigma=fit_glmm(x,post) if method=='glmm_re' else fit_gee(x,post)
    return standardized(beta,sigma,base,data['stratum'],data['forms'][:,0])[0]


def points(data, rng, m):
    draws={k:[] for k in PLAN['methods']}
    for _ in range(m):
        seed=int(rng.integers(0,2**63))
        for k in draws:
            try:
                y=impute(data,np.random.default_rng(seed),shared_re=k!='gee_no_re')
                draws[k].append(fit(y,data,k))
            except (RuntimeError, ValueError, np.linalg.LinAlgError):
                draws[k].append(np.nan)
    return {k:np.asarray(v) for k,v in draws.items()}


def one(job):
    cfg,i=job; name=cfg['name']; seed=PLAN['seed']; m=PLAN['m']; b=PLAN['b']
    data,truth,_=generate(cfg,stream(seed,name,i,0))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        centers=points(data,stream(seed,name,i,1),PLAN['m_stability'])
        boots={k:[] for k in centers}
        for j in range(b):
            sampled=resample(data,stream(seed,name,i,1000+j))
            d=points(sampled,stream(seed,name,i,2000+j),m)
            for k in d:
                if np.isfinite(d[k]).all(): boots[k].append(float(d[k].mean()))
        rows=[]
        for k in centers:
            e=float(centers[k][:m].mean()); stable=float(centers[k].mean())
            success=np.isfinite(e) and len(boots[k])>=np.ceil(PLAN['min_success']*b)
            lo,hi=np.quantile(boots[k],[.025,.975]) if success else (np.nan,np.nan)
            clean=lambda v: float(v) if np.isfinite(v) else None
            rows.append(dict(scenario=name,rep=i,method=k,truth=float(truth[0]),estimate=clean(e),
                lo=clean(lo),hi=clean(hi),stable=clean(stable),bootstrap_ok=len(boots[k]),
                success=bool(success),missing=float(np.isnan(data['y']).mean()),
                warning_count=len(caught)))
    return rows


def summarize(rows):
    out=[]
    for case in PLAN['scenarios']:
        for method in PLAN['methods']:
            allr=[x for x in rows if x['scenario']==case and x['method']==method]
            rs=[x for x in allr if x['success']]; n=len(rs)
            if not n:
                out.append(dict(scenario=case,method=method,success=0,total=len(allr),decision='FAIL'));continue
            err=np.array([x['estimate']-x['truth'] for x in rs]); cover=np.mean([x['lo']<=x['truth']<=x['hi'] for x in rs]); reject=np.mean([x['lo']>0 or x['hi']<0 for x in rs]); shift=np.array([abs(x['stable']-x['estimate']) for x in rs if x['stable'] is not None]); mcse=np.sqrt(cover*(1-cover)/n)
            z=1.96; precision=np.sqrt(cover*(1-cover)/n+z*z/(4*n*n))/(1+z*z/n)
            out.append(dict(scenario=case,method=method,success=n,total=len(allr),bias=float(err.mean()),rmse=float(np.sqrt((err**2).mean())),coverage=float(cover),rejection=float(reject),mcse_bias=float(err.std(ddof=1)/np.sqrt(n)) if n>1 else None,mcse_coverage=float(mcse),mcse_rejection=float(np.sqrt(reject*(1-reject)/n)),coverage_precision=float(precision),mi_shift=float(shift.mean()) if len(shift) else None,mi_valid=len(shift),bootstrap_ok=sum(x['bootstrap_ok'] for x in allr),bootstrap_total=len(allr)*PLAN['b'],decision='NOT_VERIFIED' if precision>PLAN['mcse_limit'] else 'REVIEW_REQUIRED'))
    return out


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--out',required=True); ap.add_argument('--workers',type=int,default=3); ap.add_argument('--start',type=int,default=0); ap.add_argument('--stop',type=int,default=24); args=ap.parse_args()
    if not 0 <= args.start < args.stop <= PLAN['rep']: ap.error('invalid replication range')
    config=json.loads(Path(__file__).with_name('config.json').read_text())
    jobs=[({**config['defaults'],**c},i) for c in config['cases'] if c['name'] in PLAN['scenarios'] for i in range(args.start,args.stop)]
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    rows=[]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for rs in pool.map(one,jobs): rows.extend(rs)
    (out/'replicates.json').write_text(json.dumps(rows,separators=(',',':'),allow_nan=False)+'\n')
    summary=summarize(rows)
    (out/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    files=['tasks.py','simulate.py','estimators.py','validate_f03.py','config.json']
    manifest=dict(synthetic=True,plan=PLAN,replication_range=[args.start,args.stop],workers=args.workers,python=sys.version,platform=platform.platform(),numpy=np.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__,sources={k:hashlib.sha256(Path(__file__).with_name(k).read_bytes()).hexdigest() for k in files},artifacts={k:hashlib.sha256((out/k).read_bytes()).hexdigest() for k in ['summary.json','replicates.json']})
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'{len(rows)} method-replication rows')

if __name__=='__main__':main()
