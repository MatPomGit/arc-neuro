"""Illustrative pre-pilot precision simulation; not empirical or final N selection."""
import argparse
import json
import warnings

import numpy as np
import scipy
from scipy.stats import norm
import statsmodels
from statsmodels.regression.mixed_linear_model import MixedLM, MixedLMParams
from simulator import allocation, allocation_schedule

SEED = 20261214
CASES = ((0.0, 0.0), (0.20, 0.0), (0.10, 0.03))
CONTRAST = np.array([0, 1, 0, 0.5] + [0] * 9)


def design(slots, experience):
    rows = []
    for slot, exp in zip(slots, experience):
        for period, (variant, scenario) in enumerate(allocation(slot)):
            a = int(variant == 'A')
            c = int(scenario.startswith('complex'))
            s = 1 if scenario.endswith('vent') else -1
            rows.append([1, a, c, a*c,
                         *[int(period == j) for j in (1, 2, 3)],
                         *[int(slot % 4 == j) for j in (1, 2, 3)],
                         exp, s*(1-c), s*c])
    return np.asarray(rows, dtype=float)


def fit_width(y, x, groups):
    if np.linalg.matrix_rank(x) < x.shape[1]:
        return None, 'rank'
    for slope in (True, False):
        z = x[:, :2] if slope else x[:, :1]
        model = MixedLM(y, x, groups=groups, exog_re=z)
        free = MixedLMParams.from_components(np.ones(x.shape[1]), np.eye(z.shape[1]))
        try:
            with warnings.catch_warnings():
                warnings.simplefilter('ignore')
                fit = model.fit(reml=True, free=free, method='lbfgs', disp=False)
            if not fit.converged or np.min(np.linalg.eigvalsh(fit.cov_re)) < 1e-4:
                continue
            cov = np.asarray(fit.cov_params())[:x.shape[1], :x.shape[1]]
            variance = float(CONTRAST @ cov @ CONTRAST)
            if np.isfinite(variance) and variance > 0:
                return float(norm.ppf(.975) * np.sqrt(variance)), 'slope' if slope else 'intercept'
        except (ValueError, np.linalg.LinAlgError, FloatingPointError):
            continue
    return None, 'fit_failure'


def simulate(n, reps, seed):
    rng = np.random.default_rng(seed)
    groups = np.repeat(np.arange(n), 4)
    results = []
    for dropout, missing in CASES:
        widths, complete, counts = [], [], dict(slope=0, intercept=0, rank=0, fit_failure=0)
        for _ in range(reps):
            slots = allocation_schedule(n, int(rng.integers(2**32)))
            x = design(slots, rng.binomial(1, .5, n))
            # Hypothetical independent random effects: SD(intercept)=8,
            # SD(A slope)=8; residual SD=sqrt(225-64), hence SD(D)=15
            # before rounding and clipping. No assumed mean A effect.
            y = (50 + 10*x[:, 2] + np.repeat(rng.normal(0, 8, n), 4)
                 + x[:, 1]*np.repeat(rng.normal(0, 8, n), 4)
                 + rng.normal(0, np.sqrt(161), n*4))
            y = np.clip(5*np.rint(y/5), 0, 100)
            keep = np.repeat(rng.random(n) >= dropout, 4) & (rng.random(n*4) >= missing)
            complete.append(int(keep.reshape(n, 4).all(axis=1).sum()))
            width, status = fit_width(y[keep], x[keep], groups[keep])
            counts[status] += 1
            if width is not None:
                widths.append(width)
        results.append(dict(dropout=dropout, trial_missing=missing,
                            fit_counts=counts, median_complete=float(np.median(complete)),
                            median_half_width=round(float(np.median(widths)), 4) if widths else None,
                            p90_half_width=round(float(np.quantile(widths, .9)), 4) if widths else None,
                            precision_success=int(sum(w <= 5 for w in widths)), reps=reps))
    return dict(n=n, seed=seed, versions=dict(numpy=np.__version__, scipy=scipy.__version__,
                                              statsmodels=statsmodels.__version__), cases=results)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, default=60)
    parser.add_argument('--reps', type=int, default=100)
    parser.add_argument('--seed', type=int, default=SEED)
    args = parser.parse_args()
    if args.reps <= 0:
        parser.error('reps must be positive')
    print(json.dumps(simulate(args.n, args.reps, args.seed), indent=2, sort_keys=True))
