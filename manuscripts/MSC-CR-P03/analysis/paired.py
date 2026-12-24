"""Paired synthetic trajectories with common random numbers."""
from hashlib import sha256
from math import isfinite
from random import Random

from simulation import step
from topology import generate


def stream_seed(seed, label):
    return int.from_bytes(sha256(f"{seed}:{label}".encode()).digest(), "big")


def paired(topology, seed, *, n=200, steps=50, initial=0.5,
           exposure=0.3, shared=False, bs=1.0, ba=1.0, bx=0.0, group_initial=None):
    """Return control and influence trajectories, including initial state."""
    if steps < 0 or not 0 <= initial <= 1 or not 0 <= exposure <= 1:
        raise ValueError("Invalid simulation parameters")
    if not all(map(isfinite, (bs, ba, bx))):
        raise ValueError("Finite model coefficients required")
    probabilities = (initial, initial) if group_initial is None else tuple(group_initial)
    if len(probabilities) != 2 or not all(0 <= p <= 1 for p in probabilities):
        raise ValueError("Invalid group initial probabilities")
    g, x = generate(topology, stream_seed(seed, "graph"), n=n)
    ri = Random(stream_seed(seed, "initial"))
    ra = Random(stream_seed(seed, "exposure"))
    ru = Random(stream_seed(seed, "update"))
    y0 = tuple(int(ri.random() < probabilities[v]) for v in x)
    control = [y0]
    influence = [y0]
    for _ in range(steps):
        if shared:
            group = tuple(int(ra.random() < exposure) for _ in range(2))
            a = tuple(group[v] for v in x)
        else:
            a = tuple(int(ra.random() < exposure) for _ in x)
        u = tuple(ru.random() for _ in x)
        control.append(step(g, control[-1], x, a, u, ba=ba, bx=bx, bs=0))
        influence.append(step(g, influence[-1], x, a, u, ba=ba, bx=bx, bs=bs))
    return x, tuple(control), tuple(influence)
