"""Fictional paired ratings only; no human agreement or coverage evidence."""
import random
import unittest
from t02_bootstrap import cluster_ci, _percentile
from t02_scoring import kappa


class BootstrapTests(unittest.TestCase):
    def test_perfect_all_metrics(self):
        groups = {"a": [(0, 0), (1, 1)], "b": [(0, 0), (1, 1)]}
        for metric in ("binary", "ordinal", "icc"):
            result = cluster_ci(groups, metric)
            self.assertEqual(result["ci95"], (1, 1))
            self.assertEqual(result["valid"], 2000)

    def test_reproducibility_and_whole_clusters(self):
        groups = {"a": [(0, 0), (1, 1), (None, 0)], "b": [(0, 1), (1, 0)]}
        result = cluster_ci(groups, "binary")
        self.assertEqual(result, cluster_ci(dict(reversed(list(groups.items()))), "binary"))
        rng = random.Random(808)
        expected = []
        a, b = groups.values()
        for _ in range(2000):
            rows = (a if rng.randrange(2) == 0 else b) + (a if rng.randrange(2) == 0 else b)
            expected.append(kappa(rows)["value"])
        self.assertEqual(set(expected), {-1.0, 0.0, 1.0})
        self.assertEqual(result["ci95"], (-1, 1))
        self.assertEqual((result["pairs"], result["missing_pairs"]), (4, 1))
        self.assertEqual(result["valid"], 2000)

    def test_degenerate_draws(self):
        groups = {"a": [(0, 0)], "b": [(1, 1)]}
        result = cluster_ci(groups, "binary")
        rng = random.Random(808)
        valid = sum(rng.randrange(2) != rng.randrange(2) for _ in range(2000))
        self.assertEqual(result["valid"], valid)
        self.assertEqual(result["undefined"], 2000 - valid)
        self.assertEqual(result["status"], "too_many_undefined")
        self.assertIsNone(result["ci95"])
        self.assertEqual(result["estimate"], 1)

    def test_rare_undefined_draws(self):
        groups = {str(i): [(0, 0), (1, 1)] for i in range(2)}
        groups["z"] = [(0, 0)]
        result = cluster_ci(groups, "binary")
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["ci95"], (1, 1))
        self.assertEqual(result["valid"] + result["undefined"], 2000)
        self.assertGreater(result["undefined"], 0)
        self.assertLessEqual(result["undefined"], 100)

    def test_no_point_and_single_informative_cluster(self):
        for groups in ({}, {"a": [(None, 0)], "b": [(0, 0)]}):
            result = cluster_ci(groups, "binary")
            self.assertEqual(result["status"], "undefined_point")
            self.assertIsNone(result["ci95"])
        result = cluster_ci({"a": [(0, 0), (1, 1)], "b": [(None, 0)]}, "binary")
        self.assertEqual(result["status"], "insufficient_clusters")
        self.assertIsNone(result["ci95"])

    def test_percentile_interpolation(self):
        self.assertAlmostEqual(_percentile([0, 1, 2, 3, 4], .025), .1)
        self.assertAlmostEqual(_percentile([0, 1, 2, 3, 4], .975), 3.9)

    def test_invalid_inputs(self):
        for groups in ({"a": []}, {"a": [(0, 2)]}, {"": [(0, 1)]}):
            with self.assertRaises(ValueError):
                cluster_ci(groups, "binary")
        with self.assertRaises(ValueError):
            cluster_ci({}, "wrong")
        with self.assertRaises(ValueError):
            cluster_ci({}, "binary", repetitions=0)


if __name__ == "__main__":
    unittest.main()
