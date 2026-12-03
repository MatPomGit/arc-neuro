"""Deterministic checks of aggregation on hand-calculated fixtures."""
import sys
import json
from tempfile import TemporaryDirectory
from unittest.mock import patch
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from summarize import summarize, paired_bias_contrast, main


def row(rep, estimate, lower, upper, method="AJ", valid=True):
    return dict(scenario="S02", n=200, replication=rep, truth=.5,
                estimate=estimate, lower=lower, upper=upper,
                method=method, valid=valid)


class SummaryTests(unittest.TestCase):
    def test_bias_coverage_failures(self):
        rows = [row(0, .4, .3, .6), row(1, .6, .55, .7),
                row(2, None, None, None, valid=False)]
        s = summarize(rows, 3)[0]
        self.assertAlmostEqual(s["bias"], 0)
        self.assertAlmostEqual(s["absolute_bias"], 0)
        self.assertAlmostEqual(s["mcse_bias"], .1)
        self.assertEqual(s["coverage"], .5)
        self.assertAlmostEqual(s["mcse_coverage"], (.25/2)**.5)
        self.assertEqual(s["point_failures"], 1)
        self.assertEqual(s["interval_failures"], 1)
        self.assertFalse(s["precision_pass"])

    def test_bounds(self):
        rows = [row(0, None, .3, .7, "bounds"),
                row(1, None, .6, .8, "bounds")]
        s = summarize(rows, 2)[0]
        self.assertEqual(s["truth_containment"], .5)
        self.assertAlmostEqual(s["mean_width"], .3)
        self.assertNotIn("coverage", s)

    def test_paired_contrast(self):
        rows = [row(i, .5, .4, .6) for i in range(3)]
        rows += [row(i, .7, .6, .8, "1-KM") for i in range(3)]
        s = paired_bias_contrast(rows, 42, 20)[0]
        self.assertEqual(s["paired"], 3)
        self.assertAlmostEqual(s["aj_minus_km_absolute_bias"], -.2)
        for endpoint in s["ci"]:
            self.assertAlmostEqual(endpoint, -.2)

    def test_duplicate_rejected(self):
        a = row(0, .5, .4, .6)
        with self.assertRaises(ValueError):
            summarize([a, a], 2)
        with self.assertRaises(ValueError):
            summarize([a], 2)

    def test_partial_collection_rejected(self):
        with TemporaryDirectory() as tmp:
            src, dst = Path(tmp) / "in.json", Path(tmp) / "out.json"
            src.write_text(json.dumps({"synthetic": True, "complete": False}))
            with patch("sys.argv", ["summarize.py", str(src), str(dst)]):
                with self.assertRaisesRegex(ValueError, "Incomplete checkpoint"):
                    main()
            self.assertFalse(dst.exists())


if __name__ == "__main__":
    unittest.main()
