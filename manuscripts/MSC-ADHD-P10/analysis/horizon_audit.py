"""Audit finite-sample horizon bounds against regenerated synthetic truth.

Uses the canonical deterministic seed mapping; does not change generator
identity, historical checkpoints, or assert coverage of population CIF.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from recovery import identification_bounds
from simulate import generate_episodes


def stream(cfg,sid,n,rep):
    key=int.from_bytes(hashlib.sha256(sid.encode()).digest()[:4],"big")
    seed=int(np.random.SeedSequence([cfg["seed"],key,n,rep]).generate_state(1,dtype=np.uint64)[0])
    return np.random.default_rng(seed)


def latent_truth(cfg,scenario,n,rep):
    rng=stream(cfg,scenario["id"],n,rep)
    x=rng.binomial(1,cfg["p_x"],n)
    r=rng.exponential(size=n)/np.array(cfg["recovery_rates"])[x]
    latent_a=rng.exponential(size=n)
    if scenario["abandonment_rate"]>0:
        latent_a/=scenario["abandonment_rate"]
    else:
        latent_a.fill(np.inf)
    return (r<=latent_a)&(r<=cfg["horizon"])


def audit(cfg,archived):
    reference={(r["scenario"],r["n"],r["replication"]):(r["lower"],r["upper"])
               for r in archived if r["method"]=="bounds"}
    rows=[]
    for scenario in cfg["scenarios"]:
        sid=scenario["id"]
        if sid not in ("S03","S04","S05","S06"):
            continue
        for n in cfg["sample_sizes"]:
            bounds=[]; actual=[]; unresolved=0; recover_unresolved=0; finite_contained=0; archive_matches=0
            for rep in range(cfg["replications"]):
                obs=generate_episodes(n,cfg,scenario,stream(cfg,sid,n,rep))
                truth=latent_truth(cfg,scenario,n,rep)
                s=obs["status"] if "status" in obs else np.where(
                    obs["event"]==1,1,np.where(obs["loss"],-1,0))
                lo,hi=identification_bounds(s)
                finite=float(truth.mean())
                if (np.any((s==1)&~truth) or np.any((s==0)&truth)):
                    raise AssertionError((sid,n,rep))
                finite_contained+=lo<=finite<=hi
                if sid=="S06":
                    assert (lo,hi)==reference[sid,n,rep]
                    archive_matches+=1
                unresolved+=int((s==-1).sum())
                recover_unresolved+=int(((s==-1)&truth).sum())
                bounds.append((lo,hi));actual.append(finite)
            b=np.array(bounds); actual=np.array(actual)
            mean=b.mean(axis=0)
            rows.append({"scenario":sid,"n":n,"replays":cfg["replications"],
                         "finite_contained":int(finite_contained),"archive_matches":archive_matches,
                         "mean_lower":float(mean[0]),"mean_upper":float(mean[1]),
                         "mean_realized_truth":float(actual.mean()),
                         "mean_width":float(np.mean(b[:,1]-b[:,0])),
                         "unresolved":unresolved,"recovered_unresolved":recover_unresolved,
                         "truth_fraction_of_unresolved":recover_unresolved/unresolved if unresolved else None,
                         "sensitivity":{str(q):float(mean[0]+q*(mean[1]-mean[0])) for q in (0,.25,.5,.75,1)}})
    return rows


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--collected",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    d=json.loads(args.collected.read_text())
    if not (d["synthetic"] and d["complete"]):
        raise ValueError("complete synthetic checkpoint required")
    result={"synthetic":True,"config_sha256":d["config_sha256"],"rows":audit(d["config"],d["rows"])}
    args.out.write_text(json.dumps(result,indent=2)+"\n")
