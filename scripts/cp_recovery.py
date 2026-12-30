"""E1.2.2 technical recovery; no final seeds; atomic P02 checkpoints."""
import argparse
import hashlib
import json
import platform
import math
from contextlib import closing
import time
from pathlib import Path
import numpy as np
import scipy
import cp_pilot
import cp_checkpoint as checkpoint
from cp_pilot import load,rng


def atomic(path,data):
    temp=path.with_suffix(path.suffix+".tmp")
    temp.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    temp.replace(path)


def provenance(paper):
    source = cp_pilot.ROOT / f"manuscripts/MSC-CP-P{paper:02d}/analysis/simulate.py"
    digest=lambda path: hashlib.sha256(Path(path).read_bytes()).hexdigest()
    return dict(paper=paper,stage="PARTIAL_T03",root=3303,python=platform.python_version(),
                numpy=np.__version__,scipy=scipy.__version__,
                source_sha256=digest(source),runner_sha256=digest(__file__),
                pilot_sha256=digest(cp_pilot.__file__),checkpoint_sha256=digest(checkpoint.__file__))


def p02(path,budget,n):
    if type(n) is not int or not 1 <= n <= 200 or not math.isfinite(budget) or budget <= 0:
        raise ValueError("invalid pilot size or budget")
    stop=time.monotonic()+budget
    meta=provenance(2)
    m=load(2)
    if tuple(m.FAMILIES)!=checkpoint.FAMILIES:
        raise ValueError("model family order changed")
    config=dict(meta,checkpoint_schema=1,replicas_per_family=n,
                trials_per_replica=checkpoint.TRIALS,starts=checkpoint.STARTS,
                cell_offset=checkpoint.CELL_OFFSET)
    with closing(checkpoint.connect(path)) as db:
        checkpoint.initialize(db,config)
        done={key for key,_,_ in checkpoint.read_records(db,n)}
        for replica in range(n):
            for i,true in enumerate(m.FAMILIES):
                # Skip completed rows before regenerating any synthetic observations.
                pending=[(j,k,s,(true,replica,channel,family,s))
                         for j,channel in enumerate(checkpoint.CHANNELS)
                         for k,family in enumerate(m.FAMILIES)
                         for s in range(checkpoint.STARTS)
                         if (true,replica,channel,family,s) not in done]
                if not pending:
                    continue
                if time.monotonic()>=stop:
                    return
                cell=checkpoint.CELL_OFFSET+i
                x,_=m.design(checkpoint.TRIALS,rng(3303,2,cell,replica,0))
                v,L,z=m.parameters(x,true)
                y,t=m.generate(v,L,z,rng(3303,2,cell,replica,1))
                for j,k,s,key in pending:
                    if time.monotonic()>=stop:
                        return
                    t0=time.monotonic()
                    try:
                        result=m.fit_family(x,y,t,key[3],key[2]=="joint",
                            rng(3303,2,cell,replica,10+100*j+10*k+s),
                            starts=1,start_index=s,terms=8,deadline=stop)
                    except TimeoutError:
                        return
                    if provenance(2)!=meta:
                        raise RuntimeError("source changed during recovery")
                    checkpoint.append(db,key,result,time.monotonic()-t0,n)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper",type=int,choices=(1,2,3,4))
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--budget-seconds",type=float,default=60)
    parser.add_argument("--n",type=int,default=2)
    args=parser.parse_args()
    if args.n<1 or args.n>200 or not math.isfinite(args.budget_seconds) or args.budget_seconds<=0:parser.error("invalid pilot size or budget")
    if args.paper==2:
        p02(args.output,args.budget_seconds,args.n)
    else:
        meta=provenance(args.paper);m=load(args.paper);t=time.monotonic()
        result=m.recovery_diagnostics(args.n,rng)
        if provenance(args.paper)!=meta:
            raise RuntimeError("source changed during recovery")
        atomic(args.output,dict(meta,results=result,elapsed_seconds=time.monotonic()-t))


if __name__=="__main__":
    main()
