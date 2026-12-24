import json
import math
import platform
from statistics import mean, stdev
import numpy as np
from smoke import run

# Same replicate seeds in each cell; disjoint from the historical 20 smoke seeds.
SEEDS = range(20262224, 20262244)
SCENARIOS = {
    "reference": {"loss": .25, "missingness": "MCAR", "jitter": 0.},
    "low_loss": {"loss": .10, "missingness": "MCAR", "jitter": 0.},
    "high_loss": {"loss": .40, "missingness": "MCAR", "jitter": 0.},
    "MAR": {"loss": .25, "missingness": "MAR", "jitter": 0.},
    "MNAR": {"loss": .25, "missingness": "MNAR", "jitter": 0.},
    "jitter": {"loss": .25, "missingness": "MCAR", "jitter": 1.2},
}


def wilson(successes, n):
    z = 1.959963984540054
    p = successes / n
    center = (p + z*z/(2*n))/(1+z*z/n)
    half = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return [max(0., center-half), min(1., center+half)]


def summarize(rows, reference_rows):
    good = [row for row in rows if "error" not in row]
    n = len(good)
    ref = {r["seed"]: r["delta_b"] for r in reference_rows if "error" not in r}
    shifts = [r["delta_b"] - ref[r["seed"]] for r in good if r["seed"] in ref]
    if not n:
        return {"requested": len(rows), "completed": 0}
    rejects = sum(r["ci"][0] > 0 for r in good)
    excludes = sum(r["ci"][0] > 0 or r["ci"][1] < 0 for r in good)
    return {
        "requested": len(rows), "completed": n,
        "mean_delta_b": mean(r["delta_b"] for r in good),
        "sd_delta_b": stdev(r["delta_b"] for r in good) if n > 1 else None,
        "paired_delta_vs_reference": mean(shifts) if shifts else None,
        "paired_n": len(shifts),
        "positive_rejections": rejects,
        "positive_rejection_wilson_95": wilson(rejects, n),
        "two_sided_exclusions": excludes,
        "mean_ci_width": mean(r["ci"][1] - r["ci"][0] for r in good),
        **{f"mean_{key}": mean(r[key] for r in good) for key in
           ("prompt_loss", "temporal_eligible", "opportunity_rate", "test_windows",
            "test_event_prevalence", "test_people_excluded", "train_people_excluded")},
    }


def experiment():
    import scipy
    import sklearn
    import warnings
    from sklearn.exceptions import ConvergenceWarning

    cells = {}
    for name, config in SCENARIOS.items():
        by_effect = {}
        for effect in (0., .6):
            rows = []
            for seed in SEEDS:
                try:
                    with warnings.catch_warnings():
                        warnings.simplefilter('error', ConvergenceWarning)
                        row = run(effect, seed, **config)
                    if not all(math.isfinite(x) for x in (row["delta_b"], *row["ci"])):
                        raise ValueError("nonfinite estimate")
                    rows.append({key: row[key] for key in ('seed', 'delta_b', 'ci', 'prompt_loss', 'temporal_eligible', 'opportunity_rate', 'test_windows', 'test_event_prevalence', 'test_people_excluded', 'train_people_excluded')})
                except (ValueError, FloatingPointError, ConvergenceWarning) as exc:
                    rows.append({"seed": seed, "error": str(exc)})
            reference = rows if name == "reference" else cells["reference"][str(effect)]["rows"]
            by_effect[str(effect)] = {"summary": summarize(rows, reference), "rows": rows}
        cells[name] = by_effect
    return {
        "synthetic": True,
        "interpretation": "bounded stress diagnostic; not qualified N, coverage or empirical results",
        "python": platform.python_version(),
        "numpy": np.__version__, "scipy": scipy.__version__, "sklearn": sklearn.__version__,
        "seeds": list(SEEDS), "scenarios": SCENARIOS,
        "n": 200, "days": 14, "prompts_per_day": 4,
        "cells": cells,
    }


if __name__ == "__main__":
    print(json.dumps(experiment(), separators=(',', ':'), sort_keys=True, allow_nan=False))
