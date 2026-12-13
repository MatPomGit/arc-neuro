"""Staged paired comparison; synthetic fixed bank, not final sample-size selection."""
import argparse
import json
import platform
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy
from h1_glmm_sim import (SEED_ROOT, SEED_SCHEME, replication_key,
                         replication_indices, sample, fit_observed)
from h1_glmm_missing import report
from h1_rd_simple import estimate


def replicate(args):
    n, mechanism, effect, i, reps = args
    truth = (0., .1)[effect]
    seed = replication_key(n, mechanism, effect, i)
    rng, y, a, p, c = sample(seed, truth, n, mechanism)
    simple = dict(seed=seed, missing=float(np.isnan(y).mean()), **estimate(y, a))
    glmm = fit_observed(seed, rng, y, a, p, c, reps, mechanism) if reps else None
    return dict(simple=simple, glmm=glmm)


def metrics(rows, truth, simple=False):
    out = report(rows, truth)
    errors = np.array([r['rd']-truth for r in rows if r['rd'] is not None])
    out['bias_mcse'] = float(errors.std(ddof=1)/np.sqrt(len(errors))) if len(errors)>1 else None
    out['rmse_mcse'] = (float((errors**2).std(ddof=1)/np.sqrt(len(errors))/(2*out['rmse']))
                        if len(errors)>1 and out['rmse']>0 else None)
    if simple:
        for k in ('reduced','scenario_boundary','bootstrap_valid','bootstrap_failed','bootstrap_errors'):
            out.pop(k)
    return out


def run(n, outer, paired, reps, start=0, workers=1):
    if not 0 <= paired <= outer or (paired and reps < 2) or workers < 1:
        raise ValueError('invalid simulation counts')
    indices = replication_indices(outer, start)
    groups = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for mechanism in ('MCAR', 'MAR', 'MNAR'):
            for effect, truth in enumerate((0., .1)):
                args = [(n, mechanism, effect, i, reps if i < start+paired else 0) for i in indices]
                rows = list(pool.map(replicate, args, chunksize=1 if paired else 32))
                simple = [r['simple'] for r in rows]
                group = dict(mechanism=mechanism, simple=metrics(simple, truth, True))
                if paired:
                    both = rows[:paired]
                    glmm = [r['glmm'] for r in both]
                    group.update(glmm=metrics(glmm, truth), paired_simple=metrics(simple[:paired], truth, True),
                                 pairs=[dict(seed=r['simple']['seed'], simple_rd=r['simple']['rd'], simple_ci=r['simple']['ci'],
                                             glmm_rd=r['glmm']['rd'], glmm_ci=r['glmm']['ci'], glmm_sd=r['glmm'].get('sd'),
                                             bootstrap_valid=r['glmm'].get('valid'), bootstrap_failed=r['glmm'].get('failed')) for r in both])
                groups.append(group)
    return dict(n=n, outer=outer, paired=paired, bootstrap_reps=reps, start=start,
                seed_scheme=SEED_SCHEME, seed_root=SEED_ROOT, python=platform.python_version(),
                numpy=np.__version__, scipy=scipy.__version__, groups=groups)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, required=True)
    parser.add_argument('--outer', type=int, default=1000)
    parser.add_argument('--paired', type=int, default=0)
    parser.add_argument('--reps', type=int, default=11)
    parser.add_argument('--start', type=int, default=20000)
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    print(json.dumps(run(args.n,args.outer,args.paired,args.reps,args.start,args.workers), indent=2, allow_nan=False))
