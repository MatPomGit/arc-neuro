import unittest
import numpy as np

class ExcludedCounts(unittest.TestCase):
    def test_counts(self):
        n = 6
        train_people = np.array([0, 1, 2])
        g = np.repeat(np.arange(n), 2)
        for eligible, expected in [([0, 1, 4, 6, 10], (1, 1)), (list(range(12)), (0, 0)), ([], (3, 3))]:
            with self.subTest(eligible=eligible):
                mask = np.isin(np.arange(len(g)), eligible)
                tr = np.flatnonzero(mask & np.isin(g, train_people))
                te = np.flatnonzero(mask & ~np.isin(g, train_people))
                d = np.zeros(len(np.unique(g[te])))
                actual = (n-len(train_people)-len(d), len(train_people)-len(np.unique(g[tr])))
                self.assertEqual(actual, expected)

if __name__ == '__main__':
    unittest.main()
