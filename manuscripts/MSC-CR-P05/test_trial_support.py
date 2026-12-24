import unittest
from trial_support import summarize


class SupportTests(unittest.TestCase):
    def test_cells(self):
        rows = [
            ("g", "p1", "i", 0, 1, 1),
            ("g", "p2", "i", 0, 1, 0),
            ("g", "p3", "i", 0, 1, None),
            ("g", "p4", "i", 1, 0, 0),
            ("g", "p5", "i", 1, 1, 1),
            ("g", "p6", "i", 0, 0, 0),
        ]
        cells, supported = summarize(rows, ["g"], ["i"])
        self.assertTrue(supported)
        c = cells["g", 1]
        self.assertEqual((c["numerator"], c["denominator"], c["missing"], c["persons"]), (1, 2, 1, 2))
        self.assertEqual(c["proportion"], .5)
        self.assertEqual(cells["g", 0]["proportion"], 1)
        # Initial correctness includes concordant trials and missing final outcomes.
        self.assertEqual((c["baseline_numerator"], c["baseline_denominator"]), (1, 4))
        self.assertEqual(c["baseline_proportion"], .25)
        self.assertEqual(cells["g", 0]["baseline_proportion"], .5)
        self.assertEqual(sum(c["baseline_numerator"] for c in cells.values()), 2)
        self.assertEqual(sum(c["baseline_denominator"] for c in cells.values()), 6)

    def test_empty(self):
        cells, supported = summarize([], ["g"], ["i"])
        self.assertFalse(supported)
        self.assertIsNone(cells["g", 0]["proportion"])
        self.assertIsNone(cells["g", 0]["baseline_proportion"])

    def test_incomplete_bank(self):
        _, supported = summarize([("g", "p", "i", 0, 1, 1),
                                  ("g", "q", "i", 1, 0, 1)], ["g"], ["i", "j"])
        self.assertFalse(supported)

    def test_duplicate(self):
        row = ("g", "p", "i", 0, 1, 1)
        with self.assertRaises(ValueError):
            summarize([row, row], ["g"], ["i"])

    def test_inconsistent_participant_groups_even_outside_support(self):
        rows = [("g1", "p", "i", 0, 0, 0), ("g2", "p", "j", 1, 0, None)]
        with self.assertRaisesRegex(ValueError, "inconsistent groups"):
            summarize(rows, ["g1", "g2"], ["i", "j"])

    def test_consistent_group_multiple_items(self):
        rows = [("g", "p", "i", 0, 1, 1), ("g", "p", "j", 1, 0, None)]
        cells, _ = summarize(rows, ["g"], ["i", "j"])
        self.assertEqual(cells["g", 0]["persons"], 0)
        self.assertEqual(cells["g", 0]["baseline_proportion"], 1)


if __name__ == "__main__":
    unittest.main()
