from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'analysis'))
from audit_benchmark import alpha, audit_grid, interval_grid, agreement_grid, posterior, metrics


def direct_alpha(rows):
    # Independent ordered-pair implementation, including unequal row sizes.
    pairs = []
    for row in rows:
        values = [v for v in row if v is not None]
        if len(values) >= 2:
            pairs.extend((a,b,F(1,len(values)-1)) for a,b in permutations(values,2))
    n = sum(w for _,_,w in pairs)
    if n < 2:
        return None
    o = sum(w for a,b,w in pairs if a!=b)
    e = sum(w*z for a,_,w in pairs for b,_,z in pairs if a!=b)/(n-1)
    return 1-o/e if e else None


class AuditTests(unittest.TestCase):
    def test_bayes(self):
        self.assertEqual(posterior(F(1,10),F(9,10),F(1,10)),F(1,2))
        self.assertIsNone(posterior(F(1,2),F(0),F(0)))
        self.assertEqual(sum(r['cases'] for r in audit_grid()),100)
        self.assertTrue(all(r['unsupported_naive']<=r['naive_support'] for r in audit_grid()))

    def test_interval_grid(self):
        r=interval_grid()
        self.assertEqual(sum(r[k] for k in ('supported','refuted','unresolved')),100)
        self.assertEqual(r['center_supported'],26)
        self.assertEqual(r['center_supported_but_unresolved']+r['center_refuted_but_unresolved'],r['unresolved'])

    def test_alpha_ordered_pairs(self):
        rows=[[0,0,1,None],[1,1,1,2],[0,2,None,None],[2,None,None,None]]
        self.assertEqual(alpha(rows),direct_alpha(rows))
        self.assertEqual(alpha([[0,0],[1,1]]),1)
        self.assertIsNone(alpha([[0,0],[0,None]]))
        self.assertEqual(alpha([[0,1],[0,1]]),F(-1,2))

    def test_shared_wrong_rule(self):
        a,b,c = agreement_grid()[9:12]
        self.assertEqual(a['hard_fragments'],20)
        self.assertEqual(a['alpha'],b['alpha'])
        self.assertEqual(b['accuracy_all_planned'],0)
        self.assertEqual(c['alpha'],1)
        self.assertGreater(c['accuracy_available'],a['accuracy_available'])
        self.assertLess(c['accuracy_all_planned'],a['accuracy_all_planned'])

    def test_no_observations(self):
        out=metrics([[None]*4],[0])
        self.assertIsNone(out['alpha'])
        self.assertIsNone(out['accuracy_available'])
        self.assertEqual(out['accuracy_all_planned'],0)


if __name__ == '__main__':
    unittest.main()
