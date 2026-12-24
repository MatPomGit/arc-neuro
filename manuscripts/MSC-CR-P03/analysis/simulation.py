"""Synthetic binary network diffusion; no empirical calibration."""
from math import exp, isfinite


def step(neighbors, y, x, a, u, *, b0=-0.5, bx=0.0, bp=1.0,
         ba=0.0, bs=0.0):
    """Synchronous update with externally supplied uniform draws.

    neighbors is an adjacency list; all inputs refer to the old state.
    Isolated nodes have zero centered social exposure.
    """
    if not all(map(isfinite, (b0, bx, bp, ba, bs))):
        raise ValueError("Finite model coefficients required")
    n = len(y)
    if not all(len(v) == n for v in (neighbors, x, a, u)):
        raise ValueError("Inconsistent node counts")
    if any(v not in (0, 1) for seq in (y, x, a) for v in seq):
        raise ValueError("Expected binary inputs")
    if any(not 0 <= v < 1 for v in u):
        raise ValueError("Uniform draws must be in [0, 1)")
    result = []
    for i, adj in enumerate(neighbors):
        s = sum(y[j] for j in adj) / len(adj) - 0.5 if adj else 0.0
        z = b0 + bx*x[i] + bp*y[i] + ba*a[i] + bs*s
        if not isfinite(z):
            raise ValueError("Non-finite logit")
        q = 1/(1+exp(-z)) if z >= 0 else exp(z)/(1+exp(z))
        result.append(int(u[i] < q))
    return tuple(result)
