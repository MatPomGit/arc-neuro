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


if __name__ == "__main__":
    unittest.main()
