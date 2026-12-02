"""Candidate estimators for synthetic trials only.

GLMM uses marginal likelihood with Gauss-Hermite integration. The working
independence GEE candidate targets the same standardized risk differences.
Imputation is an approximate hierarchical predictive model, not a validated
implementation of a final multilevel MI/SAP.
"""
import numpy as np
import warnings
from numpy.polynomial.hermite import hermgauss
from scipy.optimize import minimize
from scipy.special import expit, logsumexp
import statsmodels.api as sm

NAMES = ("Delta14", "Deltapost", "Deltaret")
Q, W = hermgauss(15)
Q = Q * np.sqrt(2)
LW = np.log(W / np.sqrt(np.pi))


def design(arm, time, baseline, stratum, form, slot, base_form):
    arm, time, baseline, stratum, form, slot, base_form = np.broadcast_arrays(
        arm, time, baseline, stratum, form, slot, base_form)
    return np.stack((np.ones_like(arm), arm, time, arm*time,
                     baseline, stratum, form == 1, form == 2,
                     (slot-3.5)/3.5, base_form == 1, base_form == 2), axis=-1).astype(float)


def quadrature(nodes):
    q, w = hermgauss(nodes)
    return q*np.sqrt(2), np.log(w/np.sqrt(np.pi))


def fit_glmm(x, y, nodes=15):
    """x: participant x repeated trials x predictors; y fully imputed."""
    q, lw = quadrature(nodes)
    k = x.shape[-1]
    def objective(par):
        b = par[:k]
        re = np.exp(par[k]) * q
        eta = (x @ b)[..., None] + re
        ll = np.sum(y[..., None]*eta - np.logaddexp(0, eta), axis=1)
        logp = ll + lw
        post = np.exp(logp - logsumexp(logp, axis=1, keepdims=True))
        residual = (y[..., None] - expit(eta))*post[:, None, :]
        grad = np.r_[np.einsum("ntk,ntq->k", x, residual),
                     np.sum(residual*re)]
        return -np.sum(logsumexp(logp, axis=1)), -grad
    opt = minimize(objective, np.r_[np.zeros(k), -0.5], jac=True,
                   method="L-BFGS-B", bounds=[(-14, 14)]*k+[(-5, 2)],
                   options={"maxiter": 150, "ftol": 1e-9})
    projected = opt.jac.copy()
    if opt.x[k] <= -4.99 and projected[k] > 0:
        projected[k] = 0
    if not opt.success or not np.isfinite(opt.fun) or not np.isfinite(projected).all() or np.max(np.abs(projected)) > .05 or np.any(np.abs(opt.x[:k]) >= 13.99) or opt.x[k] >= 1.99:
        raise RuntimeError("GLMM nonconvergence or coefficient boundary")
    if opt.x[k] <= -4.99:
        warnings.warn("GLMM variance at lower numerical boundary", RuntimeWarning)
    return opt.x[:k], float(np.exp(opt.x[k]))


def fit_gee(x, y):
    n, m, k = x.shape
    model = sm.GEE(y.ravel(), x.reshape(-1, k), groups=np.repeat(np.arange(n), m),
                   family=sm.families.Binomial(),
                   cov_struct=sm.cov_struct.Independence())
    fit = model.fit(maxiter=100)
    if not fit.converged or not np.isfinite(fit.params).all() or np.max(np.abs(fit.params)) >= 14:
        raise RuntimeError("GEE nonconvergence or coefficient boundary")
    return np.asarray(fit.params), 0.0


def _ridge_logistic(x, y, penalty=1.0):
    """Laplace approximation with fixed weak Gaussian regularization."""
    k = x.shape[1]
    def fun(b):
        z = x @ b
        return (np.sum(np.logaddexp(0,z)-y*z)+penalty*np.dot(b,b)/2,
                x.T @ (expit(z)-y)+penalty*b)
    fit = minimize(fun, np.zeros(k), jac=True, method="BFGS")
    if not np.isfinite(fit.x).all() or np.max(np.abs(fun(fit.x)[1])) > 1e-3:
        raise RuntimeError("imputation fit failed")
    prob = expit(x @ fit.x)
    hess = x.T @ (x*(prob*(1-prob))[:,None]) + penalty*np.eye(k)
    return fit.x, np.linalg.inv(hess)


def impute(data, rng, delta=(0., 0.), *, shared_re=True):
    """Conditional predictive draws on defining, permitted missing trials.
    Includes observed history, visit counts and a shared posterior RE draw.
    No unobserved truth is available to this function.
    """
    y = data["y"]
    if np.isin(data["reason"], ["UNDEFINED", "DATA_NOT_PERMITTED"]).any():
        raise ValueError("Full behavioral ITT unavailable; no imputation")
    if not np.isnan(y).any():
        return y.copy()
    if delta in ((-np.inf,-np.inf),(np.inf,np.inf),(-np.inf,np.inf),(np.inf,-np.inf)):
        return np.where(np.isfinite(y), y, (np.asarray(delta)[data["arm"]][:,None,None]>0).astype(float))
    n = len(y)
    if not np.isfinite(y).any():
        raise RuntimeError("No observed trials")
    a = data["arm"][:,None,None]
    x = data["stratum"][:,None,None]
    v = np.arange(3)[None,:,None]
    f = data["forms"][:,:,None]
    j = np.arange(8)[None,None,:]
    observed = np.isfinite(y)
    count = observed.sum(axis=2)
    total = np.nansum(y,axis=2)
    # Use other visits only; no same-visit leave-one-out availability leakage.
    features = []
    for t in range(3):
        c = np.where(v == t, 0, count[:,t,None,None])
        z = np.where(v == t, 0, total[:,t,None,None])
        features.extend(((z+0.5)/(c+1), c/8))
    arr = np.broadcast_arrays(np.ones((n,3,8)), a, x, v==1, v==2,
                              a*(v==1), a*(v==2), f==1, f==2,
                              (j-3.5)/3.5, *features)
    mat = np.stack(arr,axis=-1).astype(float)
    beta, cov = _ridge_logistic(mat[observed], y[observed])
    b = rng.multivariate_normal(beta,cov)
    eta = mat @ b
    prob = expit(eta)
    # Shared random intercept, approximate conditional normal posterior;
    # unit prior SD is a simulation assumption, not calibrated clinical evidence.
    precision = 1 + np.sum(np.where(observed, prob*(1-prob), 0),axis=(1,2))
    loc = np.nansum(y-prob,axis=(1,2))/precision
    u = rng.normal(loc, 1/np.sqrt(precision))
    shift = np.asarray(delta)[data["arm"]][:,None,None]*(v>0)
    pred = expit(eta+(u[:,None,None] if shared_re else 0)+shift)
    return np.where(observed, y, rng.binomial(1,pred))


def standardized(beta, sigma, baseline, stratum, base_form, nodes=15):
    """Uniform form/slot support implied by all six permutations at each visit."""
    q, lw = quadrature(nodes)
    # Given the baseline form, two remaining permutations are admissible.
    remaining = (base_form[:,None] + np.array([1,2])) % 3
    def p(a,t):
        x = design(a,t,baseline[:,None,None],stratum[:,None,None],
                   remaining[:,:,None],np.arange(8)[None,None,:],base_form[:,None,None])
        eta = x @ beta
        return float(np.mean(np.sum(expit(eta[...,None]+sigma*q)*np.exp(lw),axis=-1)))
    post = p(1,0)-p(0,0)
    day14 = p(1,1)-p(0,1)
    return np.array([day14,post,day14-post])


def point(data, rng, m=2, delta=(0.,0.), method="glmm", nodes=15):
    if method not in ("glmm","gee"):
        raise ValueError("Unknown estimator")
    estimates = []
    for _ in range(m):
        y = impute(data,rng,delta)
        base = y[:,0,:].mean(axis=1)
        n = len(base)
        x = design(data["arm"][:,None,None],np.arange(2)[None,:,None],
                   base[:,None,None],data["stratum"][:,None,None],
                   data["forms"][:,1:,None],np.arange(8)[None,None,:],
                   data["forms"][:,0,None,None]).reshape(n,16,-1)
        post = y[:,1:,:].reshape(n,16)
        beta,sigma = fit_glmm(x,post,nodes) if method=="glmm" else fit_gee(x,post)
        estimates.append(standardized(beta,sigma,base,data["stratum"],data["forms"][:,0],nodes))
    return np.mean(estimates,axis=0)


def resample(data,rng):
    # Resampling unit is whole participant; repeated indices get distinct row IDs.
    idx = np.concatenate([rng.choice(g,len(g),replace=True)
                          for a in (0,1) for s in (0,1)
                          if len(g:=np.flatnonzero((data["arm"]==a)&(data["stratum"]==s)))])
    return {k:v[idx].copy() for k,v in data.items() if isinstance(v,np.ndarray)}


def estimate(data,rng,*,m=2,b=19,delta=(0.,0.),method="glmm"):
    """Percentile cluster bootstrap, re-imputing within every replicate.
    No switching models after seeing effects. Failure is reported explicitly.
    """
    if m < 1 or b < 2:
        raise ValueError("m>=1 and b>=2 required")
    center_rng = np.random.default_rng(rng.integers(0,2**63))
    sample_rng = np.random.default_rng(rng.integers(0,2**63))
    imp_rng = np.random.default_rng(rng.integers(0,2**63))
    center = point(data,center_rng,m,delta,method)
    draws = []
    for _ in range(b):
        try:
            draws.append(point(resample(data,sample_rng),np.random.default_rng(imp_rng.integers(0,2**63)),m,delta,method))
        except (RuntimeError, ValueError, np.linalg.LinAlgError):
            pass
    if len(draws) < max(2,int(np.ceil(0.9*b))):
        raise RuntimeError(f"Bootstrap success {len(draws)}/{b}")
    lo,hi = np.quantile(draws,[.025,.975],axis=0)
    return center,lo,hi,len(draws)
