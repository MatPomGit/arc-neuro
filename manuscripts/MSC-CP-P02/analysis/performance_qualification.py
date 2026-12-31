"""E1.2.6 candidate WFPT acceleration; qualification only, no pilot writes.

The reference engine, checkpoint and ten-start acceptance criterion are untouched.
Both candidates keep the same series terms and observation ordering. A full-pilot
engine change needs a separate provenance decision, even for equal sampled fits.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import platform
import sys
import time

import numpy as np
import scipy
from scipy.special import logsumexp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts'))
from cp_pilot import load, rng


def signed_rows(a, axis, b, return_sign):
    """Real signed log-sum-exp along rows, separating maximum terms.

    Keep summation order; delegate non-finite results to SciPy. Do not truncate
    the image/spectral expansion or exponentiate an unscaled negative log-RT.
    """
    a = np.where(b == 0, -np.inf, a)
    peak = a.max(axis=1, keepdims=True)
    top = a == peak
    lead = np.sum(b * top, axis=1, keepdims=True)
    with np.errstate(divide='ignore', invalid='ignore'):
        tail = np.sum(b * np.exp(np.where(top, -np.inf, a) - peak), axis=1, keepdims=True)
        q = np.where(tail == 0, tail, tail / lead)
        out = (np.log1p(np.where(q < -1, -q - 2, q)) + np.log(np.abs(lead)) + peak).ravel()
        sign = (np.sign(q + 1) * np.sign(lead)).ravel()
    if np.isfinite(out).all():
        return out, sign
    return logsumexp(a, axis=axis, b=b, return_sign=return_sign)


def choice_groups(x, family, model):
    """Fixed row groups equal in all covariates used by this fitted family."""
    cols = [0, 1, 4, 5]
    a, b, c = model.FAMILIES[family]
    if a:
        cols.append(3)
    if b or c:
        cols.append(2)
    _, ix, inv = np.unique(x[:, cols], axis=0, return_index=True, return_inverse=True)
    return ix, inv


def grouped_likelihood(model, original, ix, inv):
    def likelihood(y, t, v, L, z, joint=True, terms=32):
        if joint:
            return original(y, t, v, L, z, joint, terms)
        probs = model.categories(v[ix], L[ix], z[ix], terms=terms)[inv, y]
        if np.any(probs <= 0):
            raise FloatingPointError('zero choice likelihood')
        return float(np.log(probs).sum())
    return likelihood


def fit_pair(key):
    i, j, k, s = key
    model = load(2)  # fresh isolated module for this pair only
    family, truth, cell = list(model.FAMILIES)[k], list(model.FAMILIES)[i], 200 + i
    x, _ = model.design(512, rng(3303, 2, cell, 0, 0))
    v, L, z = model.parameters(x, truth)
    y, t = model.generate(v, L, z, rng(3303, 2, cell, 0, 1))
    original = model.log_likelihood
    t0, c0 = time.monotonic(), time.process_time()
    ix, inv = choice_groups(x, family, model)
    group_wall, group_cpu = time.monotonic() - t0, time.process_time() - c0
    candidate = grouped_likelihood(model, original, ix, inv)
    out = {}
    order = ('reference', 'candidate') if (i+j+k+s) % 2 == 0 else ('candidate', 'reference')
    for mode in order:
        model.log_likelihood = original if mode == 'reference' else candidate
        model.logsumexp = logsumexp if mode == 'reference' else signed_rows
        t0, c0 = time.monotonic(), time.process_time()
        fit = model.fit_family(x, y, t, family, j == 0,
                               rng(3303, 2, cell, 0, 10+100*j+10*k+s),
                               starts=1, start_index=s, terms=8)
        out[mode] = dict(fit=fit, wall_s=time.monotonic()-t0,
                         cpu_s=time.process_time()-c0)
    return dict(key=list(key), unique=len(ix), group_wall_s=group_wall,
                group_cpu_s=group_cpu, **out)


def keys(full_null=False):
    result = [(i,j,k,0) for i in range(5) for j in range(2) for k in range(5)]
    if full_null:
        result += [(0,j,k,s) for s in range(1,10) for j in range(2) for k in range(5)]
    return result


def summarize(rows):
    model = load(2)
    families = tuple(model.FAMILIES)
    rows = sorted(rows, key=lambda a: a['key'])
    if len({tuple(a['key']) for a in rows}) != len(rows):
        raise ValueError('duplicate start')
    timings, rankings = {}, []
    comparable = [a for a in rows if a['reference']['fit'] is not None and a['candidate']['fit'] is not None]
    status_mismatches = sum((a['reference']['fit'] is None) != (a['candidate']['fit'] is None) for a in rows)
    max_bic = max((abs(a['reference']['fit']['bic'] - a['candidate']['fit']['bic']) for a in comparable), default=None)
    max_parameters = max((float(np.max(np.abs(np.asarray(a['reference']['fit']['parameters']) -
                                                       a['candidate']['fit']['parameters'])))
                          for a in comparable if 'parameters' in a['reference']['fit']), default=None)
    for j, channel in enumerate(('joint','choice')):
        subset = [a for a in rows if a['key'][1] == j]
        timings[channel] = {'pairs': len(subset)}
        for mode in ('reference','candidate'):
            timings[channel][mode] = dict(
                cpu_s=sum(a[mode]['cpu_s'] for a in subset),
                wall_s=sum(a[mode]['wall_s'] for a in subset),
                converged=sum(a[mode]['fit'] is not None for a in subset))
        for i, truth in enumerate(families):
            selected = {}
            for k, family in enumerate(families):
                selected[family] = [a for a in subset if a['key'][0] == i and a['key'][2] == k]
            for n in (1,10):
                if any(not set(range(n)) <= {a['key'][3] for a in batch} for batch in selected.values()):
                    continue
                entry = dict(truth=truth, channel=channel, starts=n)
                for mode in ('reference','candidate'):
                    best = {family:min((a[mode]['fit']['bic'] for a in batch
                                       if a['key'][3] < n and a[mode]['fit'] is not None), default=None)
                            for family,batch in selected.items()}
                    rank = None
                    if all(bic is not None for bic in best.values()):
                        sorted_families = sorted(best,key=best.get)
                        if best[sorted_families[1]]-best[sorted_families[0]] >= 2:
                            rank = sorted_families[0]
                    entry[mode] = dict(best_bic=best, selected=rank)
                rankings.append(entry)
    return dict(pairs=len(rows), exact_equal=sum(a['reference']['fit']==a['candidate']['fit'] for a in rows),
                convergence_status_mismatches=status_mismatches, max_bic_delta=max_bic,
                max_parameter_delta=max_parameters, timings=timings, rankings=rankings,
                ranking_mismatches=sum(a['reference'] != a['candidate'] for a in rankings))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--workers', type=int, default=1, choices=range(1,4))
    parser.add_argument('--full-null', action='store_true')
    args = parser.parse_args()
    if args.output.exists():
        parser.error('refuse to overwrite previous qualification result')
    started=time.monotonic()
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        futures = [executor.submit(fit_pair, key) for key in keys(args.full_null)]
        rows = [f.result() for f in as_completed(futures)]
    document=dict(schema=1, stage='candidate qualification; production NOT_CHANGED',
                  reference_source_sha256=hashlib.sha256((Path(__file__).parent/'simulate.py').read_bytes()).hexdigest(),
                  runner_sources_sha256={name:hashlib.sha256((ROOT/'scripts'/name).read_bytes()).hexdigest()
                                         for name in ('cp_pilot.py','cp_recovery.py','cp_checkpoint.py')},
                  qualification_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                  workers=args.workers, full_null=args.full_null, total_wall_s=time.monotonic()-started,
                  summary=summarize(rows), rows=sorted(rows,key=lambda a:a['key']))
    args.output.write_text(json.dumps(document,indent=2,allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
