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
O = s.Observation
FULL = O(90000, True)


def act(t, scenario="A", kind="intention"):
    target = s.TARGETS[scenario][kind == "resume"]
    return E(t, kind, True, *target)


def reminder(condition, events, delay=None, obs=FULL):
    return s.reminder(condition, events, delay, observation=obs)


def classify(events, obs=FULL, scenario="A"):
    return s.classify(events, observation=obs, scenario=scenario)


class ScenarioTests(unittest.TestCase):
    def test_ut01_first_context(self):
        self.assertEqual(reminder("C", [E(0, "context", False),
                         E(15000, "context"), E(25000, "context")]).displayed, 15000)
        self.assertEqual(reminder("C", [E(55000, "context")]).displayed, 55000)
        self.assertEqual(reminder("C", [E(0, "context")]).displayed, 0)

    def test_ut02_time_independent(self):
        for t in (15000, 35000):
            self.assertEqual(reminder("T", [E(t, "context")], 25000).displayed, 25000)
        self.assertNotEqual(reminder("C", [E(15000, "context")]).displayed,
                            reminder("C", [E(35000, "context")]).displayed)

    def test_ut03_single_equal_message(self):
        c = reminder("C", [E(15000, "context"), E(15001, "context")])
        self.assertEqual(c, reminder("T", [], 15000))
        self.assertEqual(c.duration, 5000)

    def test_ut04_no_context(self):
        self.assertEqual(reminder("C", [E(55001, "context")]).status, "no_context")
        self.assertIsNone(reminder("C", []).displayed)

    def test_ut05_boundaries(self):
        for t, y in ((9999, 0), (10000, 1), (59999, 1), (60000, 0)):
            self.assertEqual(classify([act(t)]).y, y)
        self.assertTrue(classify([act(90000, kind="resume")]).resumed)

    def test_ut06_failure(self):
        self.assertEqual(classify([]).y, 0)
        for reason in ("log_loss", "scenario_failure"):
            self.assertIsNone(classify([E(30000, reason)], O(29999, True)).y)
        x = s.evaluate("T", "A", 1, [E(15000, "presentation_failure")], 15000, observation=FULL)
        self.assertEqual(x["outcome"].y, 0)
        self.assertEqual(x["reminder"].status, "presentation_failure")

    def test_ut07_success_survives(self):
        self.assertEqual(classify([act(10000), E(20000, "log_loss")], O(15000, True)).y, 1)
        self.assertIsNone(classify([act(10000), E(10000, "log_loss")], O(9999, False)).y)

    def test_ut08_censoring(self):
        self.assertEqual((classify([]).resume_time, classify([]).censor), (90000, "administrative"))
        x = classify([E(20000, "withdrawal")], O(18000, True))
        self.assertEqual((x.resume_time, x.censor), (18000, "withdrawal"))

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
        c = [reminder("C", [E(t, "context")]).displayed for t in s.DELAYS]
        self.assertEqual(sorted(c), sorted(s.reference_delays(71)))

    def test_ut11_reproducibility(self):
        self.assertEqual(s.assignments(3, 17), s.assignments(3, 17))
        self.assertEqual(s.reference_delays(17), s.reference_delays(17))

    def test_ut12_independent_outcomes(self):
        x = s.evaluate("T", "B", 2, [act(10000, "B"), act(80000, "B", "resume")],
                       35000, observation=FULL)
        self.assertEqual(x["reminder"].displayed, 35000)
        self.assertEqual(x["outcome"].y, 1)
        self.assertEqual(x["outcome"].resume_time, 80000)
        self.assertEqual(classify([act(1000, kind="resume")]).y, 0)

    def test_invalid_inputs(self):
        for f in (lambda: E(True, "context"), lambda: E(-1, "resume"),
                  lambda: E(1, []), lambda: E(1, "unknown"),
                  lambda: reminder("T", [], 99),
                  lambda: classify([E(2, "resume"), E(1, "context")]),
                  lambda: s.assignments(0, 42), lambda: O(0, True),
                  lambda: classify([E(20000, "log_loss")], O(20000, True))):
            with self.assertRaises(ValueError):
                f()

    def test_truncated_display_and_repeats(self):
        self.assertEqual(reminder("T", [E(16000, "log_loss")], 15000, O(15999, True)).duration, 1000)
        self.assertEqual(classify([act(10000), act(10001)]).repeats, 1)

    def test_f01_context_after_stop(self):
        trace = [E(20000, "log_loss"), E(25000, "context")]
        self.assertEqual(reminder("C", trace, obs=O(19000, True)).status, "context_unobservable")
        self.assertEqual(reminder("T", trace, 25000, O(19000, True)).planned, 25000)
        self.assertEqual(reminder("C", [], obs=O(55000, True)).status, "no_context")

    def test_f02_no_implicit_observation(self):
        for obs in (O(None, False), O(90000, False), O(20000, True)):
            self.assertIsNone(classify([], obs).y)
        with self.assertRaises(TypeError):
            s.classify([], scenario="A")

    def test_f03_simultaneous_stops(self):
        a = E(20000, "withdrawal")
        b = E(20000, "log_loss")
        for trace in ([a,b], [b,a]):
            self.assertEqual(classify(trace, O(19000, True)).stop_reason, "log_loss")

    def test_f04_boundary_observation(self):
        self.assertEqual(classify([E(60000, "log_loss")], O(59999, True)).y, 0)
        self.assertIsNone(classify([E(59999, "log_loss")], O(59998, True)).y)
        self.assertEqual(classify([], O(89999, True)).censor, "incomplete")

    def test_f05_wrong_actions(self):
        self.assertEqual(classify([act(10000, "B")]).wrong, 1)
        self.assertEqual(classify([act(10000, "B")]).y, 0)
        self.assertFalse(classify([act(1000, "B", "resume")]).resumed)
        self.assertEqual(classify([E(10000, "intention")]).y, 0)

    def test_f07_conflicting_opportunity(self):
        with self.assertRaises(ValueError):
            classify([act(10000)], O(90000, False))
        self.assertEqual(classify([act(10000), E(20000, "log_loss")],
                                  O(15000, True)).y, 1)

    def test_f08_no_observation_vs_zero_time(self):
        x = classify([], O(None, False))
        self.assertIsNone(x.resume_time)
        self.assertEqual(x.censor, "unobserved")
        self.assertFalse(x.resumed)
        x = classify([E(0, "log_loss")], O(None, False))
        self.assertIsNone(x.resume_time)
        self.assertEqual(x.stop_reason, "log_loss")
        x = classify([act(0, kind="resume")], O(0, False))
        self.assertEqual(x.resume_time, 0)
        self.assertTrue(x.resumed)
        self.assertEqual(x.censor, "event")
        x = classify([], O(0, False))
        self.assertEqual(x.resume_time, 0)
        self.assertFalse(x.resumed)
        self.assertEqual(x.censor, "incomplete")

    def test_f06_post_stop_actions(self):
        self.assertIsNone(classify([E(20000, "log_loss"), act(25000)], O(19000, True)).y)
        self.assertTrue(classify([act(1000, kind="resume"), E(20000, "log_loss")],
                                 O(19000, True)).resumed)


if __name__ == "__main__":
    unittest.main()
