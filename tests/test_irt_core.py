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
