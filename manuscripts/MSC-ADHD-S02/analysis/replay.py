"""Sequence qualification and reference-controller replay, offline only."""
import argparse
import json
from pathlib import Path
from conformance import ROOT, pinned_checkout, load_module, load_json


def qualify_sequence(records, manifest, queue):
    """One explicitly bounded session; return canonical ordered envelopes."""
    if not records:
        raise ValueError("empty session")
    first, last = manifest["first"], manifest["last"]
    if type(first) is not int or type(last) is not int or first < 0 or last < first:
        raise ValueError("invalid session bounds")
    for record in records:
        queue.validate_record(record)
        json.dumps(record, allow_nan=False)
    queue.validate_event_identity_consistency(records)
    unique = {r["event"]["event_id"]: r["event"] for r in records}
    events = sorted(unique.values(), key=lambda event: event["sequence_number"])
    for event in events:
        for field in ("session_id", "participant_pseudonym", "event_schema_version",
                      "intervention_version", "configuration_hash"):
            if event[field] != manifest[field]:
                raise ValueError(f"provenance mismatch: {field}")
    if len(events) != last - first + 1 or any(
        event["sequence_number"] != first + i for i, event in enumerate(events)
    ):
        raise ValueError("sequence conflict or gap")
    if events[0]["event_type"] != "session_started" or events[-1]["event_type"] != "session_ended":
        raise ValueError("missing session boundary")
    if any(event["event_type"] in ("session_started", "session_ended")
           for event in events[1:-1]):
        raise ValueError("additional session boundary")
    if any(a["monotonic_ms"] > b["monotonic_ms"] for a, b in zip(events, events[1:])):
        raise ValueError("monotonic clock regression")
    return events


def evaluate_reference(adapt_root):
    root = pinned_checkout(adapt_root, "adapt")
    replay = load_module(root / "scripts/replay_controller.py", "s02_controller")
    rules = load_json(ROOT / "contracts/config/controller_rules.example.json")
    replay.validate_rules(rules)
    cases = load_json(root / "examples/controller_replay_cases.json")
    if not cases or len({c["case_id"] for c in cases}) != len(cases):
        raise ValueError("empty or duplicated replay cases")
    first = replay.evaluate_cases(cases, rules)
    second = replay.evaluate_cases(cases, rules)
    if first != second or not all(c["match"] for c in first):
        raise ValueError("reference mismatch or nondeterminism")
    return first


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--adapt", required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(evaluate_reference(args.adapt), sort_keys=True, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
