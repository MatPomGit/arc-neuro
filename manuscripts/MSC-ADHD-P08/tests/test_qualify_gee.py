"""Structural tests for the new qualification runner (no expensive simulation)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"analysis"))
from qualify_gee import PRIMARY, plan_for, stability_comparison


class QualificationTest(unittest.TestCase):
    def test_plans(self):
        low, high = plan_for("qualification"), plan_for("stability")
        self.assertEqual((low["rep"], low["m"], low["b"]), (1000, 20, 1000))
        self.assertEqual((high["rep"], high["m"], high["b"]), (20, 40, 2000))
        self.assertEqual(low["seed"], high["seed"])
        self.assertNotEqual(low["seed"], plan_for("smoke")["seed"])
        self.assertEqual(low["scenarios"], PRIMARY)
        self.assertEqual(low["methods"], ["gee_no_re"])
        self.assertEqual(plan_for("sensitivity")["scenarios"], ["mnar"])

    def test_stability(self):
        rows = [dict(scenario=c, rep=i, method="gee_no_re", truth=0.,
                     missing=0., success=True, estimate=.03, lo=-.02, hi=.08)
                for c in PRIMARY for i in range(20)]
        self.assertTrue(all(x["decision"]=="PASS"
                            for x in stability_comparison(rows, rows)))
        shifted = [dict(x, estimate=.06) for x in rows]
        self.assertTrue(all(x["decision"]=="FAIL"
                            for x in stability_comparison(rows, shifted)))
        with self.assertRaises(ValueError):
            stability_comparison(rows, rows[:-1])
        with self.assertRaises(ValueError):
            stability_comparison(rows, [dict(x, missing=.1) for x in rows])


if __name__ == "__main__":
    unittest.main()
