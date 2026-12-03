"""S02 study-specific harness; no library implementations are copied."""
import argparse
import copy
import csv
import importlib.util
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "events": "786335535e7362626505e3dfe3a498d9ffd629ad",
    "adapt": "f35f59264a1ebadb63d6b699d3fe86c5e4476225",
}


def pinned_checkout(path, kind):
    path = Path(path).resolve()
    def git(*args):
        return subprocess.check_output(["git", "-C", str(path), *args], text=True).strip()
    if Path(git("rev-parse", "--show-toplevel")).resolve() != path:
        raise ValueError("Supply the dependency repository root")
    if git("rev-parse", "HEAD") != PINS[kind] or git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError(f"Unverified or dirty {kind} checkout")
    return path / "migration" / "arc-adhd"


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_json(path):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError(f"Duplicate JSON key: {key}")
            result[key] = value
        return result
    value = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=pairs)
    json.dumps(value, allow_nan=False)
    return value


def mutate(event, mutation):
    result = copy.deepcopy(event)
    if mutation == "required_field":
        del result["schema_version"]
    elif mutation == "terminal_state_exclusivity":
        result.update(right_censored=True, censor_reason="event_window_end")
    elif mutation == "challenge_eligibility":
        result["challenge_eligibility"]["core_eligible"] = False
    elif mutation == "reference_context_identity":
        result["target_rule_recovery_reference"]["rule_id"] = "A"
    elif mutation == "score_domain":
        result["recovery_score_q"] = 0.1
    elif mutation == "timing_invariant":
        result["recovery_latency_ms"] += 1
    elif mutation == "timing_qualification":
        result["target_rule_recovery_reference"]["correct_go_rt_trials"] = 3
    else:
        raise ValueError(f"Unknown mutation {mutation}")
    return result


def evaluate(events_root):
    root = pinned_checkout(events_root, "events")
    validator = load_module(root / "scripts/validate_recovery_event.py", "s02_event_validator")
    schema = load_json(ROOT / "contracts/schemas/recovery_event.schema.json")
    if schema != load_json(root / "schemas/recovery_event.schema.json"):
        raise ValueError("Schema mismatch")
    manifest = load_json(ROOT / "conformance/expectations.json")
    cases = []
    observed = load_json(root / "examples/recovery_event.observed.json")
    for item in manifest:
        event = load_json(root / item["source"]) if "source" in item else mutate(observed, item["id"])
        diagnostic = ""
        try:
            validator.validate_event(event, schema)
        except validator.ValidationError as exc:
            accepted = False
            diagnostic = str(exc)
        else:
            accepted = True
        match = accepted == item["accept"]
        specific = match and (accepted or (
            diagnostic.startswith(item["location"] + ":") and item["reason"] in diagnostic
        ))
        cases.append({"id": item["id"], "expected_accept": item["accept"],
                      "accepted": accepted, "diagnostic": diagnostic, "verdict_match": match,
                      "diagnostic_match": specific})
    return cases


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--events", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cases = evaluate(args.events)
    args.output.mkdir(parents=True, exist_ok=True)
    summary = {"dependency_sha": PINS["events"], "cases": cases,
               "reference_accepted": sum(c["accepted"] for c in cases if c["expected_accept"]),
               "mutations_rejected": sum(not c["accepted"] for c in cases if not c["expected_accept"]),
               "diagnostics_matched": sum(c["diagnostic_match"] for c in cases if not c["expected_accept"])}
    (args.output / "conformance_report.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    with (args.output / "conformance_cases.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(cases[0]))
        writer.writeheader()
        writer.writerows(cases)
    return int(not all(c["verdict_match"] and c["diagnostic_match"] for c in cases))


if __name__ == "__main__":
    raise SystemExit(main())
