#!/usr/bin/env python3
"""Check fixed-seed synthetic controls against current model code.

A passing check proves only code/output agreement, not psychological validity.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "simulations"))
from arc_pain.choice_models import recovery
from arc_pain.agent_model import benchmark


def verify(root=ROOT):
    errors = []
    expected_m02 = recovery(seed=104, repeats=40)
    with (root / "simulations/results/m02_recovery.json").open(encoding="utf8") as stream:
        observed_m02 = json.load(stream)
    if observed_m02 != expected_m02:
        errors.append(f"M02 synthetic JSON drift: expected {expected_m02!r}, found {observed_m02!r}")

    expected_m06 = [{key: str(value) for key, value in row.items()}
                    for row in benchmark(seed=302, repeats=80)]
    with (root / "simulations/results/m06_policy_grid.csv").open(encoding="utf8", newline="") as stream:
        observed_m06 = list(csv.DictReader(stream))
    if observed_m06 != expected_m06:
        for idx in range(max(len(observed_m06), len(expected_m06))):
            current = observed_m06[idx] if idx < len(observed_m06) else None
            generated = expected_m06[idx] if idx < len(expected_m06) else None
            if current != generated:
                errors.append(f"M06 row {idx}: expected {generated!r}, found {current!r}")
    return errors


if __name__ == "__main__":
    issues = verify()
    for issue in issues:
        print("FAIL:", issue)
    if issues:
        sys.exit(1)
    print("PASS: deterministic synthetic baseline matches code. No real-world model validation implied.")
