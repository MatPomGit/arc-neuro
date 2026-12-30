"""E1.2.1 qualification; independent development and pilot namespaces only."""
import argparse
import hashlib
import json
import platform
import time
from pathlib import Path

import numpy as np
import scipy
import cp_pilot
from cp_pilot import load,rng,summarize


def qualify(paper, family=None):
    m=load(paper)
    if paper==1:
        return dict(development=m.pilot(200,rng,summarize,root=2202,offset=2000),
                    new_pilot=m.pilot(200,rng,summarize,root=3303,offset=10000),
                    sensitivity=m.missing_sensitivity(200,rng,summarize))
    if paper==2:
        reference=m.reference_check()
        x,_=m.design(128,rng(2202,2,0,0,0))
        v,L,z=m.parameters(x,"null")
        y,t=m.generate(v,L,z,rng(2202,2,0,0,1))
        development={channel:m.fit_family(x,y,t,"null",joint,rng(2202,2,0,0,3))
                     for channel,joint in (("choice",False),("joint",True))}
        cells={}
        if family is not None:
            i=list(m.FAMILIES).index(family)
            cell=100+i; x,c=m.design(512,rng(3303,2,cell,0,0))
            v,L,z=m.parameters(x,family)
            y,t=m.generate(v,L,z,rng(3303,2,cell,0,1))
            fits={}
            for j,(channel,joint) in enumerate((("choice",False),("joint",True))):
                recovered,details=m.recover(x,y,t,joint,rng(3303,2,cell,0,3+j))
                fits[channel]=dict(recovered=recovered,fits=details)
            cells[family]=dict(cell=cell,condition=c,results=fits)
        return dict(reference=reference,development=development,smoke=cells,
                    recovery_status="SINGLE_FAMILY_SMOKE" if family else "NOT_RUN",
                    limitations=["Only one recovery replicate per selected family, not a 200-replicate contrast.",
                                 "Reference grid bounded to specified points; no off-family recovery."])
    return m.sensitivity(200,rng,summarize)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper",type=int,choices=range(1,5))
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--family",choices=("null","threshold","valuation","both","start"),
                        help="P02: run one costly recovery cell and save separately")
    args=parser.parse_args()
    if args.family is not None and args.paper!=2:
        parser.error("--family applies only to P02")
    model=cp_pilot.ROOT / f"manuscripts/MSC-CP-P{args.paper:02d}/analysis/simulate.py"
    sources=(model,Path(cp_pilot.__file__),Path(__file__))
    hashes=lambda: tuple(hashlib.sha256(p.read_bytes()).hexdigest() for p in sources)
    digest,pilot_digest,qualifier_digest=hashes()
    start=time.perf_counter()
    result=qualify(args.paper,args.family)
    if hashes()!=(digest,pilot_digest,qualifier_digest):
        raise RuntimeError("source changed during qualification")
    result.update(paper=args.paper,stage="PARTIAL_T03",elapsed_seconds=time.perf_counter()-start,
                  root_development=2202,root_pilot=3303,python=platform.python_version(),
                  numpy=np.__version__,scipy=scipy.__version__,source_sha256=digest,
                  pilot_sha256=pilot_digest,qualifier_sha256=qualifier_digest)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
