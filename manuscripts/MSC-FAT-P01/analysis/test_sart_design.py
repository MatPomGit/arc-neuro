import csv
import unittest
from pathlib import Path
import numpy as np
from sart_design import (PROFILES, WEIGHTS, X, calibrate, estimates, score_bounds,
                         simulate, ENDPOINTS, SIZES)


class SartDesignTests(unittest.TestCase):
    def test_linear_projection(self):
        self.assertAlmostEqual(float(WEIGHTS.sum()), 0)
        self.assertAlmostEqual(float(X @ WEIGHTS), 1)
        self.assertAlmostEqual(float((.2+.05*X) @ WEIGHTS), .05)

    def test_generator_targets(self):
        for p,(base,si,ss,_) in PROFILES.items():
            for d in ENDPOINTS:
                with self.subTest(p=p,d=d):
                    _,_,curve=calibrate(base,d,si,ss)
                    self.assertAlmostEqual(curve[0],base)
                    self.assertAlmostEqual(float(curve@WEIGHTS) if d==0 else float(curve[-1]-curve[0]),d)

    def test_exclude_not_zero_impute(self):
        scores=np.array([[.1,.2,.3],[.2,.3,.4]])
        mask=np.array([[1,1,0],[1,1,1]],bool)
        means,_,_,valid,n=estimates(scores,mask)
        np.testing.assert_allclose(means,[.15,.3])
        np.testing.assert_array_equal(n,[2,3]);self.assertTrue(valid.all())

    def test_sharp_sample_bounds(self):
        errors=np.array([[1,2,3,4,5,6],[9,8,7,6,5,4]])
        observed=np.array([[1,0,1,1,0,1],[1,1,1,1,1,1]],bool)
        low,high=score_bounds(errors,observed)
        truth=(errors/10)@WEIGHTS
        self.assertTrue(np.all(low<=truth+1e-12));self.assertTrue(np.all(high>=truth-1e-12))
        self.assertAlmostEqual(low[1],truth[1]);self.assertAlmostEqual(high[1],truth[1])
        for bound, extreme in [(low, np.where(WEIGHTS>0,0,10)),(high,np.where(WEIGHTS>0,10,0))]:
            hypothetical=np.where(observed,errors,extreme)
            np.testing.assert_allclose(bound,(hypothetical/10)@WEIGHTS)

    def test_replay(self):
        self.assertEqual(simulate('reference',.05,60,30,7),simulate('reference',.05,60,30,7))

    def test_stored_grid(self):
        with (Path(__file__).parent/'design_results.csv').open() as stream: rows=list(csv.DictReader(stream))
        keys={(r['profile'],float(r['design_endpoint']),int(r['n'])) for r in rows}
        self.assertEqual(keys,{(p,d,n) for p in PROFILES for d in ENDPOINTS for n in SIZES})
        self.assertEqual(len(keys),len(rows))
        self.assertTrue(all(int(r['valid'])==int(r['reps'])==int(r['finite_bounds_cover_full']) for r in rows))
        for p,expected in [('low',60),('reference',140),('adverse_mcar',220)]:
            candidates=[int(r['n']) for r in rows if r['profile']==p and float(r['design_endpoint'])==.05 and float(r['power_lower'])>=.80]
            self.assertEqual(min(candidates),expected)
        self.assertFalse(any(r['profile']=='adverse_mnar' and float(r['power_lower'])>=.80 for r in rows))


if __name__=='__main__': unittest.main()
