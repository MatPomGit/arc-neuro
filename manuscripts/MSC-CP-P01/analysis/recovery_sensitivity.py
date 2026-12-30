"""E1.2.4 off-prototype finite-grid and accuracy-only diagnostic; no final seeds."""
import argparse
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.special import expit, logit
from scipy.stats import chi2

sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
from cp_pilot import load,rng,summarize
import cp_pilot
from calibrate_recovery import cutoff
import calibrate_recovery

BASE_SHA="f23bc32be9921e4bf961fef57d48d6ab8a08e455"
A_GRID=np.array([0.,.1,.2,.3,.4,.5,.6,.7,.8,.9,1.,1.2,1.4,1.7,2.])
K_GRID=np.unique(np.r_[.005,.01,.02,.035,.05,np.log(2)/8,.12,np.log(4)/8,.23,.30,.45,.6,.8,1.])
GRID=np.array([(a,k) for a in A_GRID for k in K_GRID])
TRUTHS=((.3,.05),(.3,.30),(1.2,.05),(1.2,.30))
N=20


def fresh_calibration(model,split,cell,i):
    # All calibrations are independent of process/observation seeds and of other groups.
    random=rng(1101,1,100+10*split+cell,i,1)
    y=random.random(100)<expit(model.B[0])
    rt=model.M[0]+model.RTSD*random.normal(size=100)
    if not y.any():
        raise FloatingPointError("no correct calibration observations")
    return float(logit((y.sum()+.5)/101)),float(rt[y].mean())


def synthetic(model,cell,root,i,truth):
    a,k=truth
    p=rng(root,1,100+cell,i,0)
    o=rng(root,1,100+cell,i,1)
    decay,var=model.transition(k,model.DT,model.SIGMA)
    x=np.empty(len(model.TIMES));x[0]=a
    for j in range(1,len(x)):
        x[j]=decay*x[j-1]+np.sqrt(var)*p.normal()
    y=o.random(len(x))<expit(model.B[0]-x)
    rt=model.M[0]+model.GAMMA*x+model.RTSD*o.normal(size=len(x))
    rt[~y]=np.nan
    return y,rt,np.ones_like(y,dtype=bool)


def score(model,obs,b,m,truth):
    values=np.array([model.free_loglik(obs,b,m,a,k,81) for a,k in GRID])
    truth_indices=np.flatnonzero(np.isclose(GRID,truth,atol=1e-14,rtol=0).all(axis=1))
    if len(truth_indices)!=1 or not np.isfinite(values).all():
        raise ValueError("invalid diagnostic grid")
    j=int(truth_indices[0]);best=int(np.argmax(values))
    lr=2*(values[best]-values)
    # Check quadrature convergence at the maximizer and exact truth.
    fine=[model.free_loglik(obs,b,m,*GRID[i],161) for i in (j,best)]
    discrepancy=max(abs(fine[0]-values[j]),abs(fine[1]-values[best]))/len(model.TIMES)
    if discrepancy>=.001:
        raise FloatingPointError("unqualified quadrature")
    point=GRID[best]
    boundary=bool(point[0] in A_GRID[[0,-1]] or point[1] in K_GRID[[0,-1]])
    return dict(estimate=point.tolist(),boundary=boundary,truth_lr=float(lr[j]),lr=lr.tolist(),
                quadrature_delta=float(discrepancy))


def compact(row,threshold,nominal):
    fit=row["fit"]
    if fit is not None:
        support=GRID[np.asarray(fit.pop("lr")) <= threshold]
        fit.update(calibrated_covered=fit["truth_lr"]<=threshold,nominal_covered=fit["truth_lr"]<=nominal,
                   support_size=len(support),profile_projection_width=np.ptp(support,axis=0).tolist())
    return row


def recovery_summary(rows):
    valid=[r for r in rows if r["fit"] is not None]
    error=np.array([np.array(r["fit"]["estimate"])-r["truth"] for r in valid])
    return dict(n=len(rows),successful=len(valid),failures=len(rows)-len(valid),
                boundary=sum(r["fit"]["boundary"] for r in valid),
                rmse=np.sqrt(np.mean(error**2,axis=0)).tolist() if valid else None,
                nominal_covered=sum(r["fit"]["nominal_covered"] for r in valid),
                calibrated_covered=sum(r["fit"]["calibrated_covered"] for r in valid),
                mean_set_size=float(np.mean([r["fit"]["support_size"] for r in valid])) if valid else None,
                mean_profile_projection_width=np.mean([r["fit"]["profile_projection_width"] for r in valid],axis=0).tolist() if valid else None,
                max_quadrature_delta=max((r["fit"]["quadrature_delta"] for r in valid),default=None))


def off_prototypes(model):
    nominal=float(chi2.ppf(.95,df=2))
    dev=[];pilot=[];oracle=[]
    for split,root in enumerate((2202,3303)):
        for cell,truth in enumerate(TRUTHS):
            for i in range(N):
                obs=synthetic(model,cell,root,i,truth)
                b,m=fresh_calibration(model,split,cell,i)
                row=dict(cell=cell,replica=i,truth=list(truth),calibration=[b,m])
                try:
                    fit=score(model,obs,b,m,truth)
                except (ValueError,FloatingPointError):
                    fit=None
                (pilot if split else dev).append(dict(row,fit=fit))
                if split:
                    try:
                        fit=score(model,obs,model.B[0],model.M[0],truth)
                    except (ValueError,FloatingPointError):
                        fit=None
                    oracle.append(dict(row,calibration=[float(model.B[0]),float(model.M[0])],fit=fit))
    if any(r["fit"] is None for r in dev):
        raise RuntimeError("unqualified development calibration")
    per_cell=[cutoff([r["fit"]["truth_lr"] for r in dev if r["cell"]==cell]) for cell in range(len(TRUTHS))]
    threshold=max(per_cell)
    # Oracle evaluated against the common plugin-calibrated threshold, not a separately
    # calibrated confidence procedure; this isolates point-estimation sensitivity.
    dev=[compact(r,threshold,nominal) for r in dev]
    pilot=[compact(r,threshold,nominal) for r in pilot]
    oracle=[compact(r,threshold,nominal) for r in oracle]
    return dict(truths=TRUTHS,amplitude_grid=A_GRID.tolist(),rate_grid=K_GRID.tolist(),n_per_cell_per_split=N,
                calibration_trials=100,quadrature_nodes=[81,161],seed_cell_offset=100,
                nominal_joint_cutoff=nominal,development_cutoffs=per_cell,plugin_cutoff=threshold,
                plugin_pilot=recovery_summary(pilot),oracle_pilot_common_plugin_threshold=recovery_summary(oracle),
                plugin_by_cell=[recovery_summary([r for r in pilot if r["cell"]==j]) for j in range(len(TRUTHS))],
                oracle_by_cell=[recovery_summary([r for r in oracle if r["cell"]==j]) for j in range(len(TRUTHS))],
                development_rows=dev,pilot_rows=pilot,oracle_rows=oracle)


def accuracy_likelihood(obs,b,prototype):
    y,_,keep=obs
    a,grid,first,matrix=prototype
    def emission(j,x):
        p=expit(b-x)
        return p if y[j] else 1-p
    ll=float(np.log(emission(0,a))) if keep[0] else 0.
    weights=first.copy()
    for j in range(1,len(y)):
        if keep[j]:
            weights*=emission(j,grid)
            norm=weights.sum()
            if norm<=0 or not np.isfinite(norm):
                raise FloatingPointError("invalid accuracy-only likelihood")
            ll+=float(np.log(norm))
            weights/=norm
        weights=weights@matrix
    return ll


def channel_comparison(model,n=200,development_n=1000):
    b,m=model.calibration(rng);offset=120000
    cats=np.full((2,11),.5)
    for label in range(2):
        for i in range(development_n):
            obs=model.episode(label,2202,offset+i,rng)
            cats[label,model.category(obs,b[0])]+=1
    cats/=cats.sum(axis=1,keepdims=True)
    mods=[model.model(label,161) for label in range(2)]
    rows=[]
    for i in range(n):
        label=i%2;obs=model.episode(label,3303,offset+i,rng)
        full=[model.likelihood(obs,b[0],m[0],mod) for mod in mods]
        acc=[accuracy_likelihood(obs,b[0],mod) for mod in mods]
        threshold=cats[:,model.category(obs,b[0])]
        correct=lambda p:int(p[label]>p[1-label]) # strict ties never count
        rows.append(dict(replica=offset+i,label=label,full=correct(full),
                         accuracy_only=correct(acc),threshold=correct(threshold)))
    def delta(a,c):
        return summarize([r[a]-r[c] for r in rows])
    return dict(n=n,development_per_class=development_n,offset=offset,
                counts={name:sum(r[name] for r in rows) for name in ("full","accuracy_only","threshold")},
                full_minus_threshold=delta("full","threshold"),
                accuracy_minus_threshold=delta("accuracy_only","threshold"),
                full_minus_accuracy=delta("full","accuracy_only"),rows=rows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    digest=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    sources={"model":Path(__file__).with_name("simulate.py"),"script":Path(__file__),
             "rng":Path(cp_pilot.__file__),"rank_cutoff":Path(calibrate_recovery.__file__)}
    hashes={k:digest(v) for k,v in sources.items()}
    start=time.monotonic();cpu=time.process_time();model=load(1)
    result=dict(off_prototypes=off_prototypes(model),accuracy_channel=channel_comparison(model),
                provenance=dict(base_sha=BASE_SHA,sha256=hashes,python=platform.python_version(),
                                numpy=np.__version__,scipy=scipy.__version__,development_root=2202,pilot_root=3303,
                                calibration_root=1101),state="PARTIAL_T03",
                limitations=["Finite grid and four synthetic truth points; no continuous confidence region or global calibration.",
                             "Fresh calibrations independent across groups for plugin benchmark; oracle shares pilot episodes, uses same plugin threshold descriptively.",
                             "Accuracy-only comparison uses the fixed nominal prior calibration and new seeds; all differences are diagnostic, not final primary results.",
                             "Twenty independent groups per off-prototype cell give 5pp coverage resolution. No qualification of arbitrary A/k, alternative noise or off-family generators."])
    if hashes!={k:digest(v) for k,v in sources.items()}:
        raise RuntimeError("source changed during run")
    result.update(cpu_seconds=time.process_time()-cpu,elapsed_seconds=time.monotonic()-start)
    with args.output.open("x",encoding="utf-8") as handle:
        json.dump(result,handle,separators=(",",":"),allow_nan=False);handle.write("\n")


if __name__=="__main__":
    main()
