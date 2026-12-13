"""Synthetic pilot: whole-visit MAR, IPW, school jackknife linearization."""
import numpy as np
from scipy.special import expit, ndtri
from scipy.stats import t
from estimate_t03 import GROUPS, N, I, J, X, W, fit


def unpack(y, seq):
    a=[]
    for v in range(2):
        f=seq^v
        if np.any(y[:,v,(1-f)*N:(2-f)*N]!=-1):
            raise ValueError('bad structural mask')
        a.append(y[:,v,f*N:(f+1)*N])
    if not np.isin(a[0],[0,1,2]).all():
        raise ValueError('incomplete T0 unsupported')
    r=np.isin(a[1],[0,1,2]).all(axis=1)
    if not np.all(r|np.all(a[1]==-2,axis=1)):
        raise ValueError('partial visit unsupported')
    return a[0],a[1],r


def propensity(a,r):
    if r.all(): return np.ones(len(r))
    if not r.any(): raise ValueError('no retained pupils')
    z=np.column_stack((np.ones(len(r)),(a.sum(axis=1)-12)/6))
    beta=np.zeros(2)
    for _ in range(50):
        p=expit(z@beta)
        step=np.linalg.solve(z.T@((p*(1-p))[:,None]*z),z.T@(r-p))
        beta+=step
        if np.max(abs(step))<1e-9: break
    else: raise ValueError('propensity did not converge')
    p=expit(z@beta)
    if p.min()<.05 or p.max()>.9999: raise ValueError('positivity/separation warning')
    return p


def tetra(p,q,joint):
    if np.any((p<=0)|(p>=1)|(q<=0)|(q>=1)): raise ValueError('degenerate margin')
    u,v=ndtri(p),ndtri(q)
    def cdf(r):
        z=r[:,None]*(X+1)/2
        d=np.exp(-(u[:,None]**2-2*z*u[:,None]*v[:,None]+v[:,None]**2)/(2*(1-z*z)))/np.sqrt(1-z*z)/(2*np.pi)
        return p*q+r/2*(d@W)
    lo,hi=np.full(len(p),-.98),np.full(len(p),.98)
    if np.any((joint<=cdf(lo))|(joint>=cdf(hi))): raise ValueError('tetrachoric boundary')
    for _ in range(32):
        mid=(lo+hi)/2; lower=cdf(mid)<joint
        lo,hi=np.where(lower,mid,lo),np.where(lower,hi,mid)
    return (lo+hi)/2


def moments(y,schools,omit=None,ipw=True):
    out=[]
    for (_,seq),rows,sch in zip(GROUPS,y,schools,strict=True):
        keep=sch!=omit if omit is not None else np.ones(len(sch),bool)
        a,b,r=unpack(rows[keep],seq)
        if not ipw: a,b=a[r],b[r]; r=np.ones(len(a),bool)
        w=1/propensity(a,r)[r]; w/=w.sum()
        full=np.column_stack((a[r],b[r])); zero=(full==0).astype(float)
        p=w@zero; q=w@(full<=1); joint=zero.T@(w[:,None]*zero)
        if np.any(p>=q) or np.any(q>=1): raise ValueError('empty category')
        pi,pj,joint=p[I].copy(),p[J].copy(),joint[I,J]
        baseline=(a==0).astype(float); p0=baseline.mean(0); q0=(a<=1).mean(0)
        if np.any(p0>=q0) or np.any(q0>=1): raise ValueError('empty baseline category')
        within=J<N; pi[within]=p0[I[within]]; pj[within]=p0[J[within]]
        joint[within]=(baseline.T@baseline/len(a))[I[within],J[within]]
        p[:N]=p0; q[:N]=q0
        out.append(np.r_[p,q,tetra(pi,pj,joint)])
    return np.concatenate(out)


def generate(seed,nschools=16,n=48):
    rng=np.random.default_rng(seed); ys=[]; ids=[]
    for g,s in GROUPS:
        sch=np.repeat(np.arange(nschools)+g*nschools,n)
        u=np.random.default_rng(seed+100+g).normal(size=nschools)[sch%nschools]
        cov=np.array([[1,.45],[.45,1]])-.12*np.ones((2,2))
        z=rng.multivariate_normal([.25*g,.25*g+.2],cov,size=len(sch))+np.sqrt(.12)*u[:,None]
        y=np.full((len(sch),2,24),-1,dtype=int)
        for v in range(2):
            latent=z[:,v,None]*(.65+.04*np.arange(N))+rng.normal(size=(len(sch),N))
            low=-.7+.025*np.arange(N); high=low+np.exp(.3+.01*np.arange(N))
            f=s^v; y[:,v,f*N:(f+1)*N]=(latent>low).astype(int)+(latent>high).astype(int)
        ys.append(y); ids.append(sch)
    full=np.array(ys); missing=full.copy()
    for (g,s),rows in zip(GROUPS,missing,strict=True):
        a,_,_=unpack(rows,s); p=expit(.85+(1.1 if g else -.6)*(a.sum(axis=1)-12)/6)
        rows[rng.random(len(rows))>p,1,(1-s)*N:(2-s)*N]=-2
    return full,missing,np.array(ids)


def contrast(keys):
    c=np.zeros(len(keys))
    for g,s in GROUPS: c[keys.index(('mu',g,s,1))]=.5 if g else -.5
    return c


def interval(y,schools,target,est,keys):
    c=contrast(keys); point=c@est.x; influence=c@np.linalg.pinv(est.jac)
    variance=0.; counts=[]; replicates=[]
    for g in range(2):
        ids=np.unique(schools[2*g:2*g+2]); counts.append(len(ids))
        vals=np.array([point+influence@(moments(y,schools,int(s))-target) for s in ids])
        variance+=(len(ids)-1)/len(ids)*np.sum((vals-vals.mean())**2)
        replicates.extend(vals)
    se=np.sqrt(variance); critical=t.ppf(.975,min(counts)-1)
    return point,se,point-critical*se,point+critical*se,replicates


def main():
    import sys, scipy
    print(f'Python {sys.version.split()[0]}, NumPy {np.__version__}, SciPy {scipy.__version__}')
    errors=[]; covers=[]
    for seed in range(31005,31008):
        full,y,schools=generate(seed)
        target=moments(y,schools); a,k,_=fit(target); c=contrast(k)
        f,_,_=fit(moments(full,schools)); b,_,_=fit(moments(y,schools,ipw=False))
        point,se,lo,hi,jk=interval(y,schools,target,a,k)
        assert se>0 and lo<point<hi
        truth=.25; errors.append([c@f.x-truth,c@b.x-truth,point-truth]); covers.append(lo<=truth<=hi)
        print(f'{seed}: missing_T2={np.sum(y==-2)//N}; complete={c@f.x:.6f}, CC={c@b.x:.6f}, IPW={point:.6f}, SE={se:.6f}, CI=[{lo:.6f},{hi:.6f}], covers={int(covers[-1])}',flush=True)
        if seed==31005:
            exact,_,_=fit(moments(y,schools,omit=0)); diff=abs(c@exact.x-jk[0]); print(f'linearization_check_abs_error={diff:.6f}',flush=True); assert diff<.05
            assert np.array_equal(target,moments(y,schools))
            for index,value in [((0,0,0,12),0),((0,0,0,0),-2)]:
                bad=y.copy(); bad[index]=value
                try: moments(bad,schools)
                except ValueError: pass
                else: raise AssertionError('bad input accepted')
    print('mean_signed_error_full_CC_IPW='+','.join(f'{v:.6f}' for v in np.mean(errors,axis=0)))
    print(f'coverage_descriptive={sum(covers)}/{len(covers)}; NOT a calibrated coverage study')

if __name__=='__main__': main()
