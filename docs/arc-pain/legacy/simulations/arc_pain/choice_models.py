"""M02: competing, explicitly synthetic utility models (not human data)."""
from dataclasses import dataclass
from itertools import product
from math import exp, log
from random import Random

KINDS = ("uncertainty", "backlash", "desert", "effort", "null")
WEIGHTS = (0.5, 1.0, 1.5, 2.0, 2.5, 3.0)

@dataclass(frozen=True)
class Option:
    reward: float
    cost: float
    uncertainty: float
    anticipated_loss: float
    deservingness: float

    def __post_init__(self):
        if min(self.cost, self.uncertainty, self.anticipated_loss) < 0:
            raise ValueError("Nonnegative cost, uncertainty and loss required")
        if not 0 <= self.deservingness <= 1:
            raise ValueError("Deservingness outside [0,1]")

def utility(o: Option, kind: str, weight: float = 1.5) -> float:
    if kind not in KINDS or weight < 0:
        raise ValueError("Invalid model or weight")
    base = o.reward - o.cost
    if kind == "uncertainty":
        return base - weight * o.uncertainty
    if kind == "backlash":
        return base - weight * o.anticipated_loss
    if kind == "desert":
        return base + 0.75 * o.deservingness * o.cost - weight * o.deservingness * max(0.0, o.reward)
    if kind == "effort":
        return base + weight * o.cost
    return base

def probability(target: Option, neutral: Option, kind: str,
                weight: float = 1.5, inverse_temperature: float = 1.25) -> float:
    if inverse_temperature <= 0:
        raise ValueError("Inverse temperature must be positive")
    d = inverse_temperature * (utility(target, kind, weight) - utility(neutral, kind, weight))
    return 1.0 / (1.0 + exp(-max(-60, min(60, d))))

def scenarios() -> list[Option]:
    """32 fully crossed synthetic scenarios, including zero-loss controls."""
    return [Option(*values) for values in product(
        (1.5, 2.5), (0.5, 1.5), (0., 1.), (0., 1.), (0., 1.))]

def choices(kind: str, weight: float = 1.5, repeats: int = 40,
            seed: int = 104) -> list[tuple[Option, int]]:
    if repeats < 1:
        raise ValueError("repeats must be >= 1")
    rng = Random(seed)
    neutral = Option(0, 0, 0, 0, 0)
    return [(o, int(rng.random() < probability(o, neutral, kind, weight)))
            for o in scenarios() for _ in range(repeats)]

def log_loss(rows: list[tuple[Option, int]], kind: str, weight: float) -> float:
    if not rows:
        raise ValueError("Empty sample")
    neutral = Option(0, 0, 0, 0, 0)
    total = 0.
    for o, y in rows:
        p = probability(o, neutral, kind, weight)
        total -= y * log(max(p, 1e-12)) + (1-y) * log(max(1-p, 1e-12))
    return total / len(rows)

def fit(rows: list[tuple[Option, int]]) -> tuple[str, float, float]:
    candidates = ((k, w) for k in KINDS for w in ((0.,) if k == "null" else WEIGHTS))
    return min(((k, w, log_loss(rows, k, w)) for k, w in candidates),
               key=lambda x: x[2])

def recovery(seed: int = 104, repeats: int = 40) -> list[dict]:
    rng = Random(seed + 300)
    options = scenarios()
    rng.shuffle(options)
    training = set(options[:24])
    results = []
    for i, generator in enumerate(KINDS[:4]):
        rows = choices(generator, repeats=repeats, seed=seed+i)
        train = [(o,y) for o,y in rows if o in training]
        holdout = [(o,y) for o,y in rows if o not in training]
        kind, weight, loss = fit(train)
        results.append(dict(generator=generator, fitted=kind, weight=weight,
                            train_log_loss=round(loss, 6),
                            heldout_log_loss=round(log_loss(holdout, kind, weight), 6),
                            heldout_null_log_loss=round(log_loss(holdout, "null", 0), 6),
                            train_choices=len(train), holdout_choices=len(holdout),
                            seed=seed+i))
    return results
