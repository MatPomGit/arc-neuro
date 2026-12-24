"""Candidate form-rating summaries; no empirical qualification decision."""
from collections import Counter
from random import Random
from statistics import mean
import json
import sys

from generate_stimuli import generate


def _contrasts(means):
    a, b, c, d = means
    return {"rhetoric": ((b-a)+(d-c))/2,
            "diagnosticity": ((c-a)+(d-b))/2,
            "rhetoric_at_low": b-a, "rhetoric_at_high": d-c,
            "diagnosticity_at_neutral": c-a, "diagnosticity_at_persuasive": d-b,
            "interaction": (d-c)-(b-a)}


def contrasts(rows, field):
    cells = {(d, r): [] for d in (0, 1) for r in (0, 1)}
    for row in rows:
        cell = (row["diagnosticity"], row["rhetoric"])
        if cell not in cells:
            raise ValueError("Invalid factor level")
        value = row.get(field)
        if value is None:
            continue
        if not isinstance(value, (int, float)) or isinstance(value, bool) or not 1 <= value <= 7:
            raise ValueError("Rating outside 1–7")
        cells[cell].append(value)
    if not all(cells.values()):
        raise ValueError("Empty rating cell")
    means = [mean(cells[k]) for k in ((0, 0), (0, 1), (1, 0), (1, 1))]
    return {"means": means, "counts": [len(v) for v in cells.values()],
            **_contrasts(means)}


def validate_assignments(rows):
    """Enforce one version of a known stimulus family per form assessor."""
    variants = {(row["family"], row["diagnosticity"], row["rhetoric"])
                for row in generate()}
    seen = set()
    for row in rows:
        assessor = row.get("assessor_id")
        family = row.get("family")
        if not isinstance(assessor, str) or not assessor or assessor != assessor.strip():
            raise ValueError("Missing or invalid assessor ID")
        d, r = row.get("diagnosticity"), row.get("rhetoric")
        if not isinstance(family, str) or type(d) is not int or type(r) is not int or (family, d, r) not in variants:
            raise ValueError("Unknown stimulus variant")
        key = (assessor, family)
        if key in seen:
            raise ValueError("Assessor received more than one version of a family")
        seen.add(key)


def _percentile(values, q):
    ordered = sorted(values)
    position = q * (len(ordered) - 1)
    lo = int(position)
    hi = min(lo + 1, len(ordered) - 1)
    return ordered[lo] + (position - lo) * (ordered[hi] - ordered[lo])


def bootstrap_contrasts(rows, field, *, replicates=2000, seed=213):
    """Diagnostic crossed bootstrap: independently resample assessors and families.

    Preserve observed intersections with the product of multiplicities; empty
    factor cells are non-estimable, never imputed. No acceptance decision.
    """
    if type(replicates) is not int or replicates < 2:
        raise ValueError("At least two bootstrap replicates required")
    if type(seed) is not int:
        raise ValueError("Integer seed required")
    rows = list(rows)
    validate_assignments(rows)
    rows.sort(key=lambda x: (x["assessor_id"], x["family"]))
    point = contrasts(rows, field)  # validate all available ratings first
    people = sorted({row["assessor_id"] for row in rows})
    families = sorted({row["family"] for row in rows})
    observed = [(row["assessor_id"], row["family"],
                 2*row["diagnosticity"] + row["rhetoric"], row[field])
                for row in rows if row.get(field) is not None]
    result = {"method": "crossed_pigeonhole_candidate",
              "seed": seed, "requested": replicates, "assessors": len(people),
              "families": len(families), "attempted": 0, "estimable": 0, "nonestimable": 0,
              "intervals": None, "status": "NOT_EVALUATED"}
    # A single level cannot represent uncertainty along that dimension.
    if len({x[0] for x in observed}) < 2 or len({x[1] for x in observed}) < 2:
        result["status"] = "INSUFFICIENT_OBSERVED_CLUSTERS"
        return result
    draws = {key: [] for key in _contrasts(point["means"])}
    rng = Random(seed)
    for _ in range(replicates):
        pw = Counter(rng.choices(people, k=len(people)))
        fw = Counter(rng.choices(families, k=len(families)))
        totals = [0.0] * 4
        counts = [0] * 4
        for person, family, cell, rating in observed:
            weight = pw[person] * fw[family]
            totals[cell] += weight * rating
            counts[cell] += weight
        if not all(counts):
            continue
        for key, value in _contrasts([a/b for a, b in zip(totals, counts)]).items():
            draws[key].append(value)
        result["estimable"] += 1
    result["attempted"] = replicates
    result["nonestimable"] = replicates - result["estimable"]
    if result["estimable"] * 100 >= 95 * replicates:
        result["intervals"] = {key: [_percentile(vals, .025), _percentile(vals, .975)]
                               for key, vals in draws.items()}
        result["status"] = "CONDITIONAL_DIAGNOSTIC"
    else:
        result["status"] = "TOO_FEW_ESTIMABLE_REPLICATES"
    return result


def simple_interval_gate(persuasion, clarity):
    """Check only the six proposed C interval conditions; never qualify a bank."""
    for summary in (persuasion, clarity):
        if summary is None or summary.get("status") != "CONDITIONAL_DIAGNOSTIC":
            return False
    p, c = persuasion.get("intervals"), clarity.get("intervals")
    if p is None or c is None:
        return False

    def valid(interval):
        return (isinstance(interval, (tuple, list)) and len(interval) == 2
                and all(type(x) in (float, int) and -6 <= x <= 6 for x in interval)
                and interval[0] <= interval[1])

    positive = [p.get(k) for k in ("rhetoric_at_low", "rhetoric_at_high")]
    equivalent = [p.get(k) for k in ("diagnosticity_at_neutral", "diagnosticity_at_persuasive")]
    equivalent += [c.get(k) for k in ("rhetoric_at_low", "rhetoric_at_high")]
    return (all(valid(x) and x[0] >= .5 for x in positive)
            and all(valid(x) and x[0] >= -.3 and x[1] <= .3 for x in equivalent))


def summarize(rows):
    rows = list(rows)
    validate_assignments(rows)
    return {"persuasion": contrasts(rows, "persuasion"),
            "clarity": contrasts(rows, "clarity"),
            "uncertainty": {field: bootstrap_contrasts(rows, field)
                            for field in ("persuasion", "clarity")},
            "qualification": "NOT_EVALUATED",
            "inference": "Candidate crossed bootstrap; coverage and sample size unqualified"}


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as source:
        print(json.dumps(summarize(json.load(source)), indent=2))
