"""T03 regression tests: python -m unittest discover -s manuscripts/MSC-ADHD-P09/tests/synthetic."""
import math
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "analysis"))
from replay import load_config, recover, track, summarize, weighted_quantile, describe, Pair, Result, scenarios


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.cfg = load_config()
        self.cfg["bootstrap"] = 100

    def test_reference_and_boundary(self):
        c = self.cfg
        self.assertEqual(track(c, 3000), Result("observed", 3000, 5000))
        self.assertEqual(track(c, 18000), Result("observed", 18000, 20000))
        self.assertEqual(track(c, 19000), Result("censored"))
        self.assertEqual(track(c, None), Result("censored"))

    def test_clock(self):
        c = self.cfg
        self.assertEqual(track(c, 3000, offset=500, ppm=300), track(c, 3000))
        self.assertEqual(track(c, 3000, anchor_error=150).status, "invalid")
        self.assertEqual(track(c, 3000, jitter=80), track(c, 3000, jitter=80))

    def test_frequency_and_jitter_oracle(self):
        c = self.cfg
        for period in (125,500,1000):
            with self.subTest(period=period):
                self.assertEqual(track(c,3000,period=period), Result("observed",3000,5000))
        class FixedJitter:
            def uniform(self, low, high):
                return high
        # All timestamps are delayed 80 ms, so the first stable grid update is 4000.
        self.assertEqual(track(c,3000,jitter=80,rng=FixedJitter()), Result("observed",4000,6000))

    def test_quality_and_stop(self):
        c = self.cfg
        self.assertEqual(track(c, 3000, period=1500).status, "invalid")
        self.assertEqual(track(c, 3000, gap=(2000,4000)).status, "invalid")
        self.assertEqual(track(c, 3000, gap=(6000,8000)), Result("observed",3000,5000))
        self.assertEqual(track(c, 3000, stop_ms=5000), Result("stop",stop=True))
        self.assertEqual(track(c, 3000, stop_ms=5001), Result("observed",3000,5000,True))
        self.assertEqual(recover([float("nan")]*20,c).status, "invalid")

    def test_participant_weighting_and_ties(self):
        self.assertEqual(weighted_quantile([[0]*99,[100]],.5), 0)
        self.assertEqual(weighted_quantile([[0]*99,[100]],.51), 100)
        self.assertEqual(weighted_quantile([[100]*99,[0]],.5), 0)
        self.assertEqual(weighted_quantile([[0],[100,100],[100]],.5), 100)

    def test_hoeffding_not_degenerate(self):
        d = describe([[500],[0,0]],500)
        self.assertEqual(d["share_in_margin"],1)
        self.assertLess(d["hoeffding_95"][0],1)
        self.assertEqual(d["hoeffding_95"][1],1)
        self.assertAlmostEqual(d["hoeffding_95"][0],max(0,1-math.sqrt(math.log(40)/4)))
        self.assertIsNone(describe([[0]],500)["hoeffding_95"])
        self.assertEqual(describe([[501]],500)["share_in_margin"],0)

    def test_scenarios_and_reproducibility(self):
        c = self.cfg
        cases = dict(scenarios(c))
        a = summarize(cases["identity"],c)
        self.assertEqual(a["D_ms"],0)
        self.assertTrue(a["bootstrap_degenerate"])
        self.assertIsNone(a["h1_supported"])
        self.assertIsNone(a["stable"])
        self.assertEqual(a,summarize(cases["identity"],c))
        self.assertEqual(summarize(cases["context_delay"],c)["D_ms"],1000)
        self.assertEqual(summarize(cases["calibrated_clock"],c)["D_ms"],0)
        self.assertIsNone(summarize(cases["one_missing"],c)["D_ms"])
        self.assertEqual(summarize(cases["censor"],c)["contexts"]["1"]["status_disagreement"],1)
        self.assertFalse(summarize(cases["censor"],c)["contexts"]["1"]["quality_gate"])
        self.assertEqual(summarize(cases["selective_loss"],c)["common_n"],c["participants"]//2)

    def test_pairing_and_denominators(self):
        c = self.cfg
        a = Result("observed",1000,3000)
        b = Result("observed",2000,4000)
        pairs = [Pair("a","s","e",0,a,b),Pair("a","t","e",1,a,b),
                 Pair("b","s","e",0,None,None,"not_done"),
                 Pair("b","t","e",1,Result("missing"),a)]
        out = summarize(pairs,c)
        self.assertEqual(out["common_n"],1)
        self.assertIsNone(out["ci95"])
        self.assertEqual(out["contexts"]["0"]["counts"]["scheduled"],2)
        self.assertEqual(out["contexts"]["0"]["availability"],1)
        self.assertEqual(out["contexts"]["1"]["one_missing_fraction"],.5)
        with self.assertRaisesRegex(ValueError,"duplicate"):
            summarize(pairs+[pairs[0]],c)
        self.assertIsNone(summarize([],c)["contexts"]["0"]["availability"])
        self.assertFalse(summarize([],c)["contexts"]["0"]["quality_gate"])

    def test_invalid_synthetic_results(self):
        c = self.cfg
        good = Result("observed",1000,3000)
        for bad in (Result("observed",19000,19000), Result("observed",1500,3500),
                    Result("observed",0,2000), Result("observed",1000,4000),
                    Result("stop",stop=False)):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                summarize([Pair("a","s","e",0,good,bad)],c)
        out = summarize([Pair("a","s","e",0,good,Result("stop",stop=True))],c)
        self.assertEqual(out["contexts"]["0"]["counts"]["stop_flag"],1)

    def test_zero_width_ci_without_constant_bootstrap(self):
        c = dict(self.cfg, bootstrap=5000)
        a = Result("observed",1000,3000)
        pairs = [Pair(str(i),str(context),"e",context,a,
                      Result("observed",2000,4000) if context and i else a)
                 for i in range(8) for context in (0,1)]
        out = summarize(pairs,c)
        self.assertEqual(out["D_ms"],1000)
        self.assertFalse(out["bootstrap_degenerate"])
        self.assertTrue(out["ci95_zero_width"])
        self.assertTrue(out["ci90_zero_width"])
        self.assertIsNone(out["h1_supported"])
        self.assertIsNone(out["stable"])
        self.assertTrue(all(v is None for v in out["sensitivity_m_ci_only"].values()))

    def test_nondegenerate_paired_bootstrap(self):
        c = self.cfg
        a = Result("observed",1000,3000)
        pairs = []
        for i in range(5):
            for context in (0,1):
                shift = i*1000 if context else 0
                b = Result("observed",1000+shift,3000+shift)
                pairs.append(Pair(str(i),str(context),"e",context,a,b))
        out = summarize(pairs,c)
        self.assertEqual(out["D_ms"],2000)
        self.assertFalse(out["bootstrap_degenerate"])
        self.assertEqual(out["bootstrap_replicates"],100)
        self.assertFalse(out["stable"])


if __name__ == "__main__":
    unittest.main()
