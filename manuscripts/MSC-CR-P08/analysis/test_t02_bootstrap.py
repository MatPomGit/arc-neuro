"""Fictional paired ratings only; no human agreement or coverage evidence."""
import random
import unittest
from unittest.mock import patch
from t02_bootstrap import cluster_ci, school_cluster_ci, _percentile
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

    def test_nonperfect_ordinal_and_icc(self):
        # The four equally likely draws AA, AB, BA, BB have hand-derived
        # ordinal kappa 1, 0, 0, -1 and ICC(A,1) 1, 0, 0, -2.
        groups = {"a": [(0, 0), (2, 2)], "b": [(0, 2), (2, 0)]}
        for metric, lower in (("ordinal", -1), ("icc", -2)):
            with self.subTest(metric=metric):
                with patch("t02_bootstrap.random.Random") as rng:
                    rng.return_value.randrange.side_effect = [0, 0, 0, 1, 1, 0, 1, 1] * 25
                    result = cluster_ci(groups, metric, repetitions=100)
                self.assertAlmostEqual(result["estimate"], 0)
                self.assertEqual(result["valid"], 100)
                self.assertEqual(result["status"], "ok")
                self.assertAlmostEqual(result["ci95"][0], lower)
                self.assertAlmostEqual(result["ci95"][1], 1)

    def test_exact_valid_draw_boundary(self):
        # Homogeneous AA has undefined agreement; AB has perfect agreement.
        groups = {"a": [(0, 0)], "b": [(2, 2)]}
        for metric in ("ordinal", "icc"):
            for valid in (19, 18):
                with self.subTest(metric=metric, valid=valid):
                    draws = [0, 1] * valid + [0, 0] * (20 - valid)
                    with patch("t02_bootstrap.random.Random") as rng:
                        rng.return_value.randrange.side_effect = draws
                        result = cluster_ci(groups, metric, repetitions=20)
                    self.assertAlmostEqual(result["estimate"], 1)
                    self.assertEqual(result["valid"], valid)
                    self.assertEqual(result["undefined"], 20 - valid)
                    if valid == 19:
                        self.assertEqual(result["status"], "ok")
                        self.assertEqual(result["ci95"], (1, 1))
                    else:
                        self.assertEqual(result["status"], "too_many_undefined")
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


class SchoolBootstrapTests(unittest.TestCase):
    def test_school_resampling_and_floor(self):
        schools = {str(i): {"student-" + str(i): [(0, 0), (1, 1)],
                            "missing-" + str(i): [(None, 0)]}
                   for i in range(20)}
        result = school_cluster_ci(schools, "binary", repetitions=100)
        self.assertEqual(result["ci95"], (1, 1))
        self.assertEqual(result["schools"], 20)
        self.assertEqual(result["students"], 40)
        self.assertEqual(result["missing_pairs"], 20)
        schools.pop("19")
        result = school_cluster_ci(schools, "binary", repetitions=100)
        self.assertEqual(result["status"], "insufficient_schools")
        self.assertIsNone(result["ci95"])

    def test_whole_school_draws(self):
        schools = {"a": {"s1": [(0, 0)], "s2": [(1, 1)]},
                   "b": {"s3": [(0, 1), (1, 0)]}}
        with patch("t02_bootstrap.random.Random") as rng:
            rng.return_value.randrange.side_effect = [0, 0, 0, 1, 1, 0, 1, 1]
            result = school_cluster_ci(schools, "binary", repetitions=4)
        self.assertEqual(result["valid"], 4)
        self.assertEqual(result["estimate"], 0)
        self.assertEqual(result["status"], "insufficient_schools")

    def test_duplicate_student_rejected(self):
        with self.assertRaises(ValueError):
            school_cluster_ci({"a": {"s": [(0, 0)]},
                               "b": {"s": [(1, 1)]}}, "binary")


if __name__ == "__main__":
    unittest.main()
