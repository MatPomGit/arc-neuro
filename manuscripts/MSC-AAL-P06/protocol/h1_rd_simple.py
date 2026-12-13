"""Equal fixed-bank cell weights with participant-cluster delta intervals."""
import numpy as np
from scipy.stats import t


def estimate(y, a):
    y, a = np.asarray(y, dtype=float), np.asarray(a)
    if (y.ndim != 2 or y.shape != a.shape or not y.size
            or not np.isin(a, [0, 1]).all() or np.isinf(y).any()
            or not np.isin(y[np.isfinite(y)], [0, 1]).all()):
        raise ValueError('invalid binary data/design')
    n, j = a.shape
    observed = np.isfinite(y)
    y0 = np.where(observed, y, 0.)
    masks = [(a == arm) & observed for arm in (0, 1)]
    counts = np.stack([m.sum(axis=0) for m in masks])
    if np.any(counts == 0):
        return dict(rd=None, ci=None, error='empty observed arm-scenario cell')
    means = np.stack([(m*y0).sum(axis=0) for m in masks])/counts
    p0, p1 = means.mean(axis=1)
    influence = [(m*(y0-means[arm])*n/counts[arm]).mean(axis=1)
                 for arm, m in enumerate(masks)]
    psi = influence[1]-influence[0]
    # Condition on the complementary randomized lists; fixed bank, independent participants.
    _, strata = np.unique(a, axis=0, return_inverse=True)
    sizes = np.bincount(strata)
    rd = float(p1-p0)
    result = dict(rd=rd, p0=float(p0), p1=float(p1), ci=None, se=None)
    if np.any(sizes < 2):
        return dict(**result, ci_error='singleton randomization list')
    variance = sum(len(z)*np.var(z, ddof=1) for k in range(len(sizes))
                   for z in [psi[strata == k]])/n**2
    se = float(np.sqrt(variance))
    if not np.isfinite(se) or se == 0:
        return dict(**result, ci_error='degenerate variance')
    half = float(t.ppf(.975, n-len(sizes))*se)
    result.update(ci=[rd-half, rd+half], se=se)
    return result
