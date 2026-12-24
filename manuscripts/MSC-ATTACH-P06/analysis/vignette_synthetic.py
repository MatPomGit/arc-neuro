"""Synthetic-only vignette generator; independent of CA."""
from itertools import product
from bisect import bisect_right
from math import isfinite, log, sqrt
from random import Random

VIGNETTES = tuple(product((0, 1), repeat=3))
THRESHOLDS = (-2.0, -1.2, -0.4, 0.4, 1.2, 2.0)
LOADINGS = (0.8, 1.0, 1.2, 0.8, 1.0, 1.2)
SCENARIOS = ("one", "rho50", "rho80", "rho95")
RHO = {"rho50": 0.5, "rho80": 0.8, "rho95": 0.95}


def means(vignette, scenario):
    """Fixed synthetic location design, shared by candidate scorers."""
    context, support, freedom = vignette
    if scenario == "one":
        z = 0.4 * (support - freedom) + 0.1 * context
        return z, -z
    return (0.5 * support + 0.1 * freedom + 0.1 * context,
            0.1 * support + 0.5 * freedom + 0.1 * context)


def generate(n, seed, scenario, dif_shift=0.0):
    """Return synthetic person blocks; context, support, freedom coded 0/1."""
    if n < 4 or scenario not in SCENARIOS or not isfinite(dif_shift):
        raise ValueError("Invalid sample size or scenario")
    rng = Random(seed)
    ids = list(range(n))
    rng.shuffle(ids)
    train = set(ids[:int(0.7 * n)])
    people = []
    for i in range(n):
        u = rng.gauss(0, 1)
        if scenario != "one":
            rho = RHO[scenario]
            a = rho * u + sqrt(1 - rho ** 2) * rng.gauss(0, 1)
        order = list(VIGNETTES)
        rng.shuffle(order)
        rows = []
        for context, support, freedom in order:
            m_c, m_a = means((context, support, freedom), scenario)
            states = (u + m_c, (-u if scenario == "one" else a) + m_a)
            responses = []
            for j, loading in enumerate(LOADINGS):
                p = min(max(rng.random(), 1e-15), 1 - 1e-15)
                latent = loading * states[j // 3] + log(p / (1 - p))
                # Shift all thresholds of a single item in context 1.
                shift = dif_shift if context == 1 and j == 0 else 0.0
                responses.append(1 + bisect_right(THRESHOLDS, latent - shift))
            rows.append({"vignette": (context, support, freedom),
                         "responses": responses})
        people.append({"person": i, "split": "train" if i in train else "test",
                       "rows": rows})
    return {"synthetic": True, "seed": seed, "scenario": scenario,
            "n": n, "people": people, "dif_shift": dif_shift}
