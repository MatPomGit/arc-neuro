"""Regression tests for saved synthetic IRT benchmark CSVs and bibliography links.

Checks reproducibility of ``MSC-IRT-P03/P04/P06/P08`` without modifying any
manuscript files. Synthetic outputs only; never empirical evidence.
"""
from __future__ import annotations

import csv
import importlib.util
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1] / "manuscripts"
IRT_MANUSCRIPTS = ("MSC-IRT-P03", "MSC-IRT-P04", "MSC-IRT-P06", "MSC-IRT-P08")
BENCHMARKS = (
    ("MSC-IRT-P03", "quality_benchmark.py", "quality-benchmark.csv", 126, 1e-6),
    ("MSC-IRT-P04", "filter_benchmark.py", "filter-benchmark.csv", 72, 1e-6),
    ("MSC-IRT-P06", "calibration_benchmark.py", "calibration-benchmark.csv", 480, 1e-6),
    ("MSC-IRT-P06", "anchor_replication.py", "anchor-replication.csv", 360, 1e-6),
    ("MSC-IRT-P08", "state_benchmark.py", "state-benchmark.csv", 48, 0.0),
)


def _compare_csv(expected_text: str, actual_text: str, tol: float) -> tuple[int, float]:
    exp_rows = list(csv.reader(expected_text.splitlines()))
    act_rows = list(csv.reader(actual_text.splitlines()))
    if len(exp_rows) != len(act_rows):
        raise AssertionError(f"row count mismatch: expected {len(exp_rows)}, got {len(act_rows)}")
    if not exp_rows:
        raise AssertionError("empty CSV output")
    if exp_rows[0] != act_rows[0]:
        raise AssertionError(f"header mismatch: {exp_rows[0]} != {act_rows[0]}")
    max_diff = 0.0
    for row_idx, (er, ar) in enumerate(zip(exp_rows[1:], act_rows[1:]), start=2):
        if len(er) != len(ar):
            raise AssertionError(f"column mismatch on row {row_idx}: {len(er)} != {len(ar)}")
        for ev, av in zip(er, ar):
            if ev == av:
                continue
            try:
                diff = abs(float(ev) - float(av))
            except ValueError as exc:
                raise AssertionError(f"string mismatch on row {row_idx}: {ev!r} != {av!r}") from exc
            if diff > max_diff:
                max_diff = diff
            if diff > tol:
                raise AssertionError(
                    f"numeric mismatch on row {row_idx}: {ev!r} vs {av!r} (diff={diff:.3e} > {tol:.3e})"
                )
    return len(exp_rows) - 1, max_diff


class IRTBenchmarkRegressionTests(unittest.TestCase):
    def test_citation_integrity(self) -> None:
        cite_pat = re.compile(
            r"\\(?:cite|parencite|textcite|citep|citet|autocite)(?:\[[^\]]*\])*\{([^}]+)\}"
        )
        key_pat = re.compile(r"^@\w+\s*\{\s*([^,\s]+)\s*,", re.MULTILINE)
        for name in IRT_MANUSCRIPTS:
            with self.subTest(manuscript=name):
                folder = ROOT / name
                tex = (folder / "main.tex").read_text(encoding="utf-8")
                bib = (folder / "references.bib").read_text(encoding="utf-8")
                bib_keys = set(key_pat.findall(bib))
                cited = {
                    k.strip()
                    for match in cite_pat.finditer(tex)
                    for k in match.group(1).split(",")
                    if k.strip()
                }
                self.assertEqual(sorted(cited - bib_keys), [], f"{name}: missing bib keys")
                self.assertEqual(sorted(bib_keys - cited), [], f"{name}: unused bib keys")

    @unittest.skipUnless(
        importlib.util.find_spec("numpy") is not None
        and importlib.util.find_spec("scipy") is not None,
        "requires numpy and scipy",
    )
    def test_benchmark_csv_reproduction(self) -> None:
        env = os.environ.copy()
        env["OPENBLAS_NUM_THREADS"] = "1"
        for name, script, csv_name, expected_rows, tol in BENCHMARKS:
            with self.subTest(manuscript=name, script=script):
                folder = ROOT / name
                result = subprocess.run(
                    [sys.executable, script],
                    cwd=folder,
                    env=env,
                    capture_output=True,
                    text=True,
                    timeout=120,
                    check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr.strip())
                expected_text = (folder / csv_name).read_text(encoding="utf-8").replace("\r\n", "\n").strip()
                actual_text = result.stdout.replace("\r\n", "\n").strip()
                rows, max_diff = _compare_csv(expected_text, actual_text, tol)
                self.assertEqual(rows, expected_rows)
                self.assertLessEqual(max_diff, tol)


if __name__ == "__main__":
    unittest.main()
