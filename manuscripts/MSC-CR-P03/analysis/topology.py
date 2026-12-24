"""Undirected simple synthetic graphs using an explicit seed."""
from random import Random


def generate(topology, seed, n=200, k=8, rewire=0.1, p_in=0.06):
    """Return sorted adjacency tuples and balanced binary group labels."""
    if n < 2 or n % 2 or not 0 < k < n:
        raise ValueError("Require even n and 0 < k < n")
    rng = Random(seed)
    x = tuple(int(i >= n // 2) for i in range(n))
    g = [set() for _ in range(n)]

    def add(i, j):
        g[i].add(j)
        g[j].add(i)

    if topology in ("ER", "SBM"):
        p_out = (k - (n // 2 - 1)*p_in)/(n // 2)
        if topology == "SBM" and not (0 <= p_in <= 1 and 0 <= p_out <= 1):
            raise ValueError("Invalid block probabilities")
        for i in range(n):
            for j in range(i+1, n):
                p = k/(n-1) if topology == "ER" else (
                    p_in if x[i] == x[j] else p_out)
                if rng.random() < p:
                    add(i, j)
    elif topology == "WS":
        if k % 2 or not 0 <= rewire <= 1:
            raise ValueError("WS requires even k and valid rewire probability")
        for d in range(1, k//2+1):
            for i in range(n):
                add(i, (i+d) % n)
        for d in range(1, k//2+1):
            for i in range(n):
                j = (i+d) % n
                if rng.random() < rewire:
                    candidates = [v for v in range(n) if v != i and v not in g[i]]
                    if candidates:
                        v = rng.choice(candidates)
                        g[i].remove(j)
                        g[j].remove(i)
                        add(i, v)
    else:
        raise ValueError("Unknown topology")
    return tuple(tuple(sorted(adj)) for adj in g), x
