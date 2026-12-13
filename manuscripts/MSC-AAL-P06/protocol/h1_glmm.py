"""Prospective H1 Laplace GLMM and conditional-bank parametric bootstrap."""
from dataclasses import dataclass

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import brentq, minimize
from scipy.special import expit

from h1_marginal import standardize


@dataclass
class Fit:
    beta: np.ndarray
    sd: np.ndarray  # participant intercept, scenario intercept, participant slope
    v: np.ndarray
    rd: float
    attempts: list


def design(n):
    if n < 4 or n % 2:
        raise ValueError('even n >= 4 required')
    return ((np.arange(n)[:, None]+np.arange(8)[None, :]) % 2,
            np.repeat([0, 0, 1, 1], 2), np.repeat([0, 1, 0, 1], 2))


def calibrate(beta0, su, sb, offset, rd):
    return brentq(lambda b: standardize((beta0, b), su, sb, offset)[2]-rd,
                  -30, 30, xtol=1e-12)


def simulate(rng, a, p, c, beta, sd, v):
    n, j = a.shape
    u = rng.normal(0, sd[0], (n, 1))
    b = rng.normal(0, sd[2], (n, 1))
    return (rng.random((n, j)) < expit(beta[0]+beta[1]*a+beta[2]*p+beta[3]*c+v+u+b*a)).astype(float)


def problem(y, a, p, c, slope):
    n, j = a.shape
    i, k = np.indices(a.shape)
    observed = np.isfinite(y)
    i, k, av, y = i[observed], k[observed], a[observed], y[observed]
    x = np.column_stack((np.ones(len(y)), av, p[k], c[k]))
    if np.linalg.matrix_rank(x) < 4 or np.unique(k).size != j or np.unique(y).size != 2:
        raise ValueError('unidentifiable observed design')
    z = np.column_stack((np.eye(n)[i], np.eye(j)[k]))
    groups = [slice(0, n), slice(n, n+j)]
    if slope:
        z = np.column_stack((z, np.eye(n)[i]*av[:, None]))
        groups.append(slice(n+j, 2*n+j))
    eye = np.eye(z.shape[1])

    def objective(t, details=False):
        Z = z.copy()
        for g, sd in zip(groups, np.exp(t[4:])):
            Z[:, g] *= sd
        fixed = x@t[:4]
        u = np.zeros(z.shape[1])
        def joint(u):
            eta = fixed+Z@u
            return np.logaddexp(0, eta).sum()-y@eta+.5*(u@u)
        for _ in range(60):
            eta = fixed+Z@u
            prob = expit(eta)
            w = prob*(1-prob)
            H = eye+Z.T@(w[:, None]*Z)
            factor = cho_factor(H)
            grad = u-Z.T@(y-prob)
            if np.max(np.abs(grad)) < 1e-7:
                break
            step = cho_solve(factor, grad)
            scale = 1.
            value = joint(u)
            while joint(u-scale*step) > value and scale > 1e-8:
                scale *= .5
            u -= scale*step
        else:
            raise RuntimeError('latent mode did not converge')
        value = joint(u)+np.log(np.diag(factor[0])).sum()
        if details:
            return value, u
        # Total derivative of log determinant, including dependence on latent mode.
        residual = y-prob
        invzt = cho_solve(factor, Z.T)
        leverage = np.sum(Z*invzt.T, axis=1)
        D = np.column_stack([x]+[Z[:, g]@u[g] for g in groups])
        rhs = -Z.T@(w[:, None]*D)
        correction = np.zeros(D.shape[1])
        for l, g in enumerate(groups, 4):
            rhs[g, l] += Z[:, g].T@residual
            correction[l] = np.sum(w*np.sum(Z[:, g]*invzt[g].T, axis=1))
        deta = D+Z@cho_solve(factor, rhs)
        gradient = -residual@D+.5*(leverage*w*(1-2*prob))@deta+correction
        return value, gradient
    return objective


KKT_TOL = 1e-4


def projected_gradient(theta, gradient, bounds):
    """Infinity norm of the unit-step projected gradient mapping."""
    theta, gradient = np.asarray(theta), np.asarray(gradient)
    lower, upper = np.asarray(bounds).T
    if (theta.shape != lower.shape or gradient.shape != theta.shape
            or not np.isfinite(theta).all() or not np.isfinite(gradient).all()
            or np.any(theta < lower) or np.any(theta > upper)):
        return np.inf
    return float(np.max(np.abs(theta-np.clip(theta-gradient, lower, upper))))


def fit(y, a, p, c):
    y, a, p, c = map(np.asarray, (y, a, p, c))
    if (y.ndim != 2 or y.shape != a.shape or p.shape != (y.shape[1],)
            or c.shape != p.shape or not np.isin(a, [0, 1]).all()
            or not np.isin(p, [0, 1]).all() or not np.isin(c, [0, 1]).all()
            or np.isinf(y).any() or not np.isin(y[np.isfinite(y)], [0, 1]).all()):
        raise ValueError('invalid binary data/design')
    n, j = y.shape
    attempts = []
    for slope in (True, False):
        objective = problem(y, a, p, c, slope)
        start = np.r_[np.zeros(4), np.log([.7, .5]+([.3] if slope else []))]
        bounds = [(-12, 12)]*4+[(np.log(.01), np.log(4.))]*(len(start)-4)
        for method in ('L-BFGS-B', 'SLSQP'):
            try:
                options = {'maxiter': 200, 'ftol': 1e-12}
                if method == 'L-BFGS-B':
                    options['gtol'] = 1e-6
                result = minimize(objective, start, jac=True, method=method, bounds=bounds,
                                  options=options)
                theta = np.asarray(result.x)
                norm = np.inf
                value = np.inf
                if theta.shape == start.shape and np.isfinite(theta).all():
                    value, grad = objective(theta)
                    norm = projected_gradient(theta, grad, bounds)
                sd = np.exp(theta[4:])
                slope_boundary = bool(slope and sd.size and sd[-1] <= .011)
                reasons = []
                if not result.success:
                    reasons.append('optimizer_status')
                if not np.isfinite(result.fun) or not np.isfinite(value):
                    reasons.append('nonfinite_objective')
                if norm > KKT_TOL:
                    reasons.append('projected_gradient')
                if (theta.shape != start.shape or not np.isfinite(theta).all()
                        or np.max(np.abs(theta[:4])) >= 11.99 or np.max(sd) >= 3.99):
                    reasons.append('parameter_bounds')
                valid = not reasons
                attempts.append(dict(slope=slope, method=method, success=valid,
                                     slope_boundary=slope_boundary, sd=sd.tolist(),
                                     projected_gradient=norm if np.isfinite(norm) else None,
                                     kkt_tol=KKT_TOL, reasons=reasons,
                                     message=str(result.message)))
                if valid and not slope_boundary:
                    _, u = objective(result.x, details=True)
                    sd = np.r_[sd, 0.] if not slope else sd
                    v = sd[1]*u[n:n+j]
                    beta = result.x[:4]
                    rd = standardize(beta[:2], sd[0], sd[2], beta[2]*p+beta[3]*c+v)[2]
                    return Fit(beta, sd, v, rd, attempts)
            except (RuntimeError, ValueError, np.linalg.LinAlgError) as e:
                attempts.append(dict(slope=slope, method=method, success=False, message=str(e)))
    raise RuntimeError(f'no acceptable fit: {attempts}')


def bootstrap(rng, fitted, y, a, p, c, reps=2000):
    if reps < 2:
        raise ValueError('at least two bootstrap replicates')
    errors = []
    reduced = 0
    for _ in range(reps):
        sim = simulate(rng, a, p, c, fitted.beta, fitted.sd, fitted.v)
        sim[~np.isfinite(y)] = np.nan
        try:
            est = fit(sim, a, p, c)
            errors.append(est.rd-fitted.rd)
            reduced += int(est.sd[2] == 0)
        except (RuntimeError, ValueError):
            continue
    # No interval if more than 10% failed; report denominator even on failure.
    ci = None
    if len(errors) >= max(2, .9*reps):
        lo, hi = np.quantile(errors, [.025, .975])
        ci = [float(fitted.rd-hi), float(fitted.rd-lo)]
    return dict(ci=ci, valid=len(errors), failed=reps-len(errors), reduced=reduced)
