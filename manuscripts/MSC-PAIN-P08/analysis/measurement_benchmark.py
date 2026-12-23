"""Synthetic scale-comparability and bootstrap stress test; no human data."""
import argparse
import csv
import itertools
import json
from math import ceil, sqrt
from statistics import NormalDist
from pathlib import Path

import numpy as np

SEED = 2026122308
SD_MIN = 1.0  # illustrative predeclared resolution gate; no empirical freeze


def value(z, e, center, scale=10., shift=0.):
    return np.clip(center + scale*(z+e+shift), 0., 100.)


def marginal(center, noise, delta):
    vals0 = value(np.array([-1., -1., 1., 1.]), np.array([-noise, noise]*2), center)
    vals1 = value(np.array([-1., -1., 1., 1.]), np.array([-noise, noise]*2), center, shift=delta)
    sd = float(vals0.std(ddof=0))
    diff = float(vals1.mean()-vals0.mean())
    return {"sd": sd, "raw_effect": diff, "standardized_effect": diff/sd if sd>=SD_MIN else None,
            "ceiling": float((vals0==100).mean())}


def exact_grid():
    rows = []
    domain = list(itertools.product((50,80,90,95,100), (0.,.5,1.,2.)))
    for (cf,ef),(cn,en),(df,dn) in itertools.product(domain,domain,((.5,.5),(.25,.5),(.5,.25))):
        f,n = marginal(cf,ef,df),marginal(cn,en,dn)
        observed = f["standardized_effect"]-n["standardized_effect"] if (
            f["standardized_effect"] is not None and n["standardized_effect"] is not None) else None
        rows.append({"center_fact":cf,"noise_fact":ef,"center_norm":cn,"noise_norm":en,
                     "latent_fact":df,"latent_norm":dn,"latent_difference":df-dn,
                     "observed_difference":observed,"raw_difference":f["raw_effect"]-n["raw_effect"],
                     "sd_fact":f["sd"],"sd_norm":n["sd"],"ceiling_fact":f["ceiling"],"ceiling_norm":n["ceiling"]})
    return rows


SCENARIOS = {
    # center F,N; noise F,N; treatment shifts F,N; post missing mechanism
    "matched_null": ((50,50),(1.,1.),(.5,.5),"none"),
    "unequal_reliability": ((50,50),(.5,2.),(.5,.5),"none"),
    "norm_ceiling": ((50,95),(.5,.5),(.5,.5),"none"),
    "latent_reversal": ((50,50),(0.,2.),(.25,.5),"none"),
    "matched_nonzero": ((50,50),(1.,1.),(.75,.25),"none"),
    "mcar": ((50,50),(1.,1.),(.5,.5),"mcar"),
    "mnar": ((50,50),(1.,1.),(.5,.5),"mnar"),
    "near_degenerate": ((50,110),(1.,0.),(.5,.5),"none"),
}


def generate(cfg,n_arm,rng):
    centers,noises,deltas,missing=cfg
    n=2*n_arm
    a=np.repeat(np.arange(2),n_arm)
    f=rng.choice((-1.,1.),n)
    # P(same)=.75 gives latent correlation .5; both marginals symmetric.
    z=np.column_stack((f, f*np.where(rng.random(n)<.75,1.,-1.)))
    e0=rng.choice((-1.,1.),(n,2))*noises
    e1=rng.choice((-1.,1.),(n,2))*noises
    base=value(z,e0,centers)
    post=value(z,e1,centers,shift=a[:,None]*deltas)
    observed=np.ones((n,2),dtype=bool)
    u=rng.random(n)
    if missing=="mcar":
        observed[:,0]=u>=.15
    elif missing=="mnar":
        # F post data disappear preferentially for large F changes in treated arm.
        observed[:,0]=u>=np.where((a==1)&(post[:,0]-base[:,0]>5),.40,.05)
    return base,post,observed


def contrast(base,post,observed,n_arm):
    sd=base.std(axis=0,ddof=1)
    if np.any(sd<SD_MIN):
        return None
    d=(post-base)/sd
    pair=observed.all(axis=1)
    score=d[:,0]-d[:,1]
    if pair[:n_arm].sum()<2 or pair[n_arm:].sum()<2:
        return None
    return float(score[n_arm:][pair[n_arm:]].mean()-score[:n_arm][pair[:n_arm]].mean())


def sharp_bounds(base,post,obs,n_arm):
    sd=base.std(axis=0,ddof=1)
    if np.any(sd<SD_MIN):
        return None
    weights=np.outer(np.repeat((-1.,1.),n_arm),np.array([1.,-1.])/sd)/n_arm
    known=(weights*(post-base))*obs
    lo=np.minimum(weights*(-base),weights*(100-base))
    hi=np.maximum(weights*(-base),weights*(100-base))
    return float((known+lo*~obs).sum()),float((known+hi*~obs).sum())


def bootstrap(base,post,obs,n_arm,rng, B=5000):
    center=contrast(base,post,obs,n_arm)
    if center is None:
        return None
    pair=obs.all(axis=1)
    delta=post-base
    # whole-person resampling within each arm; baseline SD from ALL draws
    # including participants without endpoints. Sums/squares yield ddof=1.
    ss=[]; sq=[]; changes=[]; counts=[]
    for arm in (0,1):
        ids=rng.integers(arm*n_arm,(arm+1)*n_arm,size=(B,n_arm))
        x=base[ids]
        ss.append(x.sum(axis=1))
        sq.append((x*x).sum(axis=1))
        valid=pair[ids]
        changes.append((delta[ids]*valid[...,None]).sum(axis=1))
        counts.append(valid.sum(axis=1))
    sm=ss[0]+ss[1]
    var=np.maximum(0,(sq[0]+sq[1]-sm*sm/(2*n_arm))/(2*n_arm-1))
    sd=np.sqrt(var)
    valid=(counts[0]>=2)&(counts[1]>=2)&(sd>=SD_MIN).all(axis=1)
    if valid.mean()<.95:
        return None
    ds=changes[1][valid]/counts[1][valid,None]-changes[0][valid]/counts[0][valid,None]
    z=(ds/sd[valid])@np.array([1.,-1.])
    # Sensitivity: incorrectly fix denominators at original SD.
    fixed=(ds/base.std(axis=0,ddof=1))@np.array([1.,-1.])
    lo,hi=np.quantile(z,(.025,.975),method="linear")
    flo,fhi=np.quantile(fixed,(.025,.975),method="linear")
    return center,float(lo),float(hi),float(flo),float(fhi),int(valid.sum())


def eval_cell(cfg,n_arm,R,B,seed):
    centers,noises,deltas,missing=cfg
    f,n=(marginal(centers[j],noises[j],deltas[j]) for j in (0,1))
    target=f["standardized_effect"]-n["standardized_effect"] if (
        f["standardized_effect"] is not None and n["standardized_effect"] is not None) else None
    rng_data=np.random.default_rng(seed)
    rng_boot=np.random.default_rng(seed+1000000)
    out=[]; covered_bound=[]; widths=[]; missing_fraction=[]
    for _ in range(R):
        base,post,obs=generate(cfg,n_arm,rng_data)
        missing_fraction.append(1-float(obs.mean()))
        bounds=sharp_bounds(base,post,obs,n_arm)
        full=contrast(base,post,np.ones_like(obs),n_arm)
        if bounds is not None and full is not None:
            covered_bound.append(bounds[0]-1e-12<=full<=bounds[1]+1e-12)
            widths.append(bounds[1]-bounds[0])
        b=bootstrap(base,post,obs,n_arm,rng_boot,B)
        if b is not None:
            out.append(b)
    result={"latent_difference":deltas[0]-deltas[1],"observed_target":target,
            "mean_missing_fraction":float(np.mean(missing_fraction)),
            "valid_studies":len(out),"bound_replays":len(covered_bound),
            "truth_in_bounds":sum(covered_bound),
            "mean_bound_width":float(np.mean(widths)) if widths else None}
    if not out or target is None:
        return result
    y,lo,hi,flo,fhi,valid=np.array(out).T
    return {**result,"mean_estimate":float(y.mean()),"bias_vs_observed":float(np.mean(y-target)),
            "coverage_reestimated":float(np.mean((lo<=target)&(target<=hi))),
            "coverage_fixed_sd":float(np.mean((flo<=target)&(target<=fhi))),
            "mean_width_reestimated":float(np.mean(hi-lo)),
            "mean_width_fixed_sd":float(np.mean(fhi-flo)),
            "positive_ci_fraction":float(np.mean(lo>0)),
            "mean_valid_bootstrap":float(valid.mean())}


def repetition_planning():
    """Ideal linear measurement; equicorrelated item errors at each time.

    No heterogeneity of person-specific change or change-score errors across
    domains/time. Illustration, not the empirical design or bootstrap power.
    """
    z=NormalDist().inv_cdf(.975)+NormalDist().inv_cdf(.80)
    rows=[]
    for m in (1,4,8):
        for rho in (0.,.5,1.):
            a=rho+(1-rho)/m
            gap=.5*(1/sqrt(1+.25*a)-1/sqrt(1+4*a))
            # Matched domain noise e=1; latent treatment difference .5.
            var=4*a/(1+a)
            effect=.5/sqrt(1+a)
            n=ceil(2*var*z*z/(effect*effect))
            rows.append({"items":m,"error_correlation":rho,
                         "equal_latent_effect_apparent_gap":gap,
                         "ideal_n_per_arm":n,
                         "ideal_total_rounded_20":20*ceil(2*n/20)})
    return rows


def run(R=250,B=5000):
    grid=exact_grid()
    summary={}
    for d in (0.,-.25,.25):
        a=[r for r in grid if r["latent_difference"]==d]
        v=[r for r in a if r["observed_difference"] is not None]
        summary[str(d)]={"cases":len(a),"defined":len(v),
                         "large_difference":sum(abs(r["observed_difference"])>=.1 for r in v),
                         "sign_reversal":sum(r["observed_difference"]*d<0 for r in v),
                         "range":[min(r["observed_difference"] for r in v), max(r["observed_difference"] for r in v)]}
    simulation=[]
    for i,(name,cfg) in enumerate(SCENARIOS.items()):
        for n in (20,40):
            simulation.append({"scenario":name,"n_per_arm":n,
                               **eval_cell(cfg,n,R,B,SEED+100*i+n)})
    return {"seed":SEED,"replays_per_cell":R,"bootstrap_replicates":B,"numpy":np.__version__,
            "sd_min":SD_MIN,"grid_summary":summary,"grid":grid,
            "scenarios":SCENARIOS,"simulation":simulation,"repetition_planning":repetition_planning()}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--replays",type=int,default=250)
    args=p.parse_args()
    result=run(args.replays)
    grid=result.pop("grid")
    path=args.out.with_name("measurement-grid.csv")
    with path.open("w",encoding="utf-8",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(grid[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(grid)
    args.out.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
