"""Additional fixed-bank simulation profiles; all outcomes synthetic."""
import argparse
import json
import platform
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

import numpy as np
import scipy
from scipy.optimize import brentq
from h1_glmm import design, calibrate, simulate
from h1_glmm_sim import SEED_ROOT, replication_rng, replication_indices, missingness
from h1_marginal import marginal_probability
from h1_rd_simple import estimate
from h1_compare import metrics
from h1_mnar import sensitivity

# Stable profile indices, not a full factorial. Dropout independent of Y and assignment.
PROFILES = ((.60, .50, None, 0., 0.), (.60, .70, 'MCAR', .05, 0.),
            (.75, .70, 'MAR', .15, .10), (.80, .70, 'MAR', .20, .10),
            (.80, .70, 'MNAR', .20, .10))
EFFECTS = (0., .05, .10, .15)


@lru_cache(maxsize=20)
def parameters(profile, effect):
    baseline, _, _, _, _ = PROFILES[profile]
    _, p, c = design(4)
    v = np.linspace(-.7, .7, 8)
    offset = .4*p-.3*c+v
    b0 = brentq(lambda b: marginal_probability(b, .8, offset)-baseline, -30, 30)
    return (b0, calibrate(b0, .8, .3, offset, EFFECTS[effect]), .4, -.3)


def sample(args):
    n, profile, effect, index = args
    _, fraction, mechanism, rate, dropout = PROFILES[profile]
    # First component 0 reserves a disjoint namespace from prior keys (N>=4).
    rng = replication_rng((0, n, profile, effect, index))
    a, p, c = design(n)
    a[:int(round(fraction*n))] = a[0].copy()
    a[int(round(fraction*n)):] = 1-a[0]
    y = simulate(rng, a, p, c, parameters(profile, effect), [.8,.5,.3], np.linspace(-.7,.7,8))
    if mechanism is not None:
        y = missingness(rng, y, a, c, mechanism, rate)
    lost = rng.random(n) < dropout
    y[lost] = np.nan
    return y, a, lost


def replicate(args):
    y, a, lost = sample(args)
    out = dict(missing=float(np.isnan(y).mean()), dropout=float(lost.mean()), **estimate(y,a))
    sens = sensitivity(y,a)
    return dict(**out, lower=sens['bounds'][0], upper=sens['bounds'][1], tipping=sens['tipping'],
                tipping_status=sens['status'])


def run(outer=1000, workers=1, start=0):
    indices = replication_indices(outer, start)
    groups = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for n in (40,80,160,320):
            for profile in range(len(PROFILES)):
                for effect, truth in enumerate(EFFECTS):
                    rows = list(pool.map(replicate, ((n,profile,effect,i) for i in indices), chunksize=32))
                    summary = metrics(rows, truth, True)
                    summary.update(dropout_mean=float(np.mean([r['dropout'] for r in rows])),
                                   mean_bound_width=float(np.mean([r['upper']-r['lower'] for r in rows])),
                                   robust_positive=sum(r['lower']>0 for r in rows),
                                   tipping_counts={s:sum(r['tipping_status']==s for r in rows) for s in
                                     ('empty_observed_cell','nonpositive_at_zero','crossing','no_crossing_in_range')})
                    groups.append(dict(n=n,profile=profile,truth=truth,summary=summary))
    return dict(profiles=PROFILES, effects=EFFECTS, seed_root=SEED_ROOT, seed_scheme='spawn-key-v1-extended',
                start=start, outer=outer, python=platform.python_version(), numpy=np.__version__,
                scipy=scipy.__version__, groups=groups)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outer', type=int, default=1000)
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--start', type=int, default=0)
    args = parser.parse_args()
    print(json.dumps(run(args.outer,args.workers,args.start), indent=2, allow_nan=False))
