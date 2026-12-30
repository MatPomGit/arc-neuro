"""Bounded independent development/edge checks, not the production pilot."""
import argparse
import hashlib
import json
from multiprocessing import Pool, TimeoutError
import os
from pathlib import Path
import platform
import time

import numpy as np
import scipy
from scipy.special import logsumexp
from performance_qualification import load, rng, signed_rows, choice_groups, grouped_likelihood
from continue_qualification import save

BASE_SHA = '637fba31dfeccb4d3343c1f0717ef90d32f17729'
CASES = [('null',128),('threshold',128),('valuation',512),('both',512),
         ('start',2048),('outside',128)]
SEED = 2202


def data(case):
    model = load(2)
    truth, n = CASES[case]
    cell = 800+case
    x, condition = model.design(n,rng(SEED,2,cell,17,0))
    v,L,z = model.parameters(x,'both' if truth=='outside' else truth)
    y,t = model.generate(v,L,z,rng(SEED,2,cell,17,1))
    if truth=='outside':
        # Fixed perturbation schedule, not a treated DDM generator label:
        # choices flipped and fast/slow RTs plus additional forced timeouts.
        hit=np.flatnonzero(y!=2)
        y[hit[:6]]=1-y[hit[:6]]
        t[hit[6:12]]=model.TND+.01
        t[hit[12:18]]=model.DEADLINE-.01
        y[hit[18:24]]=2
        t[hit[18:24]]=model.DEADLINE
    return model,x,y,t,condition


def planned_keys():
    return ([(i,j,k,0) for i in range(len(CASES)) for j in range(2) for k in range(5)]
            + [(0,j,k,s) for s in range(1,10) for j in range(2) for k in range(5)])


def compare(key):
    i,j,k,s=key
    model,x,y,t,condition=data(i)
    family=list(model.FAMILIES)[k]
    original=model.log_likelihood
    start=time.monotonic(); cpu=time.process_time()
    ix,inv=choice_groups(x,family,model)
    candidate=grouped_likelihood(model,original,ix,inv)
    group_cpu=time.process_time()-cpu; group_wall=time.monotonic()-start
    result={}
    for mode in ('reference','candidate') if sum(key)%2==0 else ('candidate','reference'):
        model.logsumexp=logsumexp if mode=='reference' else signed_rows
        model.log_likelihood=original if mode=='reference' else candidate
        start=time.monotonic(); cpu=time.process_time()
        fit=model.fit_family(x,y,t,family,j==0,rng(SEED,2,800+i,17,10+100*j+10*k+s),
                             starts=1,start_index=s,terms=8)
        result[mode]=dict(fit=fit,cpu_s=time.process_time()-cpu,wall_s=time.monotonic()-start)
    return dict(key=list(key),group_cpu_s=group_cpu,group_wall_s=group_wall,**result)


def edge_checks():
    # Signed cancellations, masked terms, large log offsets and cancellation of maxima.
    a=np.array([[1000,999,998],[-1000,-1001,-1002],[0,0,-1],
                [0,-1e-10,-50],[100,-100,0],[0,0,0]],float)
    b=np.array([[1,-1,1],[1,-1,-1],[1,-1,1],[1,-1,1],[0,1,-1],[1,-1,0]],float)
    ref=logsumexp(a,b=b,axis=1,return_sign=True)
    got=signed_rows(a,axis=1,b=b,return_sign=True)
    # Exact zero has log absolute value -inf. Both signs must equal zero.
    finite=np.isfinite(ref[0])&np.isfinite(got[0])
    signed=dict(sign_equal=bool(np.array_equal(ref[1],got[1])),finite_equal=bool(
        np.array_equal(np.isfinite(ref[0]),np.isfinite(got[0]))),
        max_log_delta=float(np.max(np.abs(ref[0][finite]-got[0][finite]),initial=0)),
        rows=len(a))
    checks=[]
    for i in range(len(CASES)):
        model,x,y,t,condition=data(i)
        original=model.log_likelihood
        for family in model.FAMILIES:
            ix,inv=choice_groups(x,family,model)
            grouped=grouped_likelihood(model,original,ix,inv)
            # Structural columns used by candidate fitted family. Fit-bound corners
            # include near-min/near-max threshold and starting-point probabilities.
            d,r,u,us,h,qq=x.T
            ac=np.asarray(model.FAMILIES[family])!=0
            for label,theta in [('nominal',[1,.4,np.log(.8),.2,.2, .6,.6,.6]),
                ('low',[0,-2,np.log(.2),-2,-2,-2,-2,-2]),
                ('high',[4,2,np.log(3),2,2,2,2,2])]:
                bd,br,a0,ah,zq,*ex=theta
                au,bu,zu=np.asarray(ex)*ac
                v=bd*d-br*r-bu*u;L=2*np.exp(a0+ah*h+au*us)
                z=scipy.special.expit(zq*qq+zu*u)
                for joint in (False,True):
                    values=[]
                    for mode in ('reference','candidate'):
                        model.logsumexp=logsumexp if mode=='reference' else signed_rows
                        f=original if mode=='reference' else grouped
                        try:
                            value=f(y,t,v,L,z,joint=joint,terms=32)
                            values.append(float(value) if np.isfinite(value) else 'nonfinite')
                        except (FloatingPointError,ValueError,OverflowError) as err:
                            values.append(type(err).__name__)
                    delta=abs(values[0]-values[1])/len(y) if all(isinstance(vv,float) for vv in values) else None
                    checks.append(dict(case=i,family=family,corner=label,joint=joint,
                        reference=values[0],candidate=values[1],delta_per_observation=delta))
        model.logsumexp=logsumexp
    # Invalid domain is rejected before optimization by the same reference function.
    neg=[]
    for mode in ('reference','candidate'):
        model=load(2);model.logsumexp=logsumexp if mode=='reference' else signed_rows
        for v,L,z,t in [(0,0,.5,1),(0,1,0,1),(0,1,1,1),(0,1,.5,0)]:
            try: model.log_density(v,L,z,t)
            except ValueError: neg.append([mode,v,L,z,t,True])
            else: neg.append([mode,v,L,z,t,False])
    return dict(signed=signed,likelihood=checks,invalid=neg)


def aggregate(rows):
    keys=[tuple(r['key']) for r in rows]
    if len(keys)!=len(set(keys)) or not set(keys)<=set(planned_keys()):
        raise ValueError('invalid or duplicate key')
    both=[r for r in rows if r['reference']['fit'] is not None and r['candidate']['fit'] is not None]
    rankings=[]
    families=list(load(2).FAMILIES)
    for i,(truth,n) in enumerate(CASES):
        for j in range(2):
            subset=[r for r in rows if r['key'][:2]==[i,j]]
            for starts in (1,10):
                if not {(i,j,k,s) for k in range(5) for s in range(starts)} <= set(keys):
                    continue
                rank={}
                for mode in ('reference','candidate'):
                    best={families[k]:min((r[mode]['fit']['bic'] for r in subset if r['key'][2]==k and
                                  r['key'][3]<starts and r[mode]['fit'] is not None),default=None) for k in range(5)}
                    selected=None
                    if all(v is not None for v in best.values()):
                        order=sorted(best,key=best.get)
                        if best[order[1]]-best[order[0]]>=2:selected=order[0]
                    rank[mode]=dict(best_bic=best,selected=selected)
                rankings.append(dict(case=i,truth=truth,n=n,channel=j,starts=starts,**rank))
    return dict(complete_pairs=len(rows),remaining_pairs=len(planned_keys())-len(rows),
        by_case=[sum(r['key'][0]==i for r in rows) for i in range(len(CASES))],
        exact_equal=sum(r['reference']['fit']==r['candidate']['fit'] for r in rows),
        status_mismatches=sum((r['reference']['fit'] is None)!=(r['candidate']['fit'] is None) for r in rows),
        converged_both=len(both),
        max_bic_delta=max((abs(r['reference']['fit']['bic']-r['candidate']['fit']['bic']) for r in both),default=None),
        max_parameter_delta=max((float(np.max(np.abs(np.asarray(r['reference']['fit']['parameters'])-
                        r['candidate']['fit']['parameters']))) for r in both),default=None),
        rankings=rankings,ranking_mismatches=sum(r['reference']['selected']!=r['candidate']['selected'] for r in rankings))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--budget-seconds',type=int,default=330,choices=range(1,361))
    parser.add_argument('--workers',type=int,default=3,choices=range(1,4))
    args=parser.parse_args()
    if args.output.exists():parser.error('refuse overwrite')
    if any(os.environ.get(k)!='1' for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS')):
        parser.error('set all three thread limits to 1')
    started=time.monotonic(); folder=Path(__file__).parent
    paths=[Path(__file__),folder/'simulate.py',folder/'performance_qualification.py',
           folder/'continue_qualification.py',folder.parents[2]/'scripts/cp_pilot.py']
    digest=lambda:{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    hashes=digest()
    doc=dict(base_sha=BASE_SHA,source_sha256=hashes,seed=SEED,cell_offset=800,replica=17,
        cases=[dict(truth=truth,n=n) for truth,n in CASES],planned_pairs=len(planned_keys()),
        python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
        budget_s=args.budget_seconds,workers=args.workers,edge=edge_checks(),rows=[],status='IN_PROGRESS')
    for i,c in enumerate(doc['cases']):
        _,_,y,t,cond=data(i);c.update(counts=np.bincount(y,minlength=3).tolist(),condition=cond)
    doc['aggregate']=aggregate(doc['rows']);save(args.output,doc)
    with Pool(args.workers) as pool:
        results=pool.imap_unordered(compare,planned_keys(),chunksize=1)
        for _ in planned_keys():
            remaining=args.budget_seconds-(time.monotonic()-started)
            if remaining<=0:break
            try:row=results.next(timeout=remaining)
            except TimeoutError:break
            doc['rows'].append(row);doc['rows'].sort(key=lambda r:r['key'])
            doc['aggregate']=aggregate(doc['rows']);save(args.output,doc)
        pool.terminate()
    if hashes!=digest():raise RuntimeError('source changed')
    doc['status']='COMPLETE' if len(doc['rows'])==len(planned_keys()) else 'BUDGET_STOP'
    doc['elapsed_wall_s']=time.monotonic()-started;save(args.output,doc)
    print(json.dumps({k:v for k,v in doc['aggregate'].items() if k!='rankings'}))


if __name__=='__main__':main()
