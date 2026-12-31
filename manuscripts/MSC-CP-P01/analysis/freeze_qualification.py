"""E1.2.10: bounded extreme interactions and fixed-panel conditional precision."""
import argparse
import hashlib
import json
import math
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy

import prototype_qualification as p
import cp_pilot

BASE_SHA="637fba31dfeccb4d3343c1f0717ef90d32f17729"
CELL_OFFSET=1000
# Fixed before any run; a small stress set rather than a post hoc favorable subset.
CASES=(("nominal_repeat",dict(p.BASE)),
       ("long_dense",dict(p.BASE,T=16.,dt=.25)),
       ("high_noise_mcar",dict(p.BASE,sigma=.15,rt_sd=.5,mcar=.3)),
       ("high_noise_mnar",dict(p.BASE,sigma=.15,rt_sd=.5,mnar=True)))
OOD=(("nominal",{}),("two_phase",dict(off_family=True)),("rt_shift",dict(rt_shift=.3)),
     ("lapses",dict(lapses=.1)))


def scores(obs,cfg,b,m):
    return [np.column_stack([p.loglik(obs,cfg,c,b,m,n,e) for c in (0,1)])
            for n,e in ((81,1.),(161,1.),(241,1.5))]


def outcome(values,label):
    values=np.asarray(values)
    good=np.isfinite(values).all(1)
    tie=good&(values[:,0]==values[:,1])
    correct=good&(values[:,label]>values[:,1-label])
    return correct.astype(int),int(tie.sum()),int((~good).sum())


def conditional_summary(rows):
    differences=np.array([np.array(r["full_correct"])-r["threshold_correct"] for r in rows])
    strata=2*p.PANELS
    n=strata*p.PER_CLASS
    if differences.shape!=(strata,p.PER_CLASS):
        raise ValueError("incomplete strata")
    var=float(np.mean(differences.var(axis=1,ddof=1)))
    candidate=max(1000,math.ceil(var/.01**2/strata)*strata) if var>0 else None
    if candidate is not None and candidate>10000:
        candidate=None
    panel_mean=differences.reshape(p.PANELS,2,p.PER_CLASS).mean((1,2))
    failures=sum(r["full_failures"]+r["threshold_failures"] for r in rows)
    max_gap=np.max([r["gaps"] for r in rows],axis=0).tolist() if not failures else None
    agreement=(np.sum([r["agreement"] for r in rows],axis=0)/n).tolist() if not failures else None
    return dict(n=n,mean_pp=float(100*differences.mean()),
                conditional_mcse_pp=float(100*np.sqrt(var/n)),conditional_variance=var,
                panel_means_pp=(100*panel_mean).tolist(),
                panel_mcse_pp=float(100*panel_mean.std(ddof=1)/np.sqrt(p.PANELS)),
                candidate_R=candidate if not failures else None,
                full_ties=sum(r["full_ties"] for r in rows),
                threshold_ties=sum(r["threshold_ties"] for r in rows),
                failures=failures,max_gap=max_gap,agreement=agreement,
                qualified=bool(not failures and max(max_gap)<.001 and min(agreement)>=.99))


def evaluate(name,cfg,case):
    rows=[]
    for panel in range(p.PANELS):
        ident=6000+20*(CELL_OFFSET+case)+panel
        b,m=p.calibration(cfg,ident)
        nbin=int(2*cfg["T"]//2)+1
        counts=np.full((2,nbin+2),.5)
        for label in (0,1):
            train=p.generate(cfg,label,2202,2*ident+label,p.TRAIN)
            counts[label]+=np.bincount(p.categories(train,b),minlength=nbin+2)
        cats=counts/counts.sum(1,keepdims=True)
        for label in (0,1):
            obs=p.generate(cfg,label,3303,2*ident+label,p.PER_CLASS)
            threshold,t_ties,t_fail=outcome(cats[:,p.categories(obs,b)].T,label)
            error=None
            try:
                vals=scores(obs,cfg,b,m)
                full,f_ties,f_fail=outcome(vals[-1],label)
                gaps=[float(np.max(np.abs(a-z))/len(obs[0])) for a,z in zip(vals,vals[1:])]
                agree=[int(np.sum(np.sign(a[:,0]-a[:,1])==np.sign(z[:,0]-z[:,1])))
                       for a,z in zip(vals,vals[1:])]
                ignored=None
                if cfg["mnar"]:
                    ignored=outcome(np.column_stack([p.loglik(obs,cfg,c,b,m,241,1.5,True)
                                                     for c in (0,1)]),label)[0].tolist()
            except (FloatingPointError,ValueError) as err:
                full=np.zeros(p.PER_CLASS,dtype=int);f_ties=0;f_fail=p.PER_CLASS
                gaps=None;agree=None;ignored=None;error=str(err)
            rows.append(dict(panel=panel,ident=ident,label=label,calibration=[b,m],
                 threshold_probabilities=cats.tolist(),full_correct=full.tolist(),
                 threshold_correct=threshold.tolist(),full_ties=f_ties,threshold_ties=t_ties,
                 full_failures=f_fail,threshold_failures=t_fail,gaps=gaps,agreement=agree,
                 ignored_correct=ignored,error=error))
    return dict(name=name,config=cfg,rows=rows,**conditional_summary(rows))


def out_family(nominal):
    # Source-generator labels used only to sample equally, never scored as class truth.
    data=[]
    for panel in range(p.PANELS):
        b,m=nominal["rows"][2*panel]["calibration"]
        for label in (0,1):
            for name,kwargs in OOD:
                raw=[p.model.episode(label,3303,200000+panel*1000+label*100+i,
                                     cp_pilot.rng,**kwargs) for i in range(p.PER_CLASS)]
                obs=(p.model.TIMES,*map(np.stack,zip(*raw)))
                vals=scores(obs,p.BASE,b,m)
                likelihood=np.logaddexp(vals[-1][:,0],vals[-1][:,1])-np.log(2)
                data.append(dict(panel=panel,sampling_source=label,name=name,
                     score_per_record=(likelihood/len(obs[0])).tolist(),
                     max_gap=max(float(np.max(np.abs(a-z))/len(obs[0])) for a,z in zip(vals,vals[1:]))))
    return dict(rows=data,mean_logscore={name:float(np.mean([v for row in data if row["name"]==name
                        for v in row["score_per_record"]])) for name,_ in OOD},
                max_gap=max(row["max_gap"] for row in data),
                n_per_scenario=p.PANELS*2*p.PER_CLASS,
                limitation="No unique true class for off-family, no calibrated rejection rule; descriptive predictive log score.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    prior=Path(__file__).resolve().parents[1]/"results"/"prototype-qualification-e129.json"
    files=(Path(__file__),Path(p.__file__),Path(p.model.__file__),Path(cp_pilot.__file__),prior)
    hashes=lambda:{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
    start=hashes();t=time.perf_counter()
    results=[evaluate(name,cfg,i) for i,(name,cfg) in enumerate(CASES)]
    ood=out_family(results[0])
    previous=json.loads(prior.read_text())["results"]
    qualified=all(x["qualified"] and x["candidate_R"] is not None for x in previous+results)
    # Choose the common fixed candidate after calibration/pilot, before any final seeds.
    max_r=max(x["candidate_R"] or 0 for x in previous+results)
    candidate=max(5000,max_r) if qualified and ood["max_gap"]<.001 else None
    if hashes()!=start: raise RuntimeError("sources changed")
    payload=dict(stage="PARTIAL_T03",base_sha=BASE_SHA,roots=[1101,2202,3303],cell_offset=CELL_OFFSET,
                 results=results,off_family=ood,prior_cells=len(previous),candidate_R_per_cell=candidate,
                 limitations=["Four fixed independent calibration/development panels equally weighted; conditional inference only.",
                    "Between-panel variability reported as sensitivity, not a population calibration estimate.",
                    "No final seeds, no frozen protocol, no parameter-recovery or clinical claim."],
                 source_sha256=start,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                 elapsed_seconds=time.perf_counter()-t)
    with args.output.open("x",encoding="utf-8") as file:
        json.dump(payload,file,indent=2,allow_nan=False);file.write("\n")


if __name__=="__main__":
    main()

