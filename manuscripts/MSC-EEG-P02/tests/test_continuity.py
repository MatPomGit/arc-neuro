"""Synthetic continuity cases; no physical measurements."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from continuity import summarize_continuity


class ContinuityTests(unittest.TestCase):
    def test_regular(self):
        result = summarize_continuity([(0, 0.0, 0), (0, 0.1, 1)])
        self.assertEqual(result["host_gaps"], 0)
        self.assertEqual(result["counter_skipped_indices"], 0)
        self.assertIsNone(result["physical_packet_loss"])

    def test_gap_and_jump(self):
        result = summarize_continuity([(0, 0.0, 0), (0, 0.5, 3)])
        self.assertEqual(result["host_gaps"], 1)
        self.assertEqual(result["counter_skipped_indices"], 2)
        self.assertEqual(result["longest_within_connection_gap_s"], 0.5)

    def test_reconnect(self):
        result = summarize_continuity([(0, 0.0, 9), (1, 5.0, 0), (1, 5.1, 1)])
        self.assertEqual(result["observed_reconnects"], 1)
        self.assertEqual(result["counter_reversals"], 0)
        self.assertEqual(result["host_gaps"], 0)

    def test_duplicate_and_reversal(self):
        result = summarize_continuity([(0, 0.0, 2), (0, 0.1, 2), (0, 0.2, 1)])
        self.assertEqual(result["duplicate_indices"], 1)
        self.assertEqual(result["counter_reversals"], 1)

    def test_empty(self):
        result = summarize_continuity([])
        self.assertIsNone(result["longest_within_connection_gap_s"])
        self.assertIsNone(result["physical_packet_loss"])

    def test_no_within_connection_interval(self):
        for events in [
            [(0, 0.0, 0)],
            [(0, 0.0, 0), (1, 5.0, 0)],
        ]:
            with self.subTest(events=events):
                result = summarize_continuity(events)
                self.assertIsNone(result["longest_within_connection_gap_s"])
                self.assertEqual(result["host_gaps"], 0)

    def test_observed_zero_interval(self):
        result = summarize_continuity([(0, 1.0, 0), (0, 1.0, 1)])
        self.assertEqual(result["longest_within_connection_gap_s"], 0.0)

    def test_reused_epoch_rejected(self):
        events = [(0, 0.0, 9), (1, 1.0, 0), (0, 2.0, 10)]
        with self.assertRaisesRegex(ValueError, "Reused connection epoch"):
            summarize_continuity(events)

    def test_forward_step_excess_is_not_unique_missing(self):
        # Index 1 is late, and all indices 0..2 eventually occur.
        result = summarize_continuity(
            [(0, 0.0, 0), (0, 0.1, 2), (0, 0.2, 1), (0, 0.3, 2)]
        )
        self.assertEqual(result["counter_skipped_indices"], 1)
        self.assertEqual(result["counter_reversals"], 1)
        self.assertIsNone(result["physical_packet_loss"])

    def test_invalid(self):
        for events in [[(0, 1.0, 0), (0, 0.0, 1)], [(0, float("nan"), 0)], [(0, 0.0, -1)]]:
            with self.subTest(events=events), self.assertRaises(ValueError):
                summarize_continuity(events)
        with self.assertRaises(ValueError):
            summarize_continuity([], gap_threshold_s=0)


if __name__ == "__main__":
    unittest.main()
