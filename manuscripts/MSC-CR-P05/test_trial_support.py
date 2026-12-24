import itertools
from fractions import Fraction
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

    def test_concordant_choice_cannot_change(self):
        for b in (0, 1):
            with self.assertRaisesRegex(ValueError, "Concordant binary choice"):
                summarize([("g", "p", "i", b, b, 1-b)], ["g"], ["i"])

    def test_binary_transition_identities(self):
        # Exhaustive probability-weighted enumeration of admissible choices.
        for b, c, e in itertools.product((Fraction(0), Fraction(1, 2), Fraction(1)), repeat=3):
            u = g = Fraction(0)
            for initial, advice in itertools.product((0, 1), repeat=2):
                mass = (b if initial else 1-b) / 2
                chance = c if (initial, advice) == (0, 1) else e
                finals = ((initial, 1),) if initial == advice else (
                    (initial, 1-chance), (advice, chance))
                for final, p in finals:
                    u += mass*p*(final != initial)
                    g += mass*p*(final-initial)
            self.assertEqual(u, ((1-b)*c+b*e)/2)
            self.assertEqual(g, ((1-b)*c-b*e)/2)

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

    def test_missing_outcome_bounds(self):
        rows = [("g", "p1", "i", 0, 1, 1),
                ("g", "p2", "i", 0, 1, 0),
                ("g", "p3", "i", 0, 1, None),
                ("g", "p4", "i", 1, 1, None)]
        cells, supported = summarize(rows, ["g"], ["i"])
        self.assertAlmostEqual(cells["g", 1]["missing_lower"], 1/3)
        self.assertAlmostEqual(cells["g", 1]["missing_upper"], 2/3)
        self.assertIsNone(cells["g", 0]["missing_lower"])
        self.assertFalse(supported)

    def test_all_missing_is_not_support(self):
        cells, supported = summarize([("g", "p", "i", 0, 1, None)], ["g"], ["i"])
        self.assertIsNone(cells["g", 1]["proportion"])
        self.assertEqual((cells["g", 1]["missing_lower"],
                          cells["g", 1]["missing_upper"]), (0, 1))
        self.assertFalse(supported)

    def test_bounds_equal_enumeration(self):
        for d in range(5):
            for n in range(d + 1):
                for m in range(5):
                    rows = [("g", str(i), "i", 0, 1, f)
                            for i, f in enumerate([1]*n + [0]*(d-n) + [None]*m)]
                    c = summarize(rows, ["g"], ["i"])[0]["g", 1]
                    if not d + m:
                        self.assertIsNone(c["missing_lower"])
                        self.assertIsNone(c["missing_upper"])
                        continue
                    completions = [(n + sum(z))/(d+m)
                                   for z in itertools.product((0, 1), repeat=m)]
                    self.assertEqual(c["missing_lower"], min(completions))
                    self.assertEqual(c["missing_upper"], max(completions))


if __name__ == "__main__":
    unittest.main()
