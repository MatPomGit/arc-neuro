"""Fixed-bank pattern-mixture point sensitivity, not confidence intervals."""
import numpy as np
from scipy.special import expit, logit
from scipy.optimize import brentq


RD_ZERO_TOL = 1e-12


def numerical_zero(value):
    """Normalize roundoff only; not a threshold for practical relevance."""
    return 0. if abs(value) <= RD_ZERO_TOL else float(value)


def cells(y, a):
    y, a = np.asarray(y, dtype=float), np.asarray(a)
    if (y.ndim != 2 or y.shape != a.shape or not y.size
            or not np.isin(a, [0, 1]).all() or np.isinf(y).any()
            or not np.isin(y[np.isfinite(y)], [0, 1]).all()):
        raise ValueError('invalid binary data/design')
    assigned = np.stack([a == arm for arm in (0, 1)])
    total = assigned.sum(axis=1)
    if np.any(total == 0):
        raise ValueError('empty assigned arm-scenario cell')
    observed = (assigned & np.isfinite(y)).sum(axis=1)
    success = (assigned & (y == 1)).sum(axis=1)
    return total, observed, success


def sensitivity(y, a, max_shift=20.):
    """Adverse path delta0=+d, delta1=-d; crossing RD=0, not CI=0."""
    if not np.isfinite(max_shift) or max_shift <= 0:
        raise ValueError('invalid maximum shift')
    total, observed, success = cells(y, a)
    missing = total-observed
    low, high = (success/total).mean(axis=1), ((success+missing)/total).mean(axis=1)
    shifts = sorted({d for d in (0., .5, 1., 2., 4.) if d <= max_shift} | {float(max_shift)})
    result = dict(bounds=[numerical_zero(low[1]-high[0]), numerical_zero(high[1]-low[0])],
                  shifts=shifts, rd_path=None, tipping=None,
                  max_shift=float(max_shift), status='empty_observed_cell')
    if np.any(observed == 0):
        return result
    p = success/observed
    # Exact observed risk anchor. At p=0/1 finite logit shifts retain the endpoint.
    logits = logit(p)

    def rd(d):
        q = expit(logits+np.array([[d], [-d]]))
        means = ((success+missing*q)/total).mean(axis=1)
        return float(means[1]-means[0])

    result['rd_path'] = [numerical_zero(rd(d)) for d in shifts]
    if numerical_zero(rd(0.)) <= 0:
        result.update(status='nonpositive_at_zero', tipping=0.)
    elif rd(max_shift) <= 0:
        result.update(status='crossing', tipping=float(brentq(rd, 0., max_shift)))
    elif numerical_zero(rd(max_shift)) == 0:
        result.update(status='crossing', tipping=float(max_shift))
    else:
        result.update(status='no_crossing_in_range')
    return result
