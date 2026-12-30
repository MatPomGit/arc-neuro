"""Local unit controls for the four E1.2 nominal simulation kernels."""
import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
from cp_pilot import load,rng

class TestCP(unittest.TestCase):
    def test_policy(self):
        m=load(4)
        exog=m.draws(4,0,rng)
        baseline=m.rollout("selection","never",exog)
        self.assertEqual(baseline["uptake"],0)
        for family in m.FAMILIES:
            for policy in m.POLICIES:
                row=m.rollout(family,policy,exog)
                self.assertTrue(np.all((row["states"]>=0)&(row["states"]<=1)))
                if family=="selection":
                    np.testing.assert_array_equal(row["states"],baseline["states"])
                    self.assertEqual(row["probability"],baseline["probability"])
                np.testing.assert_array_equal(row["states"],m.rollout(family,policy,exog)["states"])


if __name__=="__main__":
    unittest.main()
