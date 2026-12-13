"""Small diagnostic simulation; not a sample-size or confirmatory power study."""
import argparse
import json
import platform
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.special import expit
from h1_glmm import bootstrap, calibrate, design, fit, simulate


SEED_ROOT = 20261213
SEED_SCHEME = 'spawn-key-v1'
MECHANISM_CODES = {None: 0, 'MCAR': 1, 'MAR': 2, 'MNAR': 3}


def replication_key(n, mechanism, effect_index, index):
    """Stable, disjoint configuration identities, independent of batch size/order."""
    if mechanism not in MECHANISM_CODES or effect_index not in (0, 1):
        raise ValueError('invalid configuration')
    if not all(isinstance(x, (int, np.integer)) and 0 <= x < 2**32 for x in (n, index)):
        raise ValueError('n and replicate index must be uint32 integers')
    return (int(n), MECHANISM_CODES[mechanism], int(effect_index), int(index))


def replication_rng(seed):
    """Serialized spawn keys for new runs; integer seeds for historical fixtures."""
    if isinstance(seed, (tuple, list)):
        return np.random.default_rng(np.random.SeedSequence(SEED_ROOT, spawn_key=tuple(seed)))
    return np.random.default_rng(seed)


def replication_indices(outer, start):
    if not all(isinstance(x, (int, np.integer)) for x in (outer, start)) or outer < 1 or start < 0 or start+outer > 2**32:
        raise ValueError('invalid replication range')
    return range(start, start+outer)


def missingness(rng, y, a, c, mechanism, rate=.1):
    if mechanism not in ('MCAR', 'MAR', 'MNAR') or not 0 < rate < 1:
        raise ValueError('invalid mechanism or rate')
    score = np.zeros_like(y) if mechanism == 'MCAR' else .7*a+.5*c
    if mechanism == 'MNAR':
        score = score+1.2*(1-y)
    intercept = brentq(lambda b: expit(b+score).mean()-rate, -30, 30)
    mask = rng.random(y.shape) < expit(intercept+score)
    return np.where(mask, np.nan, y)


@lru_cache(maxsize=2)
def simulation_beta(rd):
    _, p, c = design(4)
    v = np.linspace(-.7, .7, 8)
    return (.8, calibrate(.8, .8, .3, .4*p-.3*c+v, rd), .4, -.3)


def sample(seed, rd, n, mechanism=None):
    """One fixed-bank synthetic dataset and its remaining RNG stream."""
    rng = replication_rng(seed)
    a, p, c = design(n)
    v = np.linspace(-.7, .7, 8)
    sd = np.array([.8, .5, .3])
    beta = np.array(simulation_beta(rd))
    y = simulate(rng, a, p, c, beta, sd, v)
    if mechanism is not None:
        y = missingness(rng, y, a, c, mechanism)
    return rng, y, a, p, c


def fit_observed(seed, rng, y, a, p, c, reps, mechanism=None):
    extra = {} if mechanism is None else {'missing': float(np.isnan(y).mean())}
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


def replicate(args, mechanism=None):
    seed, rd, n, reps = args
    return fit_observed(seed, *sample(seed, rd, n, mechanism), reps, mechanism)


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


def run(n=40, outer=6, reps=19, workers=1, start=0):
    indices = replication_indices(outer, start)
    if reps < 2 or workers < 1:
        raise ValueError('invalid simulation counts')
    groups = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for k, rd in enumerate((0., .1)):
            args = [(replication_key(n, None, k, i), rd, n, reps) for i in indices]
            rows = list(pool.map(replicate, args))
            groups.append(dict(summary=summarize(rows, rd), rows=rows))
    return dict(n=n, outer=outer, start=start, seed_scheme=SEED_SCHEME, seed_root=SEED_ROOT, bootstrap_reps=reps, python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__, groups=groups)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, default=40)
    parser.add_argument('--outer', type=int, default=6)
    parser.add_argument('--reps', type=int, default=19)
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--start', type=int, default=0)
    args = parser.parse_args()
    print(json.dumps(run(args.n, args.outer, args.reps, args.workers, args.start), indent=2))
