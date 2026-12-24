import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from precision import planned_replicates, summarize


class PrecisionTests(unittest.TestCase):
    def test_planning(self):
        for sd, expected in ((0, 200), (.1, 400), (.2, 1600), (1, 10000)):
            self.assertEqual(planned_replicates(sd), expected)

    def test_student_interval(self):
        result = summarize((0, .1, .2))
        self.assertEqual(result["n"], 3)
        self.assertAlmostEqual(result["mean"], .1)
        self.assertAlmostEqual(result["sd"], .1)
        self.assertAlmostEqual(result["half_width"], .248413771175, places=8)
        self.assertAlmostEqual(result["ci_low"], .1-result["half_width"])
        self.assertAlmostEqual(result["ci_high"], .1+result["half_width"])

    def test_constant(self):
        result = summarize((.2, .2, .2))
        self.assertEqual(result["half_width"], 0)
        self.assertEqual(result["ci_low"], result["ci_high"])

    def test_invalid(self):
        for sd in (-1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                planned_replicates(sd)
        for values in ((), (0,), (0, float("nan"))):
            with self.assertRaises(ValueError):
                summarize(values)


if __name__ == "__main__":
    unittest.main()
