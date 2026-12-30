"""E1.2.9 fixed-prototype classification qualification, not free-parameter inference."""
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
from scipy.special import expit,logit

sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
import cp_pilot

model=cp_pilot.load(1)
BASE_SHA="7576ae9b36f93b6b013cb4ec4d454f197257b02e"
BASE=dict(T=8.,dt=.5,sigma=.05,rt_sd=.3,gamma=.3,mcar=0.,mnar=False)
FIELDS={"T":(4.,16.),"dt":(.25,1.),"sigma":(0.,.15),"rt_sd":(.1,.5),
        "gamma":(.2,.4),"mcar":(.1,.3),"mnar":(True,)}
PANELS=4
PER_CLASS=25
TRAIN=1000


def cells():
    yield "base",BASE.copy()
    for name,levels in FIELDS.items():
        for level in levels:
            yield f"{name}={level}",dict(BASE,**{name:level})


def generate(cfg,label,root,cell,n):
    t=np.arange(0,2*cfg["T"]+cfg["dt"]/2,cfg["dt"])
    a=model.AMPLITUDES[label]
    k=np.log(a/.2)/cfg["T"]
    decay,var=model.transition(k,cfg["dt"],cfg["sigma"])
    y=[];rt=[];keep=[]
    for i in range(n):
        p=cp_pilot.rng(root,1,cell,i,0);o=cp_pilot.rng(root,1,cell,i,1)
        miss=cp_pilot.rng(root,1,cell,i,2)
        x=np.empty(len(t));x[0]=a
        for j,z in enumerate(p.normal(size=len(t)-1),1):
            x[j]=decay*x[j-1]+np.sqrt(var)*z
        correct=o.random(len(t))<expit(model.B[0]-x)
        logrt=model.M[0]+cfg["gamma"]*x+cfg["rt_sd"]*o.normal(size=len(t))
        logrt[~correct]=np.nan
        seen=miss.random(len(t)) >= (expit(-2+2*x) if cfg["mnar"] else cfg["mcar"])
        y.append(correct);rt.append(logrt);keep.append(seen)
    return t,np.asarray(y),np.asarray(rt),np.asarray(keep)


def calibration(cfg,cell):
    random=cp_pilot.rng(1101,1,cell,0,1)
    y=random.random((2,100))<expit(model.B[:,None])
    rt=model.M[:,None]+cfg["rt_sd"]*random.normal(size=y.shape)
    if not y[0].any():
        raise FloatingPointError("empty calibration")
    return float(logit((y[0].sum()+.5)/101)),float(rt[0,y[0]].mean())


def categories(obs,b):
    t,y,_,keep=obs
    nbin=int(t[-1]//2)+1
    accessible=[];below=[]
    for j in range(nbin):
        mask=keep & (t>=2*j) & (t<2*(j+1))
        n=mask.sum(1)
        accessible.append(n>=2)
        below.append(b-logit(((y&mask).sum(1)+.5)/(n+1))<.2)
    avail=np.array(accessible).T;down=np.array(below).T
    pair=avail[:,:-1]&avail[:,1:]
    reached=pair&down[:,:-1]&down[:,1:]
    return np.where(reached.any(1),reached.argmax(1),nbin+(~pair.any(1)))


def loglik(obs,cfg,label,b,m,nodes,extent=1.,ignore_mnar=False):
    t,y,rt,keep=obs
    a=model.AMPLITUDES[label];k=np.log(a/.2)/cfg["T"]
    mean=a*np.exp(-k*t)
    decay,var=model.transition(k,cfg["dt"],cfg["sigma"])
    # Finite-horizon OU residual standard deviation; expand beyond 8 SD for tail control.
    radius=max(.2,8*np.sqrt(model.transition(k,t[-1],cfg["sigma"])[1]))*extent
    def emission(j,x):
        p=expit(b-x)
        missing=expit(-2+2*x) if cfg["mnar"] and not ignore_mnar else np.zeros_like(x)
        rtval=np.where(y[:,j],np.nan_to_num(rt[:,j]),m)
        den=np.exp(-.5*((rtval[:,None]-m-.3*x)/cfg["rt_sd"])**2)/(np.sqrt(2*np.pi)*cfg["rt_sd"])
        active=np.where(y[:,j,None],p*den,1-p)*(1-missing)
        return np.where(keep[:,j,None],active,missing if cfg["mnar"] and not ignore_mnar else 1.)
    result=np.log(emission(0,np.array([a]))[:,0])
    if var==0:
        for j in range(1,len(t)):
            result+=np.log(emission(j,np.array([mean[j]]))[:,0])
        return result
    grid=np.linspace(-radius,radius,nodes);weights=np.ones(nodes);weights[[0,-1]]=.5
    def density(x):
        lograw=-.5*(grid[None,:]-decay*np.asarray(x)[:,None])**2/var
        raw=np.exp(lograw-lograw.max(1,keepdims=True))*weights
        return raw/raw.sum(1,keepdims=True)
    matrix=density(grid);state=np.broadcast_to(density([0.]),(len(y),nodes)).copy()
    for j in range(1,len(t)):
        state*=emission(j,mean[j]+grid)
        norm=state.sum(1)
        if np.any(norm<=0) or not np.isfinite(norm).all():
            raise FloatingPointError("invalid filter normalization")
        result+=np.log(norm)
        if j<len(t)-1:
            state=(state/norm[:,None])@matrix
    if not np.isfinite(result).all():
        raise FloatingPointError("nonfinite likelihood")
    return result


def compare(cfg,cell):
    rows=[]
    for panel in range(PANELS):
        ident=6000+20*cell+panel
        b,m=calibration(cfg,ident)
        nbin=int(2*cfg["T"]//2)+1
        counts=np.full((2,nbin+2),.5)
        for label in (0,1):
            data=generate(cfg,label,2202,2*ident+label,TRAIN)
            counts[label]+=np.bincount(categories(data,b),minlength=nbin+2)
        cats=counts/counts.sum(1,keepdims=True)
        for label in (0,1):
            obs=generate(cfg,label,3303,2*ident+label,PER_CLASS)
            vals=[np.column_stack([loglik(obs,cfg,c,b,m,n,e) for c in (0,1)])
                  for n,e in ((81,1.),(161,1.),(241,1.5))]
            full=vals[-1][:,label]>vals[-1][:,1-label]
            base=cats[:,categories(obs,b)].T
            threshold=base[:,label]>base[:,1-label]
            gaps=[np.max(np.abs(a-z))/len(obs[0]) for a,z in zip(vals,vals[1:])]
            agreement=[(np.sign(a[:,0]-a[:,1])==np.sign(z[:,0]-z[:,1])) for a,z in zip(vals,vals[1:])]
            row=dict(panel=panel,label=label,n=PER_CLASS,calibration=[b,m],
                     full_correct=full.astype(int).tolist(),threshold_correct=threshold.astype(int).tolist(),
                     gaps=[float(g) for g in gaps],agreement=[int(z.sum()) for z in agreement])
            if cfg["mnar"]:
                ignored=np.column_stack([loglik(obs,cfg,c,b,m,241,1.5,True) for c in (0,1)])
                row["ignored_correct"]=(ignored[:,label]>ignored[:,1-label]).astype(int).tolist()
            rows.append(row)
    differences=np.array([np.array(r["full_correct"])-r["threshold_correct"] for r in rows])
    strata=PANELS*2
    # Conditional on the panels, independent balanced test episodes within each stratum.
    var=float(np.mean(differences.var(axis=1,ddof=1)))
    mcse=100*np.sqrt(var/(strata*PER_CLASS))
    # Also report between-panel variability of the panel-average contrast; n=4 only.
    panel_mean=differences.reshape(PANELS,2,PER_CLASS).mean((1,2))
    n=strata*PER_CLASS
    candidate=max(1000,math.ceil(var/.01**2/strata)*strata) if var>0 else None
    if candidate is not None and candidate>10000: candidate=None
    gaps=np.max([r["gaps"] for r in rows],axis=0)
    agreement=np.sum([r["agreement"] for r in rows],axis=0)/n
    return dict(n=n,mean_pp=float(100*differences.mean()),conditional_mcse_pp=float(mcse),
                panel_mcse_pp=float(100*panel_mean.std(ddof=1)/np.sqrt(PANELS)),
                candidate_R=candidate,max_gap=gaps.tolist(),agreement=agreement.tolist(),
                qualified=bool(np.all(gaps<.001) and np.all(agreement>=.99)),rows=rows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    paths=[Path(__file__),Path(model.__file__),Path(cp_pilot.__file__)]
    source=lambda:{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    hashes=source();start=time.perf_counter();results=[]
    for cell,(name,cfg) in enumerate(cells()):
        try:
            result=compare(cfg,cell)
        except (FloatingPointError,ValueError) as err:
            result=dict(failure=str(err),qualified=False)
        results.append(dict(name=name,config=cfg,cell=cell,**result))
    if source()!=hashes: raise RuntimeError("sources changed")
    report=dict(stage="PARTIAL_T03",base_sha=BASE_SHA,roots=[1101,2202,3303],
                panels=PANELS,per_class=PER_CLASS,training_per_class=TRAIN,results=results,
                source_sha256=hashes,python=platform.python_version(),numpy=np.__version__,
                scipy=scipy.__version__,elapsed_seconds=time.perf_counter()-start,
                limitations=["Pilot only; independent calibration and threshold training per panel.",
                             "Conditional MCSE given four panels; panel MCSE descriptive and not population precision.",
                             "True engineering diffusion and RT noise known; gamma fixed .3 under mismatch.",
                             "One-factor cells only; interactions and final freeze not qualified.",
                             "No free-parameter recovery or clinical conclusions."])
    with args.output.open("x",encoding="utf-8") as file:
        json.dump(report,file,indent=2,allow_nan=False);file.write("\n")


if __name__=="__main__":
    main()

