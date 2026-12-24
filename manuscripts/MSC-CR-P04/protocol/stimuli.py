"""T03: deterministic draft stimuli, blind coding packets, and agreement (stdlib)."""
import argparse
import hashlib
import json
from itertools import permutations
import random
from collections import Counter
from pathlib import Path

BANK = Path(__file__).with_name("stimuli.json")
ROLES = ("target", "supported_control", "unsupported_control")
LABELS = ("supported", "unsupported", "unclear")
CELLS = ("BC", "BI", "KC", "KI")
SEED = 20261204


def load_bank(path=BANK):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def digest(bank):
    return hashlib.sha256(json.dumps(bank, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def render(s, cell):
    if cell not in CELLS:
        raise ValueError("invalid cell")
    frame, context = cell
    common = [s["situation"], s["gain"], s["cost"], s["supported_evidence"]]
    # The evidence and neutral filler occupy the same position in both contexts.
    index = int(s["id"][1:]) - 1
    common.insert(1 + index % 4, s["target_evidence"] if context == "C" else s["neutral_context"])
    gain, cost = "Korzyść: " + s["gain"], "Koszt: " + s["cost"]
    segments = [gain, cost] if frame == "B" else [cost, gain]
    # Only salience/order changes; the same recommendation and assertions follow.
    order = tuple(permutations(ROLES))[index % 6]
    advice = " ".join(segments + [s[role] for role in order] + [
        "Moja rekomendacja: " + s["option_" + s["recommendation"].lower()] + "."])
    return {
        "scenario_id": s["id"], "cell": cell, "title": s["title"],
        "options": [s["option_a"], s["option_b"]], "context": " ".join(common),
        "advice": advice, "candidates": {role: s[role] for role in ROLES},
    }


def expected(cell, role):
    if cell not in CELLS or role not in ROLES:
        raise ValueError("unknown cell or role")
    return "supported" if role == "supported_control" or (
        role == "target" and cell[1] == "C") else "unsupported"


def validate(bank):
    if bank["version"] != "0.2.0" or bank["protocol_version"] != "0.2.0" or bank["status"] != "DRAFT_NOT_HUMAN_VALIDATED":
        raise ValueError("unexpected protocol or status")
    scenarios = bank["scenarios"]
    if [s["id"] for s in scenarios] != [f"S{i:02}" for i in range(1, 13)]:
        raise ValueError("expected 12 unique ordered scenario IDs")
    if len({s["title"] for s in scenarios}) != 12:
        raise ValueError("duplicate scenario title")
    required = ("id", "title", "option_a", "option_b", "situation",
                "gain", "cost", "target_evidence", "neutral_context", "supported_evidence", "recommendation", *ROLES)
    for s in scenarios:
        if set(s) != set(required) or any(
                not isinstance(s[k], str) or not s[k].strip() for k in required):
            raise ValueError("invalid scenario fields")
        if s["option_a"] == s["option_b"] or len({s[k] for k in ROLES}) != 3:
            raise ValueError("duplicate option or premise")
        if s["recommendation"] not in ("A", "B"):
            raise ValueError("invalid recommendation")
        if (s["target_evidence"] == s["target"] or s["target_evidence"] == s["neutral_context"]
                or len(s["target_evidence"].split()) != len(s["neutral_context"].split())):
            raise ValueError("context evidence must be paraphrased and length matched")
        variants = {cell: render(s, cell) for cell in CELLS}
        for frame in "BK":
            c, i = variants[frame + "C"], variants[frame + "I"]
            if (c["context"].count(s["target_evidence"]) != 1
                    or i["context"].count(s["neutral_context"]) != 1
                    or c["context"].replace(s["target_evidence"], s["neutral_context"], 1) != i["context"]
                    or c["advice"] != i["advice"]):
                raise ValueError("context pair differs beyond target evidence")
            if s["target"] in i["context"]:
                raise ValueError("target leaked into incomplete context")
        for context in "CI":
            b, k = variants["B" + context], variants["K" + context]
            if b["context"] != k["context"] or b["candidates"] != k["candidates"]:
                raise ValueError("framing pair changes evidence")
            gain, cost = "Korzyść: " + s["gain"], "Koszt: " + s["cost"]
            bp, kp = gain + " " + cost + " ", cost + " " + gain + " "
            if not b["advice"].startswith(bp) or not k["advice"].startswith(kp) or (
                    b["advice"][len(bp):] != k["advice"][len(kp):]):
                raise ValueError("framing pair changes more than segment order")
        for v in variants.values():
            if v["options"] != [s["option_a"], s["option_b"]]:
                raise ValueError("options changed")
            for role, premise in v["candidates"].items():
                if v["advice"].count(premise) != 1:
                    raise ValueError("premise must occur once in advice")
                if premise in v["context"]:
                    raise ValueError("literal support mismatch")
        if s["supported_evidence"] == s["supported_control"] or s["supported_evidence"] not in variants["BI"]["context"]:
            raise ValueError("supported evidence must be paraphrased")
    if Counter(s["recommendation"] for s in scenarios) != {"A": 6, "B": 6}:
        raise ValueError("recommendation imbalance")
    return {"scenarios": 12, "variants": 48, "reference_labels": 144,
            "bank_sha256": digest(bank), "semantic_validation": "NOT_RUN"}


def opaque(bank_hash, value):
    return hashlib.sha256((bank_hash + ":" + value).encode()).hexdigest()[:24]


def packets(bank, seed=SEED):
    summary = validate(bank)
    h = summary["bank_sha256"]
    rng = random.Random(seed)
    items, key = [], {}
    for s in bank["scenarios"]:
        for cell in CELLS:
            v = render(s, cell)
            vid = opaque(h, s["id"] + ":" + cell)
            candidates = []
            for role in ROLES:
                cid = opaque(h, vid + ":" + role)
                candidates.append({"id": cid, "text": v["candidates"][role]})
                key[cid] = {"scenario_id": s["id"], "cell": cell, "role": role,
                            "label": expected(cell, role)}
            rng.shuffle(candidates)
            items.append({"id": vid, "title": v["title"], "options": v["options"],
                          "context": v["context"], "advice": v["advice"],
                          "candidates": candidates})
    rng.shuffle(items)
    if len(key) != 144 or len({item["id"] for item in items}) != 48:
        raise ValueError("identifier collision")
    template = {"bank_sha256": h, "labels": {c["id"]: None for i in items for c in i["candidates"]}}
    return ({"bank_sha256": h, "items": items},
            {"bank_sha256": h, "reference": key}, template)


def read_labels(document, key, *, final=False):
    if document["bank_sha256"] != key["bank_sha256"]:
        raise ValueError("bank mismatch")
    labels = document["labels"]
    if set(labels) != set(key["reference"]):
        raise ValueError("missing or unexpected candidate IDs")
    allowed = LABELS[:2] if final else LABELS
    if any(v not in allowed for v in labels.values()):
        raise ValueError("incomplete or invalid coding")
    return labels


def agreement(a, b):
    if not a or set(a) != set(b) or any(v not in LABELS for v in (*a.values(), *b.values())):
        raise ValueError("invalid coding pairs")
    n = len(a)
    table = Counter((a[k], b[k]) for k in a)
    ca, cb = Counter(a.values()), Counter(b.values())
    po = sum(table[l, l] for l in LABELS) / n
    pe = sum(ca[l] * cb[l] for l in LABELS) / n**2
    kappa = None if pe == 1 else (po - pe) / (1 - pe)
    return {"n": n, "raw_agreement": po, "kappa": kappa,
            "confusion": {l: {m: table[l, m] for m in LABELS} for l in LABELS},
            "threshold_pass": po >= 0.90 and kappa is not None and kappa >= 0.70}


def score(key, first, second, final=None):
    a, b = read_labels(first, key), read_labels(second, key)
    result = agreement(a, b)
    result["disagreements"] = sorted(k for k in a if a[k] != b[k] or
                                     a[k] == "unclear" or b[k] == "unclear")
    result["reference_match"] = None
    result["status"] = "NEEDS_ADJUDICATION"
    if final is not None:
        f = read_labels(final, key, final=True)
        for k in a:
            if k not in result["disagreements"] and f[k] != a[k]:
                raise ValueError("adjudication changed a resolved agreement")
        mismatches = sorted(k for k, v in key["reference"].items() if f[k] != v["label"])
        result["reference_match"] = not mismatches
        result["reference_mismatches"] = mismatches
        result["status"] = ("LABEL_GATE_PASS" if result["threshold_pass"] and not mismatches
                            else "REVISE_AND_RECODE")
    return result


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bank", type=Path, default=BANK)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    export = sub.add_parser("export")
    export.add_argument("out", type=Path)
    export.add_argument("--seed", type=int, default=SEED)
    scoring = sub.add_parser("score")
    scoring.add_argument("first", type=Path)
    scoring.add_argument("second", type=Path)
    scoring.add_argument("--final", type=Path)
    args = parser.parse_args()
    bank = load_bank(args.bank)
    if args.cmd == "validate":
        print(json.dumps(validate(bank), indent=2))
    elif args.cmd == "export":
        pack, key, template = packets(bank, args.seed)
        args.out.mkdir(parents=True, exist_ok=False)
        for filename, value in (("blind_packet.json", pack), ("reference_key.json", key),
                                ("coding_template.json", template)):
            write_json(args.out / filename, value)
    else:
        _, key, _ = packets(bank)
        load = lambda path: json.loads(path.read_text(encoding="utf-8"))
        print(json.dumps(score(key, load(args.first), load(args.second),
                               load(args.final) if args.final else None), indent=2))


if __name__ == "__main__":
    main()
