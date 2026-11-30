"""Static contract and synthetic examples; not a validated EEG estimator."""

import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def candidate_pair(windows, threshold, count):
    """Test oracle for a fixed schedule; None denotes an invalid/missing window."""
    for k in range(len(windows) - count + 1):
        segment = windows[k:k + count]
        if all(value is not None and value <= threshold for value in segment):
            return k, k + count - 1
    return None


class RecoveryDefinitionTests(unittest.TestCase):
    def test_source_binds_time_and_defers_convention(self):
        source = (ROOT / "sections/02_measurement_model.tex").read_text(encoding="utf-8")
        for token in (
            r"D_{\mathrm{EEG}}(t_{k+i})",
            r"k_*=\min\mathcal{K}_e",
            r"t_{k_*}-t_0",
            r"t_{k_*+w_{\mathrm{EEG}}-1}-t_0",
            "Missing or invalid windows interrupt the sequence",
            "must select one of these conventions before analysis",
        ):
            self.assertIn(token, source)
        self.assertNotIn(r"\tau \ge 0:", source)

    def test_unfrozen_primary_endpoint(self):
        text = (ROOT / "study.yaml").read_text(encoding="utf-8")
        record = json.loads("\n".join(line for line in text.splitlines()
                                      if not line.startswith("#")))
        self.assertIsNone(record["outcomes"]["primary"])
        self.assertFalse(record["evidence"]["protocol_frozen"])
        extension = (ROOT / "sections/05a_validation_extension.tex").read_text(
            encoding="utf-8")
        self.assertIn("candidate primary feasibility measure, not yet a frozen study endpoint",
                      extension)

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
