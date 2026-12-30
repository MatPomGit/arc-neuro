"""Controls for the finite-grid and projected gain diagnostics."""
import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"analysis"))
from nonnormality_qualification import grid_bounds, power_diagnostics, run


class NonnormalityTests(unittest.TestCase):
    def test_normal_control(self):
        m=np.diag([.25,.75])
        row=grid_bounds(m,2)
        self.assertAlmostEqual(row["kreiss_lower"],1.)
        self.assertAlmostEqual(power_diagnostics(m)["projected_gain"],1.)
        for eps,radius in row["pseudospectral_radius_lower"].items():
            self.assertLessEqual(radius,.75+float(eps)+1e-10)

    def test_jordan_control(self):
        m=np.array([[.5,4.],[0,.5]])
        r=grid_bounds(m,2)
        p=power_diagnostics(m)
        self.assertGreater(r["kreiss_lower"],1.)
        self.assertGreater(p["projected_gain"],4)
        self.assertLessEqual(r["kreiss_lower"],p["augmented_sup_numerical_upper"]+1e-10)

    def test_replay_and_bounds(self):
        data=run()
        self.assertEqual(data,run())
        self.assertEqual(len(data["rows"]),20)
        self.assertEqual(data["primary_endpoint"],"unchanged")
        for r in data["rows"]:
            self.assertLess(r["spectral_radius"],1.)
            self.assertLess(r["similarity_error"],1e-12)
            self.assertLess(r["svd_gain_error"],1e-12)
            self.assertLess(r["original_gain_error"],1e-12)
            self.assertLessEqual(r["powers"]["projected_gain"],r["powers"]["augmented_gain"]+1e-12)
            self.assertGreaterEqual(r["fine"]["kreiss_lower"]+1e-12,r["coarse"]["kreiss_lower"])
            for eps,radius in r["coarse"]["pseudospectral_radius_lower"].items():
                self.assertGreaterEqual(r["fine"]["pseudospectral_radius_lower"][eps]+1e-12,radius)
            upper=r["powers"]["augmented_sup_numerical_upper"]
            if upper is not None:
                self.assertLessEqual(r["fine"]["kreiss_lower"],upper+1e-12)
