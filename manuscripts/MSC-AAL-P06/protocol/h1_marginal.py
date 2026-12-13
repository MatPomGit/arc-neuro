"""Known-parameter validation of H1 marginal standardization, not GLMM fitting."""
import json
import platform

import numpy as np
import scipy
from numpy.polynomial.hermite import hermgauss
from scipy.special import expit


def marginal_probability(intercept, sd, offset):
    offset = np.asarray(offset, dtype=float)
    if (offset.ndim != 1 or not offset.size or not np.isfinite(offset).all()
            or not np.isfinite(intercept) or not np.isfinite(sd) or sd < 0):
        raise ValueError("Invalid marginal probability parameters")
    x, w = hermgauss(40)
    return float(np.mean(expit(intercept + offset[:, None] + np.sqrt(2)*sd*x) @ w)
                 / np.sqrt(np.pi))


def standardize(beta, su, sb, offset):
    """Equal bank weights; independent normal participant intercept and slope."""
    if not np.isfinite(sb) or sb < 0 or not np.isfinite(su) or su < 0:
        raise ValueError("Invalid participant SD")
    p0 = marginal_probability(beta[0], su, offset)
    p1 = marginal_probability(beta[0]+beta[1], np.hypot(su, sb), offset)
    return p0, p1, p1-p0


def run():
    seed = 20261213
    n = 200_000
    rng = np.random.default_rng(seed)
    rows = []
    # Fixed fictional bank, not a random draw of scenarios per replicate.
    offset = .4*np.repeat([0, 0, 1, 1], 2)-.3*np.repeat([0, 1, 0, 1], 2)
    offset += np.array([-.7, .5, -.4, .2, -.2, .4, -.5, .7])
    for beta, su, sb in [((0., 0.), 1., .3), ((.8, .5), 0., 0.),
                         ((.8, .5), 1., .3), ((.8, 0.), 1., .3),
                         ((.8, -.5), 1., .3)]:
        p0, p1, rd = standardize(beta, su, sb, offset)
        u = rng.normal(0, su, (n, 1))
        b = rng.normal(0, sb, (n, 1))
        y0 = (rng.random((n, 8)) < expit(beta[0]+offset+u)).mean(axis=1)
        y1 = (rng.random((n, 8)) < expit(beta[0]+beta[1]+offset+u+b)).mean(axis=1)
        d = y1-y0
        estimates = [float(y0.mean()), float(y1.mean()), float(d.mean())]
        ses = [float(v.std(ddof=1)/np.sqrt(n)) for v in (y0, y1, d)]
        target = [p0, p1, rd]
        errors = [abs(e-t) for e, t in zip(estimates, target)]
        rows.append(dict(beta=beta, su=su, sb=sb, target=target, mc=estimates,
                         mcse=ses, abs_error=errors,
                         passed=all(e <= 4*s+1e-10 for e, s in zip(errors, ses))))
    return dict(seed=seed, n=n, offset=offset.tolist(), python=platform.python_version(),
                numpy=np.__version__, scipy=scipy.__version__, rows=rows)


if __name__ == "__main__":
    report = run()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if all(row["passed"] for row in report["rows"]) else 1)
