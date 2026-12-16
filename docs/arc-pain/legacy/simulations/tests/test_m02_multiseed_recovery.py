"""M02 synthetic finite-sample recovery regression tests."""
import unittest
from m02_multiseed_recovery import (GENERATORS, candidates, make_designs,
                                    run, summarize, wilson_interval, probability)


class RecoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = run(seed_count=3, repeats=4, flip_rates=(0.0,))
        cls.summary = summarize(cls.ledger)

    def test_every_seed_design_generator_is_in_ledger(self):
        self.assertEqual(len(self.ledger), 3 * 3 * len(GENERATORS))
        self.assertTrue(all(r["test_contexts"] > 0 and r["train_contexts"] > 0 for r in self.ledger))

    def test_exact_equivalence_is_reported_as_ambiguous(self):
        rows = [r for r in self.ledger if r["design"] == "confounded_uncertainty_equals_loss"
                and r["generator"] == "uncertainty"]
        self.assertEqual(len(rows), 3)
        self.assertTrue(all(r["family_tie"] for r in rows))
        self.assertTrue(all(r["recovered"] == 0 for r in rows))
        self.assertTrue(all("backlash" in r["tied_families"] and "uncertainty" in r["tied_families"] for r in rows))

    def test_no_desert_cue_is_ambiguous(self):
        rows = [r for r in self.ledger if r["design"] == "no_deservingness_cue"
                and r["generator"] == "desert"]
        self.assertTrue(all(r["selected_family"] not in ("null", "desert") or r["family_tie"] for r in rows))
        for option in make_designs()["no_deservingness_cue"]:
            self.assertEqual(probability(option, "desert", 1.5, 1.25),
                             probability(option, "null", 0.0, 1.25))

    def test_out_of_family_generator_is_not_claimed_recovered(self):
        rows = [r for r in self.ledger if r["generator"] == "mixture"]
        self.assertTrue(all(r["recovered"] is None and r["selected_matches_generator"] is None for r in rows))

    def test_summary_and_intervals(self):
        self.assertEqual(len(self.summary["summary"]), 18)
        self.assertEqual(wilson_interval(0, 0), [None, None])
        self.assertTrue(all(0 <= r["mean_heldout_selected_log_loss"] < 2 for r in self.summary["summary"]))

    def test_reproducible(self):
        self.assertEqual(self.ledger, run(seed_count=3, repeats=4, flip_rates=(0.0,)))

    def test_null_model_has_no_weight_grid(self):
        self.assertEqual(len([x for x in candidates() if x[0] == "null"]), 6)
        self.assertEqual(len(make_designs()["full_factorial"]), 32)


if __name__ == "__main__":
    unittest.main()
