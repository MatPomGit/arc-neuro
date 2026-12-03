"""Synthetic checks of candidate T1 timing rules; not hardware validation."""
import unittest
from itertools import product


def eligible(start, end, last, available, u, *, t0=0, valid=True):
    """Integer milliseconds on reference clock; u is a supplied bound."""
    vals = (start, end, last, available, u, t0)
    if any(type(x) is not int for x in vals) or u < 0 or valid is not True:
        return False
    return (start <= last < end <= available and start-u >= t0
            and max(end, last, available)+u < t0+5000)


class TimingTests(unittest.TestCase):
    def test_nominal(self):
        self.assertTrue(eligible(100, 4700, 4699, 4800, 100))

    def test_cutoff(self):
        self.assertFalse(eligible(100, 4900, 4899, 4900, 100))
        self.assertTrue(eligible(100, 4899, 4898, 4899, 100))

    def test_start(self):
        self.assertFalse(eligible(99, 4700, 4699, 4800, 100))
        self.assertTrue(eligible(100, 4700, 4699, 4800, 100))

    def test_latency(self):
        self.assertFalse(eligible(100, 4700, 4699, 5000, 0))
        self.assertFalse(eligible(100, 4700, 4699, 4950, 50))

    def test_invalid_segment(self):
        for flag in (False, None, 1, "false", "unknown"):
            self.assertFalse(eligible(100, 4700, 4699, 4800, 100, valid=flag))

    def test_bad_inputs(self):
        for args in [(100,4700,4700,4800,100), (100,4700,4699,4600,100),
                     (100,4700,4699,4800,-1), (100,4700,4699,None,100),
                     (100,4700,4699,float('nan'),100)]:
            self.assertFalse(eligible(*args))

    def test_shifted_origin(self):
        self.assertTrue(eligible(10100,14700,14699,14800,100,t0=10000))

    def test_adversarial_bounds(self):
        for start, available, u in product((0,50,100,101), (4800,4899,4900,4999,5000), (0,50,100)):
            if eligible(start, 4700, 4699, available, u):
                for ds, da in product((-u,0,u),repeat=2):
                    self.assertGreaterEqual(start+ds,0)
                    self.assertLess(available+da,5000)


if __name__ == '__main__':
    unittest.main()
