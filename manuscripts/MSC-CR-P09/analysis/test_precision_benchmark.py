import json
from pathlib import Path
import unittest

import numpy as np
from precision_benchmark import allocation, assurance, check_against_original, recruitment


class PrecisionBenchmarkTest(unittest.TestCase):
    def test_schedule(self):
        a, b = allocation(12)
        for x in (0, 1):
            for y in (0, 1):
                cell = (a == x) & (b == y)
                self.assertTrue(np.all(cell.sum(axis=1) == 1))
                self.assertTrue(np.all(cell.sum(axis=2) == 2))

    def test_original_estimator_and_bounds(self):
        check_against_original()

    def test_assurance(self):
        self.assertAlmostEqual(assurance(3, .5, 2), .5)
        self.assertEqual(assurance(30, 1), 1)
        self.assertEqual(assurance(29, 1), 0)
        for p in (1, .95, .95**4, .95**32, .9**32):
            plan = recruitment(p)
            n = plan["assurance_plan_people"] // 4
            self.assertGreaterEqual(assurance(n, p), .9)
            self.assertLess(assurance(n - 5, p), .9)

    def test_archived_results(self):
        result = json.loads((Path(__file__).parent.parent / "results/precision-benchmark.json").read_text())
        self.assertEqual(len(result["simulation"]), 60)
        self.assertEqual(len(result["planning"]), 18)
        for row in result["simulation"]:
            self.assertEqual(row["realized_truth_in_bounds"], result["replays_per_cell"])
            self.assertAlmostEqual(row["mean_bound_width"], 4*(1-row["mean_completion"]))
            self.assertGreater(row["valid_replays"], 0)
            self.assertEqual(row["available_valid_replays"], result["replays_per_cell"])
            if row["mask"] == "none":
                self.assertAlmostEqual(row["coverage_complete"], row["coverage_available"])
                self.assertAlmostEqual(row["bias_complete"], row["bias_available"])
                self.assertAlmostEqual(row["mean_half_width_complete"], row["mean_half_width_available"])


if __name__ == "__main__":
    unittest.main()
