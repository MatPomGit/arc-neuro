"""Synthetic engineering summary tests; not device measurements."""
import sys
import unittest
from dataclasses import replace
from pathlib import Path

ANALYSIS = Path(__file__).resolve().parents[1] / "analysis"
sys.path.insert(0, str(ANALYSIS))
try:
    from timing_benchmark import RunSummary, paired_benchmark_delta
finally:
    sys.path.remove(str(ANALYSIS))


class TimingBenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.off = RunSummary("off", "device-profile", "build", "scenario",
                              False, True, 10.0, 3.0, 10, 0)
        self.on = RunSummary("on", "device-profile", "build", "scenario",
                             True, True, 12.0, 2.0, 10, 9)

    def test_signed_deltas_and_coverage(self):
        result = paired_benchmark_delta(self.off, self.on)
        self.assertEqual(result.frame_p95_delta_ms, 2.0)
        self.assertEqual(result.schedule_abs_p95_delta_ms, -1.0)
        self.assertEqual(result.camera_coverage, 0.9)

    def test_zero_denominator_is_not_success(self):
        result = paired_benchmark_delta(
            self.off, replace(self.on, eligible_occasions=0,
                              usable_camera_occasions=0))
        self.assertIsNone(result.camera_coverage)

    def test_rejects_unmatched_runs(self):
        for field in ("profile_id", "build_id", "scenario_id"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                paired_benchmark_delta(self.off, replace(self.on, **{field: "other"}))
        for bad in (replace(self.on, run_id="off"),
                    replace(self.on, camera_on=False),
                    replace(self.on, run_id=" ")):
            with self.assertRaises(ValueError):
                paired_benchmark_delta(self.off, bad)

    def test_rejects_hard_failures(self):
        for value in (False, None, 1):
            with self.assertRaises(ValueError):
                paired_benchmark_delta(self.off, replace(self.on, hard_checks_passed=value))
        with self.assertRaises(ValueError):
            paired_benchmark_delta(replace(self.off, hard_checks_passed=False), self.on)

    def test_rejects_invalid_timing(self):
        for field in ("frame_p95_ms", "schedule_abs_p95_ms"):
            for value in (-1, float("nan"), float("inf"), True, None):
                with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                    paired_benchmark_delta(self.off, replace(self.on, **{field: value}))

    def test_rejects_invalid_counts(self):
        for n, k in ((-1, 0), (10, -1), (10, 11), (True, 1), (10, 1.5)):
            with self.subTest(n=n, k=k), self.assertRaises(ValueError):
                paired_benchmark_delta(self.off, replace(
                    self.on, eligible_occasions=n, usable_camera_occasions=k))
        with self.assertRaises(ValueError):
            paired_benchmark_delta(replace(self.off, usable_camera_occasions=1), self.on)

    def test_no_assumption_of_equal_eligible_counts(self):
        result = paired_benchmark_delta(
            self.off, replace(self.on, eligible_occasions=8, usable_camera_occasions=7))
        self.assertEqual(result.camera_coverage, 7 / 8)


if __name__ == "__main__":
    unittest.main()
