"""Deterministic planning approximation; no participant data or RNG."""
from math import floor, sqrt
from scipy.stats import nct, t


def power(k, m, loss, icc, r, slope_sd, delta, alpha=0.05):
    """k classes per stage, even m pupils per class, balanced retention.

    Outcome scale: reference marginal SD = 1; icc defines intercept
    variance fraction, r is within-class baseline/outcome correlation,
    slope_sd is residual class-specific treatment-effect SD.
    """
    if k < 2 or m < 4 or m % 2 or not (0 <= loss < 1 and 0 <= icc < 1
            and 0 <= r < 1 and slope_sd >= 0 and 0 < alpha < 1):
        raise ValueError('invalid design')
    n = floor(m / 2 * (1 - loss))
    if n < 2:
        raise ValueError('fewer than two retained per arm/class')
    v = (1 - icc) * (1 - r**2)
    se = sqrt(2 * (2 * v / n + slope_sd**2) / k)
    df = 2 * k - 2
    c = t.ppf(1 - alpha / 2, df)
    lam = abs(delta) / se
    return float(nct.sf(c, df, lam) + nct.cdf(-c, df, lam))


def minimum_classes(m, loss, icc, r, slope_sd, delta, target=0.8):
    for k in range(12, 501):
        if power(k, m, loss, icc, r, slope_sd, delta) >= target:
            return k
    return None


SCENARIOS = {
    'favourable': (0.10, 0.15, 0.60, 0.00),
    'reference': (0.15, 0.10, 0.50, 0.20),
    'adverse': (0.25, 0.05, 0.30, 0.35),
}


def report():
    print('scenario,delta,k_per_stage,total_enrolled,power')
    for name, args in SCENARIOS.items():
        for delta in (0.15, 0.25, 0.35):
            k = minimum_classes(24, *args, delta)
            if k is None:
                print(f'{name},{delta},>500,NA,NA')
            else:
                print(f'{name},{delta},{k},{48*k},{power(k, 24, *args, delta):.6f}')


def self_test():
    p = lambda k, d: power(k, 24, *SCENARIOS['reference'], d)
    assert abs(p(20, 0) - 0.05) < 1e-10
    assert p(20, 0.25) == p(20, -0.25)
    assert p(40, 0.25) > p(20, 0.25)
    assert p(20, 0.35) > p(20, 0.15)
    assert power(20, 24, 0.25, .1, .5, .2, .25) < p(20, 0.25)
    assert power(20, 24, .15, .1, .5, .4, .25) < p(20, 0.25)
    for args in SCENARIOS.values():
        for d in (.15, .25, .35):
            k = minimum_classes(24, *args, d)
            assert k is not None and power(k, 24, *args, d) >= .8
            assert k == 12 or power(k-1, 24, *args, d) < .8
    try:
        power(20, 23, .15, .1, .5, .2, .25)
    except ValueError:
        pass
    else:
        raise AssertionError('invalid input accepted')


if __name__ == '__main__':
    self_test()
    report()
