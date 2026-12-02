"""Synthetic sensitivity analysis; not power of the planned bootstrap GLMM."""
import json, platform
import numpy as np
import scipy
from scipy.special import expit
from scipy.optimize import brentq
from scipy.stats import t
from numpy.polynomial.hermite import hermgauss


def design(n):
    if n < 4 or n % 2: raise ValueError('even n >= 4')
    a=(np.arange(n)[:,None]+np.arange(8)[None,:])%2
    return a, np.repeat([0,0,1,1],2), np.repeat([0,1,0,1],2)


def calibrate(p, sd, offset):
    if not 0<p<1 or sd<0: raise ValueError('invalid calibration')
    x,w=hermgauss(40)
    return brentq(lambda b: np.mean(expit(b+np.asarray(offset)[:,None]+np.sqrt(2)*sd*x)@w)/np.sqrt(np.pi)-p,-30,30)


def counts(z,crit):
    valid=np.isfinite(z)&np.isfinite(crit)
    pos=int(np.sum(valid&(z>crit))); neg=int(np.sum(valid&(z< -crit)))
    n=len(z); p=pos/n; q=(pos+neg)/n
    return dict(reps=n,positive=pos,negative=neg,invalid=int((~valid).sum()),power=p,two_sided=q,mcse=float(np.sqrt(p*(1-p)/n)),two_sided_mcse=float(np.sqrt(q*(1-q)/n)))


def h1(rng,n,p,delta,mechanism='MCAR',reps=1000):
    a,P,C=design(n)
    if mechanism not in ('MCAR','MAR','MNAR') or reps<1: raise ValueError('invalid settings')
    offset=.4*P-.3*C
    i0=calibrate(p,np.hypot(1,.7),offset)
    i1=calibrate(p+delta,np.sqrt(1+.7**2+.3**2),offset)
    u=rng.normal(size=(reps,n,1)); v=rng.normal(0,.7,(reps,1,8)); b=rng.normal(0,.3,(reps,n,1))
    y=rng.random((reps,n,8))<expit(i0+(i1-i0)*a+offset+u+v+b*a)
    # MAR depends only on observed design variables; MNAR depends on missing outcome.
    logit=-2.197224577+ (0 if mechanism=='MCAR' else .7*a+.5*C) + (1.0*(~y) if mechanism=='MNAR' else 0)
    seen=(rng.random(y.shape)>=expit(logit))&(rng.random((reps,n,1))>=.1)
    c0=(seen&(a==0)).sum(2); c1=(seen&(a==1)).sum(2)
    d=np.divide((y&seen&(a==1)).sum(2),c1,out=np.full(c1.shape,np.nan),where=c1>0)-np.divide((y&seen&(a==0)).sum(2),c0,out=np.full(c0.shape,np.nan),where=c0>0)
    k=np.isfinite(d).sum(1); mean=np.nanmean(d,axis=1); sd=np.nanstd(d,axis=1,ddof=1)
    z=np.divide(mean,sd/np.sqrt(k),out=np.full(reps,np.nan),where=(k>1)&(sd>0))
    return dict(**counts(z,t.ppf(.975,k-1)),observed_fraction=float(seen.mean()),mean_observed_difference=float(np.nanmean(mean)))


def h2(rng,n,delta,rho,baseline=3.,reps=1000):
    design(n)
    if not 0<=rho<1 or not 1<baseline<=baseline+delta<5: raise ValueError('invalid settings')
    def arm(mean):
        p=(mean-1)/4
        if rho==0: prob=p
        else:
            concentration=1/rho-1
            prob=rng.beta(p*concentration,(1-p)*concentration,(reps,n//2,1))
        vals=(1+rng.binomial(4,prob,size=(reps,n//2,3))).mean(2)
        return np.where(rng.random(vals.shape)<.1,np.nan,vals)
    a,b=arm(baseline),arm(baseline+delta)
    na,nb=np.isfinite(a).sum(1),np.isfinite(b).sum(1)
    va,vb=np.nanvar(a,axis=1,ddof=1)/na,np.nanvar(b,axis=1,ddof=1)/nb
    with np.errstate(divide='ignore',invalid='ignore'):
        z=(np.nanmean(b,axis=1)-np.nanmean(a,axis=1))/np.sqrt(va+vb)
        df=(va+vb)**2/(va**2/(na-1)+vb**2/(nb-1))
    return counts(z,t.ppf(.975,df))


def run():
    rng=np.random.default_rng(20261204); rows=[]
    for n in (80,160,320):
        for delta in (0,.05,.1):
            for m in ('MCAR','MAR','MNAR'):
                rows.append(dict(kind='H1',n=n,delta=delta,mechanism=m,**h1(rng,n,.75,delta,m)))
    for n in (80,120,240,320):
        for delta in (0,.2,.4):
            for rho,base in ((0,3.),(.3,3.),(.6,4.2)):
                rows.append(dict(kind='H2',n=n,delta=delta,rho=rho,baseline=base,**h2(rng,n,delta,rho,base)))
    return dict(seed=20261204,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,rows=rows)

if __name__=='__main__': print(json.dumps(run(),indent=2))
