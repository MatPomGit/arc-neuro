"""Numerical checks establish software behavior, not human causal validity."""
import unittest
from arc_pain.choice_models import Option, utility, probability, scenarios, choices, recovery
from arc_pain.agent_model import (Scenario, AgentState, actions, probabilities,
                                  update, simulate_dynamics, benchmark)

class ChoiceTests(unittest.TestCase):
    def test_constraints(self):
        with self.assertRaises(ValueError):
            Option(1,-1,0,0,0)
        with self.assertRaises(ValueError):
            Option(1,1,0,0,2)
    def test_utilities(self):
        x=Option(2,1,1,0,1)
        self.assertAlmostEqual(utility(x,"uncertainty",2),-1)
        self.assertAlmostEqual(utility(x,"backlash",2),1)
        self.assertAlmostEqual(utility(x,"desert",2),-2.25)
        self.assertEqual(len(set(scenarios())),32)
    def test_nonmoral_effort_rival(self):
        self.assertAlmostEqual(utility(Option(2,1,0,0,0),"effort",1.5),2.5)
        self.assertAlmostEqual(utility(Option(2,1,0,0,1),"effort",1.5),2.5)
    def test_probability(self):
        x=Option(2,0,0,0,0); z=Option(0,0,0,0,0)
        self.assertTrue(0<probability(x,z,"null")<1)
        with self.assertRaises(ValueError):
            probability(x,z,"null",inverse_temperature=0)
        self.assertEqual(choices("desert",seed=5),choices("desert",seed=5))
    def test_model_recovery(self):
        for row in recovery(repeats=60):
            self.assertEqual(row["generator"],row["fitted"])
            self.assertLess(row["heldout_log_loss"],row["heldout_null_log_loss"])

class AgentTests(unittest.TestCase):
    def test_nonculpability_and_fairness(self):
        s=Scenario(False,False,False,True,False,fair_alternative=False)
        self.assertNotIn("sanction",actions(s))
        self.assertNotIn("innocent_burden",actions(s))
    def test_nontransfer_can_harm(self):
        s=Scenario(False,True,False,False,False)
        self.assertGreater(probabilities(s,"scarcity")["innocent_burden"],0.1)
    def test_transfer_contrast(self):
        a=Scenario(False,False,False,False,False)
        b=Scenario(False,False,False,False,True)
        self.assertGreater(probabilities(b,"transfer")["innocent_burden"],
                           probabilities(a,"transfer")["innocent_burden"])
        self.assertAlmostEqual(probabilities(a,"scarcity")["innocent_burden"],
                               probabilities(b,"scarcity")["innocent_burden"])
    def test_normalized_probability(self):
        for p in ("transfer","care","random","restoration"):
            self.assertAlmostEqual(sum(probabilities(Scenario(True,True,True,True,True),p).values()),1)
    def test_bounded_feedback(self):
        state=AgentState()
        for _ in range(100):
            state=update(state,"innocent_burden")
        self.assertTrue(0<=state.transfer_norm<=1)
        self.assertTrue(0<=state.resources<=1)
    def test_reproducible_dynamics(self):
        s=Scenario(False,True,False,False,True)
        seq=simulate_dynamics("transfer",s,steps=60,seed=9)
        self.assertEqual(seq,simulate_dynamics("transfer",s,steps=60,seed=9))
        self.assertEqual(seq[1]["observed_prior_hardship"],seq[0]["action"]=="innocent_burden")
        self.assertTrue(all(0<=v["transfer_norm"]<=1 for v in seq))

    def test_population_is_synchronous_and_deterministic(self):
        from arc_pain.agent_model import simulate_population
        a = simulate_population("transfer", population=10, rounds=30, seed=44)
        self.assertEqual(a, simulate_population("transfer", population=10, rounds=30, seed=44))
        self.assertEqual(len(a), 300)
        self.assertTrue(all(not row["observed_neighbor_harm"] for row in a[:10]))
        self.assertTrue(all(0 <= row["transfer_norm"] <= 1 for row in a))
        self.assertNotEqual(a, simulate_population("transfer", population=10, rounds=30,
                                                  seed=44, topology="complete"))
        with self.assertRaises(ValueError):
            simulate_population("care", population=1)

    def test_reproducible_grid(self):
        self.assertEqual(benchmark(seed=3,repeats=3),benchmark(seed=3,repeats=3))
        self.assertEqual(len(benchmark(seed=3,repeats=3)),12)

if __name__ == "__main__":
    unittest.main()
