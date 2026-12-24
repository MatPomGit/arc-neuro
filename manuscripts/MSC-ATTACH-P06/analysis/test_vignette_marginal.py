import copy
import unittest

import numpy as np

from vignette_synthetic import THRESHOLDS, generate, means
from vignette_marginal import (
    ONE, TWO, block_log_scores, encode, fit_dif, fit_grid,
    log_category_probs, quadrature,
)


class MarginalTests(unittest.TestCase):
    def test_quadrature_moments(self):
        for rho in ONE + TWO:
            u, a, lw = quadrature(rho, 11)
            w = np.exp(lw)
            self.assertAlmostEqual(w.sum(), 1)
            for x in (u, a):
                self.assertAlmostEqual((w * x).sum(), 0)
                self.assertAlmostEqual((w * x * x).sum(), 1)
            self.assertAlmostEqual((w * u * a).sum(), rho)

    def test_log_category_probs(self):
        for shift in (-0.5, 0.0, 0.5):
            p = np.exp(log_category_probs(np.array([-80.0, 0.0, 80.0]), shift))
            self.assertTrue(np.all(p > 0))
            np.testing.assert_allclose(p.sum(axis=0), 1.0, atol=1e-14)
            # At location=0 the cumulative probabilities equal the generator CDF.
            cdf = 1 / (1 + np.exp(-(np.array(THRESHOLDS) + shift)))
            np.testing.assert_allclose(p[:, 1].cumsum()[:-1], cdf)

    def test_location_contrasts(self):
        for context in (0, 1):
            c, a = means((context, 0, 0), "rho80")
            cs, aas = means((context, 1, 0), "rho80")
            cf, af = means((context, 0, 1), "rho80")
            self.assertAlmostEqual((cs - c) - (aas - a), 0.4)
            self.assertAlmostEqual((af - a) - (cf - c), 0.4)

    def test_missing_and_single_observation(self):
        data = generate(4, 17, "rho50")
        for p in data["people"]:
            for row in p["rows"]:
                row["responses"] = [None] * 6
        data["people"][0]["rows"][0]["responses"][0] = 4
        x, counts, _ = encode(data)
        self.assertEqual(list(counts), [1, 0, 0, 0])
        score1 = block_log_scores(x, "rho50", -1.0, 31)
        score2 = block_log_scores(x, "rho50", 0.8, 31)
        np.testing.assert_allclose(score1, score2, atol=1e-12)
        np.testing.assert_allclose(score1[1:], 0, atol=1e-12)
        with self.assertRaises(ValueError):
            fit_grid(data, 11)

    def test_whole_block_not_product_of_item_marginals(self):
        data = generate(4, 17, "rho50")
        for p in data["people"]:
            for row in p["rows"]:
                row["responses"] = [None] * 6
        row = data["people"][0]["rows"][0]
        row["responses"][:2] = [7, 7]
        x, _, _ = encode(data)
        joint = block_log_scores(x, "rho50", 0.5, 31)[0]
        row["responses"][1] = None
        x, _, _ = encode(data)
        first = block_log_scores(x, "rho50", 0.5, 31)[0]
        row["responses"][:2] = [None, 7]
        x, _, _ = encode(data)
        second = block_log_scores(x, "rho50", 0.5, 31)[0]
        self.assertGreater(joint, first + second)

    def test_split_isolation(self):
        data = generate(12, 19, "rho80", 0.5)
        altered = copy.deepcopy(data)
        for p in altered["people"]:
            if p["split"] == "test":
                for row in p["rows"]:
                    row["responses"] = [1] * 6
        first, second = fit_grid(data, 11), fit_grid(altered, 11)
        self.assertEqual((first["one_rho"], first["two_rho"]),
                         (second["one_rho"], second["two_rho"]))
        self.assertNotEqual(first["delta"], second["delta"])
        self.assertEqual(fit_dif(data, 11)["selected_shift"],
                         fit_dif(altered, 11)["selected_shift"])

    def test_dif_does_not_change_other_items(self):
        a = generate(20, 33, "rho80")
        b = generate(20, 33, "rho80", 0.5)
        changed = 0
        for p, q in zip(a["people"], b["people"]):
            self.assertEqual((p["person"], p["split"]), (q["person"], q["split"]))
            for r, s in zip(p["rows"], q["rows"]):
                self.assertEqual(r["vignette"], s["vignette"])
                self.assertEqual(r["responses"][1:], s["responses"][1:])
                if r["vignette"][0] == 1:
                    self.assertLessEqual(s["responses"][0], r["responses"][0])
                    changed += r["responses"][0] != s["responses"][0]
                else:
                    self.assertEqual(r["responses"], s["responses"])
        self.assertGreater(changed, 0)

    def test_reject_invalid(self):
        data = generate(4, 19, "one")
        data["people"][0]["rows"][0]["responses"][0] = 0
        with self.assertRaises(ValueError):
            encode(data)
        data = generate(4, 19, "one")
        data["synthetic"] = False
        with self.assertRaises(ValueError):
            encode(data)


if __name__ == "__main__":
    unittest.main()
