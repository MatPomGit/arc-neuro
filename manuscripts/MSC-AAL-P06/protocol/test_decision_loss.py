from collections import Counter
from fractions import Fraction as Q
import unittest
from decision_loss import benefit, rows, DFS, PIS, RATIOS, DH

class DecisionLossTests(unittest.TestCase):
    def test_exact_grid(self):
        rr = list(rows())
        self.assertEqual(len(rr), 48)
        counts = [Counter(row[-1] for row in rr if row[0] == str(df)) for df in DFS]
        self.assertEqual(counts, [Counter(improve=12), Counter(improve=12),
                                  Counter(improve=6, tie=1, worse=5),
                                  Counter(improve=5, tie=1, worse=6)])
    def test_break_even(self):
        for df in DFS[2:]:
            for r in RATIOS:
                pi = df / (r * DH + df)
                self.assertEqual(benefit(pi, r, DH, df), 0)
    def test_direct_cost(self):
        for df in DFS:
            for pi in PIS:
                for r in RATIOS:
                    h0, f0 = Q(13,20), Q(1,5)
                    h1, f1 = h0 + DH, f0 + df
                    self.assertTrue(0 <= h1 <= 1 and 0 <= f1 <= 1)
                    self.assertEqual(benefit(pi, r, DH, df),
                                     pi*r*(1-h0)+(1-pi)*f0-(pi*r*(1-h1)+(1-pi)*f1))
    def test_examples(self):
        self.assertEqual(benefit(Q(1,5), 3, DH, Q(1,10)), Q(-1,50))
        self.assertEqual(benefit(Q(1,5), 10, DH, Q(1,10)), Q(3,25))
