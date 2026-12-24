"""Finite conditional Fisher calibration for the candidate one-sided H2 test."""
from itertools import product

import numpy as np
from scipy.stats import binom, hypergeom


def conditional_rejection(n_r, n_w, alpha=.05):
    """Return conditional null rejection probabilities for every total success count."""
    if type(n_r) is not int or type(n_w) is not int or min(n_r, n_w) < 1:
        raise ValueError("Arm sizes must be positive integers")
    if not 0 < alpha < 1:
        raise ValueError("Invalid alpha")
    n = n_r + n_w
    values = []
    for total in range(n + 1):
        counts_w = np.arange(max(0, total - n_r), min(n_w, total) + 1)
        mass = hypergeom.pmf(counts_w, n, total, n_w)
        if not np.isclose(mass.sum(), 1, atol=1e-12):
            raise ArithmeticError("Conditional mass does not sum to one")
        p = hypergeom.sf(counts_w - 1, n, total, n_w)
        values.append(float(mass[p <= alpha].sum()))
    return np.array(values)


def run():
    """Evaluate the same fixed-size equality grid as p16_h2_boundary."""
    sizes = ((176, 176), (198, 198), (220, 220), (176, 198), (198, 176))
    risks = (.01, .05, .15, .30, .45, .5, .70, .85, .95, .99)
    rows = []
    for n_r, n_w in sizes:
        c = conditional_rejection(n_r, n_w)
        for risk in risks:
            mass = binom.pmf(np.arange(n_r + n_w + 1), n_r + n_w, risk)
            rows.append(dict(n_r=n_r, n_w=n_w, p_equal=risk,
                             rejection=float(mass @ c), conditional_max=float(c.max())))
    return rows


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2))
