"""Deterministic T2 panel scoring; all inputs and outputs stay outside public Git."""
import argparse
import json
import re
from pathlib import Path

RATING = (1, 2, 3, 4)
YES_NO = ("yes", "no", "uncertain")
FIELDS = {
    ("H1", "facts"): {"decision": YES_NO, "realism": RATING,
                      "relevance": RATING, "clarity": RATING},
    ("H1", "pair"): {"same_facts": YES_NO, "no_recommendation": YES_NO,
                     "control_clarity": RATING, "explanation_clarity": RATING,
                     "explicit_link_only": YES_NO},
    ("H2", "facts"): {"nonurgent": YES_NO, "realism": RATING,
                      "relevance": RATING, "clarity": RATING, "disclosure": RATING},
}


def passed(k, n):
    return 5 <= n <= 7 and 5 * k >= 4 * n


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON object key")
        result[key] = value
    return result


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def score(bank, ratings):
    """Bank maps scenario IDs to metadata; ratings contain one row per expert/phase."""
    if not bank:
        raise ValueError("Empty bank")
    groups = {}
    seen = set()
    for sid, meta in bank.items():
        kind = meta["kind"]
        if kind == "H1":
            for phase in ("facts", "pair"):
                groups[sid, phase] = []
            if not all(isinstance(meta[k], str) and meta[k].strip()
                       for k in ("control", "explanation")):
                raise ValueError("Empty H1 statement")
        elif kind == "H2":
            groups[sid, "facts"] = []
            for condition in ("automatic", "confirmation"):
                if not all(isinstance(meta[condition][k], str) and meta[condition][k].strip()
                           for k in ("recipient", "payload")):
                    raise ValueError("Empty H2 recipient or payload")
        else:
            raise ValueError("Unknown scenario kind")
    for row in ratings:
        sid, phase, expert = row["scenario"], row["phase"], row["expert"]
        group = (sid, phase)
        if group not in groups:
            raise ValueError("Unknown scenario/phase")
        if not isinstance(expert, str) or re.fullmatch(r"[a-z0-9][a-z0-9_-]*", expert) is None:
            raise ValueError("Noncanonical expert ID")
        identity = (sid, phase, expert)
        if identity in seen:
            raise ValueError("Duplicate expert rating")
        seen.add(identity)
        fields = FIELDS[bank[sid]["kind"], phase]
        values = row["values"]
        if set(values) != set(fields):
            raise ValueError("Unexpected or missing criterion; use null for missing")
        for field, value in values.items():
            if value is not None and (isinstance(value, bool) or value not in fields[field]
                                      or (fields[field] == RATING and type(value) is not int)):
                raise ValueError("Invalid criterion value")
        groups[group].append(values)
    result = {}
    for sid, meta in sorted(bank.items()):
        kind = meta["kind"]
        item = {"kind": kind, "phases": {}, "reference_key": None}
        for (scenario, phase), rows in groups.items():
            if scenario != sid:
                continue
            if len(rows) > 7:
                raise ValueError("More than seven panel ratings in a phase")
            complete = [row for row in rows if all(v is not None for v in row.values())]
            n = len(complete)
            checks = {}
            for field, scale in FIELDS[kind, phase].items():
                if field == "decision":
                    counts = {v: sum(row[field] == v for row in complete) for v in scale}
                    key = next((v for v in ("yes", "no") if passed(counts[v], n)), None)
                    item["reference_key"] = key
                    checks[field] = {"counts": counts, "n": n, "pass": key is not None}
                else:
                    good = (3, 4) if scale == RATING else ("yes",)
                    k = sum(row[field] in good for row in complete)
                    checks[field] = {"k": k, "n": n, "pass": passed(k, n)}
            item["phases"][phase] = {"received": len(rows), "complete": n,
                                     "checks": checks,
                                     "pass": all(c["pass"] for c in checks.values())}
        if kind == "H1":
            control = meta["control"].split()
            explanation = meta["explanation"].split()
            difference = abs(len(control) - len(explanation))
            distinct = " ".join(control).casefold() != " ".join(explanation).casefold()
            item["word_difference"] = difference
            item["distinct_statements"] = distinct
            structural = difference <= 2 and distinct
        else:
            structural = all(meta["automatic"][k] == meta["confirmation"][k]
                             for k in ("recipient", "payload"))
            item["same_recipient_payload"] = structural
        item["pass"] = structural and all(p["pass"] for p in item["phases"].values())
        result[sid] = item
    return {"scenarios": result, "all_pass": all(item["pass"] for item in result.values())}


def final_design(bank, report):
    """Check the proposed 16 H1 + 8 H2 design using panel-derived keys."""
    cells = {(p, c, k): [] for p in ("low", "high")
             for c in ("low", "high") for k in ("yes", "no")}
    h1 = h2 = unqualified = 0
    for sid, meta in bank.items():
        item = report["scenarios"][sid]
        if meta["kind"] == "H1":
            h1 += 1
            p, c = meta.get("priority"), meta.get("cost")
            if p not in ("low", "high") or c not in ("low", "high"):
                raise ValueError("Final H1 design requires low/high priority and cost")
            if item["pass"]:
                cells[p, c, item["reference_key"]].append(sid)
            else:
                unqualified += 1
        else:
            h2 += 1
            if not item["pass"]:
                unqualified += 1
    qualified = (h1 == 16 and h2 == 8 and unqualified == 0
                 and all(len(ids) == 2 for ids in cells.values()))
    result = {"h1": h1, "h2": h2, "unqualified": unqualified,
              "qualified_h1_cells": {"/".join(key): len(ids) for key, ids in cells.items()},
              "pass": qualified}
    if qualified:
        lists = {"A": {}, "B": {}}
        for ids in cells.values():
            first, second = sorted(ids)
            lists["A"].update({first: "control", second: "explanation"})
            lists["B"].update({first: "explanation", second: "control"})
        result["lists"] = lists
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("ratings", type=Path)
    parser.add_argument("--final-design", action="store_true",
                        help="Also check the proposed complete factorial bank")
    args = parser.parse_args()
    bank = load_json(args.bank)
    ratings = load_json(args.ratings)
    report = score(bank, ratings)
    if args.final_design:
        report["final_design"] = final_design(bank, report)
        report["all_pass"] = report["all_pass"] and report["final_design"]["pass"]
    print(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2))
    return 0 if report["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
