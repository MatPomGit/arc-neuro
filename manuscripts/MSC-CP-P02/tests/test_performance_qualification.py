"""E1.2.6 candidate numerical controls, independent of stored timings."""
import importlib.util
import json
from pathlib import Path
import unittest
import numpy as np
from scipy.special import logsumexp

PATH = Path(__file__).resolve().parents[1] / 'analysis/performance_qualification.py'
spec = importlib.util.spec_from_file_location('cp_p02_performance', PATH)
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)


class TestPerformance(unittest.TestCase):
    def test_signed_reductions(self):
        r = np.random.default_rng(42)
        for n in (17, 32, 65):
            a = r.normal(-1000, 40, (512, n))
            b = r.uniform(-1, 1, a.shape)
            b[0] = 0
            # Equal maxima, near-cancellation and the all-zero row.
            a[1, :2] = 0
            b[1, :2] = [1, -.999999999]
            expected = logsumexp(a, axis=1, b=b, return_sign=True)
            actual = p.signed_rows(a, 1, b, True)
            for x,y in zip(actual,expected):
                np.testing.assert_array_equal(x,y)

    def test_joint_and_choice_likelihoods_all_families(self):
        m = p.load(2)
        original = m.log_likelihood
        for i, truth in enumerate(m.FAMILIES):
            x, _ = m.design(512, p.rng(3303,2,200+i,0,0))
            v,L,z = m.parameters(x,truth)
            y,t = m.generate(v,L,z,p.rng(3303,2,200+i,0,1))
            for family in m.FAMILIES:
                ix, inv = p.choice_groups(x,family,m)
                candidate = p.grouped_likelihood(m,original,ix,inv)
                v,L,z = m.parameters(x,family)
                for terms in (8,32,64):
                    for joint in (False,True):
                        m.logsumexp = logsumexp
                        expected = original(y,t,v,L,z,joint,terms)
                        m.logsumexp = p.signed_rows
                        actual = candidate(y,t,v,L,z,joint,terms)
                        self.assertEqual(expected,actual)

    def test_saved_qualification_reaggregates(self):
        path = PATH.parents[1] / 'results/performance-qualification-e126.json'
        d = json.loads(path.read_text())
        rows = d['rows']
        self.assertEqual(p.summarize(rows), d['summary'])
        self.assertEqual(p.summarize([a for a in rows if a['key'][3] == 0]), d['first_start_summary'])
        self.assertEqual(p.summarize([a for a in rows if a['key'][0] == 0]), d['null_summary'])
        self.assertEqual(d['first_start_summary']['pairs'], 50)
        self.assertEqual(d['first_start_summary']['ranking_mismatches'], 0)
        self.assertEqual(d['summary']['convergence_status_mismatches'], 0)

    def test_summary_requires_all_starts_for_full_rank(self):
        rows = [dict(key=[0,0,k,0],reference=dict(fit=dict(bic=float(k)*3),wall_s=1.,cpu_s=1.),
                     candidate=dict(fit=dict(bic=float(k)*3),wall_s=1.,cpu_s=1.)) for k in range(5)]
        s=p.summarize(rows)
        self.assertEqual(s['exact_equal'],5)
        self.assertEqual(len(s['rankings']),1)
        self.assertEqual(s['rankings'][0]['starts'],1)
        self.assertEqual(s['rankings'][0]['candidate']['selected'],'null')
        with self.assertRaisesRegex(ValueError,'duplicate'):
            p.summarize(rows+[rows[0]])

if __name__ == '__main__':
    unittest.main()
