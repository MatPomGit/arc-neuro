"""Prospective student-cluster percentile bootstrap, standard library only."""
import math
import random

from t02_scoring import kappa, icc_a1


def _percentile(sorted_values, p):
    pos = (len(sorted_values) - 1) * p
    lo = int(pos)
    hi = min(lo + 1, len(sorted_values) - 1)
    return sorted_values[lo] + (pos - lo) * (sorted_values[hi] - sorted_values[lo])


def cluster_ci(clusters, metric, *, repetitions=2000, seed=808):
    """Map student ID to nonempty sequence of paired ratings for ONE metric.

    Use all observed students, including those with only missing pairs.
    Sample G students with replacement and retain every row per draw.
    Percentile interval conditional on estimable draws; suppress it if >5%
    fail, the original estimate is undefined, or <2 informative students.
    The 95% valid-draw rule is a prospective reporting guard, not coverage proof.
    """
    if type(repetitions) is not int or repetitions < 1:
        raise ValueError("positive integer repetitions required")
    if type(seed) is not int:
        raise ValueError("integer seed required")
    metrics = {"binary": kappa, "ordinal": lambda rows: kappa(rows, ordinal=True),
               "icc": icc_a1}
    if metric not in metrics:
        raise ValueError("unknown metric")
    if any(not isinstance(key, str) or not key for key in clusters):
        raise ValueError("nonempty string student IDs required")
    groups = [tuple(tuple(pair) for pair in clusters[key]) for key in sorted(clusters)]
    if any(not group for group in groups):
        raise ValueError("empty student cluster")
    evaluate = metrics[metric]
    point = evaluate([pair for group in groups for pair in group])
    informative = sum(any(None not in pair for pair in group) for group in groups)
    g = len(groups)
    rng = random.Random(seed)
    values = []
    if g:
        for _ in range(repetitions):
            rows = [pair for _ in range(g) for pair in groups[rng.randrange(g)]]
            value = evaluate(rows)["value"]
            if value is not None and math.isfinite(value):
                values.append(value)
    valid = len(values)
    interval = None
    if point["value"] is None:
        status = "undefined_point"
    elif informative < 2:
        status = "insufficient_clusters"
    elif valid * 20 < repetitions * 19:
        status = "too_many_undefined"
    else:
        status = "ok"
        values.sort()
        interval = (_percentile(values, .025), _percentile(values, .975))
    return {"estimate": point["value"], "ci95": interval, "status": status,
            "students": g, "informative_students": informative,
            "pairs": point["n"], "missing_pairs": point["missing"],
            "valid": valid, "undefined": repetitions - valid,
            "repetitions": repetitions, "seed": seed}
