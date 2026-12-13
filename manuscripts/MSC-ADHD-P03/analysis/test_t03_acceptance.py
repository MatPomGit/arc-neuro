import unittest
from t03_acceptance import METRICS, evaluate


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


if __name__ == "__main__":
    unittest.main()
