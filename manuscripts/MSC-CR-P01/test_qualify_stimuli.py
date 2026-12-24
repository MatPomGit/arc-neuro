import unittest
from qualify_stimuli import summarize, contrasts


class SyntheticTests(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(diagnosticity=d, rhetoric=r,
                          persuasion=3+r+d*r, clarity=5)
                     for d in (0, 1) for r in (0, 1)]

    def test_known_contrasts(self):
        out = summarize(self.rows)
        self.assertEqual(out["persuasion"]["rhetoric"], 1.5)
        self.assertEqual(out["persuasion"]["diagnosticity"], 0.5)
        self.assertEqual(out["persuasion"]["interaction"], 1)
        self.assertEqual(out["clarity"]["rhetoric"], 0)
        self.assertEqual(out["qualification"], "NOT_EVALUATED")

    def test_unequal_counts(self):
        self.assertEqual(contrasts(self.rows, "persuasion")["rhetoric"],
                         contrasts(self.rows + [self.rows[0]]*10, "persuasion")["rhetoric"])

    def test_missing_cell(self):
        with self.assertRaises(ValueError):
            summarize(self.rows[:-1])

    def test_invalid_rating(self):
        self.rows[0]["clarity"] = 8
        with self.assertRaises(ValueError):
            summarize(self.rows)


if __name__ == "__main__":
    unittest.main()
