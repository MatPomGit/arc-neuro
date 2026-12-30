"""E1.2.8 technical grid for approved area endpoint; pilot streams only."""
import argparse
import hashlib
from itertools import product
import json
from pathlib import Path
import platform
import time
import numpy as np
import scipy
from precision_qualification import precision, cp_pilot

BASE='d9a96baacc5dcbe81dc608228fea088037f69693'
CELLS=list(product((2,4),(0,1,3,6),(.5,1.),(0.,.025,.1),(False,),(0.,)))+list(product((4,),(0,1,3,6),(.5,1.),(0.,.025,.1),(True,),(-.2,0.,.2)))


def reference(r,d,impulse,noise,nl,asym):
    """Independent vector recurrence with explicit zero prehistory."""
    n=len(impulse);x=np.zeros((n,31+d,2));x[:,d]=impulse
    c=.25*np.exp(np.stack([r,-r],axis=1))
    for t in range(d+1,31+d):
        prev=x[:,t-1]; delayed=x[:,t-1-d,::-1]
        x[:,t]=(.5-np.sign(prev)*asym/2 if nl else .5)*prev+c*(np.tanh(delayed) if nl else delayed)+noise[:,t-d-1]
    return x[:,d:]


def run(n=200):
    if type(n) is not int or n<16 or n>200 or n%8: raise ValueError('balanced pilot')
    m=cp_pilot.load(3);rows=[];i=np.arange(n)
    for j,(ratio,d,amp,sigma,nl,asym) in enumerate(CELLS):
        cell=1000+j; r=np.where(i%2,np.log(ratio),-np.log(ratio)); impulse=np.zeros((n,2));impulse[i,(i//2)%2]=amp*np.where((i//4)%2,1,-1)
        noise=np.array([cp_pilot.rng(3303,3,cell,k,0).normal(0,sigma,(30,2)) for k in range(n)])
        row=dict(cell=cell,ratio=ratio,delay=d,amplitude=amp,sigma=sigma,nonlinear=nl,asymmetry=asym,failures=0)
        try:
            panels=[]; errors=[];controls=[]
            for rr in (r,np.zeros(n)):
                x=np.array([m.rollout(rr[k],d,impulse[k],noise[k],nl,asym) for k in range(n)])
                y=reference(rr,d,impulse,noise,nl,asym)
                if not np.isfinite(x).all() or not np.isfinite(y).all():raise ValueError('nonfinite trajectory')
                errors.append(float(np.max(np.abs(x-y))))
                peak=np.max(np.abs(y),axis=2)
                a=np.array([m.extended_endpoints(z) for z in x]);b=np.maximum(peak-.2,0).sum(axis=1)
                errors.append(float(np.max(np.abs(a[:,2]-b))))
                if not np.array_equal(a[:,0],(peak[:,21:31]>.2).sum(axis=1)>=8):raise ValueError('secondary event mismatch')
                panels.append(a)
                controls.append(float(np.max(np.abs(x-reference(rr,d,impulse,noise,nl,asym)))))
            # Null/reduction checks: identical symmetric couplings under identical perturbations.
            null=np.array([m.rollout(0,d,impulse[k],noise[k],nl,asym) for k in range(n)])
            null_area=np.array([m.extended_endpoints(z)[2] for z in null])
            null_error=float(np.max(np.abs(null_area-panels[1][:,2])))
            err=max(errors); tol=1e-10
            if err>tol or null_error>tol:raise ValueError('numerical tolerance exceeded')
            a,b=panels;summary=precision(a[:,2]-b[:,2]); del summary['precision_scenarios']['0.1']
            row.update(area=summary,secondary_persistent_counts=[int(a[:,0].sum()),int(b[:,0].sum())], max_trajectory_or_area_error=err, null_area_error=null_error,deterministic=sigma==0.)
            if sigma==0. and summary['within_stratum_variance']!=0.:raise ValueError('deterministic within-stratum variation')
        except (ValueError,FloatingPointError,OverflowError) as e:
            row.update(failures=n,error=str(e))
        rows.append(row)
    st=[c for c in rows if not c['failures'] and not c['deterministic']];qualified=[c for c in st if c['area']['precision_scenarios']['0.05']['within_cap'] is True]
    return dict(stage='PARTIAL_T03',base_sha=BASE,root=3303,n=n,cells=rows,threshold=.2,horizon=30,mcse_target=.05,allocation='equal 8 strata',stochastic=len(st),deterministic=sum(c.get('deterministic',False) and not c['failures'] for c in rows),failed_cells=sum(bool(c['failures']) for c in rows),stochastic_qualified=len(qualified),candidate_R=max((c['area']['precision_scenarios']['0.05']['illustrative_with_floor'] for c in qualified),default=None) if len(st)==len(qualified) and not any(c['failures'] for c in rows) else None,final_seeds='NOT_RUN',protocol_frozen=False)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    paths=[Path(__file__),Path(__file__).with_name('precision_qualification.py'),Path(cp_pilot.load(3).__file__),Path(cp_pilot.__file__)];digest=lambda:{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    before=digest();start=time.monotonic();result=run();assert digest()==before
    result.update(source_sha256=before,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,elapsed_seconds=time.monotonic()-start)
    with a.output.open('x') as out: json.dump(result,out,separators=(',',':'),allow_nan=False);out.write('\n')
if __name__=='__main__':main()
