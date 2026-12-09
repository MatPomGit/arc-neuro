"""Technical qualification regression tests (no participants)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'protocol'))
try:
    from qualification import audit_scenarios, summarize
    from simulator import SCENARIOS
finally:
    sys.path.pop(0)


def sample(repeats, s=1_000_000, a=2_000_000):
    return [{'scenario': scenario, 'variant': variant, 'duration_ns': duration}
            for scenario, steps in SCENARIOS.items()
            for variant, duration in (('S', s), ('A', a))
            for _ in range(repeats * len(steps))]


class QualificationTests(unittest.TestCase):
    def test_all_reachable_outgoing_edges(self):
        rows = audit_scenarios()
        self.assertEqual([r['minimum_actions'] for r in rows], [1, 1, 3, 3])
        self.assertEqual(sum(r['paired_edges_checked'] for r in rows), 32)

    def test_summary_and_minimum_sample(self):
        self.assertTrue(all(r['candidate_software_gate'] == 'NOT_EVALUATED'
                            for r in summarize(sample(29), 29)))
        for row in summarize(sample(30), 30):
            self.assertEqual(row['S']['median_ms'], 1)
            self.assertEqual(row['A']['p95_ms'], 2)
            self.assertEqual(row['candidate_software_gate'], 'PASS')

    def test_latency_and_difference_failures(self):
        for rows in (sample(30, 60_000_000, 60_000_000), sample(30, 1_000_000, 20_000_000)):
            self.assertTrue(all(r['candidate_software_gate'] == 'FAIL'
                                for r in summarize(rows, 30)))

    def test_missing_and_negative_samples_rejected(self):
        with self.assertRaises(ValueError):
            summarize(sample(30)[:-1], 30)
        with self.assertRaises(ValueError):
            summarize(sample(30, -1), 30)


if __name__ == '__main__':
    unittest.main()
