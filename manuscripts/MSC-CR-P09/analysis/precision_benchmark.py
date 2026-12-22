"""Reproducible prospective design stress test; all data synthetic."""
import argparse
import json
from math import ceil, comb
from pathlib import Path
from statistics import NormalDist

import numpy as np
from t02 import ITEMS, schedule, estimate
from t02_checks import missing_bounds

SEED = 20261222
Z = NormalDist().inv_cdf(.975)


def allocation(n):
    a = np.empty((n, 4, 8), dtype=np.int8)
    b = a.copy()
    for block in range(n):
        for slot, row in enumerate(schedule(909, block)):
            for item, x, y in row:
                a[block, slot, ITEMS.index(item)] = x
                b[block, slot, ITEMS.index(item)] = y
    return a, b


def contrasts(points, observed, a, b):
    sign = np.where(a == b, 1, -1)
    signed = sign * points
    full = signed.sum(axis=(2, 3)) / 80
    complete = observed.all(axis=(2, 3))
    lower = np.where(observed, signed, np.minimum(0, 10 * sign))
    upper = np.where(observed, signed, np.maximum(0, 10 * sign))
    return full, complete, lower.sum(axis=(1, 2, 3)) / (80 * a.shape[0]), upper.sum(
        axis=(1, 2, 3)) / (80 * a.shape[0])


def assurance(n, p, k=30):
    return 1 - sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(min(k, n + 1)))


def recruitment(p, k=30):
    """Minimum multiple of five blocks with >=90% retention assurance."""
    expected = 5 * ceil(k / (5 * p))
    # Expected count alone may be insufficient; start at smallest feasible multiple.
    n = max(k, 5 * ceil(k / 5))
    while assurance(n, p, k) < .90:
        n += 5
    return {"complete_probability": p, "expected_count_plan_people": 4 * expected,
            "assurance_plan_people": 4 * n,
            "assurance_at_expected_plan": assurance(expected, p, k),
            "assurance_at_assurance_plan": assurance(n, p, k)}


def available_case(points, observed, a, b):
    """Four pooled cell means and block influence-function SE.

    Retains partial blocks; assumes observed cell means identify the
    corresponding full cell means. No correction for outcome-dependent loss.
    """
    counts = []
    totals = []
    for x, y in ((0, 0), (0, 1), (1, 0), (1, 1)):
        mask = observed & (a == x) & (b == y)
        counts.append(mask.sum(axis=(2, 3)))
        totals.append((mask * points).sum(axis=(2, 3)) / 10)
    counts = np.stack(counts, axis=-1)
    totals = np.stack(totals, axis=-1)
    valid = (counts.sum(axis=1) > 0).all(axis=1)
    counts = counts[valid]
    totals = totals[valid]
    means = totals.sum(axis=1) / counts.sum(axis=1)
    signs = np.array([1., -1., -1., 1.])
    avg = means @ signs
    influence = ((totals - counts * means[:, None, :]) /
                 counts.mean(axis=1)[:, None, :]) @ signs
    se = influence.std(axis=1, ddof=1) / np.sqrt(a.shape[0])
    return avg, se, valid


def summarize(points, observed, a, b, delta):
    full, complete, low, high = contrasts(points, observed, a, b)
    truth = full.mean(axis=1)
    retained = complete.sum(axis=1)
    valid = retained >= 2
    count = retained[valid]
    c = complete[valid]
    f = full[valid]
    avg = np.sum(c * f, axis=1) / count
    se = np.sqrt(np.sum(c * (f - avg[:, None])**2, axis=1) /
                 (count - 1) / count)
    half = Z * se
    alt, alt_se, alt_valid = available_case(points, observed, a, b)
    alt_half = Z * alt_se
    return {
        "available_valid_replays": int(alt_valid.sum()),
        "bias_available": float(np.mean(alt - delta)),
        "coverage_available": float(np.mean(np.abs(alt - delta) <= alt_half)),
        "mean_half_width_available": float(np.mean(alt_half)),
        "prob_half_width_available_at_most_010_unconditional": float(np.sum(alt_half <= .10)/len(valid)),
        "valid_replays": int(valid.sum()),
        "mean_completion": float(observed.mean()),
        "mean_complete_blocks": float(retained.mean()),
        "prob_at_least_30_blocks": float(np.mean(retained >= 30)),
        "bias_complete": float(np.mean(avg - delta)),
        "bias_full": float(np.mean(truth - delta)),
        "coverage_complete": float(np.mean(np.abs(avg - delta) <= half)),
        "mean_half_width_complete": float(np.mean(half)),
        "prob_half_width_at_most_010_unconditional": float(np.sum(half <= .10)/len(valid)),
        "mean_bound_width": float(np.mean(high - low)),
        "realized_truth_in_bounds": int(np.sum((low <= truth + 1e-12) & (truth <= high + 1e-12))),
        "bounds_exclude_zero": float(np.mean((low > 0) | (high < 0))),
    }


def run(reps=2000):
    results = []
    for n in (30, 40, 60):
        a, b = allocation(n)
        for hetero in (.0, .15):
            for delta in (.0, .12):
                rng = np.random.default_rng(SEED + n * 100 + int(hetero * 100) * 10 + int(delta * 100))
                shape = (reps, n, 4, 8)
                person = rng.choice([-.10, .10], size=(reps, n, 4, 1))
                block = rng.choice([-.03, .03], size=(reps, n, 1, 1))
                interaction = rng.choice([-hetero, hetero], size=(reps, n, 4, 1))
                item = np.array([-.08, -.06, -.04, -.02, .02, .04, .06, .08])
                p = .50 + person + block + item - .07*b + (delta + interaction)*a*b
                assert p.min() >= 0 and p.max() <= 1
                points = rng.binomial(10, p)
                full = (np.where(a == b, 1, -1)*points).sum(axis=(2, 3))/80
                # One common uniform field permits paired omission comparisons.
                u = rng.random(shape)
                v = rng.random((reps, n, 1, 1))
                masks = {
                    "none": np.ones(shape, dtype=bool),
                    "row_001": u >= .01,
                    "row_005": u >= .05,
                    "whole_block_005": np.broadcast_to(v >= .05, shape),
                    "selective_block": np.broadcast_to(
                        v >= np.where(full[..., None, None] > delta, .30, .02), shape),
                }
                for name, mask in masks.items():
                    result = summarize(points, mask, a, b, delta)
                    results.append({"blocks": n, "heterogeneity": hetero,
                                    "delta": delta, "mask": name, **result})
    plans = []
    for missing in (0., .005, .01, .02, .05, .10):
        for topology, p in (("row", (1-missing)**32), ("person", (1-missing)**4),
                            ("block", 1-missing)):
            plans.append({"missing_fraction": missing, "topology": topology,
                          **recruitment(p)})
    return {"seed": SEED, "replays_per_cell": reps, "numpy": np.__version__,
            "design": "allocation from t02.schedule(909, block); conditional Binomial(10,p)",
            "planning": plans, "simulation": results}


def check_against_original():
    a, b = allocation(3)
    rng = np.random.default_rng(SEED)
    points = rng.integers(0, 11, size=(1, 3, 4, 8))
    mask = np.ones_like(points, dtype=bool)
    mask[0, 0, 0, 0] = False
    rows = [(block, slot, ITEMS[item], int(a[block, slot, item]),
             int(b[block, slot, item]), int(points[0, block, slot, item])
             if mask[0, block, slot, item] else None)
            for block in range(3) for slot in range(4) for item in range(8)]
    full, complete, low, high = contrasts(points, mask, a, b)
    original = estimate(rows)
    bounds = missing_bounds(rows, range(3))
    assert abs(original["estimate"] - full[complete].mean()) < 1e-12
    assert abs(bounds["lower"] - low[0]) < 1e-12
    assert abs(bounds["upper"] - high[0]) < 1e-12
    assert abs(high[0] - low[0] - 1/24) < 1e-12
    all_mask = np.ones_like(mask)
    alt, se, valid = available_case(points, all_mask, a, b)
    assert valid[0]
    assert abs(alt[0] - full.mean()) < 1e-12
    assert abs(se[0] - full.std(ddof=1)/np.sqrt(3)) < 1e-12
    alt, _, valid = available_case(points, mask, a, b)
    assert valid[0]
    cell_means = []
    for x, y in ((0, 0), (0, 1), (1, 0), (1, 1)):
        values = [r[5]/10 for r in rows if r[3:5] == (x, y) and r[5] is not None]
        cell_means.append(sum(values)/len(values))
    assert abs(alt[0] - (cell_means[0]-cell_means[1]-cell_means[2]+cell_means[3])) < 1e-12


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--reps", type=int, default=2000)
    args = parser.parse_args()
    check_against_original()
    args.out.write_text(json.dumps(run(args.reps), ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")
