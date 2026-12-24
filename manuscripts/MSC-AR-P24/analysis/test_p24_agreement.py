import unittest

from p24_agreement import agreement, cluster_bootstrap


class AgreementTests(unittest.TestCase):
    def test_exact_contingency(self):
        rows = [(0, 0)] * 4 + [(0, 1)] + [(1, 0)] + [(1, 1)] * 4
        result = agreement(rows)
        self.assertEqual(result["counts"], [4, 1, 1, 4])
        self.assertAlmostEqual(result["observed"], .8)
        self.assertAlmostEqual(result["kappa"], .6)

    def test_negative_kappa_and_symmetry(self):
        self.assertEqual(agreement([(0, 1), (1, 0)])["kappa"], -1)
        rows = [(0, 0), (0, 1), (1, 1), (1, 1)]
        self.assertEqual(agreement(rows)["kappa"], agreement((b, a) for a, b in rows)["kappa"])

    def test_missing_and_constant_codes(self):
        result = agreement([(0, 0), (1, 1), (None, 0), (1, None)])
        self.assertEqual((result["paired"], result["missing"], result["kappa"]), (2, 2, 1))
        self.assertIsNone(agreement([(0, 0), (0, 1)])["kappa"])
        self.assertIsNone(agreement([(None, 1)])["kappa"])
        self.assertIsNone(agreement([])["kappa"])

    def test_cluster_degeneracy_and_reproducibility(self):
        # Each person has only one class. When the same person is selected twice
        # the replicate is unestimable; mixed draws are perfect agreement.
        rows = [("a", 0, 0)] * 3 + [("b", 1, 1)] * 2
        first = cluster_bootstrap(rows, reps=200, seed=9)
        self.assertEqual(first, cluster_bootstrap(reversed(rows), reps=200, seed=9))
        self.assertEqual(first["persons"], 2)
        self.assertEqual(first["estimable"] + first["unestimable"], 200)
        self.assertGreater(first["estimable"], 0)
        self.assertGreater(first["unestimable"], 0)
        self.assertEqual(first["conditional_percentiles"], [1, 1])

    def test_single_person_not_qualified(self):
        result = cluster_bootstrap([("a", 0, 0), ("a", 1, 1)], reps=3)
        self.assertEqual(result["point"]["kappa"], 1)
        self.assertEqual(result["estimable"], 0)
        self.assertIsNone(result["conditional_percentiles"])

    def test_invalid_inputs(self):
        for rows in ([(True, 1)], [(1, 2)], [(None, "0")]):
            with self.assertRaises(ValueError):
                agreement(rows)
        with self.assertRaises(ValueError):
            cluster_bootstrap([("", 0, 1)])
        with self.assertRaises(ValueError):
            cluster_bootstrap([], reps=0)


if __name__ == "__main__":
    unittest.main()
