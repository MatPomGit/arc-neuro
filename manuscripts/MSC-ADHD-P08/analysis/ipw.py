"""Synthetic sequential observation-weighted marginal risk differences.

Monotone visit dropout, MAR conditional on recorded history; slots MCAR
within visit (the current DGP). No oracle variables in fitted estimator.
"""
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize


def history(y):
    return (np.nansum(y,axis=1)+.5)/(np.isfinite(y).sum(axis=1)+1)


def visit_prob(x, r):
    if np.all(r):
        return np.ones(len(r))
    if not np.any(r):
        raise ValueError('No attended visit in risk set')
    # Fixed mild ridge on slopes only, intercept unpenalized.
    penalty=np.array([0.,.1,.1])
    def objective(b):
        z=x@b
        return np.sum(np.logaddexp(0,z)-r*z)+.5*np.sum(penalty*b*b), x.T@(expit(z)-r)+penalty*b
    fit=minimize(objective,np.zeros(3),jac=True,method='BFGS')
    if not np.isfinite(fit.x).all() or np.max(np.abs(objective(fit.x)[1]))>1e-4:
        raise RuntimeError('Observation logistic fit failed')
    return expit(x@fit.x)


def weights(data):
    y=np.asarray(data['y']); reason=np.asarray(data['reason']); a=data['arm']
    if y.shape != (len(a),3,8) or reason.shape != y.shape:
        raise ValueError('Invalid data shape')
    if not np.isin(reason,['OK','TECHNICAL','VISIT_ABSENT']).all():
        raise ValueError('Unsupported reason or undefined/prohibited outcome')
    observed=np.isfinite(y)
    if not np.array_equal(observed,reason=='OK') or not np.isin(y[observed],[0,1]).all():
        raise ValueError('Inconsistent outcomes and reasons')
    absent=reason=='VISIT_ABSENT'
    if np.any(absent.any(2)!=absent.all(2)) or absent[:,0].any() or np.any(absent[:,1].all(1)&~absent[:,2].all(1)):
        raise ValueError('Requires monotone dropout and observed baseline visit')
    attend=~absent.all(2)
    # Slot observation conditional on attendance: constant within each visit.
    slot=np.array([observed[:,v].sum()/(8*attend[:,v].sum()) if attend[:,v].any() else 0 for v in range(3)])
    if np.min(slot)<.05:
        raise ValueError('Slot positivity failure')
    pi=np.zeros_like(y); pi[:,0]=slot[0]
    survival=np.ones(len(a))
    for v in (1,2):
        idx=np.flatnonzero(attend[:,v-1]); x=np.column_stack([np.ones(len(idx)),a[idx],history(y[idx,v-1])])
        p=visit_prob(x,attend[idx,v].astype(float))
        survival[idx]*=p
        pi[idx,v]=survival[idx,None]*slot[v]
    if np.any(pi[observed]<.05):
        raise ValueError('Observed positivity failure')
    return pi


def contrast(data,pi):
    """Hajek normalization per arm/stratum; equal target stratum weights.
    Within each stratum all planned slots have equal design weight.
    Randomized form assignment targets the marginal sequence distribution
    in expectation, not exact conditional regression standardization.
    """
    y=data['y']; obs=np.isfinite(y); a=data['arm']; s=data['stratum']
    if pi.shape!=y.shape or np.any(~np.isfinite(pi[obs])) or np.any(pi[obs]<=0):
        raise ValueError('Invalid observation weights')
    w=np.divide(1.,pi,out=np.zeros_like(y),where=obs)
    risk=np.zeros((2,2)); ess=[]
    for v in (1,2):
        for arm in (0,1):
            for st in (0,1):
                take=(a==arm)&(s==st); ww=w[take,v]; yy=np.nan_to_num(y[take,v]); total=ww.sum()
                if total<=0: raise ValueError('Empty arm/stratum/visit')
                risk[arm,v-1]+=np.mean(s==st)*np.sum(ww*yy)/total
                cluster=ww.sum(1); ess.append(float(total**2/np.sum(cluster**2)))
    diff=risk[1]-risk[0]
    return np.array([diff[1],diff[0],diff[1]-diff[0]]),dict(max_weight=float(w.max()),min_cluster_ess=min(ess))


def point_ipw(data):
    return contrast(data,weights(data))
