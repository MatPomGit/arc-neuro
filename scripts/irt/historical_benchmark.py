"""Reconstruction of chapter 2 R20/I20, Psychometria cyfrowa v1.7.0 (2026-12-10).

Preserves historical float32 grid, RNG order, finite-difference information,
and shared potential responses. Requires NumPy and SciPy.
"""
import numpy as np
from scipy.special import expit

def run(seed, method, n=10000):
    if method not in ("random", "MFI"):
        raise ValueError("unknown policy")
    g = np.linspace(-5, 5, 81, dtype=np.float32)
    prior = np.exp(-g**2/2)
    prior /= prior.sum()
    r = np.random.default_rng(seed)
    a = r.uniform(.7, 1.8, 200).astype("f")
    b = r.uniform(-2.5, 2.5, 200).astype("f")
    t = r.normal(size=n).astype("f")
    u = r.random((n, 200), dtype=np.float32)
    y = (u > 1-expit((t[:,None]-b)*a)).astype(int)
    r = np.random.default_rng(seed+12345)
    def probs(x):
        p = expit((x[:,None]-b)*a)
        return np.stack([1-p,p],axis=2)
    p = probs(g)
    dp = (probs(g+.002)-probs(g-.002))/.004
    info = np.sum(dp**2/np.maximum(p,1e-10),axis=2)
    w = np.tile(prior,(n,1))
    used = np.zeros((n,200),bool)
    idx = np.arange(n)
    for _ in range(20):
        mu = w@g
        if method == "random":
            v = r.random((n,200),dtype=np.float32)
        else:
            ix = np.clip(np.rint((mu-g[0])/(g[1]-g[0])).astype(int),0,len(g)-1)
            v = info[ix].copy()
        v[used] = -np.inf
        j = v.argmax(1)
        used[idx,j] = True
        w *= p[:,j,y[idx,j]].T
        w /= w.sum(1,keepdims=True)
    return float(np.sqrt(np.mean((w@g-t)**2)))

if __name__ == "__main__":
    for seed in (20261210,20261211,20261212):
        print(seed,run(seed,"random"),run(seed,"MFI"))
