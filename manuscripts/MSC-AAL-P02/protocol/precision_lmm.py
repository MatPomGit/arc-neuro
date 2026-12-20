"""Illustrative pre-pilot precision simulation; not empirical or final N selection."""
import argparse
import json
import warnings

import numpy as np
import scipy
from scipy.stats import norm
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
    from statsmodels.regression.mixed_linear_model import MixedLM, MixedLMParams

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
    import statsmodels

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


def oracle_information():
    """Information contributions for a known covariance, at hypothetical SD(D)=15.

    Indices: allocation slot, binary experience, bit mask of observed periods.
    Reuses the fixed-effect design used by the REML simulation.
    """
    info = np.zeros((8, 2, 16, 13, 13))
    for slot in range(8):
        for exp in range(2):
            x = design([slot], [exp])
            a = x[:, 1]
            v = 64 * np.ones((4, 4)) + 64 * np.outer(a, a) + 161 * np.eye(4)
            for mask in range(1, 16):
                keep = np.array([bool(mask & (1 << k)) for k in range(4)])
                xo = x[keep]
                vo = v[np.ix_(keep, keep)]
                info[slot, exp, mask] = xo.T @ np.linalg.solve(vo, xo)
    return info


def oracle_half_width(information):
    """Known-covariance normal CI half-width; None for unidentifiable designs.

    Omit experience only if the observed participants have no variation in it.
    """
    # Experience is column 10. Its cross-product with the intercept equals
    # either zero or the intercept information if all observed groups agree.
    cols = np.arange(len(CONTRAST))
    if (np.isclose(information[0, 10], 0, atol=1e-12, rtol=0)
            or np.isclose(information[0, 10], information[0, 0],
                          atol=1e-12, rtol=0)):
        cols = cols[cols != 10]
    matrix = information[np.ix_(cols, cols)]
    if np.linalg.matrix_rank(matrix) != len(cols):
        return None
    contrast = CONTRAST[cols]
    variance = float(contrast @ np.linalg.solve(matrix, contrast))
    if not np.isfinite(variance) or variance <= 0:
        return None
    return float(norm.ppf(.975) * np.sqrt(variance))


def wilson(success, total):
    """95% Monte Carlo interval for the precision-success probability."""
    z = norm.ppf(.975)
    p = success / total
    d = 1 + z*z/total
    centre = (p + z*z/(2*total))/d
    half = z*np.sqrt(p*(1-p)/total + z*z/(4*total*total))/d
    return [max(0., centre-half), min(1., centre+half)]


def oracle_grid(reps, seed):
    """Design sensitivity without simulating human scores or estimating variance.

    Exact GLS information conditional on each randomized design/missingness mask.
    Independent whole-participant and per-trial loss (MCAR). All variance
    components scale together to give hypothetical unrounded contrast SDs.
    This is an optimistic benchmark, not REML precision or final sample size.
    """
    rng = np.random.default_rng(seed)
    info = oracle_information()
    records = []
    for n in (40, 60, 80, 100, 120):
        for dropout, missing in (*CASES, (.20, .05)):
            base_widths = []
            complete = []
            for _ in range(reps):
                slots = np.asarray(allocation_schedule(n, int(rng.integers(2**32))))
                exp = rng.binomial(1, .5, n)
                keep = ((rng.random(n) >= dropout)[:, None]
                        & (rng.random((n, 4)) >= missing))
                masks = keep @ (1 << np.arange(4))
                complete.append(int((masks == 15).sum()))
                width = oracle_half_width(info[slots, exp, masks].sum(axis=0))
                if width is not None:
                    base_widths.append(width)
            for sd in (15, 20, 25):
                widths = np.array(base_widths) * sd/15
                success = int(np.count_nonzero(widths <= 5))
                records.append(dict(n=n, dropout=dropout, trial_missing=missing,
                                    sd_contrast=sd, reps=reps, rank_fail=reps-len(widths),
                                    median_complete=float(np.median(complete)),
                                    median_half_width=float(np.median(widths)) if len(widths) else None,
                                    p90_half_width=float(np.quantile(widths, .9)) if len(widths) else None,
                                    precision_success=success,
                                    mc_wilson_95=wilson(success, reps)))
    return dict(seed=seed, versions=dict(numpy=np.__version__, scipy=scipy.__version__),
                method="known_covariance_GLS_normal_CI_MCAR", cases=records)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, default=60)
    parser.add_argument('--reps', type=int, default=100)
    parser.add_argument('--seed', type=int, default=SEED)
    parser.add_argument('--oracle-grid', action='store_true',
                        help='known-covariance sensitivity grid; no statsmodels required')
    args = parser.parse_args()
    if args.reps <= 0:
        parser.error('reps must be positive')
    result = oracle_grid(args.reps, args.seed) if args.oracle_grid else simulate(args.n, args.reps, args.seed)
    print(json.dumps(result, indent=2, sort_keys=True))
