"""Synthetic technical GUI checks; run with xvfb-run for rendering tests."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "protocol"))
try:
    from interface import Panel, Trial, NEUTRAL, HIGHLIGHT, tk
    from simulator import CONTROLS, SCENARIOS
finally:
    sys.path.pop(0)


class TrialTests(unittest.TestCase):
    def test_all_scenarios_equivalence(self):
        for name, steps in SCENARIOS.items():
            outputs = []
            for variant in ("S", "A"):
                trial = Trial(name, variant, 1000)
                trial.act("alarm", 100)
                for i, action in enumerate(steps, 2):
                    trial.act(action, i*100)
                self.assertEqual(trial.phase, "rating")
                result = json.loads(trial.record(0))
                self.assertFalse(result["rating_missing"])
                self.assertEqual(result["trial"]["critical_errors"], 1)
                for view in (result["trial"]["initial_view"], result["trial"]["final_view"], *result["trial"]["trace"]):
                    view.pop("highlight")
                result["trial"].pop("variant")
                outputs.append(result)
            self.assertEqual(*outputs)

    def test_termination_and_missing_rating(self):
        for reason in ("timeout", "withdrawal", "fault"):
            trial = Trial("complex_light", "A", 300)
            trial.act("light", 100)
            trial.finish(reason, 300 if reason == "timeout" else 200)
            record = json.loads(trial.record(None))
            self.assertTrue(record["rating_missing"])
            self.assertIsNone(record["mental_demand"])
            self.assertIsNone(record["trial"]["goal_ms"])
            self.assertEqual(record["trial"]["termination"], reason)
            self.assertEqual(record["trial"]["exposure_ms"], 300 if reason == "timeout" else 200)

    def test_boundary_and_invalid_operations(self):
        trial = Trial("simple_light", "A", 100)
        with self.assertRaises(RuntimeError):
            trial.record(10)
        with self.assertRaises(RuntimeError):
            trial.reset()
        with self.assertRaises(ValueError):
            trial.finish("timeout", 99)
        trial.act("light", 100)
        self.assertFalse(trial.result["success"])
        self.assertEqual(trial.result["trace"], [])
        for value in (-1, 101, True, 3.5):
            with self.assertRaises(ValueError):
                trial.record(value)
        with self.assertRaises(RuntimeError):
            trial.act("light", 100)
        trial.record(100)
        with self.assertRaises(RuntimeError):
            trial.record(0)

    def test_reset_and_deterministic_serialization(self):
        trial = Trial("complex_vent", "A", 1000)
        def run():
            for i, action in enumerate(SCENARIOS[trial.scenario], 1):
                trial.act(action, i*100)
            return trial.record(50)
        first = run()
        trial.reset()
        self.assertEqual(trial.events, [])
        self.assertEqual(trial.result["critical_errors"], 0)
        self.assertEqual(first, run())


@unittest.skipIf(tk is None, "Tkinter unavailable")
class PanelTests(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(f"display unavailable: {exc}")
        self.addCleanup(self.root.destroy)

    def test_rendered_geometry_and_highlight(self):
        for name, steps in SCENARIOS.items():
            geometry = []
            for variant in ("S", "A"):
                window = tk.Toplevel(self.root)
                panel = Panel(window, Trial(name, variant, 1000), lambda _: None, clock=lambda: 0)
                window.update()
                layout = []
                for i, action in enumerate(steps):
                    layout.append([(b.winfo_x(), b.winfo_y(), b.winfo_width(), b.winfo_height(), b.cget("text"), b.cget("state")) for b in panel.buttons.values()])
                    for key, button in panel.buttons.items():
                        self.assertEqual(button.cget("bg"), HIGHLIGHT if variant == "A" and key == action else NEUTRAL)
                    panel.buttons[action].invoke()
                    window.update()
                self.assertEqual(panel.trial.phase, "rating")
                self.assertTrue(all(b.cget("state") == "disabled" and b.cget("bg") == NEUTRAL and b.cget("text").find("|") == -1 for b in panel.buttons.values()))
                geometry.append(layout)
                window.destroy()
            self.assertEqual(*geometry)

    def test_measurement_sequence_and_reset(self):
        records = []
        now = [0]
        panel = Panel(self.root, Trial("complex_light", "A", 1000), records.append, clock=lambda: now[0])
        self.root.update()
        self.assertEqual(panel.rating.cget("state"), "disabled")
        panel.buttons["alarm"].invoke()
        panel.ends["withdrawal"].invoke()
        self.assertEqual(panel.rating.cget("state"), "normal")
        self.assertEqual(panel.restart.cget("state"), "disabled")
        panel.rating.insert(0, "101")
        panel.save.invoke()
        self.assertEqual(records, [])
        panel.rating.delete(0, tk.END)
        panel.rating.insert(0, "0")
        panel.save.invoke()
        self.assertEqual(json.loads(records[0])["mental_demand"], 0)
        panel.restart.invoke()
        self.assertEqual(panel.acq.elapsed(), 0)
        self.assertEqual(panel.trial.events, [])
        self.assertEqual(panel.rating.get(), "")
        now[0] = 1_000_000_000
        panel.ends["timeout"].invoke()
        panel.skip.invoke()
        self.assertTrue(json.loads(records[1])["rating_missing"])
        self.assertEqual(json.loads(records[1])["trial"]["exposure_ms"], 1000)


if __name__ == "__main__":
    unittest.main()
