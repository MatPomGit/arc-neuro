import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
import simulate as s

BASE=json.loads(s.CONFIG.read_text())['scenarios'][0]

class SimulationTests(unittest.TestCase):
    def test_seed(self):
        self.assertEqual(s.generate(8,10,BASE,7),s.generate(8,10,BASE,7))
    def test_null_truth(self):
        self.assertEqual(s.truth(s.generate(50,20,BASE,1))[0],(0.,0.))
    def test_ht_known(self):
        # Per context 4 equally randomized, complete observations.
        cells=[((2,2,1),(2,2,1),(2,2,0),(2,2,2))]
        self.assertEqual(s.estimate(cells),(1.,1.,1.,1.))
    def test_empty(self):
        self.assertIsNone(s.estimate([((0,0,0),)*4]))
    def test_missing_bounds(self):
        cells=[((2,1,1),(2,1,0),(2,1,0),(2,1,1))]
        e=s.estimate(cells)
        self.assertEqual(e,(2.,1.,0.,2.))
    def test_policy_no_oracle_in_training(self):
        people=s.generate(20,40,BASE,4); rows=[r for p in people for r in p]
        alter=[r[:5]+(.01,.99)+r[7:] for r in rows]
        self.assertEqual(s.learn(rows),s.learn(alter))
    def test_rollout_schedule(self):
        for a in (0,1):
            p=s.generate(12,20,BASE,10,lambda r:a)
            self.assertTrue(all(r[7]==a for q in p for r in q))
            self.assertTrue(all(len(q)<=20 for q in p))
    def test_smoke(self):
        res=s.run_case(dict(BASE,n=20,t=20),dict(reps=2,bootstrap=20,reference_n=100),12)
        self.assertEqual(res['metrics']['estimable']['n_total'],2)
        self.assertIn('within_person_ope',res['metrics'])
        self.assertIsNone(res['metrics']['oracle_ope']['mean'])

    def test_partial_nulls(self):
        for name,expected in [('partial_null_theta',(0.,.12)),('partial_null_delta1',(.12,0.))]:
            c=next(c for c in json.loads(s.CONFIG.read_text())['scenarios'] if c['name']==name)
            truth,_=s.truth(s.generate(100,30,c,11))
            for a,b in zip(truth,expected): self.assertAlmostEqual(a,b)
    def test_bounds_without_observation(self):
        cts=[((2,0,0),)*4]
        self.assertIsNone(s.estimate(cts))
        self.assertEqual(s.bounds(s.aggregate(cts)),(-2.,2.))
    def test_profile_mar(self):
        cts=[((2,1,1),(2,2,2),(2,1,0),(2,2,2), (2,2,2),(2,1,1),(2,2,0),(2,1,1))]
        self.assertEqual(s.estimate(cts)[:2],(1.,1.))
        self.assertIsNone(s.estimate([((2,0,0),)+cts[0][1:]]))
    def test_chronological_decisions(self):
        people=s.generate(20,40,BASE,2)
        _,prior=s.learn([r for p in people[:10] for r in p])
        original=s.individual_decisions(people[10:],40,prior)
        altered=[[r[:8]+(1-r[8],r[9]) if r[1]>=20 and r[8] is not None else r for r in p] for p in people[10:]]
        self.assertEqual(original,s.individual_decisions(altered,40,prior))
    def test_matched_rollout(self):
        c=dict(BASE,selection=.45,carryover=.14)
        a=s.generate(20,20,c,8,lambda r:0.)
        b=s.generate(20,20,c,8,lambda r:1.)
        self.assertNotEqual(a,b)
        self.assertEqual(a,s.generate(20,20,c,8,lambda r:0.))
        self.assertTrue(all(r[7]==1 for p in b for r in p))
    def test_ope_support_and_weights(self):
        rows=[(0,t,-1,0,0,.4,.6,a,y,y) for t,(a,y) in enumerate([(0,1),(1,1),(0,0),(1,1)])]
        v=s.evaluate(rows,lambda r:1.)
        self.assertEqual(v['ope'],1.)
        self.assertEqual(v['ess'],2.)
        self.assertEqual(v['matched'],2)
        self.assertIsNone(s.evaluate(rows[:1],lambda r:1.)['ope'])
    def test_matched_late_comparators(self):
        p=s.generate(20,40,BASE,8)
        v=s.policy_experiment(p,20,40,BASE,9)
        for name in ('pause','action','random','context','personal'):
            self.assertEqual(v['within_person']['n_eval'],v['late_'+name]['n_eval'])
    def test_validation_wilson(self):
        cfg=json.loads(s.CONFIG.read_text()); s.validate_config(cfg)
        cfg['scenarios'].append(cfg['scenarios'][0])
        with self.assertRaises(ValueError): s.validate_config(cfg)
        self.assertGreater(s.summarize([0]*20,20,True)['wilson_high'],0.)
        self.assertLess(s.summarize([1]*20,20,True)['wilson_low'],1.)

if __name__=='__main__': unittest.main()
