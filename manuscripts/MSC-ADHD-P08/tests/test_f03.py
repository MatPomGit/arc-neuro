import sys
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
from validate_f03 import PLAN, points, summarize
from simulate import generate, stream
from estimators import impute

CFG=dict(name='base',n=40,effect=.1,retention=.5,missing=.1,mechanism='MAR',
         practice=.15,arm_practice=0.,form_time=0.,form_arm=0.,sd_person=.8,sd_visit=.35)


class F03Tests(unittest.TestCase):
    def test_imputation_variants_preserve_observations(self):
        data,_,_=generate(CFG,stream(PLAN['seed'],'base',0,0))
        mask=np.isfinite(data['y'])
        for re in (True,False):
            y=impute(data,np.random.default_rng(42),shared_re=re)
            self.assertTrue(np.isfinite(y).all())
            np.testing.assert_array_equal(y[mask],data['y'][mask])
        np.testing.assert_array_equal(impute(data,np.random.default_rng(42)),
                                      impute(data,np.random.default_rng(42),shared_re=True))
        data['reason'][0,2,0]='UNDEFINED'
        with self.assertRaises(ValueError):
            impute(data,np.random.default_rng(42),shared_re=False)

    def test_paired_prefix_and_complete_data(self):
        data,_,_=generate({**CFG,'missing':0},stream(PLAN['seed'],'base',0,0))
        a=points(data,np.random.default_rng(42),2)
        b=points(data,np.random.default_rng(42),5)
        for k in a:
            self.assertTrue(np.isfinite(a[k]).all())
            np.testing.assert_array_equal(a[k],b[k][:2])
        np.testing.assert_array_equal(a['gee_re'],a['gee_no_re'])

    def test_small_sample_is_not_validation(self):
        rows=[dict(scenario='null_complete',method='gee_re',success=True,
                   estimate=.01,truth=0.,lo=-.1,hi=.1,stable=.01,bootstrap_ok=39)]*2
        r=next(x for x in summarize(rows) if x['scenario']=='null_complete' and x['method']=='gee_re')
        self.assertEqual(r['coverage'],1.)
        self.assertEqual(r['decision'],'NOT_VERIFIED')


if __name__=='__main__':unittest.main()
