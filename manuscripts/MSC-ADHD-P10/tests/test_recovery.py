"""Deterministic unit tests; run with unittest discover -s tests."""
import json
from pathlib import Path
import sys
import unittest
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from recovery import (true_cif, kaplan_meier, aalen_johansen, ipcw_aj,
                      identification_bounds, bootstrap_ci)
from simulate import generate_episodes, run_benchmark


class RecoveryTests(unittest.TestCase):
    def test_no_competition(self):
        t, e = [1, 2, 3, 4], [1, 0, 1, 0]
        self.assertAlmostEqual(aalen_johansen(t, e, 4),
                               kaplan_meier(t, e, 4))

    def test_competing_events(self):
        t, e = [1, 2, 3, 4], [2, 1, 0, 1]
        self.assertAlmostEqual(aalen_johansen(t, e, 4), .75)
        self.assertAlmostEqual(kaplan_meier(t, e, 4), 1.)
        self.assertAlmostEqual(aalen_johansen(t, e, 2), .25)

    def test_ties(self):
        self.assertAlmostEqual(aalen_johansen([1, 1, 1, 2],
                                                [1, 2, 0, 1], 2), .75)

    def test_unit_weights(self):
        t, e = [1, 2, 3, 4], [2, 1, 0, 1]
        estimate, diagnostics = ipcw_aj(t, e, [0, 1, 0, 1],
                                          [False]*4, 4)
        self.assertAlmostEqual(estimate, aalen_johansen(t, e, 4))
        self.assertEqual(diagnostics["max_weight"], 1.)
        with self.assertRaises(ValueError):
            ipcw_aj(t, e, [0]*4, [False]*4, 4)

    def test_bounds_and_truth(self):
        self.assertEqual(identification_bounds([1, 0, -1, 0]), (.25, .5))
        self.assertAlmostEqual(true_cif(30, [.05, .05], 0, .5),
                               1-np.exp(-1.5))
        self.assertEqual(true_cif(30, [0, 0], 0, .5), 0.)

    def test_bootstrap(self):
        ci, count = bootstrap_ci(lambda i: .5, 10,
                                  np.random.default_rng(42), 20)
        self.assertEqual(ci, (.5, .5))
        self.assertEqual(count, 20)

    def test_generator_and_smoke(self):
        cfg = json.loads((ROOT / "analysis" / "config.json").read_text())
        for s in cfg["scenarios"]:
            a = generate_episodes(100, cfg, s, np.random.default_rng(3))
            b = generate_episodes(100, cfg, s, np.random.default_rng(3))
            for key in a:
                np.testing.assert_array_equal(a[key], b[key])
            if "status" in a:
                lo, hi = identification_bounds(a["status"])
                self.assertTrue(0 <= lo <= hi <= 1)
            else:
                self.assertTrue(np.all(a["time"] <= cfg["horizon"]))
                self.assertTrue(np.all(a["event"][a["loss"]] == 0))
        cfg["sample_sizes"] = [20]
        rows = run_benchmark(cfg, replications=1, bootstrap=3)
        self.assertEqual(rows, run_benchmark(cfg, replications=1, bootstrap=3))
        self.assertEqual(len(rows), 15)
        self.assertTrue(all(0 <= r["estimate"] <= 1
                            for r in rows if r["estimate"] is not None))


if __name__ == "__main__":
    unittest.main()
