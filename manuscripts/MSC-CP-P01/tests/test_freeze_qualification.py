"""Fixed panel, explicit tie/failure, and conditional precision controls."""
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import freeze_qualification as q


class TestFreezeQualification(unittest.TestCase):
    def test_outcome_tie_and_failure(self):
        x=np.array([[2.,1.],[1.,1.],[np.nan,1.],[1.,2.]])
        a,t,f=q.outcome(x,0)
        np.testing.assert_array_equal(a,[1,0,0,0])
        self.assertEqual((t,f),(1,1))

    def test_conditional_and_panel_variance_not_same(self):
        rows=[]
        for i in range(8):
            rows.append(dict(full_correct=[i//2%2]*25,threshold_correct=[0]*25,
                             full_failures=0,threshold_failures=0,full_ties=0,threshold_ties=0,
                             gaps=[0.,0.],agreement=[25,25]))
        result=q.conditional_summary(rows)
        self.assertEqual(result["conditional_mcse_pp"],0)
        self.assertGreater(result["panel_mcse_pp"],0)
        self.assertIsNone(result["candidate_R"])
        rows[0]["full_failures"]=1;rows[0]["gaps"]=None
        result=q.conditional_summary(rows)
        self.assertFalse(result["qualified"])
        self.assertIsNone(result["candidate_R"])

    def test_locked_cases(self):
        self.assertEqual([x[0] for x in q.CASES],
                         ["nominal_repeat","long_dense","high_noise_mcar","high_noise_mnar"])
        self.assertEqual(q.CASES[1][1]["dt"],.25)
        self.assertTrue(q.CASES[-1][1]["mnar"])


if __name__=="__main__":
    unittest.main()

