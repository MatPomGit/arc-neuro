"""Numerical orchestration tests. Mock GLMM fits; never evidence of GLMM power."""
import hashlib
import importlib.util
import sqlite3
import sys
import types
import unittest
from unittest.mock import patch
from pathlib import Path
import numpy as np
from scipy.stats import binomtest

# Inject only in this test process to exercise the optimizer without statsmodels.
stub = types.ModuleType("glmm_e119_sensitivity")
stub.np = np
stub.PROJECTS = ("MSC-APH-P02","MSC-AGN-P01","MSC-AD-P01","MSC-STROKE-P02")
stub.digest = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
stub.SCENARIOS = {}
seen = []


def mock_replicate(task):
    project,n,scenario,phase,b,seed=task
    seen.append((project,n,scenario,phase,b,seed))
    beta=stub.SCENARIOS[scenario][0]
    z=float(np.random.default_rng(np.random.SeedSequence([seed,b])).normal(12*beta,1))
    return b,beta,z,None


def summarize(rows, threshold, B, null):
    errors=sum(r[2] is not None for r in rows)
    k=sum(abs(r[1])>threshold for r in rows if r[2] is None)
    bounded=k+errors if null else k
    ci=binomtest(bounded,B).proportion_ci()
    return {"B":B,"failures":errors,"rate":bounded/B,"ci":[ci.low,ci.high]}


stub.replicate=mock_replicate
stub.summarize=summarize
spec=importlib.util.spec_from_file_location("optimizer_test_target",Path(__file__).with_name("glmm_e121_optimize.py"))
opt=importlib.util.module_from_spec(spec)
with patch.dict(sys.modules,{"glmm_e119_sensitivity":stub}):
    spec.loader.exec_module(opt)


class SerialPool:
    def map(self,fn,tasks,chunksize):
        return map(fn,tasks)


class Tests(unittest.TestCase):
    def setUp(self):
        seen.clear()
        self.db=sqlite3.connect(":memory:")
        self.db.execute("""CREATE TABLE fits
            (config TEXT,project TEXT,n INTEGER,trials INTEGER,loss REAL,beta REAL,
            stage INTEGER,phase INTEGER,b INTEGER,est REAL,z REAL,error TEXT,
            PRIMARY KEY(config,project,n,trials,loss,beta,stage,phase,b))""")

    def test_independent_null_and_alternatives_and_resume(self):
        pool=SerialPool()
        args=(self.db,pool,"config",stub.PROJECTS[0],60,20,1,100,20261220)
        a=opt.assess(*args)
        self.assertEqual(len(seen),900)  # 1 calibration + 2 null + 6 alternative
        self.assertEqual(len(set(seen)),900)
        self.assertEqual(len(a["conditions"]),6)
        self.assertFalse(any(c["qualified"] for c in a["conditions"]))
        self.assertEqual(a,opt.assess(*args))
        self.assertEqual(len(seen),900)
        self.assertEqual(a["recruitment"],80)
        self.assertEqual(a["scheduled_trials"],1600)
        opt.assess(self.db,pool,"config",stub.PROJECTS[0],60,20,0,100,20261220)
        self.assertEqual(len(set(seen)),1400)  # independent screening

    def test_pareto_and_budget(self):
        def row(n,t,passed=True):
            recruit=20*int(np.ceil(n/.85/20))
            return {"n":n,"trials":t,"recruitment":recruit,"scheduled_trials":recruit*t,
                    "conditions":[{"beta":.3,"loss":loss,"qualified":passed,
                                   "power":{"ci":[.81,.85]}} for loss in opt.LOSSES]}
        f=opt.frontier([row(60,40),row(80,20),row(100,40),row(40,20,False)],.3)
        self.assertEqual([(r["n"],r["trials"]) for r in f],[(60,40),(80,20)])
        projects={p:{"complete":True,"frontiers":{"0.3":f}} for p in stub.PROJECTS}
        self.assertFalse(opt.portfolio_frontier(projects,.3,399))
        q=opt.portfolio_frontier(projects,.3,600)
        self.assertTrue(q)
        self.assertTrue(all(r["total_people_including_pilots"]<=600 for r in q))
        self.assertEqual(opt.frontier([row(60,20,False)],.3),[])


if __name__=="__main__":
    unittest.main()
