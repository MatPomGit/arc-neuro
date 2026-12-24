"""Small synthetic precision diagnostic, not qualification or sample-size selection."""
import argparse
import json
from math import sqrt
from random import Random
from statistics import mean

from qualify_stimuli import bootstrap_contrasts, contrasts

TRUTHS = {"rhetoric": 1.0, "diagnosticity": 0.0, "interaction": 0.0}
MECHANISMS = ("complete", "mcar_10", "selective")


def dataset(seed, mechanism):
    """Integer 1–7 ratings, crossed additive random effects, fixed balanced assignment."""
    if mechanism not in MECHANISMS:
        raise ValueError(mechanism)
    rng = Random(seed)
    people = [rng.randrange(2) for _ in range(24)]
    families = [rng.randrange(2) for _ in range(48)]
    rows = []
    for i in range(24):
        for j in range(24):
            family = 24 * (i % 2) + j
            d, r = divmod((j + i // 2) % 4, 2)
            rating = 2 + r + people[i] + families[family] + rng.randrange(2)
            # Same random draw regardless of mechanism; paired datasets.
            draw = rng.random()
            rate = 0 if mechanism == "complete" else (
                .10 if mechanism == "mcar_10" else (.35 if rating >= 5 else .05))
            rows.append(dict(assessor_id=f"A{i:02d}", family=f"F{family+1:02d}",
                             diagnosticity=d, rhetoric=r,
                             persuasion=None if draw < rate else rating))
    return rows


def wilson(success, total):
    if not total:
        return None
    z = 1.959963984540054
    p = success / total
    den = 1 + z*z/total
    center = (p + z*z/(2*total))/den
    half = z*sqrt(p*(1-p)/total + z*z/(4*total*total))/den
    return [max(0., center-half), min(1., center+half)]


def benchmark(n=100, b=499):
    if n < 1:
        raise ValueError("Positive number of datasets required")
    result = {}
    for mechanism in MECHANISMS:
        estimates = {key: [] for key in TRUTHS}
        widths = {key: [] for key in TRUTHS}
        covered = dict.fromkeys(TRUTHS, 0)
        missing = []
        unavailable = 0
        for index in range(n):
            rows = dataset(202612240100 + index, mechanism)
            missing.append(sum(row["persuasion"] is None for row in rows) / len(rows))
            point = contrasts(rows, "persuasion")
            boot = bootstrap_contrasts(rows, "persuasion", replicates=b,
                                       seed=202612240900 + index)
            for key, truth in TRUTHS.items():
                estimates[key].append(point[key]-truth)
                if boot["intervals"] is not None:
                    lo, hi = boot["intervals"][key]
                    covered[key] += lo <= truth <= hi
                    widths[key].append(hi-lo)
            unavailable += boot["intervals"] is None
        valid = n - unavailable
        result[mechanism] = {
            "datasets": n, "bootstrap_replicates": b, "mean_missing": mean(missing),
            "interval_unavailable": unavailable,
            "contrasts": {key: {"true": TRUTHS[key], "bias": mean(estimates[key]),
                                 "covered": covered[key], "valid": valid,
                                 "coverage": covered[key]/valid if valid else None,
                                 "coverage_wilson_95": wilson(covered[key], valid),
                                 "mean_width": mean(widths[key]) if valid else None}
                          for key in TRUTHS}}
    return {"status": "SYNTHETIC_DEVELOPMENT_DIAGNOSTIC", "dataset_seed_base": 202612240100,
            "bootstrap_seed_base": 202612240900, "scenarios": result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", type=int, default=100)
    parser.add_argument("--bootstrap", type=int, default=499)
    args = parser.parse_args()
    print(json.dumps(benchmark(args.datasets, args.bootstrap), indent=2))
