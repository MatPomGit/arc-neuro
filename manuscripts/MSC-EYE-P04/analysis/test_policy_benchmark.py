import json
from pathlib import Path
import unittest

import numpy as np
from policy_benchmark import K, POLICIES, SCENARIOS, config, draws, exact, metrics, simulate


class PolicyTest(unittest.TestCase):
    def test_terminal_and_counts(self):
        stream = draws(7, 1000)
        for name in SCENARIOS:
            for policy in POLICIES:
                s = simulate(config(name),policy,stream)
                self.assertTrue(np.all(s["completed"]+s["incorrect"]<=1))
                self.assertTrue(np.all(s["active"]<=K))
                self.assertTrue(np.all(s["needed"]<=s["active"]))
                self.assertTrue(np.all(s["missed"]<=s["needed"]))
                self.assertTrue(np.all(s["hints"] == s["false"]+s["needed"]-s["missed"]))

    def test_static_equals_gate_when_q_low(self):
        c, stream = config("all_low_quality"), draws(5, 512)
        a,b = simulate(c,"static",stream), simulate(c,"gate_high",stream)
        for k in a:
            np.testing.assert_array_equal(a[k],b[k])

    def test_no_effect(self):
        stream = draws(4, 512)
        a = simulate(config("no_effect"),"static",stream)
        for p in POLICIES:
            b = simulate(config("no_effect"),p,stream)
            for k in ("active","needed","completed","incorrect"):
                np.testing.assert_array_equal(a[k],b[k])

    def test_oracle_and_time(self):
        for name in SCENARIOS:
            m=metrics(exact(config(name),"oracle"))
            self.assertEqual(m["false_per_planned"],0.)
            self.assertEqual(m["missed_per_needed"],0.)
        m=metrics(exact(config("heterogeneous_need_onset"),"time_only"))
        self.assertGreater(m["false_per_planned"],0.)

    def test_analytic_closed_form(self):
        c=config("nominal")
        c["late_thresholds"]=(0,0) # all trials need help at every active tick
        m=metrics(exact(c,"static"))
        terminal=1-(1-.04-.025)**K
        self.assertAlmostEqual(m["completion"],terminal*.04/(.04+.025))
        self.assertAlmostEqual(m["incorrect"],terminal*.025/(.04+.025))
        self.assertAlmostEqual(m["timeout"],1-terminal)

    def test_archive(self):
        data=json.loads((Path(__file__).parent.parent/"results/policy-benchmark.json").read_text())
        self.assertEqual(len(data["test_results"]),len(SCENARIOS)*len(POLICIES))
        self.assertEqual(data["selected_gate"],"gate_high")
        self.assertNotEqual(data["test_seed"],data["calibration_seed"])
        for r in data["test_results"]:
            m=r["simulated"]
            self.assertAlmostEqual(m["completion"]+m["incorrect"]+m["timeout"],1.)
            self.assertAlmostEqual(m["coverage_needed"]+m["missed_per_needed"],1.)
            if r["policy"]=="static":
                self.assertTrue(r["comparison"]["conjunction_mc"])
        self.assertLess(data["max_mc_standardized_error_over_raw_fields"],5.)


if __name__=="__main__":
    unittest.main()
