"""E1.2.3 exploratory mechanism recovery from event-level incomplete logs."""
import argparse
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy

sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
import cp_pilot
model=cp_pilot.load(4)

BASE_SHA="7a9ab72d3297b2123f4af060eb42e1aa8576d912"
SCENARIOS=("none","mcar10","mcar30","mnar")
LENGTH=40
ARM_SIZE=20


def mean_available(x,axis):
    """Empty records stay unknown, never become a failure or a success."""
    count=np.isfinite(x).sum(axis=axis)
    return np.divide(np.nansum(x,axis=axis),count,
                     out=np.full(np.shape(count),np.nan,dtype=float),where=count>0)


def mask_events(events,probe,uniforms,scenario):
    if scenario=="mnar":
        # p(missing | realized Bernoulli outcome) = .1 after success, .5 after failure.
        probabilities=.1+.4*(1-events[:,:,2])
        probe_probability=.1+.4*(1-probe[:,1])
    else:
        probabilities=probe_probability={"none":0.,"mcar10":.1,"mcar30":.3}[scenario]
    missing=uniforms[:,:-1]<probabilities
    probe_missing=uniforms[:,-1]<probe_probability
    observed=events.astype(float,copy=True); observed[missing]=np.nan
    test=probe.astype(float,copy=True); test[probe_missing]=np.nan
    return observed,test,missing,probe_missing


def extract_features(observed,test,missing,probe_missing):
    """Aggregate only observed event records; pass retention as observable features."""
    mid=observed.shape[1]//2
    means=mean_available(observed,axis=1)
    first=mean_available(observed[:,:mid],axis=1)
    second=mean_available(observed[:,mid:],axis=1)
    return np.column_stack((means,first[:,1],second[:,1],first[:,2],second[:,2],
                            test,missing.mean(axis=1),probe_missing))


def balanced_arms(cohorts,root,cell,rng):
    # Independent randomization stream; exactly twenty disjoint people per arm.
    assignment=np.zeros((cohorts,2*ARM_SIZE),dtype=int)
    for i in range(cohorts):
        chosen=rng(root,4,cell,i,8).permutation(2*ARM_SIZE)[:ARM_SIZE]
        assignment[i,chosen]=1
    return assignment.ravel()


def observed_log(size,family,root,cell,rng,cohorts=None):
    exog=model.batch_exog(size,LENGTH,root,cell,rng)
    assignment=None
    if cohorts is None:
        row=model.batch_rollout(family,"random",exog,return_observed=True)
        events,probe=row["events"],row["probe"]
    else:
        assignment=balanced_arms(cohorts,root,cell,rng)
        events=np.empty((size,LENGTH,3)); probe=np.empty((size,2))
        for arm,policy in enumerate(("never","always")):
            selected=assignment==arm
            # Only one observed policy per person; never read the other arm's outcome.
            row=model.batch_rollout(family,policy,tuple(a[selected] for a in exog),return_observed=True)
            events[selected]=row["events"]; probe[selected]=row["probe"]
    uniforms=np.stack([rng(root,4,cell,i,7).random(LENGTH+1) for i in range(size)])
    return events,probe,uniforms,assignment


def features_for(log,scenario):
    events,probe,uniforms,assignment=log
    observed,test,missing,probe_missing=mask_events(events,probe,uniforms,scenario)
    features=extract_features(observed,test,missing,probe_missing)
    if assignment is not None:
        arm_features=[mean_available(features[assignment==arm].reshape(-1,ARM_SIZE,features.shape[1]),axis=1)
                      for arm in (0,1)]
        features=np.column_stack((*arm_features,arm_features[1]-arm_features[0]))
    return features,missing.mean(),probe_missing.mean(),np.isnan(features).mean()


def classify(X,Y,Xt,Yt):
    pred=model.nearest_fit_predict(X,Y,Xt,np.isnan(X),np.isnan(Xt))
    confusion=np.zeros((len(model.FAMILIES),len(model.FAMILIES)),int)
    np.add.at(confusion,(Yt,pred),1)
    per_family=confusion.diagonal()/confusion.sum(axis=1)
    # Independent, stratified pilot units, fixed classifier and balanced family counts.
    n=confusion.sum(axis=1)
    mcse=np.sqrt(np.sum(per_family*(1-per_family)/(n-1)))/len(n)
    return dict(accuracy=float(np.mean(pred==Yt)),mcse_pp=float(100*mcse),
                confusion=confusion.tolist(),recall_by_family=per_family.tolist())


def diagnostic(rng,development_cohorts=60,pilot_cohorts=40,development_individual=400,pilot_individual=200):
    results={}
    for unit,development,pilot,offset in (
            ("individual",development_individual,pilot_individual,1200),
            ("cohort",development_cohorts,pilot_cohorts,1300)):
        caches={}
        for root,n,split in ((2202,development,"development"),(3303,pilot,"pilot")):
            cohorts=n if unit=="cohort" else None
            size=n*2*ARM_SIZE if cohorts is not None else n
            caches[split]=[observed_log(size,family,root,offset+j,rng,cohorts)
                           for j,family in enumerate(model.FAMILIES)]
        results[unit]={}
        for scenario in SCENARIOS:
            fitted=[]; stats=[]
            for split,n in (("development",development),("pilot",pilot)):
                rows=[features_for(log,scenario) for log in caches[split]]
                X=np.concatenate([r[0] for r in rows]); Y=np.repeat(np.arange(len(rows)),n)
                fitted.extend((X,Y)); stats.append(np.mean([r[1:] for r in rows],axis=0))
            result=classify(*fitted)
            result.update(development_per_family=development,pilot_per_family=pilot,
                          event_missing=float(stats[1][0]),probe_missing=float(stats[1][1]),
                          unknown_aggregate_fraction=float(stats[1][2]))
            results[unit][scenario]=result
    return results


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists(): raise FileExistsError("use a new pilot output path")
    paths=(Path(__file__),Path(model.__file__),Path(cp_pilot.__file__))
    hashes=lambda:{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    before=hashes()
    t=time.perf_counter()
    results=diagnostic(cp_pilot.rng)
    if hashes()!=before: raise RuntimeError("source changed during diagnostic")
    data=dict(stage="PARTIAL_T03",primary_contrast="NOT_RUN",base_sha=BASE_SHA,roots=dict(development=2202,pilot=3303),
              configuration=dict(families=list(model.FAMILIES),episodes=LENGTH,
                  cells=dict(individual=1200,cohort=1300),mask_stream=7,assignment_stream=8,
                  arm_size=ARM_SIZE,individual_policy="random",cohort_policies=["never","always"],
                  missing_event="whole record stress/use/success hidden; probe pair hidden separately",
                  mnar="P(missing)=.1 after success, .5 after failure",
                  classifier="nearest centroid with development-only imputation and scaling; fit per scenario",
                  features="nine observed aggregate features + event/probe missingness proportions; cohort arm means and differences",
                  chance=.2),source_sha256=before,python=platform.python_version(),numpy=np.__version__,
              scipy=scipy.__version__,elapsed_seconds=time.perf_counter()-t,results=results,
              limitations=["Nominal generator families and fixed parameters only; no latent parameter recovery.",
                  "Same observed logs and mask uniforms across missingness scenarios; unrelated development and pilot roots.",
                  "Cohort and individual units differ; classifier is not a clinical estimator.",
                  "Separate development fit for each mechanism; does not establish robustness to unknown missingness.",
                  "No final seed or protocol freeze; T03 remains IN_PROGRESS and T04 BLOCKED."])
    args.output.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
