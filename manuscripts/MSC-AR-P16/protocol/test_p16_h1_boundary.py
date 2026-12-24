import json
from pathlib import Path
import unittest

import numpy as np
from scipy.stats import ttest_ind_from_stats

from p16_h1_boundary import boundary, moments, reject_welch


class H1BoundaryTests(unittest.TestCase):
    def test_moments_and_reference_welch(self):
        r = np.array([[10, 4, 2], [2, 4, 10]])
        w = np.array([[2, 4, 10], [10, 4, 2]])
        nr, mr, vr = moments(r)
        nw, mw, vw = moments(w)
        expected = ttest_ind_from_stats(mw, np.sqrt(vw), nw, mr, np.sqrt(vr), nr,
                                        equal_var=False, alternative='greater').pvalue <= .05
        actual, unavailable = reject_welch(r, w)
        np.testing.assert_array_equal(actual, expected)
        np.testing.assert_array_equal(actual, [True, False])
        self.assertFalse(unavailable.any())

    def test_degenerate_distributions(self):
        r = np.array([[3, 0, 0], [3, 0, 0]])
        w = np.array([[3, 0, 0], [0, 0, 3]])
        reject, unavailable = reject_welch(r, w)
        self.assertFalse(reject.any())
        self.assertTrue(unavailable.all())

    def test_invalid_boundary(self):
        for pr, pw in ((np.array([.1, .2, .7]), np.array([.7, .2, .1])),
                       (np.array([.1, .2, .3]), np.array([.1, .2, .3]))):
            with self.assertRaises(ValueError):
                boundary(10, 10, pr, pw, 10, 1)

    def test_committed_checkpoint_and_replay(self):
        data = json.loads(Path(__file__).with_name('p16_h1_boundary.json').read_text(encoding='utf-8'))
        rows = data['rows']
        self.assertEqual(len(rows), 25)
        self.assertEqual(len({(v['scenario'], v['n_r'], v['n_w']) for v in rows}), 25)
        self.assertEqual(sum(v['reps'] for v in rows), 2_500_000)
        for v in rows:
            self.assertAlmostEqual(v['mean_r'], v['mean_w'])
            self.assertEqual(v['rejection'], v['rejected'] / v['reps'])
            self.assertLessEqual(v['rejected'] + v['unavailable'], v['reps'])
        v = max(rows, key=lambda x: x['rejection'])
        replay = boundary(v['n_r'], v['n_w'], np.array(v['p_r']), np.array(v['p_w']), v['reps'], v['seed'])
        self.assertEqual(replay['rejected'], v['rejected'])
        self.assertEqual(replay['unavailable'], v['unavailable'])


if __name__ == '__main__':
    unittest.main()
