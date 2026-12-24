import unittest
from copy import deepcopy
from t03_acceptance import METRICS, evaluate, evaluate_repeats


class AcceptanceTests(unittest.TestCase):
    def setUp(self):
        # Artificial numbers, not approved acoustic limits or measured data.
        self.limits = {k: 10 for k in METRICS}
        self.measurements = {k: {"value": 8, "uncertainty": 2} for k in METRICS}
        self.key = "onset_error_ms"

    def test_exact_boundary_and_no_exposure(self):
        result = evaluate(self.measurements, self.limits)
        self.assertEqual(result["numeric_acceptance"], "PASS")
        self.assertEqual(result["physical_qualification"], "NOT_VERIFIED")
        self.assertFalse(result["participant_ready"])

    def test_inconclusive(self):
        self.measurements[self.key]["value"] = 11
        self.assertEqual(evaluate(self.measurements, self.limits)["numeric_acceptance"], "INCONCLUSIVE")

    def test_failure_dominates_missing(self):
        self.measurements[self.key]["value"] = 13
        del self.measurements["drift_ms"]
        self.assertEqual(evaluate(self.measurements, self.limits)["numeric_acceptance"], "FAIL")

    def test_missing_limit_and_missing_measurement(self):
        for measurements, limits in (({}, self.limits), (self.measurements, {})):
            self.assertEqual(evaluate(measurements, limits)["numeric_acceptance"], "NOT_VERIFIED")

    def test_invalid_inputs(self):
        for value in (float("nan"), float("inf"), True, -1, 10**400, "8"):
            self.measurements[self.key]["value"] = value
            self.assertEqual(evaluate(self.measurements, self.limits)["numeric_acceptance"], "NOT_VERIFIED")
        self.measurements[self.key] = {"value": 8, "uncertainty": -1}
        self.assertEqual(evaluate(self.measurements, self.limits)["numeric_acceptance"], "NOT_VERIFIED")

    def test_signed_leakage(self):
        self.measurements["leakage_L_to_R_db"] = {"value": -40, "uncertainty": 2}
        self.limits["leakage_L_to_R_db"] = -38
        self.assertEqual(evaluate(self.measurements, self.limits)["numeric_acceptance"], "PASS")

    def test_unknown_metric(self):
        with self.assertRaises(ValueError):
            evaluate({"typo": {}}, self.limits)
        with self.assertRaises(ValueError):
            evaluate([], self.limits)


    def test_signed_and_unsigned_guard_band_grid(self):
        for key, limit in ((self.key, 10), ("leakage_L_to_R_db", -40)):
            self.limits[key] = limit
            for delta in range(-4, 5):
                for uncertainty in range(4):
                    low, high = delta - uncertainty, delta + uncertainty
                    expected = "PASS" if high <= 0 else "FAIL" if low > 0 else "INCONCLUSIVE"
                    self.measurements[key] = {"value": limit + delta, "uncertainty": uncertainty}
                    with self.subTest(key=key, delta=delta, uncertainty=uncertainty):
                        self.assertEqual(evaluate(self.measurements, self.limits)["checks"][key],
                                         expected)
            self.limits[key] = 10
            self.measurements[key] = {"value": 8, "uncertainty": 2}

    def test_all_repeats_pass_without_exposure_readiness(self):
        repetitions = {"r1": self.measurements, "r2": deepcopy(self.measurements)}
        result = evaluate_repeats(repetitions, ["r1", "r2"], self.limits)
        self.assertEqual(result["numeric_acceptance"], "PASS")
        self.assertEqual(result["repeat_statuses"], {"r1": "PASS", "r2": "PASS"})
        self.assertEqual(result["missing_repeats"], [])
        self.assertEqual(result["physical_qualification"], "NOT_VERIFIED")
        self.assertFalse(result["participant_ready"])

    def test_repeated_failure_cannot_be_averaged_away(self):
        bad = deepcopy(self.measurements)
        good = deepcopy(self.measurements)
        bad[self.key] = {"value": 13, "uncertainty": 2}
        good[self.key] = {"value": 1, "uncertainty": 0}
        result = evaluate_repeats({"r1": good, "r2": bad}, ["r1", "r2", "r3"], self.limits)
        self.assertEqual(result["numeric_acceptance"], "FAIL")
        self.assertEqual(result["checks"][self.key], "FAIL")
        self.assertEqual(result["repeat_statuses"]["r3"], "NOT_VERIFIED")
        self.assertEqual(result["missing_repeats"], ["r3"])

    def test_missing_repeat_dominates_inconclusive(self):
        self.measurements[self.key]["value"] = 11
        result = evaluate_repeats({"r1": self.measurements}, ["r1", "r2"], self.limits)
        self.assertEqual(result["numeric_acceptance"], "NOT_VERIFIED")
        self.assertEqual(result["repeat_statuses"]["r1"], "INCONCLUSIVE")
        self.assertEqual(result["repeat_statuses"]["r2"], "NOT_VERIFIED")

    def test_uncertainty_overlap_persists_with_complete_repeats(self):
        uncertain = deepcopy(self.measurements)
        uncertain[self.key] = {"value": 10, "uncertainty": 1}
        result = evaluate_repeats({"r1": self.measurements, "r2": uncertain},
                                  ["r1", "r2"], self.limits)
        self.assertEqual(result["numeric_acceptance"], "INCONCLUSIVE")
        self.assertEqual(result["checks"][self.key], "INCONCLUSIVE")

    def test_repeat_identity_guards(self):
        for expected in ([], ["r1", "r1"], [""], [1], ["r1 "], "r1"):
            with self.subTest(expected=expected), self.assertRaises(ValueError):
                evaluate_repeats({}, expected, self.limits)
        with self.assertRaises(ValueError):
            evaluate_repeats({"unexpected": self.measurements}, ["r1"], self.limits)
        with self.assertRaises(ValueError):
            evaluate_repeats([], ["r1"], self.limits)


if __name__ == "__main__":
    unittest.main()
