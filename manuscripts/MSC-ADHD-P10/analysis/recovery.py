"""Recovery cumulative incidence estimators for exact observations."""
import numpy as np


def true_cif(t, recovery_rates, abandonment_rate, p_x):
    rates = np.asarray(recovery_rates, dtype=float)
    total = rates + abandonment_rate
    conditional = np.divide(rates, total, out=np.zeros_like(rates),
                            where=total > 0) * (-np.expm1(-total * t))
    return float(conditional @ np.array([1-p_x, p_x]))


def _validate(time, event):
    time, event = np.asarray(time, float), np.asarray(event)
    if (time.ndim != 1 or event.shape != time.shape or not len(time)
            or not np.all(np.isfinite(time)) or np.any(time < 0)
            or not np.all(np.isin(event, [0, 1, 2]))):
        raise ValueError("Invalid exact observations")
    return time, event


def _estimate(time, event, horizon, net=False, censor_rates=None):
    time, event = _validate(time, event)
    if not np.isfinite(horizon) or horizon < 0:
        raise ValueError("Invalid horizon")
    order = np.argsort(time, kind="stable")
    t, e = time[order], event[order]
    rates = None if censor_rates is None else np.asarray(censor_rates)[order]
    unique, starts = np.unique(t, return_index=True)
    keep = unique <= horizon
    if not np.any(keep):
        return 0., {"max_weight": 1., "min_risk_set_ess": float(len(t))}
    u = unique[keep]
    max_weight, min_ess = 1., float(len(t))
    if rates is None:
        risk = (len(t)-starts)[keep]
        d1 = np.add.reduceat((e == 1).astype(float), starts)[keep]
        d2 = np.add.reduceat((e == 2).astype(float), starts)[keep]
    else:
        risk = np.zeros(len(u))
        d1 = np.zeros(len(u))
        d2 = np.zeros(len(u))
        sumsq = np.zeros(len(u))
        for rate in np.unique(rates):
            mask = rates == rate
            counts = np.cumsum(mask[::-1])[::-1][starts][keep]
            active = counts > 0
            w = np.exp(rate*u[active])
            if not np.all(np.isfinite(w)):
                raise ValueError("Nonfinite IPCW")
            risk[active] += counts[active]*w
            sumsq[active] += counts[active]*w*w
            d1[active] += np.add.reduceat((mask & (e == 1)).astype(float),
                                         starts)[keep][active]*w
            d2[active] += np.add.reduceat((mask & (e == 2)).astype(float),
                                         starts)[keep][active]*w
            if len(w):
                max_weight = max(max_weight, float(w.max()))
        if not np.all(np.isfinite(sumsq)):
            raise ValueError("Nonfinite IPCW squared weights")
        min_ess = min(min_ess, float(np.min(risk**2/sumsq)))
    h1 = d1/risk
    htotal = (d1+(0 if net else d2))/risk
    survival_before = np.r_[1., np.cumprod(1-htotal)[:-1]]
    cif = np.sum(survival_before*h1)
    return float(np.clip(cif, 0, 1)), {"max_weight": max_weight,
                                       "min_risk_set_ess": min_ess}


def kaplan_meier(time, event, horizon):
    """Return 1-KM, censoring competing events."""
    return _estimate(time, event, horizon, net=True)[0]


def aalen_johansen(time, event, horizon):
    return _estimate(time, event, horizon)[0]


def ipcw_aj(time, event, x, loss, horizon):
    """Fit exponential censoring hazards per observed binary stratum.

    Administrative end and either event censor the censoring process.
    """
    time, event = _validate(time, event)
    x, loss = np.asarray(x), np.asarray(loss, bool)
    if (x.shape != time.shape or loss.shape != time.shape
            or not np.all(np.isin(x, [0, 1]))
            or np.any(loss & (event != 0))):
        raise ValueError("Invalid censoring covariates")
    rates = np.zeros(len(time))
    for level in (0, 1):
        mask = x == level
        exposure = time[mask].sum()
        if not mask.any() or exposure <= 0:
            raise ValueError("No support in covariate stratum")
        rates[mask] = loss[mask].sum()/exposure
    return _estimate(time, event, horizon, censor_rates=rates)


def identification_bounds(status):
    """Status 1: confirmed recovery; 0: excluded; -1: unresolved."""
    s = np.asarray(status)
    if s.ndim != 1 or not len(s) or not np.all(np.isin(s, [-1, 0, 1])):
        raise ValueError("Invalid horizon status")
    return float(np.mean(s == 1)), float(np.mean(s != 0))


def bootstrap_ci(estimator, n, rng, b=399, alpha=.05, min_success=.95):
    estimates = []
    for _ in range(b):
        try:
            v = float(estimator(rng.integers(0, n, size=n)))
            if np.isfinite(v) and 0 <= v <= 1:
                estimates.append(v)
        except (ValueError, FloatingPointError):
            pass
    if len(estimates) < np.ceil(b*min_success):
        return None, len(estimates)
    return tuple(map(float, np.quantile(estimates, [alpha/2, 1-alpha/2]))), len(estimates)
