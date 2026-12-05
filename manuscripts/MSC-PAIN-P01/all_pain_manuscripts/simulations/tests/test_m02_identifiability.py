"""M02 design audit software regression checks; no human validation."""
import unittest
from m02_identifiability_audit import audit


class DesignAuditTests(unittest.TestCase):
    def test_rank_and_exact_equivalence(self):
        cases = audit()["designs"]
        self.assertEqual(cases["full_factorial"]["feature_matrix_rank"], 6)
        self.assertEqual(cases["confounded_uncertainty_equals_loss"]["feature_matrix_rank"], 5)
        self.assertEqual(cases["no_deservingness_cue"]["feature_matrix_rank"], 4)
        self.assertEqual(cases["confounded_uncertainty_equals_loss"]["kl_uncertainty_to_backlash_nats_per_choice"], 0)
        self.assertEqual(cases["no_deservingness_cue"]["kl_desert_to_null_nats_per_choice"], 0)
