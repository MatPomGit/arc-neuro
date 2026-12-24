"""Prospective D07 completeness check; no empirical data or inference."""
import math
import unittest


def complete_h1(q1, q2, evidence, style):
    """Q ratings are ordered triples; missing or invalid values fail closed."""
    return (
        all(isinstance(q, (tuple, list)) and len(q) == 3
            and all(type(v) is int and 0 <= v <= 2 for v in q)
            for q in (q1, q2))
        and all(type(v) in (int, float) and math.isfinite(v)
                for v in (evidence, style))
    )


class CompletenessQA(unittest.TestCase):
    def test_complete(self):
        self.assertTrue(complete_h1([0, 1, 2], [2, 1, 0], 0.0, -0.1))

    def test_incomplete(self):
        for q in (None, [], [0, 1, None], [0, 1, True], [0, 1, 3]):
            self.assertFalse(complete_h1(q, [0, 1, 2], 0, 0))
            self.assertFalse(complete_h1([0, 1, 2], q, 0, 0))

    def test_invalid_predictions(self):
        for p in (None, float("nan"), float("inf"), -float("inf"), True, "0"):
            self.assertFalse(complete_h1([0, 1, 2], [0, 1, 2], p, 0))
            self.assertFalse(complete_h1([0, 1, 2], [0, 1, 2], 0, p))


if __name__ == "__main__":
    unittest.main()
