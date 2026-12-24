"""Validate completed overlap reviews; return aggregate agreement only."""
import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ARMS = ("intervention", "control")
FIELDS = ("item_id", "premises", "claim", "intervention_screen_ids",
          "intervention_overlap_0_3", "control_screen_ids",
          "control_overlap_0_3", "rationale", "proposed_revision")


def load_review(path):
    bank = json.loads((BASE / "pilot-bank.json").read_text(encoding="utf-8"))
    expected = {i["id"]: i for f in bank["forms"] for i in f["items"]}
    lessons = json.loads((BASE / "lessons.json").read_text(encoding="utf-8"))
    screens = {a["arm"]: {s["id"] for s in a["screens"]} for a in lessons["arms"]}
    ratings = {}
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None or len(reader.fieldnames) != len(FIELDS) or set(reader.fieldnames) != set(FIELDS):
            raise ValueError("Invalid review header")
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError("Invalid review row width")
            item = row["item_id"]
            if item not in expected or item in ratings:
                raise ValueError("Unknown or duplicate item")
            if any(row[k] != expected[item][k] for k in ("premises", "claim")):
                raise ValueError("Modified item text")
            scores = []
            for arm in ARMS:
                raw = row[arm + "_overlap_0_3"].strip()
                if raw not in ("0", "1", "2", "3"):
                    raise ValueError("Missing or invalid rating")
                score = int(raw)
                ids = {s.strip() for s in row[arm + "_screen_ids"].split(";") if s.strip()}
                if not ids <= screens[arm] or (score > 0 and not ids):
                    raise ValueError("Invalid or missing screen reference")
                if score >= 2 and not row["rationale"].strip():
                    raise ValueError("High overlap requires rationale")
                if score == 3 and not row["proposed_revision"].strip():
                    raise ValueError("Repeated scenario requires revision")
                scores.append(score)
            ratings[item] = tuple(scores)
    if set(ratings) != set(expected):
        raise ValueError("Incomplete review")
    return ratings


def agreement(first, second):
    if not first or first.keys() != second.keys():
        raise ValueError("Reviews must cover identical items")
    result = {}
    n = len(first)
    for k, arm in enumerate(ARMS):
        pairs = [(first[i][k], second[i][k]) for i in first]
        observed = sum((a-b)**2 for a, b in pairs) / n
        expected = sum((a-d)**2 for a, _ in pairs for _, d in pairs) / n**2
        result[arm] = {
            "n": n,
            "exact_agreement": sum(a == b for a, b in pairs) / n,
            "quadratic_weighted_kappa": None if expected == 0 else 1-observed/expected,
            "review_required": sum(max(a, b) >= 2 for a, b in pairs),
            "revision_required": sum(max(a, b) == 3 for a, b in pairs),
        }
    return result
