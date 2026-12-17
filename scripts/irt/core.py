"""Synthetic 2PL/CAT baseline, not a validated clinical instrument."""
import math
import random

def probability(theta, a, b):
    if not all(map(math.isfinite, (theta, a, b))) or a <= 0:
        raise ValueError("finite parameters and positive discrimination required")
    z = a * (theta - b)
    return 1 / (1 + math.exp(-z)) if z >= 0 else math.exp(z) / (1 + math.exp(z))

def information(theta, item):
    a, b = item
    p = probability(theta, a, b)
    return a*a*p*(1-p)

def posterior(grid, bank, responses):
    if not grid or len(set(grid)) != len(grid):
        raise ValueError("nonempty unique grid required")
    logs = []
    for theta in grid:
        value = -theta*theta/2
        for i, y in responses.items():
            if not 0 <= i < len(bank) or y not in (0, 1):
                raise ValueError("invalid response")
            p = probability(theta, *bank[i])
            value += math.log(max(1e-300, p if y else 1-p))
        logs.append(value)
    weights = [math.exp(v-max(logs)) for v in logs]
    total = sum(weights)
    return [w/total for w in weights]

def estimate(grid, weights):
    if len(grid) != len(weights) or not grid:
        raise ValueError("incompatible grid")
    return sum(x*w for x,w in zip(grid,weights))

def select(bank, responses, theta, rng=None):
    available = [i for i in range(len(bank)) if i not in responses]
    if not available:
        return None
    return rng.choice(available) if rng is not None else max(available,key=lambda i: information(theta,bank[i]))

def simulate(theta, bank, budget, seed, adaptive=True):
    if not 0 <= budget <= len(bank):
        raise ValueError("invalid budget")
    grid = [i/10 for i in range(-40,41)]
    rng = random.Random(seed)
    selection_rng = random.Random(seed+1)
    responses = {}
    for _ in range(budget):
        current = estimate(grid,posterior(grid,bank,responses))
        i = select(bank,responses,current,None if adaptive else selection_rng)
        responses[i] = int(rng.random() < probability(theta,*bank[i]))
    return estimate(grid,posterior(grid,bank,responses)), responses
