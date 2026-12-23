import unittest
from statistics import NormalDist
from analysis_sdt_scale import integrated, marginal, rows

class ScaleTests(unittest.TestCase):
    def test_grid_quadrature(self):
        for row in rows():
            a,d,v=row["a"],1+row["delta_d"],row["v"]
            h,acc=marginal(a,d,v)
            self.assertAlmostEqual(h,integrated(a+d/2,v),places=10)
            self.assertAlmostEqual(acc,integrated(d/2-a,v),places=10)
            self.assertAlmostEqual(NormalDist().inv_cdf(h)+NormalDist().inv_cdf(acc),
                                   d/(1+v)**.5,places=10)

    def test_counterexample(self):
        h0,a0=marginal(0,1,0)
        h,a=marginal(.4,1.2,0)
        self.assertGreater(h,h0)
        self.assertLess(a-a0,-.05)

if __name__=="__main__":
    unittest.main()
