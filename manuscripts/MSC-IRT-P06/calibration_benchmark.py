"""Exploratory cross-interface 2PL calibration with known reference parameters.

Run OPENBLAS_NUM_THREADS=1 python calibration_benchmark.py.
Synthetic data only. No XR participants or device performance inferred.
"""
import csv
import sys
import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.optimize import minimize, minimize_scalar
from scipy.special import expit, logsumexp

SCENARIOS = ("invariant", "moderate", "large", "common_shift",
             "anchor_contamination", "nonuniform")
METHODS = ("shared", "common", "unregularized", "partial", "oracle")
TAUS = (.15, .30, .60, 1.20)
SIZES = (50, 100, 200, 400)


def quadrature(k=41):
    x, w = hermgauss(k)
    return x*np.sqrt(2), np.log(w/np.sqrt(np.pi))


def score_grid(step=.05):
    # Dense integration for continuous posterior quantiles, not discrete GH-node bounds.
    nodes=np.linspace(-6,6,round(12/step)+1)
    lp=-.5*nodes**2
    lp[[0,-1]]-=np.log(2)
    return nodes, lp-logsumexp(lp)


def posterior(y, logits, logprior):
    lp = y @ logits.T - np.logaddexp(0, logits).sum(axis=1) + logprior
    logm = logsumexp(lp, axis=1)
    return np.exp(lp-logm[:, None]), logm


def objective(free, y, a, b, anchors, nodes, logprior, tau=None, common=False):
    delta = np.zeros_like(a)
    delta[~anchors] = free[0] if common else free
    logits = (nodes[:, None]-b-delta)*a
    w, logm = posterior(y, logits, logprior)
    grad = a*(y.sum(axis=0)-w.sum(axis=0)@expit(logits))
    value = -logm.sum()
    grad = grad[~anchors]
    if common:
        return value, np.array([grad.sum()])
    if tau is not None:
        residual = free-free.mean()
        value += .5*(residual@residual)/tau**2
        grad += residual/tau**2
    return value, grad


def fit(y, a, b, anchors, nodes, logprior, tau=None, common=False):
    dim = 1 if common else int((~anchors).sum())
    args=(y,a,b,anchors,nodes,logprior,tau,common)
    if common:
        # A scalar bounded search avoids line-search sensitivity for this 1D comparator.
        result=minimize_scalar(lambda v:objective(np.array([v]),*args)[0],
                               method="bounded",bounds=(-3,3),
                               options={"xatol":1e-9,"maxiter":500})
    else:
        result = minimize(objective, np.zeros(dim), args=args,
                          method="L-BFGS-B", jac=True, bounds=[(-3,3)]*dim,
                          options={"ftol":1e-12,"gtol":1e-6,"maxiter":500})
    delta=np.zeros_like(a)
    if not result.success or not np.isfinite(result.fun):
        return delta, 1, 0
    delta[~anchors] = result.x
    return delta, 0, int(np.count_nonzero(np.abs(delta)>=3-1e-6))


def predict(y, a, b, delta, context, target, nodes, logprior):
    logits = (nodes[:,None]-b-delta)*a
    w,_ = posterior(y[:,context], logits[:,context], logprior)
    prob=np.clip(w@expit(logits[:,target]), 1e-12, 1-1e-12)
    loss=-(y[:,target]*np.log(prob)+(1-y[:,target])*np.log1p(-prob)).mean(axis=1)
    centered_cdf=w.cumsum(axis=1)-.5*w
    bounds=np.array([np.interp([.025,.975],cdf,nodes) for cdf in centered_cdf])
    return loss, w@nodes, bounds[:,0], bounds[:,1], prob


def generate(seed, scenario):
    rng=np.random.default_rng(seed)
    a=rng.uniform(.7,1.8,80)
    b=rng.uniform(-2.5,2.5,80)
    anchors=np.zeros(80,dtype=bool)
    anchors[rng.permutation(80)[:16]]=True
    # Fixed disjoint context and target, balanced by difficulty quartile.
    order=np.argsort(b).reshape(4,20)
    order=np.array([rng.permutation(x) for x in order])
    context=order[:,:5].ravel()
    target=order[:,5:10].ravel()
    z=rng.normal(size=80)
    shift=np.zeros(80)
    true_a=a.copy()
    if scenario != "invariant":
        dispersion=.8 if scenario=="large" else .4
        shift[~anchors]=dispersion*z[~anchors]
    if scenario=="common_shift":
        shift[~anchors]=.6+.1*z[~anchors]
    if scenario=="anchor_contamination":
        shift[anchors]=.6
    if scenario=="nonuniform":
        true_a[~anchors]*=np.exp(.25*z[~anchors])
    # Disjoint streams for calibration and test. Reuse draws across scenarios and budgets.
    def sample(offset,n):
        draw=np.random.default_rng(seed+offset)
        theta=draw.normal(size=n)
        y=(draw.random((n,80))<expit((theta[:,None]-b-shift)*true_a)).astype(float)
        return theta,y
    _,cal=sample(100000,400)
    theta,test=sample(200000,320)
    return a,b,anchors,context,target,true_a,shift,cal,theta,test


def choose_tau(cal, a,b,anchors,context,target,nodes,logprior,score_nodes,score_prior):
    split=int(.75*len(cal))
    train,dev=cal[:split],cal[split:]
    scores=[]
    failures=0
    for tau in TAUS:
        delta,flag,_=fit(train,a,b,anchors,nodes,logprior,tau=tau)
        failures+=flag
        loss=predict(dev,a,b,delta,context,target,score_nodes,score_prior)[0].mean()
        scores.append(np.inf if flag else loss)
    if not np.isfinite(scores).any():
        return TAUS[1],failures
    return TAUS[int(np.argmin(scores))],failures


def self_checks():
    from scipy.optimize import check_grad
    a,b,anchors,context,target,ta,shift,cal,theta,test=generate(17,"moderate")
    nodes,lp=quadrature()
    assert len(set(context)&set(target))==0 and len(set(context))==len(set(target))==20
    z=np.linspace(-.2,.2,(~anchors).sum())
    args=(cal[:12],a,b,anchors,nodes,lp,.3,False)
    error=check_grad(lambda v:objective(v,*args)[0],lambda v:objective(v,*args)[1],z)
    assert error<1e-4,error
    common_args=(cal[:12],a,b,anchors,nodes,lp,None,True)
    assert check_grad(lambda v:objective(v,*common_args)[0],
                      lambda v:objective(v,*common_args)[1],np.array([.2]))<1e-4
    shared_delta,common_flag,_=fit(cal[:50],a,b,anchors,nodes,lp,common=True)
    scalar=shared_delta[~anchors][0]
    scalar_args=(cal[:50],a,b,anchors,nodes,lp,None,True)
    loss=objective(np.array([scalar]),*scalar_args)[0]
    brute=min(objective(np.array([v]),*scalar_args)[0] for v in np.linspace(-3,3,121))
    assert common_flag==0 and loss<=brute+1e-8
    delta,flag,_=fit(cal[:50],a,b,anchors,nodes,lp,tau=.3)
    assert flag==0 and np.array_equal(delta[anchors],np.zeros(16))
    first=predict(test[:8],a,b,delta,context,target,nodes,lp)
    changed=test[:8].copy()
    changed[:,target]=1-changed[:,target]
    second=predict(changed,a,b,delta,context,target,nodes,lp)
    np.testing.assert_array_equal(first[4],second[4])  # target answers not in posterior
    np.testing.assert_array_equal(first[1],second[1])
    fine,lp_fine=quadrature(81)
    refined=predict(test[:8],a,b,delta,context,target,fine,lp_fine)
    maxdiff=np.max(np.abs(first[4]-refined[4]))
    assert maxdiff<.002,maxdiff
    dense,dense_lp=score_grid()
    dense2,dense2_lp=score_grid(.025)
    score1=predict(test[:8],a,b,delta,context,target,dense,dense_lp)
    score2=predict(test[:8],a,b,delta,context,target,dense2,dense2_lp)
    interval_diff=max(np.max(np.abs(score1[i]-score2[i])) for i in (2,3))
    assert interval_diff < .005, interval_diff
    np.testing.assert_allclose(score1[4],refined[4],atol=.0002,rtol=0)
    # Uniform anchor-preserving shift model collapses to shared at zero.
    zero=np.zeros_like(a)
    np.testing.assert_array_equal(predict(test[:8],a,b,zero,context,target,nodes,lp)[4],
                                  predict(test[:8],a,b,zero.copy(),context,target,nodes,lp)[4])
    print(f"PASS gradient {error:.8g}, anchors, disjoint context/target, target leakage, "
          f"quadrature refinement {maxdiff:.8g}, score interval refinement {interval_diff:.8g}",file=sys.stderr)


def main():
    self_checks()
    nodes,lp=quadrature()
    score_nodes,score_prior=score_grid()
    writer=csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(["scenario","bank_seed","n_cal","n_test","method","tau","fallback",
                     "tuning_failures","bound_count","logloss","theta_rmse",
                     "theta_bias","coverage95","dif_rmse","delta_vs_unreg","paired_mc_se"])
    for seed in range(20261222,20261226):
        for scenario in SCENARIOS:
            a,b,anchors,context,target,ta,truth,cal,theta,test=generate(seed,scenario)
            for n in SIZES:
                y=cal[:n]
                tau,tune_fail=choose_tau(y,a,b,anchors,context,target,nodes,lp,score_nodes,score_prior)
                fits={"shared":(a,np.zeros_like(a),0,0),
                      "oracle":(ta,truth,0,0)}
                for k,reg,common in (("common",None,True),("unregularized",None,False),
                                     ("partial",tau,False)):
                    delta,flag,bound=fit(y,a,b,anchors,nodes,lp,tau=reg,common=common)
                    fits[k]=(a,delta,flag,bound)
                estimates={k:predict(test,v[0],b,v[1],context,target,score_nodes,score_prior)
                           for k,v in fits.items()}
                baseline=estimates["unregularized"][0]
                for k in METHODS:
                    loss,score,lo,hi,_=estimates[k]
                    _,delta,flag,bound=fits[k]
                    d=loss-baseline
                    row=[scenario,seed,n,len(theta),k,tau if k=="partial" else "",
                         flag,tune_fail if k=="partial" else 0,bound,loss.mean(),
                         np.sqrt(np.mean((score-theta)**2)),(score-theta).mean(),
                         ((theta>=lo)&(theta<=hi)).mean(),
                         np.sqrt(np.mean((delta-truth)**2)),
                         d.mean(),d.std(ddof=1)/np.sqrt(len(theta))]
                    writer.writerow(row[:9]+[f"{v:.8f}" for v in row[9:]])


if __name__=="__main__":
    main()
