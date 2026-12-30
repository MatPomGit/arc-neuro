"""E1.3 scope, freeze gate, production-format and development-only checks."""
import copy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import yaml

PAPER=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(PAPER/"analysis"))
import final_run as f


class FinalRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan=json.loads((PAPER/f.PLAN).read_text())
        cls.model=f.cp_pilot.load(3)

    def test_exact_plan_scope(self):
        f.validate_plan(self.plan)
        for mutate in (lambda p:p["cells"].pop(),lambda p:p.update(primary_cell=1035),
                       lambda p:p["cells"][1].update(R=16),lambda p:p["cells"][0].update(seed=1),
                       lambda p:p["proposed_final_seed"].update(root=3303)):
            plan=copy.deepcopy(self.plan);mutate(plan)
            with self.assertRaises(ValueError):
                f.validate_plan(plan)

    def test_receipt_rejects_wrong_sha_unfrozen_changed_scope_source(self):
        with tempfile.TemporaryDirectory() as td:
            repo=Path(td);paper=repo/"manuscripts"/"MSC-CP-P03"
            for name in f.SOURCE_NAMES:
                out=paper/name;out.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(PAPER/name,out)
            article=yaml.safe_load((PAPER/f.ARTICLE).read_text())
            receipt=dict(freeze="E1.3",owner_decision_date="2026-12-31",primary_cell=1034,
                         final_root=4404,target_mcse=.05,stochastic_pairs=80000,deterministic_pairs=320,
                         sha256={name:f.digest(paper/name) for name in f.SOURCE_NAMES})
            path=paper/f.ARTICLE
            def save():
                article["roadmap"]["results_plan"]=json.dumps(receipt)
                path.write_text(yaml.safe_dump(article),encoding="utf-8")
                return f.digest(path)
            article["evidence"]["study"]["protocol_frozen"]=False
            with self.assertRaises(ValueError):f.verify_receipt(save(),paper)
            article["evidence"]["study"]["protocol_frozen"]=True
            actual=save()
            with self.assertRaises(ValueError):f.verify_receipt("0"*64,paper)
            self.assertEqual(f.verify_receipt(actual,paper)[0],self.plan)
            receipt["primary_cell"]=1035
            with self.assertRaises(ValueError):f.verify_receipt(save(),paper)
            receipt["primary_cell"]=1034
            save()
            (paper/"analysis/simulate.py").write_text("tampered",encoding="utf-8")
            with self.assertRaises(ValueError):f.verify_receipt(save(),paper)

    def test_committed_gate(self):
        with tempfile.TemporaryDirectory() as td:
            repo=Path(td);paper=repo/"manuscripts"/"MSC-CP-P03"
            for name in (f.ARTICLE,*f.SOURCE_NAMES):
                out=paper/name;out.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(PAPER/name,out)
            def git(*args):
                return subprocess.check_output(["git","-C",str(repo),*args],stderr=subprocess.DEVNULL)
            git("init","-q")
            with self.assertRaises(subprocess.CalledProcessError):f.verify_committed(paper)
            git("add",".");git("-c","user.name=Test","-c","user.email=test@example.invalid","commit","-qm","fixture")
            self.assertEqual(f.verify_committed(paper),git("rev-parse","HEAD").decode().strip())
            (paper/f.ARTICLE).write_text("dirty",encoding="utf-8")
            with self.assertRaises(ValueError):f.verify_committed(paper)

    def test_development_smoke_reproduces_primary_pilot(self):
        # This is a previously generated development/pilot fixture, NOT final root.
        cell=self.plan["cells"][34]
        def pilot_noise(cell_id,i):
            return f.cp_pilot.rng(3303,3,cell_id,i,0)
        row=f.run_cell(cell,self.model,pilot_noise,n=200)
        saved=json.loads((PAPER/f.PILOT).read_text())["cells"][34]
        self.assertEqual(row["status"],"OK")
        area=row["summary"]["area"]
        self.assertAlmostEqual(area["difference"],saved["area"]["mean"],places=12)
        self.assertAlmostEqual(area["within_stratum_variance"],saved["area"]["within_stratum_variance"],places=12)
        self.assertAlmostEqual(area["mcse"],saved["area"]["mcse"],places=12)
        self.assertEqual(row["summary"]["persistent"]["arm_means"],[0.,0.])
        self.assertGreater(row["summary"]["persistent"]["difference_ci95"][1],0.)
        np.testing.assert_array_equal(np.array(row["pairs"])[:,:,0].sum(axis=0),saved["secondary_persistent_counts"])

    def test_deterministic_never_calls_rng(self):
        def forbidden(*args):raise AssertionError("deterministic RNG")
        row=f.run_cell(self.plan["cells"][0],self.model,forbidden)
        self.assertEqual(row["status"],"OK")
        self.assertEqual(len(row["pairs"]),8)
        self.assertIsNone(row["summary"]["area"]["mcse"])
        self.assertIsNone(row["summary"]["area"]["precision_met"])

    def test_failure_retains_all_denominators_and_stops(self):
        def forbidden(*args):raise AssertionError("RNG after failure")
        seen=[]
        with patch.object(self.model,"rollout",return_value=np.zeros((1,2))):
            result=f.execute(self.plan,self.model,forbidden,seen.append)
        f.validate_result(result,self.plan)
        self.assertEqual(len(seen),120)
        self.assertEqual(result["run_status"],"FAILED_TECHNICAL")
        self.assertEqual(result["cells"][0]["failures"],1)
        self.assertEqual(result["cells"][0]["unrun"],7)
        self.assertEqual(result["cells"][1]["unrun"],1000)
        self.assertIsNone(result["primary_precision_met"])
        broken=copy.deepcopy(result);broken["run_status"]="COMPLETE"
        with self.assertRaises(ValueError):f.validate_result(broken,self.plan)
        broken=copy.deepcopy(result);broken["cells"].pop()
        with self.assertRaises(ValueError):f.validate_result(broken,self.plan)

    def test_cli_fails_before_seed_access_wrong_receipt_or_overwrite(self):
        with tempfile.TemporaryDirectory() as td:
            out=Path(td)/"test.json"
            args=["final_run.py","--mode","final","--article-sha256","0"*64,"--output",str(out)]
            with patch.object(sys,"argv",args),patch.object(f.np.random,"SeedSequence",side_effect=AssertionError("seed access")):
                with self.assertRaises(ValueError):f.main()
                self.assertFalse(out.exists())
                out.write_text("existing",encoding="utf-8")
                with self.assertRaises(FileExistsError):f.main()
                self.assertEqual(out.read_text(),"existing")


if __name__=="__main__":
    unittest.main()
