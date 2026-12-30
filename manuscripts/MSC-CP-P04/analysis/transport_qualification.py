"""E1.2.4 fixed nominal classifier under untrained missingness and generator shifts."""
import argparse
import hashlib
import json
import platform
import time
from pathlib import Path

import numpy as np
import scipy

import event_qualification as eq

model=eq.model
BASE_SHA="f23bc32be9921e4bf961fef57d48d6ab8a08e455"
FAMILIES=tuple(model.FAMILIES)
NUISANCE=dict(omega=.5,alpha=.12,phi=.04,eta_s=2.2,heterogeneity=.5)
WEAK={"transfer":dict(tau=.04),"substitution":dict(kappa=.02),
      "mixture":dict(tau=.04,kappa=.02),"lost_practice":{},"selection":{}}
# Fixed in advance: same nominal training/calibration for every pilot scenario.
SCENARIOS=("nominal","mcar10","mcar30","mnar","late_dropout","nuisance","weak",
           "nuisance_mnar")
UNLABELED={
    "boundary_transfer_zero":("transfer",dict(tau=0.),("transfer","lost_practice"),"lost_practice"),
    "boundary_mixture_zero_kappa":("mixture",dict(kappa=0.),("mixture","transfer"),"transfer"),
    "off_negative_transfer":("transfer",dict(tau=-.08),(),None),
    "off_negative_kappa":("substitution",dict(kappa=-.04),(),None),
}


def observed_log(size,family,root,cell,rng,cohorts=None,params=None):
    """Keep the one assigned arm's realized log, never a latent state or unassigned outcome."""
    params={} if params is None else params
    exog=model.batch_exog(size,eq.LENGTH,root,cell,rng)
    assignment=None
    if cohorts is None:
        row=model.batch_rollout(family,"random",exog,return_observed=True,**params)
        events,probe=row["events"],row["probe"]
    else:
        assignment=eq.balanced_arms(cohorts,root,cell,rng)
        events=np.empty((size,eq.LENGTH,3)); probe=np.empty((size,2))
        for arm,policy in enumerate(("never","always")):
            selected=assignment==arm
            row=model.batch_rollout(family,policy,tuple(a[selected] for a in exog),return_observed=True,**params)
            events[selected]=row["events"]; probe[selected]=row["probe"]
    uniforms=np.stack([rng(root,4,cell,i,7).random(eq.LENGTH+1) for i in range(size)])
    return events,probe,uniforms,assignment


def features(log,scenario):
    if scenario!="late_dropout":
        return eq.features_for(log,scenario)
    # Independent 30% participant dropout after 20 events; all later events and probe missing.
    events,probe,uniforms,assignment=log
    dropout=uniforms[:,-1]<.3
    missing=np.zeros(events.shape[:2],dtype=bool)
    missing[dropout,eq.LENGTH//2:]=True
    observed=events.copy(); observed[missing]=np.nan
    test=probe.copy(); test[dropout]=np.nan
    x=eq.extract_features(observed,test,missing,dropout)
    if assignment is not None:
        arms=[eq.mean_available(x[assignment==arm].reshape(-1,eq.ARM_SIZE,x.shape[1]),axis=1)
              for arm in (0,1)]
        x=np.column_stack((*arms,arms[1]-arms[0]))
    return x,missing.mean(),dropout.mean(),np.isnan(x).mean()


class NominalCentroid:
    """Fixed scaler/centroids, separate nominal calibration of abstention heuristics."""
    def __init__(self,X,Y,calibration):
        if not np.all(np.isfinite(X)) or not np.all(np.isfinite(calibration)):
            raise ValueError("nominal development/calibration must be complete")
        mean=X.mean(0); scale=X.std(0)
        self.active=scale>1e-12  # do not standardize degenerate absence/uptake columns
        if not np.any(self.active):
            raise ValueError("no nonconstant nominal features")
        self.mean=mean[self.active]; self.scale=scale[self.active]
        z=(X[:,self.active]-self.mean)/self.scale
        self.centroids=np.stack([z[Y==i].mean(0) for i in range(len(FAMILIES))])
        _,distance,margin,_=self.score(calibration)
        self.radius=float(np.quantile(distance,.95))
        self.margin_floor=float(np.quantile(margin,.05))

    def score(self,X):
        x=X[:,self.active]
        informative=np.any(np.isfinite(x),axis=1)
        z=(np.where(np.isfinite(x),x,self.mean)-self.mean)/self.scale
        distances=np.sqrt(np.mean((z[:,None,:]-self.centroids)**2,axis=2))
        order=np.argsort(distances,axis=1,kind="stable")
        nearest,runnerup=np.take_along_axis(distances,order[:,:2],axis=1).T
        margin=(runnerup-nearest)/np.maximum(runnerup,1e-15)
        return order[:,0],nearest,margin,informative

    def predict(self,X):
        forced,distance,margin,informative=self.score(X)
        far=distance>self.radius
        close=margin<=self.margin_floor
        accepted=(~far)&(~close)&informative
        return forced,accepted,far,close,informative


def report(fit,X,Y=None,compatible=()):
    forced,accepted,far,close,informative=fit.predict(X)
    labels=np.where(accepted,forced,len(FAMILIES))
    counts=np.bincount(labels,minlength=len(FAMILIES)+1)
    result=dict(n=len(X),coverage=float(accepted.mean()),
                forced_counts=np.bincount(forced,minlength=len(FAMILIES)).tolist(),
                decision_counts=counts.tolist(),far=int(far.sum()),small_margin=int(close.sum()),
                all_missing=int((~informative).sum()))
    if Y is not None:
        confusion=np.zeros((len(FAMILIES),len(FAMILIES)+1),dtype=int)
        np.add.at(confusion,(Y,labels),1)
        correct=forced==Y
        strata=[correct[Y==i] for i in range(len(FAMILIES))]
        mcse=np.sqrt(sum(r.var(ddof=1)/len(r) for r in strata))/len(strata)
        result.update(forced_accuracy=float(correct.mean()),forced_mcse_pp=float(100*mcse),
                      accepted_correct_over_all=float(np.mean(correct&accepted)),
                      selective_accuracy=float(correct[accepted].mean()) if accepted.any() else None,
                      confusion=confusion.tolist())
    elif compatible:
        # Alias-equivalent generators have a compatible label SET, not a unique truth.
        result.update(compatible_labels=list(compatible),
                      compatible_accepted=int(np.sum(accepted&np.isin(forced,[FAMILIES.index(v) for v in compatible]))))
    return result


def diagnostic(unit,development,calibration,pilot,offset,rng):
    cohorts=unit=="cohort"
    def build(family,root,cell,n,params=None):
        size=n*2*eq.ARM_SIZE if cohorts else n
        return observed_log(size,family,root,cell,rng,n if cohorts else None,params)
    def cohort_rows(logs,mask):
        rows=[features(log,mask) for log in logs]
        return np.concatenate([r[0] for r in rows]),np.mean([r[1:] for r in rows],axis=0)
    train,_=cohort_rows([build(f,2202,offset+i,development) for i,f in enumerate(FAMILIES)],"none")
    cal,_=cohort_rows([build(f,2202,offset+10+i,calibration) for i,f in enumerate(FAMILIES)],"none")
    fit=NominalCentroid(train,np.repeat(np.arange(len(FAMILIES)),development),cal)
    fit_record=dict(active_features=np.flatnonzero(fit.active).tolist(),imputation_mean=fit.mean.tolist(),
                    scale=fit.scale.tolist(),centroids=fit.centroids.tolist(),
                    radius=fit.radius,margin_floor=fit.margin_floor)
    nominal=[build(f,3303,offset+20+i,pilot) for i,f in enumerate(FAMILIES)]
    nuisance=[build(f,3303,offset+20+i,pilot,NUISANCE) for i,f in enumerate(FAMILIES)]
    weak=[build(f,3303,offset+20+i,pilot,WEAK[f]) for i,f in enumerate(FAMILIES)]
    configs={
        "nominal":(nominal,"none"),"mcar10":(nominal,"mcar10"),
        "mcar30":(nominal,"mcar30"),"mnar":(nominal,"mnar"),"late_dropout":(nominal,"late_dropout"),
        "nuisance":(nuisance,"none"),"weak":(weak,"none"),"nuisance_mnar":(nuisance,"mnar")}
    labeled={}
    Y=np.repeat(np.arange(len(FAMILIES)),pilot)
    for scenario,(logs,mask) in configs.items():
        X,stats=cohort_rows(logs,mask)
        labeled[scenario]=dict(report(fit,X,Y),event_missing=float(stats[0]),
                               probe_missing=float(stats[1]),unknown_aggregate_fraction=float(stats[2]))
    unlabeled={}
    for i,(name,(carrier,params,compatible,alias)) in enumerate(UNLABELED.items()):
        cell=offset+30+i
        log=build(carrier,3303,cell,pilot,params)
        alias_equal=None
        if alias is not None:
            reference=build(alias,3303,cell,pilot)
            alias_equal=all(a is None and b is None or np.array_equal(a,b) for a,b in zip(log,reference))
            if not alias_equal:
                raise RuntimeError("claimed boundary equivalence not reproduced")
        X,*stats=features(log,"none")
        unlabeled[name]=dict(report(fit,X,compatible=compatible),alias_exact_observed_logs=alias_equal)
    return dict(development_per_family=development,calibration_per_family=calibration,
                pilot_per_family=pilot,fit=fit_record,labeled=labeled,unlabeled=unlabeled)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists(): raise FileExistsError("use a new pilot output path")
    paths=(Path(__file__),Path(eq.__file__),Path(model.__file__),Path(eq.cp_pilot.__file__))
    hashes=lambda:{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    before=hashes(); start=time.perf_counter()
    results={"individual":diagnostic("individual",400,200,200,1500,eq.cp_pilot.rng),
             "cohort":diagnostic("cohort",60,40,40,1600,eq.cp_pilot.rng)}
    if hashes()!=before: raise RuntimeError("source changed during diagnostic")
    data=dict(stage="PARTIAL_T03",primary_contrast="NOT_RUN",base_sha=BASE_SHA,
              configuration=dict(families=list(FAMILIES),decision_labels=[*FAMILIES,"abstain"],
                  roots=dict(development=2202,pilot=3303),cell_offsets=dict(individual=1500,cohort=1600),
                  cell_split="development offset+j, calibration offset+10+j, pilot labeled offset+20+j, unlabeled offset+30+i",
                  mask_stream=7,assignment_stream=8,episodes=eq.LENGTH,arm_size=eq.ARM_SIZE,
                  nominal_model="fixed Euclidean RMS nearest centroid, nonconstant nominal features only, development-only scaling and mean imputation",
                  rejection="95th percentile nearest distance or margin <=5th percentile, fixed separate nominal calibration; also all features missing",
                  masks=dict(mcar10=.1,mcar30=.3,mnar="0.1 after success, 0.5 after failure",
                             late_dropout="independent 30% after half training; subsequent events and probe hidden"),
                  nuisance=NUISANCE,weak=WEAK,
                  unlabeled={name:dict(carrier=carrier,parameters=params,compatible=list(compatible),alias=alias)
                             for name,(carrier,params,compatible,alias) in UNLABELED.items()}),
              source_sha256=before,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
              elapsed_seconds=time.perf_counter()-start,results=results,
              limitations=["No refit or tuning on pilot. Threshold percentiles are engineering diagnostics, not calibrated inferential guarantees.",
                           "Labeled shifts retain the nominal family definitions; weak positive coefficients can approach collapse. Boundary aliases and off-family rows have no unique truth or accuracy.",
                           "Negative transfer/substitution coefficients are stress tests beyond prespecified nonnegative ranges; not clinical hypotheses.",
                           "Pilot labeled scenarios share exogenous paths and masks; descriptive paired shifts, not independent samples.",
                           "Forced accuracy MCSE is conditional on fixed fitted classifier, strata and scenario; selective accuracy must be interpreted with coverage.",
                           "Only observed arm and realized outcomes enter features; no latent skill, susceptibility, true conditional success or missing values enter prediction.",
                           "No parameter recovery, clinical interpretation, final seed or protocol freeze; T03 remains IN_PROGRESS, T04 BLOCKED."])
    args.output.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
