"""E1.2.9 independent area-grid audit and pre-freeze plan (no final seed calls)."""
import argparse
import hashlib
from itertools import product
import json
import math
from pathlib import Path
import numpy as np

PAPER = Path(__file__).resolve().parents[1]
BASE_SHA = "7576ae9b36f93b6b013cb4ec4d454f197257b02e"
SPEC = list(product((2,4),(0,1,3,6),(.5,1.),(0.,.025,.1),(False,),(0.,)))
SPEC += list(product((4,),(0,1,3,6),(.5,1.),(0.,.025,.1),(True,),(-.2,0.,.2)))
N = 200
TARGET = .05
TOL = 1e-10
PRIMARY = 1034


def close(x,y):
    if np.shape(x)!=np.shape(y) or not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        raise ValueError("nonfinite audit statistic")
    np.testing.assert_allclose(x,y,rtol=0,atol=TOL)


def simulate(spec,cell):
    """Independent per-channel recurrence, no import of pilot model or aggregator."""
    ratio,delay,amp,sigma,nonlinear,asym = spec
    idx = np.arange(N)
    orientation = np.where(idx%2,1,-1)
    impulse = np.zeros((N,2))
    impulse[idx,(idx//2)%2] = amp*np.where(idx//4%2,1.,-1.)
    noise = np.zeros((N,30,2))
    if sigma:
        for i in idx:
            rng = np.random.default_rng(np.random.SeedSequence(3303,spawn_key=(3,cell,int(i),0)))
            noise[i] = rng.normal(0,sigma,(30,2))
    scores,events = [],[]
    for r in (orientation*np.log(ratio),np.zeros(N)):
        z = np.zeros((N,31,2))
        z[:,0,:] = impulse
        coefficients = [.25*np.exp(r),.25*np.exp(-r)]
        for t in range(1,31):
            for channel in (0,1):
                prev = z[:,t-1,channel]
                delayed = z[:,t-1-delay,1-channel] if t-1>=delay else np.zeros(N)
                if nonlinear:
                    # Explicit directional damping branch independent of pilot sign arithmetic.
                    damping = np.where(prev>0,.5+asym/2,np.where(prev<0,.5-asym/2,.5))
                    z[:,t,channel] = (1-damping)*prev + coefficients[channel]*np.tanh(delayed) + noise[:,t-1,channel]
                else:
                    z[:,t,channel] = .5*prev + coefficients[channel]*delayed + noise[:,t-1,channel]
        if not np.all(np.isfinite(z)):
            raise ValueError("nonfinite independent recurrence")
        peak = np.maximum(abs(z[:,:,0]),abs(z[:,:,1]))
        scores.append(np.sum(np.maximum(peak-.2,0),axis=1))
        events.append(int(np.count_nonzero(np.count_nonzero(peak[:,21:]>.2,axis=1)>=8)))
    return scores[0]-scores[1],events


def summarize(d):
    if len(d)!=N or not np.all(np.isfinite(d)):
        raise ValueError("invalid paired rows")
    layers = [d[i::8] for i in range(8)]
    means = [float(np.mean(x)) for x in layers]
    variance = float(np.mean([np.var(x,ddof=1) if np.ptp(x)>0 else 0. for x in layers]))
    return dict(mean=float(np.mean(means)),stratum_means=means,within_stratum_variance=variance,
                mcse=math.sqrt(variance/N),nonzero=int(np.count_nonzero(d)))


def plan_cell(row,spec,independent):
    s,events=independent
    if type(row["failures"]) is not int or row["failures"]!=0 or row["deterministic"] is not (spec[3]==0):
        raise ValueError("failed or mismatched cell")
    if row["secondary_persistent_counts"]!=events or row["area"]["nonzero"]!=s["nonzero"]:
        raise ValueError("endpoint count mismatch")
    for key in ("mean","stratum_means","within_stratum_variance","mcse"):
        close(row["area"][key],s[key])
    for key in ("max_trajectory_or_area_error","null_area_error"):
        if not math.isfinite(row[key]) or not 0<=row[key]<=TOL:
            raise ValueError("numerical check failed")
    v = s["within_stratum_variance"]
    precision = row["area"]["precision_scenarios"]["0.05"]
    if spec[3]==0:
        if v!=0 or any(precision[k] is not None for k in ("required","illustrative_with_floor","within_cap")):
            raise ValueError("invalid deterministic qualification")
        return dict(cell=row["cell"],mode="deterministic",evaluations=8,seed=None,R=None,
                    independent_variance=0.,secondary_persistent_counts=events)
    if not math.isfinite(v) or v<=0:
        raise ValueError("zero or invalid stochastic variance")
    required=8*math.ceil(v/(8*TARGET**2))
    R=max(1000,required)
    if R>10000 or type(precision["required"]) is not int or type(precision["illustrative_with_floor"]) is not int or precision["within_cap"] is not True or precision!={"required":required,"illustrative_with_floor":R,"within_cap":True}:
        raise ValueError("precision unqualified or inconsistent")
    return dict(cell=row["cell"],mode="stochastic",R=R,per_stratum=R//8,
                independent_variance=v,predicted_mcse=math.sqrt(v/R),
                secondary_persistent_counts=events)


def plan(manifest, replay=simulate):
    """Fail closed on any invalid/incomplete row; no plan emitted for partial evidence."""
    invariants={"stage":"PARTIAL_T03","base_sha":"d9a96baacc5dcbe81dc608228fea088037f69693",
                "root":3303,"n":200,"threshold":.2,"horizon":30,"mcse_target":TARGET,
                "allocation":"equal 8 strata","stochastic":80,"deterministic":40,"failed_cells":0,
                "stochastic_qualified":80,"final_seeds":"NOT_RUN","protocol_frozen":False}
    if any(manifest.get(k)!=v or type(manifest.get(k)) is not type(v) for k,v in invariants.items()) or len(manifest["cells"])!=120:
        raise ValueError("manifest gate failed")
    result=[]
    keys=("ratio","delay","amplitude","sigma","nonlinear","asymmetry")
    for i,(row,spec) in enumerate(zip(manifest["cells"],SPEC)):
        if type(row["cell"]) is not int or row["cell"]!=1000+i or type(row["nonlinear"]) is not bool or tuple(row[k] for k in keys)!=spec:
            raise ValueError("cell inventory mismatch")
        if row["failures"]:
            raise ValueError("failed cell")
        d,events=replay(spec,row["cell"])
        result.append(dict(plan_cell(row,spec,(summarize(d),events)),**dict(zip(keys,spec))))
    stochastic=[r for r in result if r["mode"]=="stochastic"]
    if manifest["candidate_R"]!=max(r["R"] for r in stochastic):
        raise ValueError("aggregate candidate mismatch")
    return dict(review="GO_TO_E1.3_FREEZE_REVIEW_ONLY",base_sha=BASE_SHA,primary_cell=PRIMARY,owner_decision_date="2026-12-31",
                cells=result,stochastic_cells=len(stochastic),deterministic_cells=len(result)-len(stochastic),
                model=dict(a=.5,c=.25,horizon=30,threshold=.2,noise="independent Gaussian innovations, shared within each paired replicate",prehistory="zero, impulse at t=0"),
                max_independent_variance=max(r["independent_variance"] for r in stochastic),
                max_predicted_mcse=max(r["predicted_mcse"] for r in stochastic),
                max_variance_cell=max(stochastic,key=lambda r:r["independent_variance"])["cell"],
                planned_stochastic_pairs=sum(r["R"] for r in stochastic),
                planned_deterministic_pairs=8*(len(result)-len(stochastic)),target=TARGET,
                proposed_final_seed=dict(root=4404,paper=3,cell_ids="1000..1119; deterministic cells use no RNG",
                    replica_ids="0..R-1",stream=0,spawn_key="(3,cell_id,replica_id,0)",
                    allocation="i%2 orientation; (i//2)%2 partner; (i//4)%2 sign"),
                final_seeds="NOT_RUN",protocol_frozen=False,
                rules=["Freeze exact complete cell inventory and seed manifest before any final computation.",
                       "Stochastic R fixed from positive independent pilot within-stratum variance, minimum 1000, maximum 10000 and multiple of 8. Deterministic: evaluate exactly eight strata once; no MCSE estimate.",
                       "Failure of any pair/shape/finite/secondary/tolerance check invalidates entire cell; retain all expected replicates and failure count; no dropping, replacing, imputing or outcome-dependent extension.",
                       "Do not start final seed 4404 through pilot runner. Use separate reviewed final runner with fail-closed protocol SHA gate.",
                       "If measured final MCSE exceeds 0.05, report precision not met. No adaptive top-up, no effect-based stop; halt if technical integrity fails.",
                       "Only cell 1034 linear ratio4/delay1/amplitude1/sigma.025 is primary. Other conditions descriptive sensitivity; nonlinear not isospectral."])
    

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    evidence=PAPER/"results/full-qualification-e128.json"
    manifest=json.loads(evidence.read_text())
    for name,digest in manifest["source_sha256"].items():
        p=PAPER.parents[1]/"scripts"/name if name=="cp_pilot.py" else PAPER/"analysis"/name
        if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:
            raise ValueError("historical source hash mismatch")
    out=plan(manifest)
    out.update(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               evidence_sha256=hashlib.sha256(evidence.read_bytes()).hexdigest(),numpy=np.__version__)
    with args.output.open("x",encoding="utf-8") as handle:
        json.dump(out,handle,indent=2,allow_nan=False);handle.write("\n")


if __name__=="__main__":
    main()
