import unittest
from t02 import CELLS, ITEMS, estimate, schedule


def fixture():
    return [(b, s, item, a, f, 3 + a + f + (b+1)*a*f)
            for b in range(3) for s, row in enumerate(schedule(909, b))
            for item, a, f in row]


class TestT02(unittest.TestCase):
    def test_schedule(self):
        rows = schedule(909, 1)
        self.assertEqual(rows, schedule(909, 1))
        for row in rows:
            self.assertEqual({x[0] for x in row}, set(ITEMS))
            self.assertTrue(all(sum(x[1:] == c for x in row) == 2 for c in CELLS))
        for item in ITEMS:
            self.assertEqual({x[1:] for row in rows for x in row if x[0] == item}, set(CELLS))

    def test_known_interaction(self):
        out = estimate(fixture())
        self.assertAlmostEqual(out['estimate'], .2)
        self.assertAlmostEqual(out['se'], .1 / 3**.5)
        self.assertLess(out['ci'][0], .2)
        self.assertGreater(out['ci'][1], .2)
        self.assertAlmostEqual(estimate(list(reversed(fixture())))['estimate'], .2)

    def test_missing(self):
        rows = fixture()
        rows[0] = (*rows[0][:-1], None)
        out = estimate(rows)
        self.assertEqual(out['excluded_blocks'], 1)
        self.assertAlmostEqual(out['estimate'], .25)

    def test_invalid(self):
        rows = fixture()
        for bad in (rows + [rows[0]], [(*rows[0][:-1], 11)] + rows[1:], rows[:32]):
            with self.assertRaises(ValueError):
                estimate(bad)

    def test_zero_variance(self):
        out = estimate([(*r[:-1], 5) for r in fixture()])
        self.assertEqual(out['ci'], (0., 0.))


if __name__ == '__main__':
    unittest.main()
