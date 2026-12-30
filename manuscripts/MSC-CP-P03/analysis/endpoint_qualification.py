"""E1.2.3 pilot-only comparison of pre-existing secondary endpoints."""
import argparse
import hashlib
import json
import platform
import sys
from pathlib import Path

import numpy as np
import scipy

sys.path.insert(0,str(Path(__file__).resolve().parents[3] / "scripts"))
import cp_pilot

CELL=300
ROOT=3303
BASE_SHA="7a9ab72d3297b2123f4af060eb42e1aa8576d912"
NAMES=("persistent","endpoint","excess_area","restricted_return_index","no_return")


def qualify(n=200):
    if type(n) is not int or not 16<=n<=200 or n%8:
        raise ValueError("pilot requires 16..200 balanced replicas")
    m=cp_pilot.load(3)
    a,b=[],[]
    for i in range(n):
        r=(1 if i%2 else -1)*np.log(4)
        impulse=np.zeros(2)
        impulse[(i//2)%2]=1 if (i//4)%2 else -1
        noise=cp_pilot.rng(ROOT,3,CELL,i,0).normal(0,.025,(30,2))
        a.append(m.extended_endpoints(m.rollout(r,1,impulse,noise)))
        b.append(m.extended_endpoints(m.rollout(0,1,impulse,noise)))
    a,b=np.array(a),np.array(b)
    diff=a-b
    rows={}
    for j,name in enumerate(NAMES):
        d=diff[:,j]
        strata=d.reshape(-1,8)
        # Equal fixed allocation: independent replicas within each of eight strata.
        var=np.var(strata,axis=0,ddof=1)
        mcse=float(np.sqrt(np.sum(var)/(64*(n//8))))
        rows[name]=dict(asymmetric_mean=float(a[:,j].mean()),symmetric_mean=float(b[:,j].mean()),
                        paired_mean=float(d.mean()),paired_sd=float(d.std(ddof=1)),
                        stratified_mcse=mcse,nonzero_pairs=int(np.count_nonzero(d)),
                        distinct_differences=int(len(np.unique(d))))
    bound=m.recovery_diagnostics(1,cp_pilot.rng)
    asym=bound["asymmetric_mean_bound"]; sym=bound["symmetric_mean_bound"]
    cap=10000
    return dict(stage="PARTIAL_T03",root=ROOT,cell=CELL,n=n,allocation="equal 8 orientation/partner/sign strata",
                configuration=dict(delay=1,amplitude=1,sigma=.025,horizon=30,threshold=.2),
                endpoints=rows,primary_counts=[int(a[:,0].sum()),int(b[:,0].sum())],
                primary_bounds=dict(asymmetric_risk_upper=asym,symmetric_risk_upper=sym,
                    contrast_pp_lower=-100*sym,contrast_pp_upper=100*asym,
                    cap_replicas=cap,expected_events_upper=[cap*asym,cap*sym],
                    probability_at_least_one_symmetric_upper=min(1.,cap*sym)),
                decision="REVISE_PRIMARY_INFORMATIVENESS",
                proposal="Retain primary as rare-event bound; consider prespecified excess area as new primary only after owner decision, protocol revision and independent qualification. No endpoint selected or frozen here.",
                limits=["Pilot contrasts are descriptive, not confirmatory.",
                        "Analytic bounds are not estimated event frequencies.",
                        "Continuous endpoints have different units, not comparable to the 1 pp criterion.",
                        "No final R, no final seed, no endpoint change."])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n",type=int,default=200)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    model=Path(cp_pilot.load(3).__file__)
    sources=(Path(__file__),model,Path(cp_pilot.__file__))
    hashes=lambda:[hashlib.sha256(p.read_bytes()).hexdigest() for p in sources]
    before=hashes()
    result=qualify(args.n)
    if hashes()!=before:
        raise RuntimeError("source changed")
    result.update(base_sha=BASE_SHA,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                  source_sha256=dict(zip(("qualification","model","pilot"),before)))
    with args.output.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(result,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
