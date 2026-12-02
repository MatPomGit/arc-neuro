import sys
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
from ipw import weights, contrast, point_ipw
from simulate import generate, stream

CFG=dict(name='base',n=80,effect=.1,retention=.5,missing=.1,mechanism='MAR',practice=.15,arm_practice=0.,form_time=0.,form_arm=0.,sd_person=.8,sd_visit=.35)

class IPWTests(unittest.TestCase):
    def test_complete(self):
        d,_,_=generate({**CFG,'missing':0},stream(42,'base',0,0)); np.testing.assert_array_equal(weights(d),np.ones_like(d['y']))
        rd,_=point_ipw(d); m=[d['y'][d['arm']==a,1:].mean((0,2)) for a in (0,1)]; diff=m[1]-m[0]; np.testing.assert_allclose(rd,[diff[1],diff[0],diff[1]-diff[0]],atol=1e-12)
    def test_mar(self):
        d,_,_=generate(CFG,stream(42,'base',0,0)); p=weights(d); obs=np.isfinite(d['y']); self.assertTrue(np.all((p[obs]>0)&(p[obs]<=1))); self.assertTrue(np.isfinite(point_ipw(d)[0]).all())
    def test_missing_baseline(self):
        d,_,_=generate(CFG,stream(42,'base',0,0)); d['y'][0,0]=np.nan; d['reason'][0,0]='TECHNICAL'; self.assertTrue(np.isfinite(point_ipw(d)[0]).all())
    def test_guard(self):
        d,_,_=generate(CFG,stream(42,'base',0,0)); d['reason'][0,2,0]='UNDEFINED'; self.assertRaises(ValueError,weights,d)
    def test_oracle_constant_weights(self):
        d,_,_=generate({**CFG,'missing':0},stream(42,'base',0,0)); a,_=contrast(d,np.ones_like(d['y'])); b,_=contrast(d,np.full_like(d['y'],.5)); np.testing.assert_allclose(a,b,atol=1e-12)
if __name__=='__main__':unittest.main()
