"""Local unit controls for the four E1.2 nominal simulation kernels."""
import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
from cp_pilot import load,rng,summarize

class TestCP(unittest.TestCase):
    def test_balanced_replication_count(self):
        m=load(3)
        # 1023 is the historic invalid candidate, round upwards, not down.
        fake=lambda _:dict(sd=.32,candidate_final_n=1023)
        self.assertEqual(m.balanced_summary([0,1],fake)["candidate_final_n"],1024)
        self.assertIsNone(m.balanced_summary([0]*8,summarize)["candidate_final_n"])
        self.assertEqual(m.balanced_summary([-1,1]*4,summarize)["candidate_final_n"],10000)
        pilot=m.pilot(8,rng,summarize)
        self.assertEqual(pilot["persistent_hits_asymmetric"],0)
        self.assertEqual(pilot["persistent_hits_symmetric"],0)
        self.assertIsNone(pilot["contrast"]["candidate_final_n"])
        rows=m.sensitivity(8,rng,summarize)["cells"]
        for row in rows:
            for endpoint in ("persistent","endpoint","no_return"):
                size=row[endpoint]["candidate_final_n"]
                if size is not None:
                    self.assertTrue(1000<=size<=10000)
                    self.assertEqual(size%8,0)

    def test_endpoint_qualification(self):
        import importlib.util
        path=Path(__file__).resolve().parents[1]/"analysis/endpoint_qualification.py"
        spec=importlib.util.spec_from_file_location("endpoint_qualification",path)
        q=importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
        self.assertEqual(q.qualify(16),q.qualify(16))
        with self.assertRaises(ValueError):
            q.qualify(17)
        data=q.qualify(16)
        self.assertEqual(data["primary_counts"],[0,0])
        self.assertGreater(data["endpoints"]["excess_area"]["distinct_differences"],1)
        self.assertLess(data["primary_bounds"]["expected_events_upper"][0],3)
        self.assertEqual(data["decision"],"REVISE_PRIMARY_INFORMATIVENESS")

    def test_precision_qualification(self):
        import importlib.util
        path=Path(__file__).resolve().parents[1]/"analysis/precision_qualification.py"
        spec=importlib.util.spec_from_file_location("precision_qualification",path)
        q=importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
        d=np.tile(np.linspace(.1,.8,8),25)
        self.assertEqual(q.precision(d)["mcse"],0)
        self.assertIsNone(q.precision(d)["precision_scenarios"]["0.05"]["required"])
        with self.assertRaises(ValueError):
            q.precision(np.arange(19))
        data=q.run(16)
        self.assertEqual(data,q.run(16))
        self.assertEqual(len(data["cells"]),16)
        self.assertEqual(data["primary_endpoint"],"unchanged")
        for c in data["cells"]:
            for scenario in c["excess_area"]["precision_scenarios"].values():
                if scenario["required"] is not None:
                    self.assertEqual(scenario["required"]%8,0)

    def test_dyad(self):
        m=load(3)
        u=np.zeros((30,2)); x=np.array([0.,1.])
        for delay in (0,1,3,6):
            r=np.log(4)
            matrix=m.matrix(r,delay)
            state=np.r_[x,np.zeros(2*delay)]
            seq=m.rollout(r,delay,x,u)
            for t in range(31):
                np.testing.assert_allclose((np.linalg.matrix_power(matrix,t)@state)[:2],seq[t],atol=1e-12)
            self.assertLess(np.max(np.abs(np.linalg.eigvals(matrix))),1)
        self.assertGreater(m.gain(np.log(4),0),1)
        self.assertAlmostEqual(m.gain(0,0),1)
        self.assertTrue(np.isfinite(m.rollout(np.log(4),1,x,u,True,.2)).all())


    def test_source_sequential_control(self):
        m=load(3)
        for alpha in (0.,.5,1.):
            for beta in (0.,.5,1.):
                row=m.forys_control(alpha,beta)
                self.assertLess(row["rho"],1.)
                self.assertLess(row["polynomial_error"],1e-10)
        state=np.zeros((31,2))
        self.assertEqual(m.extended_endpoints(state)[3],0)
        state[:]=1.
        self.assertEqual(m.extended_endpoints(state)[3],31)

    def test_directional_majorant_and_rare_bound(self):
        m=load(3); r=m.recovery_diagnostics(1,rng)
        self.assertLess(r["maximum_error"],1e-10)
        self.assertLess(r["maximum_comparison_rho"],1)
        self.assertGreater(r["asymmetric_mean_bound"],0.)
        self.assertLess(r["asymmetric_mean_bound"],.001)

if __name__=="__main__":
    unittest.main()
