"""Synthetic observed-normal benchmark, not ordinal CFA or empirical evidence."""
import numpy as np
from scipy.stats import norm

def run():
    rng = np.random.default_rng(20261210)
    for n in (200, 300, 400, 500, 600):
        for rho in (.6, .8, .85, .9):
            x = rng.normal(size=(1000, n))
            y = rho*x + np.sqrt(1-rho*rho)*rng.normal(size=x.shape)
            x -= x.mean(1)[:, None]
            y -= y.mean(1)[:, None]
            r = (x*y).sum(1)/np.sqrt((x*x).sum(1)*(y*y).sum(1))
            z = np.arctanh(r)
            h = norm.ppf(.975)/np.sqrt(n-3)
            lo, hi = np.tanh(z-h), np.tanh(z+h)
            print(n, rho, round(np.mean(hi-lo),4),
                  round(np.mean((lo<=rho)&(hi>=rho)),3),
                  round(np.mean(np.maximum(abs(lo),abs(hi))<.85),3))

if __name__ == "__main__":
    run()
