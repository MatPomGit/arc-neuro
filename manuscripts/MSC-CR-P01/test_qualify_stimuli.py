import unittest
from qualify_stimuli import summarize, contrasts, bootstrap_contrasts, simple_interval_gate, _contrasts


class SyntheticTests(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(assessor_id=f"A{d}{r}", family="F01",
                          diagnosticity=d, rhetoric=r,
                          persuasion=3+r+d*r, clarity=5)
                     for d in (0, 1) for r in (0, 1)]

    def test_known_contrasts(self):
        out = summarize(self.rows)
        self.assertEqual(out["persuasion"]["rhetoric"], 1.5)
        self.assertEqual(out["persuasion"]["diagnosticity"], 0.5)
        self.assertEqual(out["persuasion"]["interaction"], 1)
        self.assertEqual(out["clarity"]["rhetoric"], 0)
        self.assertEqual(out["qualification"], "NOT_EVALUATED")

    def test_unequal_counts(self):
        self.assertEqual(contrasts(self.rows, "persuasion")["rhetoric"],
                         contrasts(self.rows + [self.rows[0]]*10, "persuasion")["rhetoric"])

    def test_missing_cell(self):
        with self.assertRaises(ValueError):
            summarize(self.rows[:-1])

    def test_invalid_rating(self):
        self.rows[0]["clarity"] = 8
        with self.assertRaises(ValueError):
            summarize(self.rows)

    def test_assignment_duplicate_and_cross_variant(self):
        for other in (self.rows[0], dict(self.rows[1],
                                       assessor_id=self.rows[0]["assessor_id"])):
            with self.assertRaisesRegex(ValueError, "more than one version"):
                summarize(self.rows + [other])

    def test_assignment_missing_rating_still_counts(self):
        missing = dict(self.rows[0], persuasion=None, clarity=None)
        with self.assertRaisesRegex(ValueError, "more than one version"):
            summarize(self.rows + [missing])

    def test_invalid_assignment(self):
        for changes in ({"family": "F49"}, {"assessor_id": ""},
                        {"assessor_id": " A "}, {"diagnosticity": True}):
            bad = [dict(self.rows[0], **changes)] + self.rows[1:]
            with self.assertRaises(ValueError):
                summarize(bad)

    def test_same_assessor_distinct_family(self):
        extra = dict(self.rows[0], family="F02")
        self.assertEqual(summarize(self.rows + [extra])["qualification"],
                         "NOT_EVALUATED")

    def test_simple_interval_gate_counterexample(self):
        def exact(means):
            return {"status": "CONDITIONAL_DIAGNOSTIC",
                    "intervals": {k: [v, v] for k, v in _contrasts(means).items()}}
        good = exact([3, 4, 3, 4])
        clear = exact([5, 5, 5, 5])
        reversed_effect = exact([2, 5, 4, 3])
        self.assertEqual(_contrasts([2, 5, 4, 3])["rhetoric"], 1)
        self.assertEqual(_contrasts([2, 5, 4, 3])["diagnosticity"], 0)
        self.assertFalse(simple_interval_gate(reversed_effect, clear))
        self.assertTrue(simple_interval_gate(good, clear))
        self.assertFalse(simple_interval_gate(good, None))
        self.assertFalse(simple_interval_gate(good, exact([5, 5.4, 5, 4.6])))
        self.assertEqual(summarize(self.rows)["qualification"], "NOT_EVALUATED")


class BootstrapTests(unittest.TestCase):
    @staticmethod
    def balanced(vary=False):
        rows = []
        # 24 synthetic assessors, 24 families per assessor, 6 per cell;
        # every family is observed three times per cell.
        for i in range(24):
            for j in range(24):
                family = 24 * (i % 2) + j + 1
                d, r = divmod((j + i // 2) % 4, 2)
                offset = (i % 3 + j % 3) / 4 if vary else 0
                rows.append(dict(assessor_id=f"A{i:02d}", family=f"F{family:02d}",
                                 diagnosticity=d, rhetoric=r,
                                 persuasion=3 + r + offset, clarity=5 + offset))
        return rows

    def test_constant_cells_known_zero_width(self):
        rows = self.balanced()
        x = bootstrap_contrasts(rows, "persuasion", replicates=100)
        self.assertEqual(x["estimable"], 100)
        self.assertEqual(x["intervals"]["rhetoric"], [1, 1])
        self.assertEqual(x["intervals"]["interaction"], [0, 0])

    def test_order_and_seed_reproducible(self):
        rows = self.balanced(vary=True)
        a = bootstrap_contrasts(rows, "persuasion", replicates=100)
        b = bootstrap_contrasts(rows[::-1], "persuasion", replicates=100)
        self.assertEqual(a, b)
        self.assertGreater(a["intervals"]["rhetoric"][1],
                           a["intervals"]["rhetoric"][0])

    def test_sparse_replicates_not_qualified(self):
        rows = [dict(assessor_id=f"A{i}", family=f"F{i+1:02d}",
                     diagnosticity=i//2, rhetoric=i%2, persuasion=3)
                for i in range(4)]
        x = bootstrap_contrasts(rows, "persuasion", replicates=200)
        self.assertGreater(x["nonestimable"], 0)
        self.assertIsNone(x["intervals"])
        self.assertEqual(x["estimable"] + x["nonestimable"], 200)
        self.assertEqual(x["status"], "TOO_FEW_ESTIMABLE_REPLICATES")

    def test_single_observed_family_cannot_support_interval(self):
        rows = [dict(row, persuasion=None) if row["family"] != "F01" else row
                for row in self.balanced()]
        x = bootstrap_contrasts(rows, "persuasion", replicates=100)
        self.assertEqual(x["status"], "INSUFFICIENT_OBSERVED_CLUSTERS")
        self.assertEqual(x["attempted"], 0)
        self.assertIsNone(x["intervals"])

    def test_invalid_args_and_duplicate_missing(self):
        rows = self.balanced()
        for arg in (0, 1, True, 2.5):
            with self.assertRaises(ValueError):
                bootstrap_contrasts(rows, "persuasion", replicates=arg)
        with self.assertRaisesRegex(ValueError, "more than one version"):
            bootstrap_contrasts(rows + [dict(rows[0], persuasion=None)], "persuasion")



class BenchmarkTests(unittest.TestCase):
    def test_dataset_balance_and_paired_missingness(self):
        from collections import Counter
        from qualification_benchmark import dataset
        complete = dataset(202612240100, "complete")
        missing = dataset(202612240100, "mcar_10")
        self.assertEqual(len(complete), 576)
        self.assertEqual(Counter((r["diagnosticity"], r["rhetoric"]) for r in complete),
                         {(0, 0): 144, (0, 1): 144, (1, 0): 144, (1, 1): 144})
        for a,b in zip(complete, missing):
            self.assertEqual({k:v for k,v in a.items() if k != "persuasion"},
                             {k:v for k,v in b.items() if k != "persuasion"})
            self.assertIn(b["persuasion"], (None, a["persuasion"]))
        self.assertTrue(all(1 <= r["persuasion"] <= 7 for r in complete))

    def test_benchmark_smoke_reproducibility(self):
        from qualification_benchmark import benchmark
        x = benchmark(2, 39)
        self.assertEqual(x, benchmark(2, 39))
        self.assertEqual(x["status"], "SYNTHETIC_DEVELOPMENT_DIAGNOSTIC")
        for scenario in x["scenarios"].values():
            self.assertEqual(scenario["datasets"], 2)
            for summary in scenario["contrasts"].values():
                self.assertEqual(summary["valid"] + scenario["interval_unavailable"], 2)
                self.assertLessEqual(summary["covered"], summary["valid"])



if __name__ == "__main__":
    unittest.main()
