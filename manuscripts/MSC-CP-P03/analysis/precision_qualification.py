"""E1.2.4 independent exploratory precision assessment of the secondary area endpoint."""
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

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import cp_pilot

BASE_SHA = "f23bc32be9921e4bf961fef57d48d6ab8a08e455"
ROOT = 3303
TARGETS = (.05, .1)  # illustrative MCSE, state-times-step; not an approved gate
CELLS = [(4, d, s, False, 0.) for d in (0,1,3,6) for s in (0., .025, .1)]
CELLS += [(2,1,.025,False,0.)] + [(4,1,.025,True,a) for a in (-.2,0.,.2)]


def precision(d):
    d=np.asarray(d,float)
    if d.ndim!=1 or len(d)<16 or len(d)%8 or not np.isfinite(d).all():
        raise ValueError("finite paired differences with balanced eight strata required")
    strata=d.reshape(-1,8)
    means=strata.mean(axis=0)
    variances=strata.var(axis=0,ddof=1)
    # Exact repeated values can acquire tiny spurious variance by rounding the mean.
    variances[np.ptp(strata,axis=0)==0]=0.
    var=float(variances.mean())
    # Var(overall mean) = average within-stratum sample variance / total n.
    candidates={}
    for target in TARGETS:
        required=8*math.ceil(var/target**2/8) if var>0 else None
        planned=max(1000,required) if required is not None else None
        candidates[str(target)]=dict(required=required,
            illustrative_with_floor=planned if planned is not None and planned<=10000 else None,
            within_cap=planned<=10000 if planned is not None else None)
    return dict(mean=float(means.mean()),stratum_means=means.tolist(),
                within_stratum_variance=var,mcse=float(np.sqrt(var/len(d))),
                nonzero=int(np.count_nonzero(d)),precision_scenarios=candidates)


def run(n=200):
    if type(n) is not int or n<16 or n>200 or n%8:
        raise ValueError("balanced technical pilot 16..200")
    model=cp_pilot.load(3)
    records=[]
    for j,(ratio,delay,sigma,nonlinear,asymmetry) in enumerate(CELLS):
        cell=700+j
        a,b=[],[]
        for i in range(n):
            r=(1 if i%2 else -1)*np.log(ratio)
            impulse=np.zeros(2); impulse[(i//2)%2]=1 if (i//4)%2 else -1
            noise=cp_pilot.rng(ROOT,3,cell,i,0).normal(0,sigma,(30,2))
            a.append(model.extended_endpoints(model.rollout(r,delay,impulse,noise,nonlinear,asymmetry)))
            b.append(model.extended_endpoints(model.rollout(0,delay,impulse,noise,nonlinear,asymmetry)))
        a,b=np.array(a),np.array(b)
        records.append(dict(cell=cell,ratio=ratio,delay=delay,sigma=sigma,
            nonlinear=nonlinear,asymmetry=asymmetry,amplitude=1.,
            primary_counts=[int(a[:,0].sum()),int(b[:,0].sum())],
            excess_area=precision(a[:,2]-b[:,2]),
            restricted_return_index=precision(a[:,3]-b[:,3])))
        # Precision scenarios have area units; never present them as return-index plans.
        del records[-1]["restricted_return_index"]["precision_scenarios"]
    return dict(stage="PARTIAL_T03",root=ROOT,n=n,allocation="equal 8 orientation/partner/sign strata",
                horizon=30,threshold=.2,area_mcse_scenarios=list(TARGETS),cells=records,
                decision="OWNER_DECISION_REQUIRED",primary_endpoint="unchanged",
                limitations=["Independent pilot cells, descriptive only; no multiplicity-adjusted inference.",
                             "Area targets illustrative in state-times-step; not authorized precision or final R.",
                             "Zero within-stratum variance does not qualify a replication count.",
                             "Nonlinear sensitivity is not an isospectral comparison."])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    paths=[Path(__file__),Path(cp_pilot.load(3).__file__),Path(cp_pilot.__file__)]
    digest=lambda:{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    before=digest()
    start=time.monotonic()
    result=run()
    if digest()!=before:
        raise RuntimeError("source changed")
    result.update(base_sha=BASE_SHA,source_sha256=before,python=platform.python_version(),
                  numpy=np.__version__,scipy=scipy.__version__,elapsed_seconds=time.monotonic()-start)
    with args.output.open("x",encoding="utf-8") as handle:
        json.dump(result,handle,indent=2,allow_nan=False);handle.write("\n")


if __name__=="__main__":
    main()
