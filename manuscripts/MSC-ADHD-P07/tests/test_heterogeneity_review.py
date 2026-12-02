import sys
import unittest
import tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
import heterogeneity_review as r
import heterogeneity as h
import numpy as np
from scipy.optimize import check_grad

class ReviewTests(unittest.TestCase):
    def test_gradient(self):
        f=h.objective_for(h.generate(8,r.cases()['reference'],7),5)
        b=np.r_[np.zeros(7),np.log([.4,.5])]
        self.assertLess(check_grad(lambda x:f(x)[0],lambda x:f(x)[1],b),1e-3)
    def test_ledger(self):
        s=dict(r.cases()['reference'],dropout=1)
        p,l,a=h.generate(12,s,3,True)
        self.assertTrue(all(x[:2]==(40,20) and x[2]==len(rows) and x[3]==1 for x,rows in zip(a,p)))
    def test_leakage(self):
        p=h.generate(5,r.cases()['reference'],3);z,lw=h.quadrature(5);b=np.r_[np.zeros(7),np.log([.4,.5])]
        q=[[x if x[1]<20 else x[:8]+(1-x[8],x[9]) for x in rows] for rows in p]
        self.assertEqual(r.decisions(p,b,z,lw),r.decisions(q,b,z,lw))
    def test_interval_and_export(self):
        self.assertEqual(r.weighted_quantile(np.array([1.,2.]),np.array([.5,.5]),.025),1.)
        self.assertGreater(r.wilson(0,10)[1],0)
        s=dict(r.cases()['reference'],n=40);v=r.run_case(s,7,5)
        self.assertEqual(v['converged'],1);self.assertLessEqual(v['eb_coverage'],1)
        self.assertEqual(v['eb_n'],20)
        self.assertAlmostEqual(v['gain_hier_new_reference_value'],v['hier_within_reference_value']-v['hier_new_reference_value'])
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'x.json';r.export({'cases':{'reference':{'metrics':{'gain_hier_new_reference_value':r.summary([0.,.1])}}}},p)
            self.assertTrue(p.with_suffix('.csv').is_file());self.assertTrue(p.with_suffix('.svg').is_file())

if __name__=='__main__':unittest.main()
