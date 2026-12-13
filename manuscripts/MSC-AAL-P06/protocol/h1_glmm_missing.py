"""Synthetic missingness diagnostic; conditional-mask bootstrap is not MAR/MNAR validation."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
import platform

import numpy as np
import scipy
from h1_glmm_sim import replicate, summarize


def replicate_missing(args):
    seed, n, truth, mechanism, reps = args
    return replicate((seed, truth, n, reps), mechanism)


def report(rows, truth):
    out = summarize(rows, truth)
    out['missing_mean'] = float(np.mean([r['missing'] for r in rows]))
    out['scenario_boundary'] = sum(r.get('sd', [0, np.inf])[1] <= .011 for r in rows)
    for key in ('coverage_given_ci', 'rejection_given_ci', 'positive_given_ci', 'covered_per_attempt', 'rejection_per_attempt', 'positive_per_attempt'):
        p = out[key]
        n = out['intervals'] if key.endswith('given_ci') else out['attempted']
        if p is None:
            out[key+'_mcse'] = out[key+'_wilson95'] = None
            continue
        out[key+'_mcse'] = float(np.sqrt(p*(1-p)/n))
        z = 1.959963984540054
        center = (p+z*z/(2*n))/(1+z*z/n)
        half = z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
        out[key+'_wilson95'] = [float(max(0,center-half)),float(min(1,center+half))]
    return out


def run(n=40, outer=4, reps=9, workers=1):
    if outer < 1 or reps < 2 or workers < 1:
        raise ValueError('invalid simulation counts')
    groups = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for k, mechanism in enumerate(('MCAR', 'MAR', 'MNAR')):
            for l, truth in enumerate((0., .1)):
                args = [(20261213+100000*n+10000*k+1000*l+i, n, truth, mechanism, reps) for i in range(outer)]
                rows = list(pool.map(replicate_missing, args))
                groups.append(dict(mechanism=mechanism, summary=report(rows, truth), rows=rows))
    return dict(n=n, outer=outer, bootstrap_reps=reps, python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__, groups=groups)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, default=40)
    parser.add_argument('--outer', type=int, default=4)
    parser.add_argument('--reps', type=int, default=9)
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    print(json.dumps(run(args.n, args.outer, args.reps, args.workers), indent=2, allow_nan=False))
