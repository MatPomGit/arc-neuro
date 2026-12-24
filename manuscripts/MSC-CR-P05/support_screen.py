"""Synthetic support screen for the prospective 36-item bank; not a GLMM.

The allocation is generated before any simulated answer. Results describe
eligible observed discordant trials and finite-bank support, not equivalence,
power, or a qualified sample size.
"""
import json
from statistics import NormalDist

import numpy as np

N_GRID = (60, 100, 160, 220, 300)
REPLICATES = 1000
SEED = 20261224
SCENARIOS = (
    ("equal_reference", (.70, .70, .70), .4, 0.),
    ("equal_adverse", (.70, .70, .70), .8, .10),
    ("heterogeneous_reference", (.55, .70, .85), .4, 0.),
    ("heterogeneous_adverse", (.55, .70, .85), .8, .10),
)


def logistic(x):
    return 1 / (1 + np.exp(-x))


def marginal_intercepts(targets, sd):
    """Match marginal baseline probabilities over person and item effects."""
    nodes, weights = np.polynomial.hermite.hermgauss(40)
    shift = 2 * sd * nodes  # sqrt(2) times the SD of N(0, 2 sd^2)
    lo = np.full(len(targets), -16.)
    hi = np.full(len(targets), 16.)
    for _ in range(60):
        mid = (lo + hi) / 2
        risks = (logistic(mid[:, None] + shift) @ weights) / np.sqrt(np.pi)
        below = risks < np.asarray(targets)
        lo = np.where(below, mid, lo)
        hi = np.where(below, hi, mid)
    return (lo + hi) / 2


def allocate(rng, replicates, groups, n):
    """Bank IDs 0..35; each 3-person block covers each item twice."""
    blocks = (n + 2) // 3
    order = np.argsort(rng.random((replicates, groups, blocks, 3, 12)), axis=-1)
    selected = np.stack([
        np.concatenate((order[..., :4 * k], order[..., 4 * (k + 1):]), axis=-1)
        for k in range(3)
    ], axis=3)
    selected += 12 * np.arange(3)[None, None, None, None, :, None]
    items = selected.reshape(replicates, groups, 3 * blocks, 3, 8)[:, :, :n]
    # Four correct and four incorrect advice trials in every domain.
    rank = np.argsort(np.argsort(rng.random(items.shape), axis=-1), axis=-1)
    return items.reshape(replicates, groups, n, 24), (rank < 4).reshape(replicates, groups, n, 24)


def generate(rng, replicates, n, targets, sd, missing):
    items, advice = allocate(rng, replicates, len(targets), n)
    item_effect = rng.normal(0, sd, (replicates, 36))
    person_effect = rng.normal(0, sd, (replicates, len(targets), n, 1))
    by_item = np.take_along_axis(item_effect[:, None, None, :], items, axis=-1)
    logits = marginal_intercepts(targets, sd)[None, :, None, None] + person_effect + by_item
    initial = rng.random(items.shape) < logistic(logits)
    observed = rng.random(items.shape) >= missing
    return items, advice, initial, observed


def diagnostics(items, advice, initial, observed):
    r, g, n, trials = items.shape
    offsets = (np.arange(r * g).reshape(r, g, 1, 1) * 36) + items
    discordant = initial != advice
    counts, persons, item_counts, missing_widths = [], [], [], []
    for a in (0, 1):
        possible = discordant & (advice == a)
        mask = possible & observed
        counts.append(mask.sum(axis=(2, 3)))
        persons.append(mask.any(axis=3).sum(axis=2))
        item_counts.append(np.bincount(offsets[mask], minlength=r*g*36).reshape(r,g,36))
        total = possible.sum(axis=(2, 3))
        missing_widths.append(np.divide(total - counts[-1], total,
                          out=np.ones_like(total, dtype=float), where=total > 0))
    counts = np.stack(counts, axis=-1)
    persons = np.stack(persons, axis=-1)
    item_counts = np.stack(item_counts, axis=-1)
    return {
        "trials": counts,
        "persons": persons,
        "item_counts": item_counts,
        "min_trials": counts.min(axis=(1, 2)),
        "min_persons": persons.min(axis=(1, 2)),
        "min_item_count": item_counts.min(axis=(1, 2, 3)),
        "baseline": initial.mean(axis=(2, 3)),
        "raw_selectivity_bound_width": (missing_widths[0] + missing_widths[1]).max(axis=1),
    }


def lower_wilson(successes, n):
    z = NormalDist().inv_cdf(.975)
    p = successes / n
    return (p + z*z/(2*n) - z*np.sqrt(p*(1-p)/n + z*z/(4*n*n))) / (1 + z*z/n)


def screen(n, targets, sd, missing, seed, replicates=REPLICATES):
    rng = np.random.default_rng(seed)
    keys = ("trials", "min_trials", "min_persons", "min_item_count", "baseline",
            "raw_selectivity_bound_width")
    combined = {k: [] for k in keys}
    for start in range(0, replicates, 25):
        d = diagnostics(*generate(rng, min(25, replicates - start), n, targets, sd, missing))
        for key in keys:
            combined[key].append(d[key])
    d = {k: np.concatenate(v) for k,v in combined.items()}
    full = int(np.count_nonzero(d["min_item_count"] > 0))
    return {
        "n_per_group": n, "replicates": replicates,
        "full_support_count": full, "full_support_wilson_lower_95": lower_wilson(full, replicates),
        "min_item_count_p05": float(np.quantile(d["min_item_count"], .05)),
        "min_trials_p05": float(np.quantile(d["min_trials"], .05)),
        "min_persons_p05": float(np.quantile(d["min_persons"], .05)),
        "mean_trials_by_group_and_advice": d["trials"].mean(axis=0).tolist(),
        "mean_baseline_by_group": d["baseline"].mean(axis=0).tolist(),
        "max_raw_selectivity_bound_width_p95": float(np.quantile(d["raw_selectivity_bound_width"], .95)),
    }


def experiment():
    return {
        "synthetic": True,
        "interpretation": "support screen only: no fitted GLMM, power, DIF or qualified N",
        "seed": SEED, "numpy": np.__version__, "advice_cell_order": [0, 1],
        "group_order": ["10-12", "15-17", "20-30"],
        "scenarios": [
            {"name": name, "baseline_targets": targets,
             "sd_person_and_item": sd, "missing_probability": missing,
             "results": [screen(n, targets, sd, missing,
                                np.random.SeedSequence([SEED, index, n])) for n in N_GRID]}
            for index, (name, targets, sd, missing) in enumerate(SCENARIOS)
        ],
    }


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2, sort_keys=True, allow_nan=False))
