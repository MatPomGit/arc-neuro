"""Offline synthetic contract tests; no participant data."""
import importlib.util
from pathlib import Path
import sys
import unittest
from collections import Counter

PATH = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AAL-P08/protocol/scenarios.py"
SPEC = importlib.util.spec_from_file_location("aal_p08_scenarios", PATH)
s = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = s
SPEC.loader.exec_module(s)
E = s.Event


class ScenarioTests(unittest.TestCase):
    def test_ut01_first_context(self):
        self.assertEqual(s.reminder("C", [E(0, "context", False),
                         E(15000, "context"), E(25000, "context")]).displayed, 15000)
        self.assertEqual(s.reminder("C", [E(55000, "context")]).displayed, 55000)

    def test_ut02_time_independent(self):
        for t in (15000, 35000):
            self.assertEqual(s.reminder("T", [E(t, "context")], 25000).displayed, 25000)
        self.assertNotEqual(s.reminder("C", [E(15000, "context")]).displayed,
                            s.reminder("C", [E(35000, "context")]).displayed)

    def test_ut03_single_equal_message(self):
        c = s.reminder("C", [E(15000, "context"), E(15001, "context")])
        t = s.reminder("T", [], 15000)
        self.assertEqual(c, t)
        self.assertEqual(c.duration, 5000)

    def test_ut04_no_context(self):
        self.assertEqual(s.reminder("C", [E(55001, "context")]).status, "no_context")
        self.assertIsNone(s.reminder("C", []).displayed)

    def test_ut05_boundaries(self):
        for t, y in ((9999, 0), (10000, 1), (59999, 1), (60000, 0)):
            self.assertEqual(s.classify([E(t, "intention")]).y, y)
        self.assertTrue(s.classify([E(90000, "resume")]).resumed)

    def test_ut06_failure(self):
        self.assertEqual(s.classify([]).y, 0)
        self.assertIsNone(s.classify([E(30000, "log_loss")]).y)
        self.assertIsNone(s.classify([E(30000, "scenario_failure")]).y)
        result = s.evaluate("T", "A", 1, [E(15000, "presentation_failure")], 15000)
        self.assertEqual(result["outcome"].y, 0)
        self.assertEqual(result["reminder"].status, "presentation_failure")

    def test_ut07_success_survives(self):
        self.assertEqual(s.classify([E(10000, "intention"), E(20000, "log_loss")]).y, 1)
        self.assertIsNone(s.classify([E(10000, "intention"), E(10000, "log_loss")]).y)

    def test_ut08_censoring(self):
        self.assertEqual((s.classify([]).resume_time, s.classify([]).censor),
                         (90000, "administrative"))
        self.assertEqual(s.classify([E(20000, "withdrawal")]).censor, "withdrawal")
        self.assertEqual(s.classify([E(20000, "withdrawal")]).resume_time, 20000)

    def test_ut09_balance(self):
        rows = s.assignments(2, 42)
        for block in (rows[:4], rows[4:]):
            self.assertEqual(Counter(block), Counter(s.SEQUENCES))
            for row in block:
                self.assertEqual({x[0] for x in row}, {"C", "T"})
                self.assertEqual({x[1] for x in row}, {"A", "B"})
            for period in (0, 1):
                self.assertEqual(Counter(row[period] for row in block),
                                 Counter(("CA", "CB", "TA", "TB")))

    def test_ut10_distribution(self):
        c = [s.reminder("C", [E(t, "context")]).displayed for t in s.DELAYS]
        self.assertEqual(sorted(c), sorted(s.reference_delays(71)))

    def test_ut11_reproducibility(self):
        self.assertEqual(s.assignments(3, 17), s.assignments(3, 17))
        self.assertEqual(s.reference_delays(17), s.reference_delays(17))

    def test_ut12_independent_outcomes(self):
        x = s.evaluate("T", "B", 2, [E(10000, "intention"), E(80000, "resume")], 35000)
        self.assertEqual(x["reminder"].displayed, 35000)
        self.assertEqual(x["outcome"].y, 1)
        self.assertEqual(x["outcome"].resume_time, 80000)
        self.assertEqual(s.classify([E(1000, "resume")]).y, 0)

    def test_invalid_inputs(self):
        for f in (lambda: E(True, "context"), lambda: E(-1, "resume"),
                  lambda: E(1, "unknown"), lambda: s.reminder("T", [], 99),
                  lambda: s.classify([E(2, "resume"), E(1, "context")]),
                  lambda: s.assignments(0, 42)):
            with self.assertRaises(ValueError):
                f()

    def test_truncated_display_and_repeats(self):
        self.assertEqual(s.reminder("T", [E(16000, "log_loss")], 15000).duration, 1000)
        self.assertEqual(s.classify([E(10000, "intention"), E(10001, "intention")]).repeats, 1)


if __name__ == "__main__":
    unittest.main()
