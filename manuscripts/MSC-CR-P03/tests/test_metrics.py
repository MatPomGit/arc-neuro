import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from metrics import contrasts


class MetricsTests(unittest.TestCase):
    def test_exact_contrasts(self):
        x = (0, 0, 1, 1)
        initial = (0, 0, 0, 0)
        c = (initial, (1, 0, 1, 0))
        i = (initial, (1, 0, 1, 1))
        self.assertEqual(contrasts(x, c, i), {
            "final_adoption": .25,
            "adoption_trajectory": (0, .25),
            "final_group_gap": .5,
        })

    def test_null_and_reverse(self):
        x = (0, 1)
        c = ((0, 0), (0, 1))
        i = ((0, 0), (1, 1))
        self.assertEqual(contrasts(x, c, c)["adoption_trajectory"], (0, 0))
        a, b = contrasts(x, c, i), contrasts(x, i, c)
        for key in ("final_adoption", "final_group_gap"):
            self.assertEqual(a[key], -b[key])
        self.assertEqual(a["adoption_trajectory"],
                         tuple(-v for v in b["adoption_trajectory"]))

    def test_invalid(self):
        y = ((0, 0),)
        for x, c, i in (
            ((0, 0), y, y),
            ((0, 1), (), ()),
            ((0, 1), y, y+y),
            ((0, 1), y, ((1, 0),)),
            ((0, 1), y, ((0, 2),)),
            ((0, 1), y, ((0,),)),
        ):
            with self.assertRaises(ValueError):
                contrasts(x, c, i)


if __name__ == "__main__":
    unittest.main()
