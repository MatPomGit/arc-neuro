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
    return [{'scenario': scenario, 'variant': variant, 'block': block, 'step': step,
             'invoke_ns': 0, 'callback_ns': 0, 'committed_ns': 0,
             'configured_ns': 0, 'idle_ns': duration, 'duration_ns': duration}
            for scenario, steps in SCENARIOS.items()
            for variant, duration in (('S', s), ('A', a))
            for block in range(repeats) for step in range(len(steps))]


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

    def test_duplicate_and_unknown_keys(self):
        rows = sample(30)
        for bad in (rows[:-1] + [rows[0]], rows + [dict(rows[0], variant='X')],
                    [dict(rows[0], block=True)] + rows[1:]):
            with self.assertRaises(ValueError):
                summarize(bad, 30)

    def test_inconsistent_timestamps(self):
        rows = sample(30)
        for patch in ({'committed_ns': 2_000_000}, {'duration_ns': 1}, {'idle_ns': 1.5}):
            with self.assertRaises(ValueError):
                summarize([dict(rows[0], **patch)] + rows[1:], 30)

    def test_component_summary(self):
        rows = sample(30)
        for row in rows:
            row['committed_ns'] = 250_000
            row['configured_ns'] = 500_000
        for cell in summarize(rows, 30):
            self.assertEqual(cell['S']['callback_to_commit_return']['median_ms'], .25)
            self.assertEqual(cell['S']['configured_to_idle']['median_ms'], .5)


if __name__ == '__main__':
    unittest.main()
