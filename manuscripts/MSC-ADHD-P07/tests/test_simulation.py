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

if __name__=='__main__': unittest.main()
