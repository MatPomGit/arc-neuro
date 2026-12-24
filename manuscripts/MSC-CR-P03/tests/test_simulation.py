"""Deterministic qualification of the diffusion kernel."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from simulation import step


class KernelTests(unittest.TestCase):
    def test_synchronous(self):
        self.assertEqual(step([[1], [0]], [0, 1], [0, 0],
                              [0, 0], [.5, .5], b0=0, bp=0, bs=4),
                         (1, 0))

    def test_isolated(self):
        args = ([[]], [0], [0], [0], [.4])
        self.assertEqual(step(*args, bs=0), step(*args, bs=100))

    def test_zero_influence(self):
        args = ([0, 1], [0, 0], [0, 0], [.3, .7])
        self.assertEqual(step([[1], [0]], *args, bs=0),
                         step([[], []], *args, bs=0))

    def test_no_exposure(self):
        args = ([[1], [0]], [0, 1], [0, 0], [0, 0], [.4, .6])
        self.assertEqual(step(*args, ba=0), step(*args, ba=100))

    def test_label_symmetry(self):
        g = [[1], [0]]
        y = step(g, [0, 1], [0, 0], [0, 0], [.2, .8],
                 b0=-.5, bp=1, bs=2)
        z = step(g, [1, 0], [0, 0], [0, 0], [.8, .2],
                 b0=-.5, bp=1, bs=2)
        self.assertEqual(z, tuple(1-v for v in y))

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            step([[]], [0], [0], [0], [1.0])

    def test_nonfinite_coefficients(self):
        args = ([[]], [0], [0], [0], [.4])
        for name in ("b0", "bx", "bp", "ba", "bs"):
            for value in (float("nan"), float("inf"), -float("inf")):
                with self.subTest(name=name, value=value), self.assertRaises(ValueError):
                    step(*args, **{name: value})

    def test_overflowed_logit(self):
        with self.assertRaisesRegex(ValueError, "Non-finite logit"):
            step([[]], [1], [0], [0], [.4], b0=1e308, bp=1e308)


if __name__ == "__main__":
    unittest.main()
