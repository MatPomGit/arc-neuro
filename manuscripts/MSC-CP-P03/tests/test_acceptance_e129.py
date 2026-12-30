"""Independent pre-freeze acceptance and fail-closed mutation cases."""
import copy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import numpy as np

PAPER=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(PAPER/"analysis"))
import acceptance_e129 as a
import full_qualification as q


class AcceptanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest=json.loads((PAPER/"results/full-qualification-e128.json").read_text())

    def test_exact_inventory_and_replay(self):
        actual=a.plan(self.manifest)
        self.assertEqual(actual["primary_cell"],1034)
        self.assertEqual(a.SPEC[1034-1000],(4,1,1.,.025,False,0.))
        self.assertEqual(actual["planned_stochastic_pairs"],80000)
        self.assertEqual(actual["planned_deterministic_pairs"],320)
        self.assertEqual(actual["proposed_final_seed"]["root"],4404)
        self.assertEqual(actual["final_seeds"],"NOT_RUN")
        for r in actual["cells"]:
            if r["mode"]=="deterministic":
                self.assertIsNone(r["R"])
                self.assertIsNone(r["seed"])
            else:
                self.assertEqual(r["R"],1000)
                self.assertLessEqual(r["predicted_mcse"],.05)

    def test_reject_aggregate_and_inventory_mutations(self):
        for mutate in (lambda j:j.update(failed_cells=1),
                       lambda j:j.update(protocol_frozen=True),
                       lambda j:j["cells"].pop(),
                       lambda j:j["cells"][0].update(cell=1001),
                       lambda j:j["cells"][0].update(failures=200),
                       lambda j:j["cells"][0].update(failures=False),
                       lambda j:j["cells"][0].update(max_trajectory_or_area_error=float("nan")),
                       lambda j:j["cells"][0]["area"].update(stratum_means=0),
                       lambda j:j["cells"][0]["area"]["precision_scenarios"]["0.05"].update(required=8)):
            j=copy.deepcopy(self.manifest);mutate(j)
            with self.assertRaises((ValueError,AssertionError)):
                a.plan(j)

    def test_fail_closed_stochastic_zero_variance_and_cap(self):
        row=copy.deepcopy(self.manifest["cells"][1])
        for v in (0.,100.):
            s=dict(mean=row["area"]["mean"],stratum_means=row["area"]["stratum_means"],
                   within_stratum_variance=v,mcse=np.sqrt(v/200),nonzero=row["area"]["nonzero"])
            row["area"].update(s)
            with self.assertRaises(ValueError):
                a.plan_cell(row,a.SPEC[1],(s,row["secondary_persistent_counts"]))

    def test_historical_runner_faults_fail_closed(self):
        original=q.cp_pilot.load(3)
        spec=q.CELLS[1:2]
        for failure in ("nonfinite","shape","error","bad_endpoint","zero_variance"):
            with self.subTest(failure=failure), patch.object(q,"CELLS",spec), patch.object(q.cp_pilot,"load",return_value=original):
                if failure=="zero_variance":
                    actual=q.precision
                    with patch.object(q,"precision",side_effect=lambda d:actual(np.zeros(len(d)))):
                        r=q.run(16)
                    self.assertEqual(r["stochastic_qualified"],0)
                    self.assertIsNone(r["candidate_R"])
                elif failure=="bad_endpoint":
                    with patch.object(original,"extended_endpoints",return_value=(0,0,np.nan,0)):
                        r=q.run(16)
                    self.assertEqual(r["failed_cells"],1);self.assertIsNone(r["candidate_R"])
                else:
                    kwargs={"return_value":np.full((31,2),np.nan)} if failure=="nonfinite" else (
                        {"return_value":np.zeros((2,2))} if failure=="shape" else {"side_effect":FloatingPointError("injected")})
                    with patch.object(original,"rollout",**kwargs):
                        r=q.run(16)
                    self.assertEqual(r["failed_cells"],1)
                    self.assertEqual(r["cells"][0]["failures"],16)
                    self.assertIsNone(r["candidate_R"])


if __name__=="__main__":
    unittest.main()
