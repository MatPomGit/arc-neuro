"""Synthetic H1 Welch boundary at equal means and varying ordinal distributions."""
from itertools import product
import json
from math import sqrt

import numpy as np
import scipy
from scipy.stats import norm, t

VALUES = np.array([1., 5., 9.])
SIZES = ((176, 176), (198, 198), (220, 220), (176, 198), (198, 176))
DISTRIBUTIONS = (
    ('symmetric_equal', (.325, .35, .325), (.325, .35, .325)),
    ('symmetric_narrow_wide', (.05, .90, .05), (.45, .10, .45)),
    ('symmetric_wide_narrow', (.45, .10, .45), (.05, .90, .05)),
    ('skew_low_high', (.25, .70, .05), (.55, .10, .35)),
    ('skew_high_low', (.55, .10, .35), (.25, .70, .05)),
)


def moments(counts):
    n = counts.sum(axis=-1)
    mean = (counts @ VALUES) / n
    var = np.sum(counts * (VALUES - mean[..., None]) ** 2, axis=-1) / (n - 1)
    return n, mean, var


def reject_welch(r, w, alpha=.05):
    nr, mr, vr = moments(r)
    nw, mw, vw = moments(w)
    ar, aw = vr / nr, vw / nw
    se2 = ar + aw
    ok = se2 > 0
    df = np.divide(se2**2, ar**2 / (nr - 1) + aw**2 / (nw - 1),
                   out=np.ones_like(se2), where=ok)
    return ok & (mw - mr > t.isf(alpha, df) * np.sqrt(se2)), ~ok


def boundary(nr, nw, pr, pw, reps, seed):
    if min(nr, nw) < 2 or reps < 1:
        raise ValueError('Invalid sample sizes or replicate count')
    for p in (pr, pw):
        if len(p) != 3 or min(p) < 0 or not np.isclose(sum(p), 1, atol=1e-12, rtol=0):
            raise ValueError('Invalid probabilities')
    if not np.isclose(pr @ VALUES, pw @ VALUES, atol=1e-12, rtol=0):
        raise ValueError('H1 boundary requires equal population means')
    rng = np.random.default_rng(seed)
    reject, unavailable = reject_welch(rng.multinomial(nr, pr, size=reps),
                                      rng.multinomial(nw, pw, size=reps))
    k = int(reject.sum())
    phat = k / reps
    z = norm.ppf(.975)
    center = (phat + z*z/(2*reps)) / (1 + z*z/reps)
    half = z*sqrt(phat*(1-phat)/reps + z*z/(4*reps*reps)) / (1 + z*z/reps)
    return dict(n_r=nr, n_w=nw, p_r=pr.tolist(), p_w=pw.tolist(),
                mean_r=float(pr @ VALUES), mean_w=float(pw @ VALUES),
                reps=reps, rejected=k, unavailable=int(unavailable.sum()),
                rejection=phat, mcse=sqrt(phat*(1-phat)/reps),
                wilson95=[max(0., center-half), min(1., center+half)])


def run(reps=100_000, base_seed=161224):
    rows = []
    for i, ((nr, nw), (name, pr, pw)) in enumerate(product(SIZES, DISTRIBUTIONS)):
        seed = int(np.random.SeedSequence([base_seed, i]).generate_state(1)[0])
        row = boundary(nr, nw, np.array(pr), np.array(pw), reps, seed)
        rows.append(dict(scenario=name, seed=seed, **row))
    return dict(scope='synthetic H1 Welch equality boundary; fixed observed counts',
                alpha=.05, base_seed=base_seed, numpy=np.__version__, scipy=scipy.__version__, rows=rows)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
