"""Deterministic synthetic technical checks, not a power study."""
import sys
import unittest
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'analysis'))
from simulate_w import Config, analyze, classify_y, composite, diagnostics, estimator_rows, generate
from simulate import counts

SEED = 20261214
BASE = Config(availability=1, selection=0, stop_base=0, stop_action=0,
              stop_context=0, withdrawal=0, withdrawal_stop=0, joint_loss=0)


class CompositeTests(unittest.TestCase):
    def test_truth_table(self):
        expected = {(0, True): 0, (0, False): 0, (0, None): 0,
                    (1, True): 0, (1, False): 1, (1, None): None,
                    (None, True): 0, (None, False): None, (None, None): None}
        for (y, stop), w in expected.items():
            with self.subTest(y=y, stop=stop):
                self.assertEqual(composite(y, stop), w)

    def test_schedule_and_reproducibility(self):
        p = generate(4, BASE, SEED)
        self.assertEqual(p, generate(4, BASE, SEED))
        for rows in p:
            self.assertEqual([r.t for r in rows], list(range(40)))
            self.assertTrue(all(sum(r.c for r in rows[t:t+4]) == 2 for t in range(0,40,4)))
            self.assertTrue(all(r.status == 'ALLOCATED' for r in rows))
            self.assertEqual(rows[20].last_a, .5)
        retained = generate(4, replace(BASE, retention=1), SEED)
        self.assertTrue(all(r[20].last_a == r[19].a for r in retained))
        self.assertEqual([[r.c for r in x] for x in p], [[r.c for r in x] for x in retained])

    def test_stop_ends_session(self):
        p = generate(4, replace(BASE, stop_base=1), SEED)
        for rows in p:
            self.assertEqual([r.t for r in rows if r.a is not None], [0,20])
            self.assertTrue(all(r.w == 0 and r.actual_stop for r in rows if r.a is not None))
            self.assertEqual(rows[1].status, 'SESSION_ENDED')
            self.assertIsNone(rows[1].w)

    def test_withdrawal(self):
        p = generate(3, replace(BASE, withdrawal=1), SEED)
        for rows in p:
            self.assertEqual(rows[0].status, 'ALLOCATED')
            self.assertTrue(all(r.status == 'WITHDRAWN' and r.a is None for r in rows[1:]))

    def test_unavailable_empty_clusters(self):
        cfg = replace(BASE, availability=0)
        p = generate(3, cfg, SEED)
        self.assertEqual(estimator_rows(p), [[], [], []])
        self.assertIsNone(analyze(p, cfg, 39, SEED)['estimate'])
        self.assertTrue(all(r.status == 'UNAVAILABLE' for rows in p for r in rows))

    def test_joint_log_loss(self):
        p = generate(4, replace(BASE, joint_loss=1), SEED)
        self.assertTrue(all(r.w is None and r.stop is None and r.joint_loss for rows in p for r in rows))
        self.assertTrue(all(r.latent_w in (0,1) for rows in p for r in rows))
        self.assertEqual(sum(v[0] for person in counts(estimator_rows(p)) for v in person), 160)

    def test_execution_failure(self):
        cfg = replace(BASE, execution_failure=1)
        p = generate(8, cfg, SEED)
        for r in (r for rows in p for r in rows if r.a is not None):
            self.assertTrue(r.execution_failure)
            self.assertIsNone(r.w)
            self.assertEqual(r.y_status, 'TRUNCATED')
        result = analyze(p, cfg, 39, SEED)
        self.assertTrue(result['hypothetical_scenario'])
        self.assertTrue(result['execution_failure_realized'])
        self.assertFalse(result['q_matches_joint_loss_design'])
        self.assertIsNone(result['h1_decision'])

    def test_reference_null_and_ht_bootstrap(self):
        cfg = replace(BASE, d0=0, d1=0, heterogeneity=0)
        p = generate(12, cfg, SEED)
        out = analyze(p, cfg, 39, SEED+1)
        self.assertEqual(out['reference_on_histories'][0], (0.,0.))
        self.assertIsNotNone(out['estimate'])
        self.assertIsNotNone(out['ci'])
        self.assertAlmostEqual(out['estimate'][0], out['estimate'][2])
        self.assertAlmostEqual(out['estimate'][0], out['estimate'][3])
        self.assertEqual(out, analyze(p, cfg, 39, SEED+1))
        self.assertIsNone(out['h1_decision'])

    def test_observed_stop_overrides_missing_y(self):
        cfg = replace(BASE, stop_base=1, component_loss=.5)
        rows = [r for p in generate(8, cfg, SEED) for r in p if r.a is not None]
        examples = [r for r in rows if r.stop is True and r.y is None]
        self.assertTrue(examples)
        self.assertTrue(all(r.w == 0 for r in examples))

    def test_selection_and_history(self):
        cfg = replace(BASE, availability=.5, selection=.8)
        p = generate(8, cfg, SEED)
        control = generate(8, replace(cfg, selection=0), SEED)
        self.assertNotEqual(p, control)
        self.assertTrue(any(r.status == 'UNAVAILABLE' for rows in p for r in rows))
        self.assertTrue(any(r.status == 'ALLOCATED' for rows in p for r in rows))
        self.assertEqual([[r.c for r in x] for x in p], [[r.c for r in x] for x in control])

    def test_mar_h_and_mnar_diagnostics(self):
        for mechanism in ('MCAR', 'MAR', 'MAR_H', 'MNAR'):
            cfg = replace(BASE, joint_loss=.25, mechanism=mechanism)
            p = generate(12, cfg, SEED)
            rows = estimator_rows(p)
            self.assertTrue(any(r[8] is None for person in rows for r in person))
            self.assertEqual(sum(v[0] for person in counts(rows, mechanism == 'MAR_H') for v in person), 480)
            out = analyze(p, cfg, 39, SEED+1)
            self.assertIsNotNone(out['estimate'])
            self.assertFalse(out['observation_model_qualified'])
            self.assertIsNone(out['h1_decision'])

    def test_execution_loss_counterexample(self):
        # 2 STOP, 4 non-STOP successes, 4 non-STOP failures; half of
        # each non-STOP group loses execution, all STOP outcomes observed.
        truth = Fraction(4, 10)
        observed = Fraction(2, 6)
        self.assertEqual(observed - truth, -Fraction(1, 15))
        self.assertEqual(Fraction(2, 4), Fraction(1, 2))
        self.assertEqual(Fraction(4, 6), Fraction(2, 3))
        cfg = replace(BASE, execution_failure=.5)
        out = analyze(generate(3, BASE, SEED), cfg, 39, SEED+1)
        self.assertTrue(out['hypothetical_scenario'])
        self.assertFalse(out['execution_failure_realized'])
        self.assertFalse(out['q_matches_joint_loss_design'])

    def test_observed_status_and_late_stop(self):
        self.assertEqual(classify_y(None, False, True, True), 'TRUNCATED')
        self.assertEqual(classify_y(None, True, False, True), 'TRUNCATED_AMBIGUOUS')
        self.assertEqual(classify_y(None, None, False, True), 'UNRESOLVED')
        self.assertEqual(classify_y(None, False, False, True), 'MISSING')
        cfg = replace(BASE, stop_base=1)
        rows = [r for p in generate(40, cfg, SEED) for r in p if r.a is not None]
        late = [r for r in rows if r.y == 1]
        self.assertTrue(late)
        self.assertTrue(all(r.stop is True and r.w == 0 for r in late))
        cfg = replace(BASE, component_loss=.5)
        rows = [r for p in generate(8, cfg, SEED) for r in p if r.a is not None]
        unknown = [r for r in rows if r.y == 1 and r.stop is None]
        self.assertTrue(unknown)
        self.assertTrue(all(r.w is None for r in unknown))

    def test_diagnostics_denominators(self):
        cfg = Config(execution_failure=.2, component_loss=.2)
        p = generate(12, cfg, SEED)
        d = diagnostics(p)
        cells = d['cells'].values()
        allocated = sum(c['allocated'] for c in cells)
        self.assertEqual(allocated + sum(sum(c.values()) for c in d['not_allocated'].values()), 480)
        self.assertEqual(allocated, sum(len(rows) for rows in estimator_rows(p)))
        self.assertTrue(all(c['w_success'] <= c['w_observed'] <= c['allocated'] for c in cells))
        self.assertTrue(all(c['stop_observed'] <= c['actual_stop_truth'] <= c['allocated'] for c in cells))
        self.assertEqual(sum(c['execution_incident'] for c in cells), sum(r.execution_failure for rows in p for r in rows))
        self.assertEqual(d, analyze(p, cfg, 39, SEED+1)['diagnostics'])

    def test_invalid_configuration(self):
        with self.assertRaises(ValueError):
            Config(retention=2)
        with self.assertRaises(ValueError):
            Config(mechanism='unknown')
        with self.assertRaises(ValueError):
            generate(0, BASE, SEED)


if __name__ == '__main__':
    unittest.main()
