"""Controls for approved area-grid qualification; no final seeds."""
import hashlib
import json
from pathlib import Path
import sys
import unittest
import numpy as np

PAPER=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(PAPER/'analysis'))
import full_qualification as q

class FullQualificationTests(unittest.TestCase):
    def test_cells_and_saved_contract(self):
        d=json.loads((PAPER/'results/full-qualification-e128.json').read_text())
        self.assertEqual(len(set(q.CELLS)),120)
        self.assertEqual([x['cell'] for x in d['cells']],list(range(1000,1120)))
        self.assertEqual(d['n'],200)
        self.assertEqual(d['root'],3303)
        self.assertEqual(d['failed_cells'],0)
        self.assertEqual((d['stochastic'],d['deterministic']),(80,40))
        self.assertEqual(d['stochastic_qualified'],80)
        self.assertEqual(d['final_seeds'],'NOT_RUN')
        self.assertFalse(d['protocol_frozen'])
        for row in d['cells']:
            self.assertLessEqual(row['max_trajectory_or_area_error'],1e-10)
            self.assertEqual(row['null_area_error'],0.)
            v=row['area']['within_stratum_variance']
            if row['deterministic']:
                self.assertEqual(v,0.)
                self.assertIsNone(row['area']['precision_scenarios']['0.05']['required'])
            else:
                r=row['area']['precision_scenarios']['0.05']['illustrative_with_floor']
                self.assertEqual(r%8,0)
                self.assertLessEqual(np.sqrt(v/r),.05)
    def test_reductions_and_outside_nominal(self):
        m=q.cp_pilot.load(3);z=np.zeros((30,2))
        for d in (0,1,3,6):
            for asym in (-.2,0.,.2):
                for nl in (False,True):
                    zero=m.rollout(np.log(4),d,np.zeros(2),z,nl,asym)
                    self.assertEqual(m.extended_endpoints(zero)[2],0.)
            # tanh reduction near zero with zero directional asymmetry.
            u=np.array([1.e-5,-1.e-5]);linear=m.rollout(np.log(4),d,u,z)
            nonlinear=m.rollout(np.log(4),d,u,z,True,0.)
            np.testing.assert_allclose(linear,nonlinear,atol=1.e-12,rtol=0)
            # Linear sign symmetry; nonlinear directional asymmetry is not assumed symmetric.
            np.testing.assert_allclose(linear,-m.rollout(np.log(4),d,-u,z),atol=1.e-15,rtol=0)
            # Partner swap + orientation reversal leaves max absolute area unchanged.
            self.assertAlmostEqual(m.extended_endpoints(m.rollout(np.log(4),d,[1.,0.],z))[2],m.extended_endpoints(m.rollout(-np.log(4),d,[0.,1.],z))[2])
    def test_small_grid_replay(self):
        a=q.run(16);b=q.run(16)
        self.assertEqual(a,b)
        self.assertEqual(a['failed_cells'],0)

if __name__=='__main__':unittest.main()
