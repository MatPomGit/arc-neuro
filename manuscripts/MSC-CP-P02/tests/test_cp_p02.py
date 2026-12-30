"""Local unit controls for the four E1.2 nominal simulation kernels."""
import sys
import copy
import json
import sqlite3
import tempfile
from contextlib import closing
from unittest.mock import patch, Mock
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
from cp_pilot import load,rng

class TestCP(unittest.TestCase):
    def test_ddm(self):
        m=load(2)
        for v in (-1.,0.,1.):
            self.assertAlmostEqual(float(m.eventual_lower(v,1.6,.5)),float(expit(-1.6*v)))
            for z in (.25,.5,.75):
                p=m.categories(v,1.6,z)
                self.assertAlmostEqual(p.sum(),1)
                # Independent numerical integration of densities (not an independent generator).
                integral=quad(lambda t: float(m.lower(v,1.6,z,t,density=True)),1e-7,7.7,epsabs=1e-8)[0]
                self.assertAlmostEqual(integral,p[0],places=7)
        x,c=m.design(512,rng(3303,2,0,0,0))
        self.assertLessEqual(c,30)
        v,L,z=m.parameters(x,"both")
        a=m.generate(v,L,z,rng(3303,2,0,0,1))
        b=m.generate(v,L,z,rng(3303,2,0,0,1))
        for p,q in zip(a,b):
            np.testing.assert_array_equal(p,q)
        self.assertTrue(np.all((a[1]>=.3)&(a[1]<=8)))
        self.assertTrue(np.isfinite(m.log_likelihood(*a,v,L,z)))


    def test_reference_and_log_density(self):
        m=load(2)
        for v,L,z,t in ((0.,1.6,.5,.5),(2.,4.,.25,7.7),(-2.,1.2,.75,.25)):
            np.testing.assert_allclose(m.categories(v,L,z,t),m.reference_cdf(v,L,z,t,400),atol=.005)
            self.assertAlmostEqual(float(np.exp(m.log_density(v,L,z,t))),
                                   float(m.lower(v,L,z,t,density=True)),places=12)
        # Direct density underflows here; the log density remains finite.
        self.assertTrue(np.isfinite(m.log_density(1.,40.,.5,.01)))

    def test_integer_time_dtype(self):
        m=load(2)
        for t in (1,2):
            for fn in (m.categories,m.lower,m.log_density):
                expected=fn(1.,1.6,.5,float(t))
                got=fn(1.,1.6,.5,t)
                np.testing.assert_array_equal(got,expected)
                self.assertEqual(got.dtype.kind,"f")
        np.testing.assert_allclose(m.categories(1.,1.6,.5,1),[.14793833,.73274336,.11931831],atol=1e-8)

    def test_historical_checkpoint_summary_and_duplicate(self):
        from cp_recovery_summary import summarize
        folder=Path(__file__).resolve().parents[1]/"results"
        data=json.loads((folder/"recovery-checkpoint.json").read_text())
        expected=json.loads((folder/"recovery-summary.json").read_text())
        self.assertEqual(summarize(data),expected)
        records=data["records"]["null:0"]["channels"]["joint"]["null"]
        records[-1]=copy.deepcopy(records[0])
        with self.assertRaisesRegex(ValueError,"duplicate"):
            summarize(data)

    def test_sqlite_resume_and_provenance(self):
        import cp_checkpoint as cp
        import cp_recovery as recovery
        from cp_recovery_summary import summarize
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"pilot.sqlite"
            model=Mock()
            model.FAMILIES=dict.fromkeys(cp.FAMILIES)
            model.design.return_value=("x",None)
            model.parameters.return_value=("v","L","z")
            model.generate.return_value=("y","t")
            # Two starts commit, then an interrupted third start is not recorded.
            model.fit_family.side_effect=[{"bic":1.},None,TimeoutError()]
            with patch.object(recovery,"load",return_value=model):
                recovery.p02(path,60,1)
                partial=summarize(cp.read_sqlite(path))
                self.assertEqual(partial["starts_completed"],2)
                self.assertEqual(partial["paired_complete"],0)
                self.assertEqual(model.fit_family.call_args_list[2].kwargs["start_index"],2)
                model.fit_family.side_effect=None
                model.fit_family.return_value={"bic":2.}
                model.fit_family.reset_mock()
                recovery.p02(path,60,1)
                self.assertEqual(model.fit_family.call_args_list[0].kwargs["start_index"],2)
                self.assertEqual(model.fit_family.call_count,498)
                result=summarize(cp.read_sqlite(path))
                self.assertEqual(result["starts_completed"],500)
                self.assertEqual(result["paired_complete"],5)
                model.reset_mock()
                recovery.p02(path,60,1)
                model.design.assert_not_called()
                model.generate.assert_not_called()
                model.fit_family.assert_not_called()
                with self.assertRaisesRegex(ValueError,"configuration mismatch"):
                    recovery.p02(path,60,2)
                with patch.object(recovery,"provenance",return_value=dict(recovery.provenance(2),pilot_sha256="changed")):
                    with self.assertRaisesRegex(ValueError,"provenance"):
                        recovery.p02(path,60,1)
            with closing(cp.connect(path)) as db:
                with self.assertRaises(sqlite3.IntegrityError):
                    cp.append(db,("null",0,"joint","null",0),None,.1,1)
                self.assertEqual(db.execute("SELECT COUNT(*) FROM fits").fetchone()[0],500)
                with self.assertRaises(ValueError):
                    cp.append(db,("null",0,"joint","null",10),None,.1,1)
            with self.assertRaises(ValueError):
                recovery.p02(Path(tmp)/"historical.json",60,1)

    def test_budget_before_generation(self):
        import cp_checkpoint as cp
        import cp_recovery as recovery
        with tempfile.TemporaryDirectory() as tmp:
            model=Mock()
            model.FAMILIES=dict.fromkeys(cp.FAMILIES)
            path=Path(tmp)/"pilot.sqlite"
            with patch.object(recovery,"load",return_value=model),patch.object(recovery.time,"monotonic",side_effect=[0,2]):
                recovery.p02(path,1,1)
            model.design.assert_not_called()
            self.assertEqual(cp.read_sqlite(path)["records"],{})

    def test_checkpoint_summary(self):
        from cp_recovery_summary import summarize
        m=load(2)
        data=dict(starts=10,replicas_per_family=1,elapsed_seconds=1,
                  records={"null:0":{"truth":"null","replica":0,"channels":{"joint":{"null":[{"start":0,"result":{"bic":1.},"seconds":.1}]}}}})
        r=summarize(data)
        self.assertEqual(r["paired_complete"],0)
        self.assertEqual(r["starts_completed"],1)
        self.assertIsNone(r["rows"][0]["channels"]["joint"]["correct"])
        x,_=m.design(128,rng(2202,2,2,0,0));v,L,z=m.parameters(x,"both")
        y,t=m.generate(v,L,z,rng(2202,2,2,0,1))
        self.assertLess(abs(m.log_likelihood(y,t,v,L,z,terms=8)-
                            m.log_likelihood(y,t,v,L,z,terms=32))/len(y),.001)

if __name__=="__main__":
    unittest.main()
