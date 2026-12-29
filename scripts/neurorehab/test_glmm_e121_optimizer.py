"""Numerical orchestration tests. Mock GLMM fits; never evidence of GLMM power."""
import hashlib
import multiprocessing
import os
import tempfile
from concurrent.futures import ProcessPoolExecutor
from functools import partial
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


def crash_once(task):
    value, marker = task
    if value == 3:
        try:
            with open(marker, "x"):
                pass
        except FileExistsError:
            pass
        else:
            os._exit(9)
    return value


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

    def test_spawn_pool_recovers_abrupt_worker_exit(self):
        factory = partial(ProcessPoolExecutor,
                          mp_context=multiprocessing.get_context("spawn"))
        with tempfile.TemporaryDirectory() as tmp:
            marker = str(Path(tmp) / "crashed")
            with opt.RecoveringPool(4, factory=factory) as pool:
                results = list(pool.map(crash_once,
                               ((i,marker) for i in range(24)),chunksize=1))
                self.assertEqual(results, list(range(24)))
                self.assertEqual(pool.workers,2)
            self.assertTrue(Path(marker).exists())

    def test_partial_checkpoint_is_flushed(self):
        class PartialPool:
            def map(self, fn, tasks, chunksize):
                for i, task in enumerate(tasks):
                    if i == 3:
                        raise RuntimeError("interrupted")
                    yield fn(task)
        args=("config",stub.PROJECTS[0],60,20,0.,.3,1,2,10,20261220)
        with self.assertRaises(RuntimeError):
            opt.get_fits(self.db,PartialPool(),*args)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM fits").fetchone()[0],3)
        rows=opt.get_fits(self.db,SerialPool(),*args)
        self.assertEqual(len(rows),10)
        self.assertEqual(len(seen),10)

    def test_legacy_checkpoint_requires_exact_config(self):
        import json
        config={"code":"new","generator":opt.LEGACY_GENERATOR[0],
                "baseline":opt.LEGACY_BASELINE[0],"seed":123}
        old=json.dumps(dict(config,code=opt.LEGACY_CODE[0]),sort_keys=True)
        self.db.execute("INSERT INTO fits VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                        (old,stub.PROJECTS[0],60,20,0.,.3,1,2,0,.3,1.,None))
        self.assertEqual(opt.checkpoint_key(self.db,config,True),old)
        self.assertNotEqual(opt.checkpoint_key(self.db,config,False),old)
        with self.assertRaises(ValueError):
            opt.checkpoint_key(self.db,dict(config,seed=456),True)
        with self.assertRaises(ValueError):
            opt.checkpoint_key(self.db,dict(config,generator="changed"),True)

    def test_deterministic_vb_start_is_fixed_and_restored(self):
        class FakeGLMM:
            k_fep, k_vcp, k_vc = 4, 2, 20
            def fit_vb(self, **kwargs):
                return kwargs
        original = FakeGLMM.fit_vb
        captured = []
        def replicate(task):
            captured.append(FakeGLMM().fit_vb(minim_opts={"maxiter":500}))
            return task[4], .4, 2., None
        with patch.object(stub,"BinomialBayesMixedGLM",FakeGLMM,create=True), \
                patch.object(stub,"replicate",replicate):
            task=(stub.PROJECTS[0],60,20,0.,.4,1,2,0,20261230,True)
            opt.fit(task)
            opt.fit(task)
        self.assertIs(FakeGLMM.fit_vb,original)
        self.assertEqual(len(captured),2)
        for kwargs in captured:
            np.testing.assert_array_equal(kwargs["mean"],np.zeros(26))
            np.testing.assert_array_equal(kwargs["sd"],np.full(26,np.exp(-.5)))
            self.assertEqual(kwargs["minim_opts"],{"maxiter":500})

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
