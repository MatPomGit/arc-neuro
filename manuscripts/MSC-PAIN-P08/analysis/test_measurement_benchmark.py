import csv
import json
from pathlib import Path
import unittest

import numpy as np
from measurement_benchmark import SCENARIOS, SD_MIN, bootstrap, contrast, exact_grid, generate, marginal, repetition_planning, sharp_bounds


class MeasurementTests(unittest.TestCase):
    def test_linear_attenuation(self):
        for e in (0.,.5,1.,2.):
            a=marginal(50,e,.5)
            self.assertAlmostEqual(a["standardized_effect"],.5/np.sqrt(1+e**2))
        self.assertIsNone(marginal(110,0.,.5)["standardized_effect"])

    def test_grid(self):
        rows=exact_grid()
        self.assertEqual(len(rows),1200)
        self.assertEqual(sum(r["latent_difference"]==0 and
                             abs(r["observed_difference"])>=.1 for r in rows),230)
        self.assertEqual(sum(r["latent_difference"]*r["observed_difference"]<0 for r in rows),92)

    def test_bound_and_baseline_all(self):
        base,post,obs=generate(SCENARIOS["mnar"],20,np.random.default_rng(42))
        full=contrast(base,post,np.ones_like(obs),20)
        lo,hi=sharp_bounds(base,post,obs,20)
        self.assertLessEqual(lo,full)
        self.assertGreaterEqual(hi,full)
        # Force two missing endpoint components and enumerate all four corners.
        obs=np.ones_like(obs); obs[3,0]=False; obs[25,1]=False
        lo,hi=sharp_bounds(base,post,obs,20)
        candidates=[]
        for x,y in ((0,0),(0,100),(100,0),(100,100)):
            p=post.copy(); p[3,0]=x; p[25,1]=y
            candidates.append(contrast(base,p,np.ones_like(obs),20))
        self.assertAlmostEqual(lo,min(candidates))
        self.assertAlmostEqual(hi,max(candidates))

    def test_bootstrap_against_direct_resampling(self):
        n,B=20,200
        base,post,obs=generate(SCENARIOS["mcar"],n,np.random.default_rng(8))
        r=bootstrap(base,post,obs,n,np.random.default_rng(4),B)
        self.assertIsNotNone(r)
        rng=np.random.default_rng(4)
        ids=np.column_stack((rng.integers(0,n,(B,n)),rng.integers(n,2*n,(B,n))))
        estimates=[contrast(base[x],post[x],obs[x],n) for x in ids]
        estimates=[x for x in estimates if x is not None]
        self.assertEqual(len(estimates),r[5])
        np.testing.assert_allclose(np.quantile(estimates,[.025,.975]),r[1:3],rtol=0,atol=1e-12)

    def test_undefined(self):
        base,post,obs=generate(SCENARIOS["near_degenerate"],20,np.random.default_rng(9))
        self.assertIsNone(contrast(base,post,obs,20))
        self.assertIsNone(sharp_bounds(base,post,obs,20))
        self.assertIsNone(bootstrap(base,post,obs,20,np.random.default_rng(10),200))
        base,post,obs=generate(SCENARIOS["matched_null"],20,np.random.default_rng(9))
        obs[:20]=False
        self.assertIsNone(contrast(base,post,obs,20))

    def test_repetition_planning(self):
        rows=repetition_planning()
        independent={x["items"]:x for x in rows if x["error_correlation"]==0}
        self.assertEqual([independent[m]["ideal_total_rounded_20"] for m in (1,4,8)],[520,140,80])
        shared=[x for x in rows if x["error_correlation"]==1]
        self.assertTrue(all(x["ideal_total_rounded_20"]==520 for x in shared))
        self.assertTrue(all(x["equal_latent_effect_apparent_gap"]==shared[0]["equal_latent_effect_apparent_gap"] for x in shared))

    def test_archived(self):
        p=Path(__file__).parent.parent/"results"
        d=json.loads((p/"measurement-benchmark.json").read_text())
        self.assertEqual(len(d["simulation"]),16)
        with (p/"measurement-grid.csv").open(newline="",encoding="utf-8") as f:
            self.assertEqual(len(list(csv.DictReader(f))),1200)
        for a in d["simulation"]:
            self.assertEqual(a["truth_in_bounds"],a["bound_replays"])
            if a["scenario"]=="near_degenerate":
                self.assertEqual(a["valid_studies"],0)


if __name__=="__main__":
    unittest.main()
