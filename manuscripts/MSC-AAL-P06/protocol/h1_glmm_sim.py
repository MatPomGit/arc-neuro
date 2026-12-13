"""Small diagnostic simulation; not a sample-size or confirmatory power study."""
import argparse
import json
import platform
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.special import expit
from h1_glmm import bootstrap, calibrate, design, fit, simulate


def missingness(rng, y, a, c, mechanism, rate=.1):
    if mechanism not in ('MCAR', 'MAR', 'MNAR') or not 0 < rate < 1:
        raise ValueError('invalid mechanism or rate')
    score = np.zeros_like(y) if mechanism == 'MCAR' else .7*a+.5*c
    if mechanism == 'MNAR':
        score = score+1.2*(1-y)
    intercept = brentq(lambda b: expit(b+score).mean()-rate, -30, 30)
    mask = rng.random(y.shape) < expit(intercept+score)
    return np.where(mask, np.nan, y)


def replicate(args, mechanism=None):
    seed, rd, n, reps = args
    rng = np.random.default_rng(seed)
    a, p, c = design(n)
    v = np.linspace(-.7, .7, 8)
    sd = np.array([.8, .5, .3])
    beta = np.array([.8, calibrate(.8, .8, .3, .4*p-.3*c+v, rd), .4, -.3])
    y = simulate(rng, a, p, c, beta, sd, v)
    extra = {}
    if mechanism is not None:
        y = missingness(rng, y, a, c, mechanism)
        extra['missing'] = float(np.isnan(y).mean())
    try:
        f = fit(y, a, p, c)
    except (RuntimeError, ValueError, np.linalg.LinAlgError) as e:
        return dict(seed=seed, rd=None, fit_error=str(e), ci=None, **extra)
    row = dict(seed=seed, rd=f.rd, sd=f.sd.tolist(),
               outer_reduced=bool(f.sd[2]==0), attempts=f.attempts, **extra)
    try:
        return dict(**row, **bootstrap(rng, f, y, a, p, c, reps))
    except (RuntimeError, ValueError, np.linalg.LinAlgError) as e:
        return dict(**row, bootstrap_error=str(e), ci=None)


def summarize(rows, truth):
    errors = np.array([r['rd']-truth for r in rows if r['rd'] is not None])
    ci = [r['ci'] for r in rows if r['ci'] is not None]
    covered = sum(lo <= truth <= hi for lo, hi in ci)
    rejected = sum(lo > 0 or hi < 0 for lo, hi in ci)
    positive = sum(lo > 0 for lo, hi in ci)
    n, m = len(rows), len(ci)
    return dict(truth=truth, attempted=n, converged=len(errors), intervals=m,
                fit_failed=n-len(errors), ci_failed_after_fit=len(errors)-m,
                bias=float(errors.mean()) if errors.size else None,
                rmse=float(np.sqrt(np.mean(errors**2))) if errors.size else None,
                reduced=sum(r.get('outer_reduced', False) for r in rows),
                bootstrap_valid=sum(r.get('valid', 0) for r in rows),
                bootstrap_failed=sum(r.get('failed', 0) for r in rows),
                bootstrap_errors=sum('bootstrap_error' in r for r in rows),
                covered=covered, rejected=rejected, positive=positive,
                coverage_given_ci=covered/m if m else None,
                rejection_given_ci=rejected/m if m else None,
                positive_given_ci=positive/m if m else None,
                covered_per_attempt=covered/n if n else None,
                rejection_per_attempt=rejected/n if n else None,
                positive_per_attempt=positive/n if n else None)


def run(n=40, outer=6, reps=19, workers=1):
    if outer < 1 or reps < 2 or workers < 1:
        raise ValueError('invalid simulation counts')
    groups = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for k, rd in enumerate((0., .1)):
            args = [(20261213+10000*k+i, rd, n, reps) for i in range(outer)]
            rows = list(pool.map(replicate, args))
            groups.append(dict(summary=summarize(rows, rd), rows=rows))
    return dict(n=n, outer=outer, bootstrap_reps=reps, python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__, groups=groups)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, default=40)
    parser.add_argument('--outer', type=int, default=6)
    parser.add_argument('--reps', type=int, default=19)
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    print(json.dumps(run(args.n, args.outer, args.reps, args.workers), indent=2))
