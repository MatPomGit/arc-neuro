import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
from tasks import task_bank,score,SEQUENCES
from simulate import generate,calibrate
from estimators import estimate,impute,resample,standardized

CFG=dict(n=40,effect=.1,retention=.5,missing=.1,mechanism="MAR",
         practice=.15,arm_practice=0.,form_time=0.,form_arm=0.,
         sd_person=.8,sd_visit=.35)


class TaskTests(unittest.TestCase):
    def test_bank(self):
        bank=task_bank()
        self.assertEqual(bank,task_bank())
        self.assertEqual(len(bank),36)
        self.assertEqual(len(SEQUENCES),6)
        self.assertEqual(len({c for row in bank for c in row["cards"]}),144)
        for form in "ABC":
            rows=[r for r in bank if r["form"]==form and r["interrupted"]]
            self.assertEqual(len(rows),8)
            self.assertEqual(sorted(r["cards"].index(r["target"]) for r in rows),[0,0,1,1,2,2,3,3])

    def test_exact_thresholds(self):
        for h in (20,30,45):
            r=score([(h,1,"a","action","x")],h,"x")
            self.assertEqual(r[h],(1,"OK"))
            for k in (20,30,45):
                if k<h:self.assertEqual(r[k],(0,"OK"))

    def test_wrong_then_correct(self):
        r=score([(5,1,"a","action","bad"),(6,2,"b","action","x")],6,"x")
        self.assertTrue(all(v==(0,"OK") for v in r.values()))

    def test_stop_before_and_after(self):
        self.assertEqual(score([(25,1,"s","SAFETY_STOP",None)],25,"x")[30],(None,"SAFETY_STOP"))
        self.assertEqual(score([(10,1,"a","action","x"),(15,2,"s","SAFETY_STOP",None)],15,"x")[45],(1,"OK"))
        self.assertEqual(score([],21,"x")[20],(0,"OK"))
        self.assertEqual(score([],21,"x")[30],(None,"INCOMPLETE"))

    def test_same_time_order(self):
        self.assertEqual(score([(10,1,"a","action","x"),(10,1,"s","SAFETY_STOP",None)],10,"x")[30],(None,"TECHNICAL"))
        self.assertEqual(score([(10,1,"a","action","x"),(10,2,"s","SAFETY_STOP",None)],10,"x")[30],(1,"OK"))

    def test_structural(self):
        self.assertEqual(score([],0,"x",flags=["VISIT_ABSENT"])[30],(None,"VISIT_ABSENT"))
        self.assertEqual(score([],0,"x",flags=["UNDEFINED","DATA_NOT_PERMITTED"])[30],(None,"DATA_NOT_PERMITTED"))


class SimulationTests(unittest.TestCase):
    def test_truth(self):
        _,truth=calibrate(CFG)
        np.testing.assert_allclose(truth,[.05,.10,-.05],atol=1e-10)

    def test_reproducibility(self):
        a,t,h=generate(CFG,np.random.default_rng(42))
        b,u,k=generate(CFG,np.random.default_rng(42))
        for key in a:np.testing.assert_array_equal(a[key],b[key])
        np.testing.assert_array_equal(t,u)
        self.assertTrue(np.all(h[20][np.isfinite(h[20])]<=h[30][np.isfinite(h[30])]))
        self.assertTrue(np.all(h[30][np.isfinite(h[30])]<=h[45][np.isfinite(h[45])]))

    def test_no_missing_and_strata(self):
        a,_,_=generate({**CFG,"missing":0},np.random.default_rng(2))
        self.assertFalse(np.isnan(a["y"]).any())
        b=resample(a,np.random.default_rng(3))
        for arm in (0,1):
            for s in (0,1):
                self.assertEqual(np.sum((b["arm"]==arm)&(b["stratum"]==s)),10)
        np.testing.assert_array_equal(standardized(np.zeros(9),.5,np.zeros(40),a["stratum"]),np.zeros(3))

    def test_imputation_guard_and_observed(self):
        a,_,_=generate(CFG,np.random.default_rng(42))
        observed=np.isfinite(a["y"])
        y=impute(a,np.random.default_rng(7))
        self.assertTrue(np.isfinite(y).all())
        np.testing.assert_array_equal(y[observed],a["y"][observed])
        a["reason"][0,2,0]="UNDEFINED"
        with self.assertRaises(ValueError):impute(a,np.random.default_rng(7))

    def test_small_estimation(self):
        a,_,_=generate({**CFG,"missing":0,"n":80},np.random.default_rng(42))
        est,lo,hi,ok=estimate(a,np.random.default_rng(100),m=1,b=3)
        self.assertEqual(ok,3)
        self.assertTrue(np.isfinite(est).all())
        self.assertTrue(np.all(lo<=hi))
        self.assertAlmostEqual(est[2],est[0]-est[1])


if __name__=="__main__":
    unittest.main()
