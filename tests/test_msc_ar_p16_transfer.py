"""Synthetic tests; no participant data."""
import importlib.util
import sys
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AR-P16/protocol/transfer.py"
spec = importlib.util.spec_from_file_location("msc_ar_p16_transfer", path)
model = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = model
spec.loader.exec_module(model)


class TransferTest(unittest.TestCase):
    def test_inclusive_boundary(self):
        for t in (0, 29999, 30000):
            self.assertEqual(model.classify(observed_ms=30000, correct_ms=t).value, 1)

    def test_late_response(self):
        self.assertEqual(model.classify(observed_ms=31000, correct_ms=30001).value, 0)

    def test_complete_no_response(self):
        self.assertEqual(model.classify(observed_ms=30000).value, 0)

    def test_incomplete(self):
        for reason in (None, "safety", "technical"):
            self.assertIsNone(model.classify(observed_ms=29999, interruption=reason).value)

    def test_event_before_interruption(self):
        self.assertEqual(model.classify(observed_ms=1000, correct_ms=900, interruption="safety").value, 1)

    def test_withdrawal(self):
        self.assertIsNone(model.classify(observed_ms=30000, correct_ms=500, interruption="withdrawal").value)

    def test_invalid_values(self):
        for t in (-1, True, 1.5, None):
            with self.assertRaises(ValueError):
                model.classify(observed_ms=t)
        with self.assertRaises(ValueError):
            model.classify(observed_ms=100, correct_ms=101)
        with self.assertRaises(ValueError):
            model.classify(observed_ms=100, interruption="unknown")

    def test_visit_window(self):
        day = 86400000
        for t in (6*day, 7*day, 8*day):
            self.assertEqual(model.visit_window(t), "in_window")
        for t in (6*day-1, 8*day+1):
            self.assertEqual(model.visit_window(t), "outside_window")
        self.assertEqual(model.visit_window(None), "absent")

    def test_invalid_visit(self):
        for t in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                model.visit_window(t)


if __name__ == "__main__":
    unittest.main()
