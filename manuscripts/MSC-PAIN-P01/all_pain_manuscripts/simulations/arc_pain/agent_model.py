"""M06: synthetic agent policies with explicit rival causes and feedback."""
from dataclasses import dataclass
from itertools import product
from math import exp
from random import Random

ACTIONS = ("neutral", "help", "restitute", "sanction", "innocent_burden")
POLICIES = ("transfer", "scarcity", "retribution", "care", "restoration", "random")

@dataclass(frozen=True)
class Scenario:
    culpable: bool
    scarcity: bool
    restoration_available: bool
    compassion: bool
    observed_prior_hardship: bool
    fair_alternative: bool = True
    authority: float = 1.0
    mistaken_culpability: bool = False

    def __post_init__(self):
        if not 0 <= self.authority <= 1:
            raise ValueError("authority outside [0,1]")

@dataclass
class AgentState:
    transfer_norm: float = 0.
    resources: float = 1.

def actions(s: Scenario) -> tuple[str, ...]:
    feasible = ["neutral", "help"]
    if s.restoration_available:
        feasible.append("restitute")
    if s.culpable:
        feasible.append("sanction")
    if s.fair_alternative and s.authority > 0:
        feasible.append("innocent_burden")
    return tuple(feasible)

def score(a: str, s: Scenario, policy: str, state: AgentState | None = None) -> float:
    if policy not in POLICIES or a not in actions(s):
        raise ValueError("Unknown policy or infeasible action")
    state = state or AgentState()
    c, sc = float(s.compassion), float(s.scarcity)
    if a == "neutral":
        val = 0.
    elif a == "help":
        val = 1.4 * c - 0.45 - 0.8 * sc
    elif a == "restitute":
        val = 0.7 + 0.5 * c - 0.5 * sc
    elif a == "sanction":
        val = 0.7 + 0.2 * c
    else:
        # Innocent harm can arise without generalized norm transfer.
        val = -2.4 + 1.45*sc + 1.35*float(s.mistaken_culpability) - 0.3*c + 0.3*s.authority
        if policy == "transfer":
            val += 3.0*float(s.observed_prior_hardship) + 0.8*state.transfer_norm
        if policy == "scarcity":
            val += 2.0*sc
    if policy == "retribution" and a == "sanction":
        val += 2.1
    if policy == "care" and a == "help":
        val += 2.1
    if policy == "restoration" and a == "restitute":
        val += 2.1
    return val

def probabilities(s: Scenario, policy: str, state: AgentState | None = None,
                  inverse_temperature: float = 1.5) -> dict[str, float]:
    feasible = actions(s)
    if policy == "random":
        return {a: 1/len(feasible) for a in feasible}
    if inverse_temperature <= 0:
        raise ValueError("inverse_temperature must be positive")
    vals = [score(a, s, policy, state)*inverse_temperature for a in feasible]
    expvals = [exp(v-max(vals)) for v in vals]
    z = sum(expvals)
    return {a: x/z for a, x in zip(feasible, expvals)}

def sample(s: Scenario, policy: str, rng: Random, state: AgentState | None = None) -> str:
    cutoff = rng.random()
    cumulative = 0.
    probs = probabilities(s, policy, state)
    for a,p in probs.items():
        cumulative += p
        if cutoff <= cumulative:
            return a
    return next(reversed(probs))

def update(state: AgentState, action: str, learning_rate: float = 0.2) -> AgentState:
    if action not in ACTIONS or not 0 <= learning_rate <= 1:
        raise ValueError("Invalid update")
    observed = float(action == "innocent_burden")
    norm = state.transfer_norm + learning_rate*(observed-state.transfer_norm)
    cost = -0.05 if action in ("help", "restitute") else 0.08 if action == "innocent_burden" else 0.
    return AgentState(min(1., max(0., norm)),
                      min(1., max(0., state.resources+cost)))

def factorial_scenarios() -> list[Scenario]:
    return [Scenario(*v) for v in product((False, True), repeat=5)]

def benchmark(seed: int = 302, repeats: int = 80) -> list[dict]:
    if repeats < 1:
        raise ValueError("repeats must be positive")
    results = []
    for i,policy in enumerate(POLICIES):
        rng = Random(seed+i)
        for observed in (False, True):
            conditions = [s for s in factorial_scenarios()
                          if s.observed_prior_hardship == observed]
            counts = {a:0 for a in ACTIONS}
            for context in conditions:
                for _ in range(repeats):
                    counts[sample(context, policy, rng)] += 1
            n = len(conditions)*repeats
            results.append(dict(policy=policy, observed_prior_hardship=observed,
                                culpability_mixed=True, synthetic_decisions=n,
                                innocent_burden_rate=round(counts["innocent_burden"]/n, 5),
                                sanction_rate=round(counts["sanction"]/n, 5),
                                help_rate=round(counts["help"]/n, 5),
                                restitution_rate=round(counts["restitute"]/n, 5),
                                seed=seed+i))
    return results

def simulate_dynamics(policy: str, initial: Scenario, steps: int = 40,
                      seed: int = 402, learning_rate: float = 0.2) -> list[dict]:
    """Stipulated feedback is NOT empirical social learning."""
    if steps < 1:
        raise ValueError("steps must be positive")
    rng, state = Random(seed), AgentState()
    observed = initial.observed_prior_hardship
    history = []
    for t in range(steps):
        context = Scenario(initial.culpable, initial.scarcity or state.resources<0.4,
                           initial.restoration_available, initial.compassion,
                           observed, initial.fair_alternative, initial.authority,
                           initial.mistaken_culpability)
        action = sample(context, policy, rng, state)
        state = update(state, action, learning_rate)
        history.append(dict(step=t, action=action,
                            observed_prior_hardship=context.observed_prior_hardship,
                            transfer_norm=round(state.transfer_norm, 5),
                            resources=round(state.resources, 5)))
        observed = action == "innocent_burden"
    return history


def simulate_population(policy: str, population: int = 12, rounds: int = 40,
                        seed: int = 602, topology: str = "ring") -> list[dict]:
    """Synchronous, synthetic agents on a ring or complete observation graph.

    An agent observes neighbors' PREVIOUS choices, never their current action.
    This stipulated interaction is not fitted social contagion in humans.
    """
    if population < 3 or rounds < 1 or topology not in ("ring", "complete"):
        raise ValueError("Invalid population, rounds or topology")
    rng = Random(seed)
    states = [AgentState() for _ in range(population)]
    previous = ["neutral"] * population
    history = []
    for t in range(rounds):
        next_actions = []
        for i in range(population):
            neighbors = ((i-1) % population, (i+1) % population) if topology == "ring" else tuple(j for j in range(population) if j != i)
            observed = any(previous[j] == "innocent_burden" for j in neighbors)
            context = Scenario(culpable=(i+t) % 2 == 0,
                               scarcity=states[i].resources < 0.4,
                               restoration_available=i % 4 < 2,
                               compassion=i % 3 == 0,
                               observed_prior_hardship=observed,
                               fair_alternative=True,
                               mistaken_culpability=(i % 7 == 0))
            action = sample(context, policy, rng, states[i])
            next_actions.append(action)
            states[i] = update(states[i], action)
            history.append(dict(round=t, agent=i, action=action,
                                observed_neighbor_harm=observed,
                                transfer_norm=round(states[i].transfer_norm, 5),
                                resources=round(states[i].resources, 5)))
        previous = next_actions
    return history
