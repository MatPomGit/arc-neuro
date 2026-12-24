import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from runner import analyze, replicate


class RunnerTests(unittest.TestCase):
    def test_replay(self):
        args = ("ER", 42, "planning", 0)
        self.assertEqual(replicate(*args, n=20, steps=2, bs=0),
                         replicate(*args, n=20, steps=2, bs=0))

    def test_seed_domains(self):
        with patch("runner.paired") as paired, patch("runner.contrasts"):
            for phase in ("planning", "main"):
                for index in range(3):
                    paired.return_value = ((), (), ())
                    replicate("ER", 42, phase, index)
            seeds = [call.args[1] for call in paired.call_args_list]
            self.assertEqual(len(set(seeds)), 6)

    def test_analysis_contract(self):
        row = {"final_adoption": .1, "final_group_gap": 0,
               "adoption_trajectory": (0, .1)}
        with patch("runner.replicate", return_value=row) as mock:
            result = analyze("ER", 42, steps=1)
        self.assertEqual(result["planning_n"], 200)
        self.assertEqual(result["main_n"], 200)
        self.assertEqual(result["primary"]["n"], 200)
        self.assertAlmostEqual(result["primary"]["mean"], .1)
        self.assertTrue(result["precision_met"])
        self.assertEqual(len(result["trajectory"]), 2)
        calls = [call.args[2:4] for call in mock.call_args_list]
        self.assertEqual(calls, [(phase, i) for phase in ("planning", "main")
                                 for i in range(200)])

    def test_invalid_phase(self):
        with self.assertRaises(ValueError):
            replicate("ER", 42, "unknown", 0)


if __name__ == "__main__":
    unittest.main()
