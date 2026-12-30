"""E1.2.2 technical recovery; no final seeds; atomic P02 checkpoints."""
import argparse
import hashlib
import json
import platform
import time
from pathlib import Path
import numpy as np
import scipy
from cp_pilot import load,rng


def atomic(path,data):
    temp=path.with_suffix(path.suffix+".tmp")
    temp.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    temp.replace(path)


def provenance(paper):
    return dict(paper=paper,stage="PARTIAL_T03",root=3303,python=platform.python_version(),
                numpy=np.__version__,scipy=scipy.__version__,
                source_sha256=hashlib.sha256(Path(load(paper).__file__).read_bytes()).hexdigest(),
                runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


def p02(path,budget,n):
    m=load(2)
    meta=provenance(2)
    if path.exists():
        data=json.loads(path.read_text())
        if any(data.get(k)!=v for k,v in meta.items()) or data["replicas_per_family"]!=n:
            raise ValueError("checkpoint provenance or configuration mismatch")
    else:
        data=dict(meta,replicas_per_family=n,trials_per_replica=512,starts=10,
                  cell_offset=200,records={},elapsed_seconds=0.,state="IN_PROGRESS")
    start=time.monotonic()
    stop=start+budget
    previous=data["elapsed_seconds"]
    # Complete a paired replica before moving on; checkpoint each individual start.
    for replica in range(n):
        for i,true in enumerate(m.FAMILIES):
            cell=200+i
            key=f"{true}:{replica}"
            x,_=m.design(512,rng(3303,2,cell,replica,0))
            v,L,z=m.parameters(x,true)
            y,t=m.generate(v,L,z,rng(3303,2,cell,replica,1))
            row=data["records"].setdefault(key,dict(truth=true,replica=replica,channels={}))
            for j,(channel,joint) in enumerate((("joint",True),("choice",False))):
                fits=row["channels"].setdefault(channel,{})
                for k,family in enumerate(m.FAMILIES):
                    records=fits.setdefault(family,[])
                    for s in range(len(records),10):
                        if time.monotonic()>=stop:
                            data["elapsed_seconds"]=previous+time.monotonic()-start
                            atomic(path,data); return
                        t0=time.monotonic()
                        try:
                            result=m.fit_family(x,y,t,family,joint,
                                rng(3303,2,cell,replica,10+100*j+10*k+s),
                                starts=1,start_index=s,terms=8,deadline=stop)
                        except TimeoutError:
                            data["elapsed_seconds"]=previous+time.monotonic()-start
                            atomic(path,data); return
                        records.append(dict(start=s,result=result,seconds=time.monotonic()-t0))
                        data["elapsed_seconds"]=previous+time.monotonic()-start
                        atomic(path,data)
    data["state"]="COMPLETE_SMOKE"
    atomic(path,data)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper",type=int,choices=(1,2,3,4))
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--budget-seconds",type=float,default=60)
    parser.add_argument("--n",type=int,default=2)
    args=parser.parse_args()
    if args.n<1 or args.n>200 or args.budget_seconds<=0:parser.error("invalid pilot size or budget")
    if args.paper==2:
        p02(args.output,args.budget_seconds,args.n)
    else:
        m=load(args.paper);t=time.monotonic()
        result=m.recovery_diagnostics(args.n,rng)
        atomic(args.output,dict(provenance(args.paper),results=result,elapsed_seconds=time.monotonic()-t))


if __name__=="__main__":
    main()
