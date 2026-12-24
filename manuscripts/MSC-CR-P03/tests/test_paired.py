import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from paired import paired, stream_seed


class PairedTests(unittest.TestCase):
    def test_streams(self):
        labels = ("graph", "initial", "exposure", "update")
        seeds = [stream_seed(42, label) for label in labels]
        self.assertEqual(len(set(seeds)), 4)
        self.assertEqual(seeds, [stream_seed(42, label) for label in labels])
        self.assertNotEqual(seeds, [stream_seed(43, label) for label in labels])

    def test_replay_and_initial(self):
        for kind in ("ER", "WS", "SBM"):
            for shared in (False, True):
                args = dict(steps=4, shared=shared)
                result = paired(kind, 42, **args)
                self.assertEqual(result, paired(kind, 42, **args))
                x, control, influence = result
                self.assertEqual(control[0], influence[0])
                self.assertEqual(len(control), 5)
                self.assertEqual(len(influence), 5)
                self.assertTrue(all(len(y) == len(x) for y in control + influence))

    def test_null(self):
        for kind in ("ER", "WS", "SBM"):
            for shared in (False, True):
                _, control, influence = paired(kind, 42, steps=4, shared=shared, bs=0)
                self.assertEqual(control, influence)

    def test_no_exposure(self):
        for shared in (False, True):
            args = dict(steps=4, shared=shared, exposure=0)
            self.assertEqual(paired("ER", 42, ba=0, **args),
                             paired("ER", 42, ba=1, **args))

    def test_group_initial(self):
        x, control, influence = paired("SBM", 42, steps=0,
                                       group_initial=(0, 1))
        self.assertEqual(control[0], x)
        self.assertEqual(influence[0], x)

    def test_group_effect_and_null(self):
        args = dict(steps=1, initial=0, exposure=0, bs=0)
        x, control, influence = paired("SBM", 42, bx=1000, **args)
        self.assertEqual(control, influence)
        self.assertTrue(all(y == 1 for y, group in zip(control[1], x) if group == 1))
        _, baseline, _ = paired("SBM", 42, bx=0, **args)
        self.assertNotEqual(control[1], baseline[1])
        self.assertTrue(all(y == z for y, z, group in
                            zip(control[1], baseline[1], x) if group == 0))

    def test_group_defaults(self):
        args = dict(steps=4, initial=.2)
        self.assertEqual(paired("ER", 42, **args),
                         paired("ER", 42, group_initial=(.2, .2), bx=0, **args))

    def test_invalid_group_initial(self):
        for probabilities in ((.5,), (-.1, .5), (.5, 1.1)):
            with self.assertRaises(ValueError):
                paired("SBM", 42, group_initial=probabilities)

    def test_invalid_coefficient_before_any_step(self):
        for name in ("bs", "ba", "bx"):
            for value in (float("nan"), float("inf"), -float("inf")):
                with self.subTest(name=name, value=value), self.assertRaises(ValueError):
                    paired("ER", 42, steps=0, **{name: value})


if __name__ == "__main__":
    unittest.main()
