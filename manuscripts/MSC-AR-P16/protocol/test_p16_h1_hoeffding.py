import json
from pathlib import Path
import unittest

import numpy as np

from p16_h1_hoeffding import reject_hoeffding, run


class HoeffdingTests(unittest.TestCase):
    def test_tail_bound_and_direction(self):
        d = np.array([-2., 0., 1., 2.])
        np.testing.assert_array_equal(reject_hoeffding(d, 200, 200), [False, False, False, True])
        for alpha in (.01, .05, .1):
            bound = np.exp(-2 * np.maximum(d, 0)**2 / (100*(1/176+1/198)))
            np.testing.assert_array_equal(reject_hoeffding(d, 176, 198, alpha), bound <= alpha)

    def test_invalid_args(self):
        for args in ((1,0,10), (1,10,0), (1,10,10,1)):
            with self.assertRaises(ValueError):
                reject_hoeffding(*args)

    def test_replay(self):
        expected = json.loads(Path(__file__).with_name('p16_h1_hoeffding.json').read_text(encoding='utf-8'))
        actual = run()
        for key in ('boundary','paired','score_bounds','alpha'):
            self.assertEqual(actual[key], expected[key])
        self.assertEqual(len(actual['boundary']),25)
        self.assertLessEqual(actual['paired']['joint_hoeffding_fisher'], actual['paired']['h1_hoeffding'])


if __name__ == '__main__':
    unittest.main()
