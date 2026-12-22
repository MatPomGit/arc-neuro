"""Finite-grid partial-identification and estimand regressions."""
import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"analysis"))
from selection_bounds import bounds, enumerate_masks, scenario, tests


class SelectionBoundsTests(unittest.TestCase):
    def test_exact_enumeration_oracles(self):
        tests()

    def test_invalid_or_complete_intervals(self):
        with self.assertRaises(ValueError):
            bounds([],500)
        with self.assertRaises(ValueError):
            bounds([[(1000,0)]],500)
        self.assertEqual(bounds([[(0,0),(1000,1000)]],500),
                         {"median_ms":[0,0],"share_in_margin":[.5,.5]})

    def test_nonprobabilistic_grid_counts(self):
        grid=enumerate_masks()
        self.assertEqual(sum(v["count_configurations"] for v in grid.values()),476)
        high=[v for v in grid.values() if v["availability"]>=.90]
        self.assertEqual(sum(v["count_configurations"] for v in high),148)
        self.assertEqual(sum(v["hidden_median"] for v in high),2)
        self.assertEqual(sum(v["exaggerated_median"] for v in high),1)
        self.assertEqual(sum(v["false_margin_point_estimate"] for v in high),4)
        self.assertEqual(sum(v["median_not_identified"] for v in high),8)

    def test_distinct_technical_unit(self):
        n=math.ceil(math.log(.05)/math.log(.95))
        self.assertEqual(n,59)
        self.assertLess(.05**(1/(n-1)),.95)
        self.assertGreaterEqual(.05**(1/n),.95)
        self.assertEqual(scenario(2,"delay")["true_mobile_share"],.92)


if __name__=="__main__":
    unittest.main()
