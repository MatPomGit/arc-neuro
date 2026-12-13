"""Deterministic fictional rating fixtures, not independent human coding."""
import unittest
from t02_scoring import prompt_score, quality_score, kappa, icc_a1

# Fictional task: select a transport option meeting cost and time constraints.
# Codes represent supplied labels, not automated interpretation of language.
BANK = (
    ("Both cost and time limits matter.", (1, 1), (2, 2, 2, 2), (2, 2, 0, 1.0), 8),
    ("Keep it within budget.", (1, 0), (2, 1, 1, 0), (2, 1, 1, 0.5), 4),
    ("Choose an option.", (0, 0), (0, 0, 0, 0), (2, 0, 2, 0.0), 0),
    ("[missing fragment]", (1, None), (2, None, 1, 0), (2, None, None, None), None),
    ("[no applicable key]", (), (None, None, None, None), (0, None, None, None), None),
)


class ScoringTests(unittest.TestCase):
    def test_bank(self):
        for text, codes, ratings, expected, q in BANK:
            with self.subTest(text=text):
                self.assertEqual(prompt_score(codes), expected)
                self.assertEqual(quality_score(ratings), q)

    def test_invalid_scores(self):
        for codes in ((True,), (2,), (1.0,), ("1",)):
            with self.assertRaises(ValueError):
                prompt_score(codes)
        for ratings in ((0, 1, 2), (0, 1, 2, 3), (0, 1, None, False)):
            with self.assertRaises(ValueError):
                quality_score(ratings)

    def test_binary_kappa(self):
        r = kappa([(0, 0), (0, 1), (1, 1), (1, 1), (None, 0)])
        self.assertAlmostEqual(r["value"], 0.5)
        self.assertEqual((r["n"], r["missing"], r["agreement"]), (4, 1, 0.75))
        self.assertEqual(r["table"], [[1, 1], [0, 2]])

    def test_perfect_and_opposite(self):
        self.assertEqual(kappa([(0, 0), (1, 1)])["value"], 1)
        self.assertEqual(kappa([(0, 1), (1, 0)])["value"], -1)

    def test_ordinal_linear_weights(self):
        r = kappa([(0, 0), (1, 2), (2, 2)], ordinal=True)
        self.assertAlmostEqual(r["value"], 2/3)

    def test_kappa_degenerate(self):
        self.assertIsNone(kappa([(0, 0)]*3)["value"])
        self.assertIsNone(kappa([(None, 1)])["value"])
        self.assertEqual(kappa([])["n"], 0)

    def test_icc_perfect(self):
        self.assertAlmostEqual(icc_a1([(0, 0), (4, 4), (8, 8)])["value"], 1)

    def test_icc_absolute_agreement(self):
        r = icc_a1([(1, 2), (3, 4), (5, 6), (None, 8)])
        self.assertAlmostEqual(r["value"], 8/9)
        self.assertEqual((r["n"], r["missing"]), (3, 1))

    def test_icc_negative(self):
        self.assertAlmostEqual(icc_a1([(1, 5), (3, 3), (5, 1)])["value"], -3)

    def test_icc_degenerate(self):
        self.assertIsNone(icc_a1([(4, 4)]*3)["value"])
        self.assertIsNone(icc_a1([(4, 4), (None, 3)])["value"])

    def test_invalid_pairs(self):
        for func in (kappa, icc_a1):
            for rows in ([(0,)], [(None, True)], [(0, 9)]):
                with self.assertRaises(ValueError):
                    func(rows)


if __name__ == "__main__":
    unittest.main()
