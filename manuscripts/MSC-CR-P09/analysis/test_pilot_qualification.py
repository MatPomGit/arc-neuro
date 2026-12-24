"""Synthetic tests of prospective pilot criteria."""
import unittest
from t02 import schedule
from pilot_qualification import qualify


class PilotTests(unittest.TestCase):
    def setUp(self):
        self.groups = {i: "12-14" if i < 5 else "15-17" for i in range(10)}
        self.rows = {(i, s, item): (a, b, 5)
                     for i in self.groups
                     for s, row in enumerate(schedule(909, i))
                     for item, a, b in row}
        self.para = {(i, s): True for i in self.groups for s in range(4)}

    def result(self):
        return qualify(self.groups, self.rows, self.para)

    def test_complete(self):
        self.assertEqual(self.result()["status"], "PASS")
        self.assertEqual(len(self.result()["checks"]), 23)

    def test_stratified_diagnostics(self):
        r = self.result()
        self.assertEqual(len(r["diagnostics"]), 56)
        self.assertEqual(r["diagnostics"]["factor0_cell_00"]["planned"], 80)
        self.assertEqual(r["diagnostics"]["factor1_age_12-14_cell_00"]["planned"], 40)
        self.assertEqual(r["diagnostics"]["factor1_age_12-14_V01"]["planned"], 20)
        keys = [k for k in self.rows if k[2] == "V01" and self.groups[k[0]] == "12-14"]
        for k in keys[:8]:
            a, b, points = self.rows[k]
            self.rows[k] = (1-a, b, points)
        r = self.result()
        self.assertTrue(r["checks"]["factor0_V01"]["passed"])
        self.assertEqual(r["diagnostics"]["factor0_age_12-14_V01"]["correct"], 12)
        self.assertEqual(r["status"], "PASS")  # diagnostic only, no new qualification gate

    def test_missing(self):
        self.rows.clear()
        self.para.clear()
        r = self.result()
        self.assertEqual(r["status"], "REVISE")
        self.assertEqual(r["checks"]["completeness"]["planned"], 320)
        self.assertEqual(r["checks"]["completeness"]["correct"], 0)

    def test_item_boundary_and_independence(self):
        keys = [k for k in self.rows if k[2] == "V01"]
        for k in keys[:8]:
            a, b, p = self.rows[k]
            self.rows[k] = (1-a, b, p)
        self.assertTrue(self.result()["checks"]["factor0_V01"]["passed"])
        a, b, p = self.rows[keys[8]]
        self.rows[keys[8]] = (1-a, b, p)
        r = self.result()
        self.assertFalse(r["checks"]["factor0_V01"]["passed"])
        self.assertTrue(r["checks"]["factor1_V01"]["passed"])

    def test_completeness_boundary(self):
        keys = list(self.rows)
        for k in keys[:32]:
            a, b, _ = self.rows[k]
            self.rows[k] = (a, b, None)
        self.assertTrue(self.result()["checks"]["completeness"]["passed"])
        a, b, _ = self.rows[keys[32]]
        self.rows[keys[32]] = (a, b, None)
        self.assertFalse(self.result()["checks"]["completeness"]["passed"])

    def test_paraphrase_boundary(self):
        for s in range(4):
            self.para[0, s] = None
        self.assertTrue(self.result()["checks"]["paraphrase_12-14"]["passed"])
        self.para[1, 0] = False
        self.assertFalse(self.result()["checks"]["paraphrase_12-14"]["passed"])

    def test_invalid(self):
        self.rows[99, 0, "V01"] = (0, 0, 5)
        with self.assertRaises(ValueError):
            self.result()


if __name__ == "__main__":
    unittest.main()
