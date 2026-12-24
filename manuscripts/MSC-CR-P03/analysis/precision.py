"""Monte Carlo precision at the independent network level."""
from math import ceil, isfinite, sqrt
from statistics import mean, stdev


def planned_replicates(sd, target=0.01):
    """Normal-approximation planning, rounded upward in blocks of 200."""
    if not isfinite(sd) or sd < 0 or not isfinite(target) or target <= 0:
        raise ValueError("Invalid precision parameters")
    raw = (1.96 * sd / target)**2
    return min(10000, max(200, 200 * ceil(raw / 200)))


def summarize(values):
    """Two-sided 95% Student interval for independent paired contrasts."""
    from scipy.stats import t

    values = tuple(values)
    if len(values) < 2 or not all(isfinite(v) for v in values):
        raise ValueError("At least two finite contrasts required")
    n = len(values)
    estimate = mean(values)
    sd = stdev(values)
    se = sd / sqrt(n)
    half = float(t.ppf(.975, n-1)) * se
    return {"n": n, "mean": estimate, "sd": sd, "se": se,
            "ci_low": estimate-half, "ci_high": estimate+half,
            "half_width": half}
