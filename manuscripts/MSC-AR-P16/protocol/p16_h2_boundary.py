"""Finite binomial enumeration of candidate H2 tests; no participant data."""
from __future__ import annotations

import json
from itertools import product

import numpy as np
import scipy
from scipy.stats import binom, norm, t


def boundary(n_r: int, n_w: int, p: float, alpha: float = .05) -> dict[str, float]:
    """Condition on fixed observed, independent binomial arm sizes.

    Equality p_R=p_W is the H2 null boundary; a statistic with zero
    estimated standard error is marked non-testable, not significant.
    """
    if min(n_r, n_w) < 2 or not 0 <= p <= 1 or not 0 < alpha < 1:
        raise ValueError("Invalid arm sizes, common risk or alpha")
    k_r = np.arange(n_r + 1)[:, None]
    k_w = np.arange(n_w + 1)[None, :]
    pr, pw = k_r / n_r, k_w / n_w
    delta = pw - pr
    mass = binom.pmf(k_r, n_r, p) * binom.pmf(k_w, n_w, p)
    if not np.isclose(mass.sum(), 1, atol=1e-12):
        raise ArithmeticError("Binomial mass does not sum to one")

    pooled = (k_r + k_w) / (n_r + n_w)
    score_var = pooled * (1 - pooled) * (1 / n_r + 1 / n_w)
    score_ok = score_var > 0
    score_reject = score_ok & (delta > norm.isf(alpha) * np.sqrt(score_var))

    vr, vw = pr * (1 - pr) / (n_r - 1), pw * (1 - pw) / (n_w - 1)
    var = vr + vw
    welch_ok = var > 0
    dof = np.divide(
        var**2,
        vr**2 / (n_r - 1) + vw**2 / (n_w - 1),
        out=np.ones_like(var),
        where=welch_ok,
    )
    welch_reject = welch_ok & (delta > t.isf(alpha, dof) * np.sqrt(var))

    def probability(mask):
        return float(mass[mask].sum())

    return {
        "n_r": n_r,
        "n_w": n_w,
        "p_equal": p,
        "score_rejection": probability(score_reject),
        "welch_rejection": probability(welch_reject),
        "score_unavailable": probability(~score_ok),
        "welch_unavailable": probability(~welch_ok),
        "discordance": probability(score_reject != welch_reject),
    }


def run():
    sizes = ((176, 176), (198, 198), (220, 220), (176, 198), (198, 176))
    risks = (.01, .05, .15, .30, .45, .5, .70, .85, .95, .99)
    return {
        "scope": "synthetic independent binomial H2 equality boundary; fixed observed counts",
        "alpha": .05,
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "scenarios": [boundary(n_r, n_w, p) for (n_r, n_w), p in product(sizes, risks)],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
