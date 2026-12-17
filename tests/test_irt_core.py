import unittest
import random
from scripts.irt.core import probability, information, posterior, estimate, select, simulate

class IRTTests(unittest.TestCase):
    def test_probability(self):
        self.assertEqual(probability(0,1,0),.5)
        self.assertGreater(probability(1,1,0),.5)
        self.assertEqual(information(0,(1,0)),.25)
    def test_posterior(self):
        grid=[-1,0,1]
        w=posterior(grid,[(1,0)],{0:1})
        self.assertAlmostEqual(sum(w),1)
        self.assertGreater(estimate(grid,w),0)
    def test_selection(self):
        self.assertEqual(select([(1,0),(1,3)],{},0),0)
        self.assertIsNone(select([(1,0)],{0:1},0))
    def test_replay(self):
        bank=[(1,i/2) for i in range(-4,5)]
        self.assertEqual(simulate(0,bank,5,42),simulate(0,bank,5,42))
        self.assertEqual(len(simulate(0,bank,5,42,False)[1]),5)

    def test_reference_likelihood(self):
        import math
        grid = [i/8 for i in range(-40,41)]
        bank = [(0.7,-2.5),(1.8,2.5),(1.2,0.3)]
        responses = {0:1,1:0,2:1}
        raw = [math.exp(-x*x/2)*math.prod(
            (1/(1+math.exp(-a*(x-b)))) if responses[i] else
            (1/(1+math.exp(a*(x-b))))
            for i,(a,b) in enumerate(bank)) for x in grid]
        expected = [v/sum(raw) for v in raw]
        for actual, ref in zip(posterior(grid,bank,responses),expected):
            self.assertAlmostEqual(actual,ref,places=13)

    def test_fisher_derivative(self):
        for theta in (-3,0,3):
            for a,b in ((.7,-2.5),(1.8,2.5),(1.2,0.3)):
                p = probability(theta,a,b)
                dp = (probability(theta+1e-5,a,b)-probability(theta-1e-5,a,b))/2e-5
                self.assertAlmostEqual(information(theta,(a,b)),dp*dp/(p*(1-p)),places=8)
