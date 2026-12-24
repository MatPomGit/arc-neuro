import unittest
import numpy as np
from smoke import observation_masks
from sensitivity import summarize, wilson


class SensitivityTests(unittest.TestCase):
    def setUp(self):
        self.baseline = np.r_[np.ones(100), -np.ones(100)]
        self.y = np.tile([0, 1, 0], 200 * 14)
        self.opportunity = np.ones(200 * 42, dtype=bool)

    def mask(self, mechanism, loss=.25, jitter=0.):
        return observation_masks(np.random.default_rng(42), self.baseline, self.y,
                                 self.opportunity, loss, mechanism, jitter, 42)

    def test_reference_random_stream_and_monotonic_loss(self):
        reference, temporal = self.mask("MCAR")
        expected = np.random.default_rng(42).random((200, 14, 4)) >= .25
        np.testing.assert_array_equal(reference, expected)
        self.assertTrue(temporal.all())
        low, _ = self.mask("MCAR", .1)
        high, _ = self.mask("MCAR", .4)
        self.assertTrue(np.all(~high | reference))
        self.assertTrue(np.all(~reference | low))

    def test_mar_and_mnar_selection(self):
        mar, _ = self.mask("MAR")
        self.assertLess(mar[:100].mean(), mar[100:].mean())
        mnar, _ = self.mask("MNAR")
        self.assertLess(mnar[:, :, 2].mean(), mnar[:, :, 1].mean())
        self.assertLess(mnar[:, :, 2].mean(), mnar[:, :, 3].mean())

    def test_jitter_only_filters_eligibility(self):
        reference, _ = self.mask("MCAR")
        observed, temporal = self.mask("MCAR", jitter=1.2)
        np.testing.assert_array_equal(observed, reference)
        self.assertGreater(temporal.mean(), .75)
        self.assertLess(temporal.mean(), .9)
        self.assertEqual(len(temporal), 200 * 42)
        np.testing.assert_array_equal(temporal, self.mask("MCAR", jitter=1.2)[1])

    def test_invalid_parameters(self):
        for mechanism, loss, jitter in (("bad", .25, 0.), ("MCAR", -1, 0.), ("MCAR", .25, 2.)):
            with self.assertRaises(ValueError):
                self.mask(mechanism, loss, jitter)

    def test_report_counts_and_paired_differences(self):
        common = dict(prompt_loss=.25, temporal_eligible=1., opportunity_rate=.5,
                      test_windows=10, test_event_prevalence=.4,
                      test_people_excluded=0, train_people_excluded=0)
        rows = [dict(common, seed=1, delta_b=.2, ci=[.1,.3]),
                dict(common, seed=2, delta_b=-.1, ci=[-.2,-.01]),
                dict(seed=3, error="failed")]
        reference = [dict(seed=1, delta_b=.1), dict(seed=2, delta_b=0.)]
        summary = summarize(rows, reference)
        self.assertEqual((summary["requested"], summary["completed"]), (3, 2))
        self.assertEqual(summary["positive_rejections"], 1)
        self.assertEqual(summary["two_sided_exclusions"], 2)
        self.assertAlmostEqual(summary["paired_delta_vs_reference"], 0.)
        self.assertAlmostEqual(wilson(0,20)[1], .161125158, places=8)


if __name__ == "__main__":
    unittest.main()
