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

    def test_presentation(self):
        for name, steps in sim.SCENARIOS.items():
            for position in range(len(steps) + 1):
                s = sim.presentation(name, "S", position)
                a = sim.presentation(name, "A", position)
                self.assertEqual(s["controls"], a["controls"])
                self.assertEqual(s["state"], a["state"])
                self.assertIsNone(s["highlight"])
                self.assertEqual(a["highlight"],
                                 steps[position] if position < len(steps) else None)
        with self.assertRaises(ValueError):
            sim.presentation("simple_light", "A", 2)

    def test_partial_execution_and_order(self):
        events = [sim.Event(2, "light"), sim.Event(3, "heat")]
        for variant in ("S", "A"):
            result = sim.replay("complex_light", variant, events, 10)
            self.assertFalse(result["success"])
            self.assertIsNone(result["goal_ms"])
            self.assertEqual(dict(result["state"]),
                             {"light": True, "vent": False,
                              "heat": False, "alarm": False})
            self.assertEqual(result["initial_view"]["highlight"],
                             "light" if variant == "A" else None)
            self.assertEqual(result["final_view"]["highlight"],
                             "vent" if variant == "A" else None)
            self.assertFalse(result["trace"][1]["accepted"])
        with self.assertRaises(ValueError):
            sim.replay("complex_light", "A",
                       [sim.Event(3, "light"), sim.Event(2, "vent")], 10)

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


    def test_allocation_schedule(self):
        from collections import Counter
        for n in (20, 40, 60):
            for seed in range(16):
                with self.subTest(n=n, seed=seed):
                    slots = sim.allocation_schedule(n, seed)
                    self.assertEqual(len(slots), n)
                    self.assertEqual(slots, sim.allocation_schedule(n, seed))
                    for start in range(0, n // 8 * 8, 8):
                        self.assertEqual(set(slots[start:start + 8]), set(range(8)))
                    if n % 8:
                        tail = slots[-4:]
                        self.assertEqual({i % 4 for i in tail}, set(range(4)))
                        self.assertEqual(Counter(i // 4 for i in tail), {0: 2, 1: 2})
                    self.assertEqual(Counter(i % 4 for i in slots),
                                     {i: n // 4 for i in range(4)})
                    self.assertEqual(Counter(i // 4 for i in slots), {0: n // 2, 1: n // 2})
                    for slot in slots:
                        self.assertEqual(len(sim.allocation(slot)), 4)
            self.assertGreater(len({sim.allocation_schedule(n, i) for i in range(8)}), 1)

    def test_allocation_schedule_invalid(self):
        for n, seed in ((0, 0), (-20, 0), (16, 0), (20.0, 0), (20, -1),
                        (20, None), (20, True)):
            with self.subTest(n=n, seed=seed), self.assertRaises(ValueError):
                sim.allocation_schedule(n, seed)


if __name__ == "__main__":
    unittest.main()
