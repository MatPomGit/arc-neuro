"""Static contract and synthetic examples; not a validated EEG estimator."""

import json
from pathlib import Path
import unittest
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from eeg_recovery import recovery


def candidate_pair(windows, threshold, count):
    """Test oracle for a fixed schedule; None denotes an invalid/missing window."""
    for k in range(len(windows) - count + 1):
        segment = windows[k:k + count]
        if all(value is not None and value <= threshold for value in segment):
            return k, k + count - 1
    return None


class RecoveryDefinitionTests(unittest.TestCase):
    def test_source_binds_time_and_selects_entry_convention(self):
        source = (ROOT / "sections/02_measurement_model.tex").read_text(encoding="utf-8")
        for token in (
            r"D_{\mathrm{EEG}}(t_{k+i})",
            r"k_*=\min\mathcal{K}_e",
            r"t_{k_*}-t_0",
            r"t_{k_*+w_{\mathrm{EEG}}-1}-t_0",
            "Missing or invalid windows interrupt the sequence",
            "The selected primary convention for comparison with P01 is entry",
            r"T_{\mathrm{EEG}}^{(e)}=t_{k_*}-t_0",
            r"\texttt{strict\_horizon=True}",
            "Confirmation is complementary",
            "not a frozen or device-validated protocol",
        ):
            self.assertIn(token, source)
        self.assertNotIn(r"\tau \ge 0:", source)

    def test_primary_endpoint_consistent_with_protocol_state(self):
        text = (ROOT / "study.yaml").read_text(encoding="utf-8")
        record = json.loads("\n".join(line for line in text.splitlines()
                                      if not line.startswith("#")))
        frozen = record["evidence"]["protocol_frozen"]
        primary = record["outcomes"]["primary"]
        self.assertIs(type(frozen), bool)
        if frozen or primary is not None:
            self.assertIsInstance(primary, dict)
            for field in ("name", "definition"):
                self.assertTrue(isinstance(primary.get(field), str) and primary[field].strip())
        # A proposed endpoint need not be frozen. Actual freeze evidence and
        # consistency of scientific claims remain subject to protocol review.

    def test_strict_horizon_candidate(self):
        opts = dict(monitoring_ms=0, duration_ms=2, stride_ms=1,
                    threshold=1, consecutive=2)
        strict = recovery([2, 3], [2, 0], horizon_ms=4,
                          strict_horizon=True, **opts)
        self.assertEqual((strict.status, strict.censor_ms,
                          strict.onset_censor_ms), ("right_censored", 3, 2))
        legacy = recovery([2, 3, 4], [2, 0, 0], horizon_ms=4, **opts)
        self.assertEqual((legacy.status, legacy.onset_ms,
                          legacy.confirmation_ms), ("observed", 3, 4))
        with self.assertRaises(ValueError):
            recovery([2, 3, 4], [2, 0, 0], horizon_ms=4,
                     strict_horizon=True, **opts)
        with self.assertRaises(ValueError):
            recovery([2], [0], horizon_ms=3, strict_horizon=True, **opts)
        observed = recovery([2, 3], [0, 0], horizon_ms=4,
                            strict_horizon=True, **opts)
        self.assertEqual((observed.status, observed.onset_ms,
                          observed.confirmation_ms), ("observed", 2, 3))

    def test_strict_horizon_off_grid_and_gaps(self):
        opts = dict(monitoring_ms=100, duration_ms=20, stride_ms=10,
                    horizon_ms=45, threshold=1, consecutive=2,
                    strict_horizon=True)
        result = recovery([120, 130, 140], [2, 2, 2], **opts)
        self.assertEqual((result.status, result.censor_ms,
                          result.onset_censor_ms), ("right_censored", 40, 30))
        self.assertEqual(recovery([130, 140], [0, 0], **opts).status,
                         "invalid_earlier_gap")
        self.assertEqual(recovery([120, 140], [2, 0], **opts).status,
                         "invalid_incomplete")
        self.assertEqual(recovery([120, 130], [0, 0], **opts).status,
                         "observed")
        self.assertEqual(recovery([120, 130], [0, 0],
                                  telemetry_complete=False, **opts).status,
                         "invalid_telemetry")

    def test_heading(self):
        heading = (ROOT / "study.md").read_text(encoding="utf-8").splitlines()[0]
        self.assertNotIn("\u2014", heading)
        self.assertNotIn("\u2013", heading)

    def test_reference_timestamps(self):
        # Fixed prespecified grid: absent windows retain their slot.
        times = [0.5, 1.0, 1.5, 2.0]
        pair = candidate_pair([0.5, None, 0.6, 0.7], 1.0, 2)
        self.assertEqual(tuple(times[i] for i in pair), (1.5, 2.0))
        self.assertIsNone(candidate_pair([0.5, None, 0.6], 1.0, 2))

    def test_candidate_examples(self):
        examples = (
            ([2.0, 0.8, 0.7], (1, 2)),
            ([0.8, 1.4, 0.7], None),
            ([0.8, None, 0.7], None),
            ([0.8, 0.7, 1.4], (0, 1)),
            ([2.0, 1.4, 1.2], None),
            ([1.0, 1.0], (0, 1)),
            ([0.8], None),
            ([None, 0.8, 0.7], (1, 2)),
        )
        for windows, expected in examples:
            with self.subTest(windows=windows):
                self.assertEqual(candidate_pair(windows, 1.0, 2), expected)


if __name__ == "__main__":
    unittest.main()
