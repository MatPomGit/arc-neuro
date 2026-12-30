"""DDM technical pilot: mirrored lotteries, analytic CDF and joint density.

CDFs use the image expansion at short times, and the eigenfunction tail
at long times. Inverse-CDF sampling retains the right-censored category.
The likelihood recovery benchmark and independent reference gate are not run here.
"""
from itertools import product, combinations
import numpy as np
from scipy.special import expit, log_ndtr
from scipy.optimize import minimize

DEADLINE, TND = 8., .3
FAMILIES = {"null": (0,0,0), "threshold": (.6,0,0), "valuation": (0,.6,0),
            "both": (.6,.6,0), "start": (0,0,.6)}
OPTIONS = np.array(list(product((-1,0,1),(.5,1),(0,.15,.3))))


def design(n, random):
    blocks=[]
    for i,j in combinations(range(len(OPTIONS)),2):
        m,s,w = OPTIONS[i]-OPTIONS[j]
        us = (OPTIONS[i,2]+OPTIONS[j,2])/.6
        for h,q in product((-1,1),repeat=2):
            row=np.array([m,s,w/.3,us,h,q])
            blocks.append([row,row*np.array([-1,-1,-1,1,1,-1])])
    blocks=np.array(blocks)
    if n%2:
        raise ValueError("mirrored design must be even")
    for _ in range(10):
        choice=random.choice(len(blocks),n//2,replace=n//2>len(blocks))
        x=blocks[choice].reshape(n,6)
        standardized=(x-x.mean(axis=0))/x.std(axis=0)
        X=np.column_stack((np.ones(n),standardized))
        if np.linalg.matrix_rank(X)==7 and np.linalg.cond(X)<=30:
            return x[random.permutation(n)],float(np.linalg.cond(X))
    raise RuntimeError("unqualified design")


def parameters(x,family):
    au,bu,zu=FAMILIES[family]
    d,r,u,us,h,q=x.T
    return d-.4*r-bu*u,2*np.exp(np.log(.8)+.2*h+au*us),expit(.2*q+zu*u)


def eventual_lower(v,L,z):
    # Reflection of the upper-bound hitting probability.
    v,L,z=np.broadcast_arrays(v,L,z)
    ans=np.empty_like(v,dtype=float)
    near=np.abs(v*L)<1e-8
    ans[near]=1-z[near]
    p=v>0
    idx=p & ~near
    ans[idx]=np.exp(-2*v[idx]*L[idx]*z[idx])*(-np.expm1(-2*v[idx]*L[idx]*(1-z[idx])))/(-np.expm1(-2*v[idx]*L[idx]))
    idx=~p & ~near
    ans[idx]=(-np.expm1(2*v[idx]*L[idx]*(1-z[idx])))/(-np.expm1(2*v[idx]*L[idx]))
    return ans


def lower(v,L,z,t,density=False,terms=32):
    v,L,z,t=np.broadcast_arrays(v,L,z,t)
    shape=t.shape
    v,L,z,t=[a.ravel() for a in (v,L,z,t)]
    if np.any(t<=0) or np.any(L<=0) or np.any((z<=0)|(z>=1)):
        raise ValueError("invalid DDM domain")
    out=np.empty_like(t)
    small=t/L**2<.15
    if small.any():
        w,l,s,tt=(a[small,None] for a in (v,L,z,t))
        x=l*s; offsets=x+2*l*np.arange(-terms,terms+1)
        if density:
            logmag=np.log(np.abs(offsets))-.5*np.log(2*np.pi*tt**3)-offsets**2/(2*tt)-w*x-w*w*tt/2
            val=np.sum(np.sign(offsets)*np.exp(logmag),axis=1)
        else:
            aa=np.abs(offsets); vv=np.abs(w); sq=np.sqrt(tt)
            log1=-w*x-aa*vv+log_ndtr((vv*tt-aa)/sq)
            log2=-w*x+aa*vv+log_ndtr((-vv*tt-aa)/sq)
            val=np.sum(np.sign(offsets)*(np.exp(log1)+np.exp(log2)),axis=1)
        out[small]=val
    if (~small).any():
        w,l,s,tt=(a[~small,None] for a in (v,L,z,t))
        k=np.arange(1,terms+1)
        lam=.5*((k*np.pi/l)**2+w*w)
        basis=np.pi/l**2*k*np.sin(k*np.pi*s)*np.exp(-w*l*s-lam*tt)
        if density:
            out[~small]=basis.sum(axis=1)
        else:
            out[~small]=eventual_lower(w[:,0],l[:,0],s[:,0])-(basis/lam).sum(axis=1)
    if not np.isfinite(out).all() or np.any(out < -1e-9) or (not density and np.any(out>1+1e-9)):
        raise FloatingPointError("invalid first-passage series")
    return np.maximum(out,0).reshape(shape)


def categories(v,L,z,t=DEADLINE-TND,terms=32):
    lo=lower(v,L,z,t,terms=terms)
    hi=lower(-v,L,1-z,t,terms=terms)
    surv=1-lo-hi
    if (surv < -1e-9).any():
        raise FloatingPointError("negative survival")
    return np.stack((lo,hi,np.maximum(surv,0)),axis=-1)


def generate(v,L,z,random,terms=32):
    probs=categories(v,L,z,terms=terms)
    u=random.random(len(v))
    y=np.where(u<probs[:,0],0,np.where(u<probs[:,0]+probs[:,1],1,2))
    t=np.full(len(v), DEADLINE)
    hit=y!=2
    if hit.any():
        sign=np.where(y[hit]==0,1,-1)
        vv=v[hit]*sign
        zz=np.where(sign==1,z[hit],1-z[hit])
        target=random.random(hit.sum())*probs[hit,y[hit]]
        lo=np.zeros(hit.sum()); hi=np.full(hit.sum(),DEADLINE-TND)
        for _ in range(32):
            mid=(lo+hi)/2
            cdf=lower(vv,L[hit],zz,mid,terms=terms)
            move=cdf<target
            lo=np.where(move,mid,lo); hi=np.where(move,hi,mid)
        t[hit]=TND+(lo+hi)/2
    return y,t


def log_likelihood(y,t,v,L,z,joint=True,terms=32):
    probs=categories(v,L,z,terms=terms)
    val=probs[np.arange(len(y)),y].copy()
    if joint:
        hit=y!=2
        sign=np.where(y[hit]==0,1,-1)
        val[hit]=lower(v[hit]*sign,L[hit],np.where(sign==1,z[hit],1-z[hit]),
                       t[hit]-TND,density=True,terms=terms)
    if np.any(val<=0):
        raise FloatingPointError("zero likelihood")
    return float(np.log(val).sum())


def fit_family(x,y,t,family,joint,random,starts=10):
    """Bounded multistart BIC; any failed competing family is unresolved."""
    d,r,u,us,h,q=x.T
    active=np.flatnonzero(FAMILIES[family])
    bounds=[(0,4),(-2,2),(np.log(.2),np.log(3)),(-2,2),(-2,2)]+[(-2,2)]*len(active)
    def objective(theta):
        bd,br,a0,ah,zq=theta[:5]
        extras=np.zeros(3); extras[active]=theta[5:]
        au,bu,zu=extras
        try:
            return -log_likelihood(y,t,bd*d-br*r-bu*u,2*np.exp(a0+ah*h+au*us),
                                   expit(zq*q+zu*u),joint=joint)
        except (FloatingPointError,ValueError,OverflowError):
            return 1e100
    initial=np.array([1.,.4,np.log(.8),.2,.2]+[0.]*len(active))
    candidates=[]
    for i in range(starts):
        theta=initial if i==0 else np.array([random.uniform(a,b) for a,b in bounds])
        result=minimize(objective,theta,method="L-BFGS-B",bounds=bounds,
                        options={"gtol":1e-4,"ftol":1e-10,"maxiter":500})
        # A relative function-value stop after a rejected step is not
        # evidence of a constrained stationary point.
        grad=np.asarray(result.jac).copy()
        for j,(lower_bound,upper_bound) in enumerate(bounds):
            if (result.x[j]<=lower_bound+1e-8 and grad[j]>0 or
                    result.x[j]>=upper_bound-1e-8 and grad[j]<0):
                grad[j]=0
        if (result.success and np.isfinite(result.fun) and result.fun<1e99
                and np.max(np.abs(grad))<=1e-4):
            candidates.append(result)
    if not candidates:
        return None
    fit=min(candidates,key=lambda r:r.fun)
    return dict(bic=float(2*fit.fun+len(bounds)*np.log(len(y))),
                parameters=fit.x.tolist(),converged_starts=len(candidates),
                attempted_starts=starts)


def recover(x,y,t,joint,random):
    fits={family:fit_family(x,y,t,family,joint,random) for family in FAMILIES}
    if any(v is None for v in fits.values()):
        return None,fits
    ranking=sorted(fits,key=lambda family:fits[family]["bic"])
    if fits[ranking[1]]["bic"]-fits[ranking[0]]["bic"]<2:
        return None,fits
    return ranking[0],fits


def pilot(n,rng,summarize):
    cells={}
    for cell,family in enumerate(FAMILIES):
        counts=np.zeros(3,dtype=int); expected=np.zeros(3)
        worst=0.; cond=0.; rt=[]
        for i in range(n):
            x,c=design(512,rng(3303,2,cell,i,0))
            cond=max(cond,c)
            v,L,z=parameters(x,family)
            y,t=generate(v,L,z,rng(3303,2,cell,i,1))
            counts+=np.bincount(y,minlength=3)
            expected+=categories(v,L,z).sum(axis=0)
            a=log_likelihood(y,t,v,L,z,terms=32)
            b=log_likelihood(y,t,v,L,z,terms=64)
            worst=max(worst,abs(a-b)/len(y))
            rt.extend(t[y!=2].tolist())
        cells[family]=dict(n=n,trials=n*512,counts=counts.tolist(),
                           expected_counts=expected.tolist(),max_condition=cond,
                           max_loglik_delta_per_observation=worst,
                           mean_hit_rt=float(np.mean(rt)))
    return dict(configuration=dict(trials_per_replica=512,active_effect=.6,
                                   tnd=TND,deadline=DEADLINE,series_terms=[32,64]),
                cells=cells,failures=0,primary_contrast="NOT_RUN",
                limitations=["Generator-only pilot; 10-start bounded BIC estimation implemented but not qualified; primary "
                             "paired family recovery contrast NOT_RUN.",
                             "Independent accuracy reference gate not satisfied; generator and "
                             "likelihood share analytic series. No final-n estimate."])
