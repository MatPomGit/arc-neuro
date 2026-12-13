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
    mask = np.isfinite(y)
    x = np.stack((np.ones_like(a), a, np.broadcast_to(p, a.shape),
                  np.broadcast_to(c, a.shape)), axis=-1)
    if np.linalg.matrix_rank(x[mask]) < 4 or not mask.any(axis=0).all() or np.unique(y[mask]).size != 2:
        raise ValueError('unidentifiable observed design')
    y = np.where(mask, y, 0.)
    k = 2 if slope else 1

    def objective(t, details=False):
        sd = np.exp(t[4:])
        q = np.stack((np.full(a.shape, sd[0]), sd[2]*a), axis=-1) if slope else np.full((*a.shape, 1), sd[0])
        s = sd[1]
        fixed = x@t[:4]
        u, v = np.zeros((n, k)), np.zeros(j)

        def eta_at(u, v):
            return fixed+np.einsum('ijk,ik->ij', q, u)+s*v

        def joint(u, v):
            eta = eta_at(u, v)
            return np.sum((np.logaddexp(0, eta)-y*eta)*mask)+.5*(np.sum(u*u)+v@v)

        for _ in range(60):
            prob = expit(eta_at(u, v))
            residual = (y-prob)*mask
            w = prob*(1-prob)*mask
            # Participant blocks U, cross-block V and scenario Schur complement.
            U = np.eye(k)+np.einsum('ij,ijk,ijl->ikl', w, q, q)
            Uinv = np.linalg.inv(U)
            V = s*np.transpose(w[..., None]*q, (0, 2, 1))
            T = Uinv@V
            S = np.diag(1+s*s*w.sum(axis=0))-np.einsum('ikj,ikl->jl', V, T)
            factor = cho_factor(S)

            def solve(ru, rv):
                local = Uinv@ru
                vs = cho_solve(factor, rv-np.einsum('ikj,ikm->jm', V, local))
                return local-T@vs, vs

            gu = u-np.einsum('ij,ijk->ik', residual, q)
            gv = v-s*residual.sum(axis=0)
            if max(np.max(np.abs(gu)), np.max(np.abs(gv))) < 1e-7:
                break
            du, dv = solve(gu[..., None], gv[:, None])
            du, dv = du[..., 0], dv[:, 0]
            scale = 1.
            value = joint(u, v)
            while joint(u-scale*du, v-scale*dv) > value and scale > 1e-8:
                scale *= .5
            u, v = u-scale*du, v-scale*dv
        else:
            raise RuntimeError('latent mode did not converge')
        value = joint(u, v)+.5*np.linalg.slogdet(U)[1].sum()+np.log(np.diag(factor[0])).sum()
        if details:
            return value, np.r_[u[:, 0], v, u[:, 1] if slope else []]
        # Row-wise inverse-Hessian actions; no dense participant-by-participant matrix.
        local = np.einsum('ikl,ijl->ijk', Uinv, q)
        R = s*np.eye(j)[None, :, :]-np.einsum('ikj,ilk->ilj', V, local)
        vs = cho_solve(factor, R.reshape(-1, j).T).T.reshape(n, j, j)
        us = local-np.einsum('ikj,ilj->ilk', T, vs)
        diag = np.diagonal(vs, axis1=1, axis2=2)
        leverage = np.sum(q*us, axis=-1)+s*diag
        terms = [q[..., 0]*u[:, 0, None], np.broadcast_to(s*v, a.shape)]
        if slope:
            terms.append(q[..., 1]*u[:, 1, None])
        D = np.concatenate((x, np.stack(terms, axis=-1)), axis=-1)
        ru = -np.einsum('ij,ijk,ijm->ikm', w, q, D)
        rv = -s*np.einsum('ij,ijm->jm', w, D)
        ru[:, 0, 4] += np.sum(residual*q[..., 0], axis=1)
        rv[:, 5] += s*residual.sum(axis=0)
        correction = np.zeros(D.shape[-1])
        correction[4] = np.sum(w*q[..., 0]*us[..., 0])
        correction[5] = np.sum(w*s*diag)
        if slope:
            ru[:, 1, 6] += np.sum(residual*q[..., 1], axis=1)
            correction[6] = np.sum(w*q[..., 1]*us[..., 1])
        du, dv = solve(ru, rv)
        deta = D+np.einsum('ijk,ikm->ijm', q, du)+s*dv
        gradient = -np.einsum('ij,ijm->m', residual, D)+.5*np.einsum('ij,ijm->m', leverage*w*(1-2*prob), deta)+correction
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
