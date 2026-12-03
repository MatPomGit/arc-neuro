"""Synthetic tests for the MSC-AR-P16 offline transition model."""
import importlib.util
import sys
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AR-P16/protocol/policy.py"
spec = importlib.util.spec_from_file_location("msc_ar_p16_policy", path)
policy = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = policy
spec.loader.exec_module(policy)


class PolicyTest(unittest.TestCase):
    def setUp(self):
        self.config = policy.Config(1, 5, .3, .8, 4, 8, 6)

    def step(self, group, state=None, **changes):
        args = dict(accuracy=.9, frustration=2, safety_ok=True)
        args.update(changes)
        return policy.step(self.config, state or policy.State(3), group, **args)

    def test_bounds(self):
        self.assertEqual(self.step("R", policy.State(5)).state.level, 5)
        self.assertEqual(self.step("R", policy.State(1), frustration=5).state.level, 1)

    def test_equal_below_signal(self):
        for accuracy in (0, .3, .5, .8, 1):
            self.assertEqual(self.step("R", accuracy=accuracy), self.step("W", accuracy=accuracy))

    def test_reduction(self):
        self.assertEqual(self.step("R", frustration=4).state.level, 2)

    def test_no_escalation(self):
        self.assertEqual(self.step("W", frustration=4).state.level, 3)

    def test_static(self):
        self.assertEqual(self.step("S", frustration=5).state.level, 3)

    def test_safety_all_groups(self):
        for group in ("R", "W", "S"):
            for args in (dict(safety_ok=False), dict(safety_ok=None),
                         dict(stop_requested=True), dict(adverse_event=True),
                         dict(frustration=8), dict(frustration=float("nan"))):
                self.assertTrue(self.step(group, **args).state.stopped)

    def test_absorbing_stop(self):
        stopped = self.step("R", stop_requested=True).state
        self.assertEqual(self.step("W", stopped).state, stopped)

    def test_invalid_inputs(self):
        for value in (None, float("inf"), True, -1, 2, 10**400):
            self.assertTrue(self.step("R", accuracy=value).state.stopped)
        self.assertTrue(self.step("X").state.stopped)

    def test_determinism(self):
        self.assertEqual(self.step("R"), self.step("R"))

    def test_block_limit(self):
        d = self.step("R", policy.State(3, 5))
        self.assertTrue(d.state.completed)
        self.assertFalse(d.state.stopped)
        self.assertEqual(d.state.blocks, 6)
        self.assertEqual(self.step("R", d.state).reason, "already_completed")

    def test_last_block_safety_priority(self):
        for group in ("R", "W", "S"):
            d = self.step(group, policy.State(3, 5), stop_requested=True)
            self.assertTrue(d.state.stopped)
            self.assertFalse(d.state.completed)
            self.assertEqual(d.reason, "safety")

    def test_invalid_state(self):
        for state in (policy.State(3, stopped=1), policy.State(3, 6),
                      policy.State(3, completed=True), policy.State(3, 7)):
            with self.assertRaises(ValueError):
                self.step("R", state)

    def test_low_accuracy_with_frustration(self):
        for group in ("R", "W"):
            self.assertEqual(self.step(group, accuracy=.1, frustration=4).state.level, 2)

    def test_invalid_configuration(self):
        with self.assertRaises(ValueError):
            policy.Config(1, 5, .8, .3, 4, 8, 6)


if __name__ == "__main__":
    unittest.main()
