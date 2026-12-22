"""Exploratory known-parameter IRT filter benchmark, entirely synthetic.

Run with OPENBLAS_NUM_THREADS=1 python filter_benchmark.py.
Dependencies: NumPy, SciPy. 24/16/24 grid intervals; no smoothing.
"""
import csv
import sys
import numpy as np
from scipy.special import expit, ndtr

SCENARIOS = {
    # length, rho, true state SD, true time loading, fitted time loading
    "nominal": (40, .6, .4, 1., 1.),
    "short": (10, .6, .4, 1., 1.),
    "persistent": (40, .95, .4, 1., 1.),
    "uninformative": (40, .6, .4, 0., 0.),
    "wrong_sign": (40, .6, .4, -1., 1.),
    "no_state": (40, .6, 0., 0., 1.),
}
POLICIES = ("static", "response_only", "time_only", "joint")


def normal_weights(grid, mean, sd):
    edges = (grid[1:] + grid[:-1])/2
    cdf = ndtr((edges - np.asarray(mean)[..., None])/sd)
    return np.diff(np.concatenate([np.zeros_like(cdf[..., :1]), cdf,
                                   np.ones_like(cdf[..., :1])], axis=-1), axis=-1)


def generate(seed, scenario, n=160):
    length, rho, sd, loading, _ = SCENARIOS[scenario]
    rng = np.random.default_rng(seed)
    a = rng.uniform(.7, 1.8, 120)
    b = rng.uniform(-2.5, 2.5, 120)
    mu = rng.uniform(.7, 1.3, 120)
    order = rng.permutation(120)[:length]
    a, b, mu = a[order], b[order], mu[order]
    trait = rng.normal(size=n)
    speed = rng.normal(0,.6,n)
    state = rng.normal(0,sd,(n,length))
    for t in range(1,length):
        state[:,t] = rho*state[:,t-1]+np.sqrt(1-rho*rho)*state[:,t]
    y = rng.random((n,length)) < expit(a*(trait[:,None]+state-b))
    logtime = mu-speed[:,None]+loading*state+rng.normal(0,.35,(n,length))
    return a,b,mu,trait,state,y,logtime


def quantile(marginal, grid, p):
    return grid[(marginal.cumsum(axis=1)>=p).argmax(axis=1)]


def filter_online(a,b,mu,y,logtime,rho,loading,policy,refine=1,state_sd=.4):
    n, length = y.shape
    # state grids are symmetric with explicit tail bins; the static model has state=0.
    theta = np.linspace(-4,4,24*refine+1)
    speed = np.linspace(-2.4,2.4,16*refine+1) if policy in ("joint","time_only") else np.zeros(1)
    dynamic = policy != "static" and state_sd > 0
    z = np.linspace(-4*state_sd,4*state_sd,24*refine+1) if dynamic else np.zeros(1)
    pt = normal_weights(theta,0,1)
    pv = normal_weights(speed,0,.6) if len(speed)>1 else np.ones(1)
    pz = normal_weights(z,0,state_sd) if dynamic else np.ones(1)
    trans = normal_weights(z,rho*z,np.sqrt(1-rho*rho)*state_sd) if dynamic else np.ones((1,1))
    assert np.allclose(trans.sum(axis=1),1)
    p = np.broadcast_to(pt[None,:,None,None]*pv[None,None,:,None]*pz[None,None,None,:],
                        (n,len(theta),len(speed),len(z))).copy()
    est_t,est_s,lower,upper = [np.zeros((n,length)) for _ in range(4)]
    for t in range(length):
        if t:
            p = p @ trans
        if policy != "time_only":
            pr = expit(a[t]*(theta[:,None]+z[None,:]-b[t]))
            p *= np.where(y[:,t,None,None,None],pr[None,:,None,:],1-pr[None,:,None,:])
        if policy in ("joint","time_only"):
            residual = logtime[:,t,None,None]-mu[t]+speed[None,:,None]-loading*z[None,None,:]
            # missing observations contribute unit likelihood.
            loglik = np.where(np.isnan(residual),0,-.5*(residual/.35)**2)
            loglik -= loglik.max(axis=(1,2),keepdims=True)
            p *= np.exp(loglik[:,None,:,:])
        total = p.sum(axis=(1,2,3),keepdims=True)
        assert np.all(np.isfinite(total) & (total>0))
        p /= total
        marginal_t = p.sum(axis=(2,3))
        marginal_z = p.sum(axis=(1,2))
        est_t[:,t] = marginal_t @ theta
        est_s[:,t] = marginal_z @ z
        lower[:,t] = quantile(marginal_z,z,.025)
        upper[:,t] = quantile(marginal_z,z,.975)
    return est_t,est_s,lower,upper


def metrics(trait,state,result):
    et,es,lo,hi = result
    err_s = es-state
    return ((err_s**2).mean(axis=1), ((et[:,-1]-trait)**2),
            (((et+es)-(trait[:,None]+state))**2).mean(axis=1),
            ((state>=lo)&(state<=hi)).mean(axis=1),
            (hi-lo).mean(axis=1),(es**2).mean(axis=1))


def self_checks():
    a,b,mu,trait,state,y,rt = generate(31,"nominal",8)
    f = lambda y,rt,policy,**kw: filter_online(a[:y.shape[1]],b[:y.shape[1]],mu[:y.shape[1]],
                                              y,rt,.6,1.,policy,**kw)
    one = f(y[:,:8],rt[:,:8],"joint")
    whole = f(y,rt,"joint")
    for x,z in zip(one,whole):
        assert np.allclose(x,z[:,:8],atol=1e-12)
    miss = f(y,np.full_like(rt,np.nan),"joint")
    resp = f(y,rt,"response_only")
    for x,z in zip(miss,resp):
        assert np.allclose(x,z,atol=1e-12)
    zero = f(y,rt,"response_only",state_sd=0.)
    static = f(y,rt,"static")
    for x,z in zip(zero,static):
        assert np.allclose(x,z,atol=1e-12)
    refined = f(y[:,:8],rt[:,:8],"joint",refine=2)
    delta = max(np.max(np.abs(x-z)) for x,z in zip(one[:2],refined[:2]))
    assert delta<.03,delta
    print(f"PASS prefix, missing times, zero-state reduction; grid max mean difference {delta:.8f}",file=sys.stderr)


def main():
    self_checks()
    writer = csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(["scenario","bank_seed","policy","n","length","state_rmse","trait_final_rmse",
                     "combined_rmse","state_coverage95","state_interval_width","estimated_state_rms",
                     "paired_delta_state_rmse","paired_mc_se"])
    for scenario, spec in SCENARIOS.items():
        length,rho,_,_,loading = spec
        for seed in range(20261222,20261225):
            a,b,mu,trait,state,y,rt = generate(seed,scenario)
            ref = None
            for policy in POLICIES:
                result = filter_online(a,b,mu,y,rt,rho,loading,policy)
                vals = metrics(trait,state,result)
                if policy=="response_only":
                    ref=vals[0]
                r = np.sqrt(vals[0].mean())
                if ref is None:
                    delta=se=float("nan")
                else:
                    r0=np.sqrt(ref.mean())
                    delta=r-r0
                    se=(vals[0]/(2*r)-ref/(2*r0)).std(ddof=1)/np.sqrt(len(trait)) if r*r0>0 else 0
                row=[scenario,seed,policy,len(trait),length,r,
                     np.sqrt(vals[1].mean()),np.sqrt(vals[2].mean()),vals[3].mean(),
                     vals[4].mean(),np.sqrt(vals[5].mean()),delta,se]
                writer.writerow(row[:5]+[f"{v:.8f}" for v in row[5:]])


if __name__=="__main__":
    main()
