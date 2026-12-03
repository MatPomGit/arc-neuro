import sys
from pathlib import Path
import unittest
import tempfile
from unittest.mock import patch
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
from validate_f03 import PLAN, points, summarize, wilson_half_width, one, case_configs
from validate_f03 import aggregate_diagnostics, run_metadata, reserve_output
from simulate import generate, stream
from estimators import impute

CFG=dict(name='base',n=40,effect=.1,retention=.5,missing=.1,mechanism='MAR',
         practice=.15,arm_practice=0.,form_time=0.,form_arm=0.,sd_person=.8,sd_visit=.35)


class F03Tests(unittest.TestCase):
    def test_imputation_variants_preserve_observations(self):
        data,_,_=generate(CFG,stream(PLAN['seed'],'base',0,0))
        mask=np.isfinite(data['y'])
        for re in (True,False):
            y=impute(data,np.random.default_rng(42),shared_re=re)
            self.assertTrue(np.isfinite(y).all())
            np.testing.assert_array_equal(y[mask],data['y'][mask])
        np.testing.assert_array_equal(impute(data,np.random.default_rng(42)),
                                      impute(data,np.random.default_rng(42),shared_re=True))
        data['reason'][0,2,0]='UNDEFINED'
        with self.assertRaises(ValueError):
            impute(data,np.random.default_rng(42),shared_re=False)

    def test_paired_prefix_and_complete_data(self):
        data,_,_=generate({**CFG,'missing':0},stream(PLAN['seed'],'base',0,0))
        a=points(data,np.random.default_rng(42),2)
        b=points(data,np.random.default_rng(42),5)
        for k in a:
            self.assertTrue(np.isfinite(a[k]).all())
            np.testing.assert_array_equal(a[k],b[k][:2])
        np.testing.assert_array_equal(a['gee_re'],a['gee_no_re'])

    def test_wilson_half_width(self):
        for p, n, expected in ((0., 10, .1387664), (1., 10, .1387664),
                               (.5, 100, .0961685), (.95, 100, .0451034)):
            with self.subTest(p=p,n=n):
                self.assertAlmostEqual(wilson_half_width(p,n),expected,places=5)
        with self.assertRaises(ValueError):
            wilson_half_width(.5,0)

    def test_small_sample_is_not_validation(self):
        plan = dict(PLAN, scenarios=['null_complete'], methods=['gee_re'], rep=2)
        row = dict(scenario='null_complete',method='gee_re',success=True,
                   estimate=.01,truth=0.,lo=-.1,hi=.1,stable=.01,bootstrap_ok=19,
                   small_lo=-.1,small_hi=.1)
        rows = [dict(row,rep=i) for i in range(2)]
        result = summarize(rows,plan=plan)[0]
        self.assertEqual(result['coverage'],1.)
        self.assertEqual(result['criteria']['wilson_precision'],'FAIL')
        self.assertEqual(result['criteria']['coverage'],'FAIL')
        self.assertEqual(result['decision'],'FAIL')
        self.assertEqual(summarize(rows[:1],plan=plan,stop=1)[0]['decision'],'PARTIAL')
        with self.assertRaises(ValueError):
            summarize(rows[:1],plan=plan)
        with self.assertRaises(ValueError):
            summarize([rows[0],rows[0]],plan=plan)
        missing = [dict(x,stable=None) for x in rows]
        self.assertEqual(summarize(missing,plan=plan)[0]['criteria']['mi_stability'],'NOT_VERIFIED')

    def test_run_metadata(self):
        with patch.dict('os.environ', {'OPENBLAS_NUM_THREADS': '1'}, clear=True):
            result = run_metadata('a'*40)
        self.assertEqual(result['source_commit'], 'a'*40)
        self.assertEqual(result['thread_environment']['OPENBLAS_NUM_THREADS'], '1')
        self.assertIsNone(result['thread_environment']['OMP_NUM_THREADS'])
        with self.assertRaises(ValueError):
            run_metadata('short')

    def test_output_reservation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(reserve_output(root/'new'), root/'new')
            with self.assertRaises(FileExistsError):
                reserve_output(root/'new')
            old = root/'old'
            old.mkdir()
            (old/'summary.json').write_text('historic')
            with self.assertRaises(FileExistsError):
                reserve_output(old)
            self.assertEqual((old/'summary.json').read_text(), 'historic')

    def test_diagnostic_aggregation(self):
        rows = [dict(point_imputation_failures=1, bootstrap_failures=2,
                     errors={'point: error': 1}, warnings={'bootstrap: warning': 2}),
                dict(point_imputation_failures=3, bootstrap_failures=4,
                     errors={'point: error': 2})]
        result = aggregate_diagnostics(rows)
        self.assertEqual(result['point_imputation_failures'], 4)
        self.assertEqual(result['bootstrap_failures'], 6)
        self.assertEqual(result['errors'], {'point: error': 3})
        self.assertEqual(result['warnings'], {'bootstrap: warning': 2})

    def test_scenario_matrix(self):
        import json
        config = json.loads((Path(__file__).resolve().parents[1]/'analysis'/'config.json').read_text())
        cases = {c['name']: c for c in case_configs(config)}
        self.assertEqual(set(cases),set(PLAN['scenarios']))
        self.assertEqual(cases['null_mar']['effect'],0.)
        self.assertEqual(cases['null_mar']['mechanism'],'MAR')
        self.assertEqual(cases['null_mnar']['mechanism'],'MNAR')
        self.assertEqual(cases['mcar']['mechanism'],'MCAR')
        self.assertEqual(cases['base']['effect'],cases['mcar']['effect'])

    def test_small_runner_diagnostics(self):
        plan = dict(PLAN, scenarios=['null_complete'], methods=['gee_re'],
                    rep=1,m=1,m_stability=2,b=3,b_small=2)
        cfg = dict(CFG,name='null_complete',effect=0.,missing=0.)
        rows = one((cfg,0,plan))
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]['rep'],0)
        self.assertEqual(rows[0]['bootstrap_ok']+rows[0]['bootstrap_failures'],3)
        self.assertIsInstance(rows[0]['warnings'],dict)
        self.assertIsInstance(rows[0]['errors'],dict)
        self.assertEqual(summarize(rows,plan=plan)[0]['total'],1)


if __name__=='__main__':unittest.main()
