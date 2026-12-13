"""Deterministic design checks; no participant data or effect estimates."""
from collections import Counter
from itertools import permutations, product
import unittest


class EstimandTests(unittest.TestCase):
    def test_binary_truth_table(self):
        eligible = Counter()
        for key, initial, advice, final in product((0, 1), repeat=4):
            c = int(advice == key)
            b = int(initial == key)
            d = int(initial != advice)
            y = int(final == advice) if d else None
            self.assertEqual(d, int(b != c))
            if d:
                eligible[c, y] += 1
                self.assertEqual(int(final == key), c * y + (1-c) * (1-y))
            else:
                self.assertIsNone(y)
        self.assertEqual(eligible, Counter({(0, 0): 2, (0, 1): 2,
                                           (1, 0): 2, (1, 1): 2}))

    def test_allocation_balance(self):
        media = range(3)
        cells = Counter()
        per_period = Counter()
        for order, rotation, flip in product(permutations(media), media, range(2)):
            counts = Counter()
            for period, medium in enumerate(order):
                per_period[period, medium] += 1
                group = (medium + rotation) % 3
                for item in range(12):
                    c = (item + flip) % 2
                    cells[group, item, medium, c, period] += 1
                    counts[medium, c] += 1
            self.assertEqual(counts, Counter({(m, c): 6 for m in media for c in range(2)}))
        self.assertEqual(len(cells), 36 * 3 * 2 * 3)
        self.assertEqual(set(cells.values()), {2})
        self.assertEqual(set(per_period.values()), {12})

    def test_probability_scale(self):
        for a, b in product((0, .25, .5, .75, 1), repeat=2):
            balanced = (a + 1 - b) / 2
            self.assertAlmostEqual(2 * balanced - 1, a - b)
            self.assertTrue(-1 <= a - b <= 1)
        self.assertEqual((1-0)-(0-1), 2)


if __name__ == "__main__":
    unittest.main()
