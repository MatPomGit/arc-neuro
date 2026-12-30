"""Independent benchmark controls and recorded evidence aggregation."""
import json
from pathlib import Path
import sys
import unittest

import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
import independent_qualification as q


class TestIndependent(unittest.TestCase):
    def test_cases_and_keys(self):
        keys=q.planned_keys()
        self.assertEqual(len(keys),150)
        self.assertEqual(len(keys),len(set(keys)))
        self.assertEqual({q.CASES[i][1] for i,_,_,_ in keys},{128,512,2048})
        self.assertEqual(q.SEED,2202)
        for i in range(len(q.CASES)):
            m,x,y,t,c=q.data(i)
            _,x2,y2,t2,c2=q.data(i)
            np.testing.assert_array_equal(x,x2)
            np.testing.assert_array_equal(y,y2)
            np.testing.assert_array_equal(t,t2)
            self.assertEqual(c,c2)
            self.assertTrue(np.all(t[y!=2]>m.TND))
            self.assertTrue(np.all(t[y==2]==m.DEADLINE))
            self.assertLessEqual(c,30)
        self.assertGreaterEqual(int(np.count_nonzero(y==2)),6)

    def test_saved_records_reaggregate(self):
        path=Path(q.__file__).resolve().parents[1]/'results/independent-qualification-e1210.json'
        doc=json.loads(path.read_text())
        self.assertEqual(doc['planned_pairs'],len(q.planned_keys()))
        self.assertEqual(doc['aggregate'],q.aggregate(doc['rows']))
        self.assertIn(doc['status'],('COMPLETE','BUDGET_STOP'))
        self.assertEqual(len(doc['cases']),6)
        self.assertEqual(len(doc['edge']['likelihood']),180)
        self.assertTrue(all(row[-1] for row in doc['edge']['invalid']))

    def test_signed_cancellation_rows_separately(self):
        # A combined batch can fall back as a whole; check rows independently too.
        a=np.array([[1000,999,998],[-1000,-1001,-1002],[0,0,-1],
                    [0,-1e-10,-50],[100,-100,0],[0,0,0]],float)
        b=np.array([[1,-1,1],[1,-1,-1],[1,-1,1],[1,-1,1],[0,1,-1],[1,-1,0]],float)
        for i in range(len(a)):
            ref=q.logsumexp(a[i:i+1],b=b[i:i+1],axis=1,return_sign=True)
            got=q.signed_rows(a[i:i+1],b=b[i:i+1],axis=1,return_sign=True)
            np.testing.assert_array_equal(ref[1],got[1])
            np.testing.assert_allclose(ref[0],got[0],rtol=0,atol=1e-12)

    def test_duplicate_rejected(self):
        row={'key':list(q.planned_keys()[0])}
        with self.assertRaises(ValueError):
            q.aggregate([row,row])
