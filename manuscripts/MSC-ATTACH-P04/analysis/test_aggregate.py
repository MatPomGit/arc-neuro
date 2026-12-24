import unittest

from aggregate import summarize


class DirectionalRejectionTests(unittest.TestCase):
    def test_negative_interval_not_positive_rejection(self):
        records = [(0.2, 0.1, 0.3), (-0.2, -0.3, -0.1), (0, -0.1, 0.1)]
        result = summarize(records)
        self.assertAlmostEqual(result[5], 1 / 3)
        self.assertAlmostEqual(result[6], 2 / 3)

    def test_zero_endpoint_excluded_from_both_counts(self):
        result = summarize([(0.1, 0, 0.2), (-0.1, -0.2, 0)])
        self.assertEqual(result[5:7], (0, 0))


if __name__ == "__main__":
    unittest.main()
