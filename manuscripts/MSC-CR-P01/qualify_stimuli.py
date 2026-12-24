"""Point estimates only; no empirical qualification decision."""
from statistics import mean
import json
import sys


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
    a, b, c, d = (mean(cells[k]) for k in ((0, 0), (0, 1), (1, 0), (1, 1)))
    return {"means": [a, b, c, d], "counts": [len(v) for v in cells.values()],
            "rhetoric": ((b-a)+(d-c))/2,
            "diagnosticity": ((c-a)+(d-b))/2,
            "rhetoric_at_low": b-a, "rhetoric_at_high": d-c,
            "diagnosticity_at_neutral": c-a, "diagnosticity_at_persuasive": d-b,
            "interaction": (d-c)-(b-a)}


def summarize(rows):
    return {"persuasion": contrasts(rows, "persuasion"),
            "clarity": contrasts(rows, "clarity"),
            "qualification": "NOT_EVALUATED",
            "inference": "Participant and family uncertainty required"}


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as source:
        print(json.dumps(summarize(json.load(source)), indent=2))
