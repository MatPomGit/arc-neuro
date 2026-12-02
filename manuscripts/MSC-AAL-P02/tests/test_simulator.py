"""Technical contract tests; no human or empirical outcomes."""
import importlib.util
import sys
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "protocol" / "simulator.py"
spec = importlib.util.spec_from_file_location("aal_p02_simulator", path)
sim = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = sim
spec.loader.exec_module(sim)


class SimulatorTests(unittest.TestCase):
    def test_equivalence_and_replay(self):
        for name, steps in sim.SCENARIOS.items():
            events = [sim.Event(i + 1, action) for i, action in enumerate(steps)]
            s = sim.replay(name, "S", events, len(steps))
            a = sim.replay(name, "A", events, len(steps))
            self.assertEqual(a, sim.replay(name, "A", events, len(steps)))
            self.assertTrue(s["success"])
            self.assertTrue(a["success"])
            self.assertEqual(s["goal_ms"], a["goal_ms"])
            self.assertEqual(s["state"], a["state"])
            for left, right, expected in zip(s["trace"], a["trace"], steps):
                self.assertIsNone(left["highlight"])
                self.assertEqual(right["highlight"], expected)
                self.assertEqual({k:v for k,v in left.items() if k != "highlight"},
                                 {k:v for k,v in right.items() if k != "highlight"})

    def test_errors_and_incomplete(self):
        events = [sim.Event(1, "alarm"), sim.Event(2, "alarm"),
                  sim.Event(3, "heat")]
        for variant in ("S", "A"):
            result = sim.replay("complex_light", variant, events, 10)
            self.assertEqual(result["critical_errors"], 2)
            self.assertFalse(result["success"])
            self.assertIsNone(result["goal_ms"])
            self.assertEqual(result["exposure_ms"], 10)
            self.assertEqual(result["termination"], "timeout")
            self.assertFalse(any(dict(result["state"]).values()))

    def test_reset_and_termination(self):
        sim.replay("simple_light", "A", [sim.Event(1, "light")], 1)
        for reason in ("withdrawal", "fault", "timeout"):
            result = sim.replay("simple_light", "A", [], 10, reason)
            self.assertEqual(result["termination"], reason)
            self.assertFalse(any(dict(result["state"]).values()))

    def test_invalid_inputs(self):
        for events, end in [([sim.Event(-1, "light")], 3),
                            ([sim.Event(4, "light")], 3),
                            ([sim.Event(1, "unknown")], 3),
                            ([sim.Event(1, "light")], 3),
                            ([sim.Event(1, "light"), sim.Event(2, "alarm")], 2)]:
            with self.assertRaises(ValueError):
                sim.replay("simple_light", "S", events, end)

    def test_allocation(self):
        from collections import Counter
        positions = Counter()
        pairs = Counter()
        crossings = Counter()
        for i in range(8):
            row = sim.allocation(i)
            self.assertEqual(len({name for _, name in row}), 4)
            conditions = [(v, int(len(sim.SCENARIOS[n]) > 1)) for v,n in row]
            self.assertEqual(set(conditions), set(sim.CONDITIONS))
            positions.update(enumerate(conditions))
            pairs.update(zip(conditions, conditions[1:]))
            crossings.update(row)
        self.assertEqual(len(positions), 16)
        self.assertEqual(set(positions.values()), {2})
        self.assertEqual(len(pairs), 12)
        self.assertEqual(set(pairs.values()), {2})
        self.assertEqual(len(crossings), 8)
        self.assertEqual(set(crossings.values()), {4})


if __name__ == "__main__":
    unittest.main()
