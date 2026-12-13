"""Synthetic ordinal ULS: empirical margins and tetrachoric correlations."""
import numpy as np
from scipy.special import ndtr, ndtri
from scipy.optimize import least_squares
from numpy.polynomial.legendre import leggauss

GROUPS = [(g, s) for g in range(2) for s in range(2)]
ANCHORS = (0, 3, 6, 9)
N = 12
I, J = np.triu_indices(24, 1)
X, W = leggauss(24)


def summaries(y):
    out = []
    for (g, s), rows in zip(GROUPS, y, strict=True):
        obs = []
        for t in range(2):
            f = s ^ t
            if np.any(rows[:, t, (1-f)*N:(2-f)*N] != -1):
                raise ValueError('invalid structural mask')
            a = rows[:, t, f*N:(f+1)*N]
            if not np.all(np.isin(a, [0, 1, 2])):
                raise ValueError('ordinary missing or invalid category; unsupported')
            obs.append(a)
        a = np.concatenate(obs, axis=1)
        p = (a == 0).mean(axis=0)
        q = (a <= 1).mean(axis=0)
        if np.any((p <= 0) | (q >= 1) | (p >= q)):
            raise ValueError('empty category')
        b = (a == 0).astype(float)
        joint = (b.T @ b / len(a))[I, J]
        u, v = ndtri(p[I]), ndtri(p[J])
        lo, hi = np.full(len(I), -.98), np.full(len(I), .98)
        def cdf(r):
            z = r[:, None]*(X+1)/2
            density = np.exp(-(u[:, None]**2-2*z*u[:, None]*v[:, None]+v[:, None]**2)/(2*(1-z*z)))/np.sqrt(1-z*z)/(2*np.pi)
            return p[I]*p[J]+r/2*(density @ W)
        if np.any((joint <= cdf(lo)) | (joint >= cdf(hi))):
            raise ValueError('tetrachoric boundary')
        for _ in range(32):
            mid = (lo+hi)/2
            lower = cdf(mid) < joint
            lo, hi = np.where(lower, mid, lo), np.where(lower, hi, mid)
        out.append(np.r_[p, q, (lo+hi)/2])
    return np.concatenate(out)


def model(release=False):
    keys, values, lower, upper = [], [], [], []
    def add(key, val, low, high):
        if key not in keys:
            keys.append(key); values.append(val); lower.append(low); upper.append(high)
        return keys.index(key)+1
    # index zero is fixed at zero; reference mean/log-SD.
    loc, scales, items, rhos = [], [], [], []
    for g,s in GROUPS:
        for t in range(2):
            k = (g,0,0) if t == 0 else (g,s,t)
            loc.append(0 if k == (0,0,0) else add(('mu',*k), .15+.1*g+.1*t,-2,2))
            scales.append(0 if k == (0,0,0) else add(('sd',*k), .08+.05*t,-.8,.8))
            row=[]
            for i in range(N):
                key = (s^t,i) if i in ANCHORS and not (release and (g,s,t,i)==(1,1,1,0)) else (g,s,t,i)
                row.append([add(('a',*key),.65+.04*i,.15,3), add(('low',*key),-.7+.025*i,-3,3), add(('gap',*key),.3+.01*i,-2,2)])
            items.append(row)
        rhos.append(add(('rho',g,s),.45,-.95,.95))
    loc, scales, items, rhos = map(np.array,(loc,scales,items,rhos))
    def predict(x):
        x=np.r_[0.,x]
        m=x[loc,None]; sd=np.exp(x[scales,None]); a=x[items[:,:,0]]
        low=x[items[:,:,1]]; high=low+np.exp(x[items[:,:,2]])
        den=np.sqrt(1+(a*sd)**2); w=(a*sd/den).reshape(4,24)
        corr=w[:,I]*w[:,J]*np.where((I//N==J//N)[None,:],1,x[rhos,None])
        return np.concatenate([ndtr((low-a*m)/den).reshape(4,24),ndtr((high-a*m)/den).reshape(4,24),corr],axis=1).ravel()
    return predict,np.array(values),np.array(lower),np.array(upper),keys


def generate(n=2500, shift=0., seed=31004):
    rng=np.random.default_rng(seed); out=[]
    for g,s in GROUPS:
        mu=[0 if g==0 else .15+.1*g,.15+.1*g+.1]
        sd=[1 if g==0 else np.exp(.08),np.exp(.13)]
        z=rng.multivariate_normal(mu,np.outer(sd,sd)*[[1,.45],[.45,1]],size=n)
        y=np.full((n,2,24),-1,dtype=int)
        for t in range(2):
            a=.65+.04*np.arange(N); low=-.7+.025*np.arange(N)
            if (g,s,t)==(1,1,1): low[0]+=shift
            high=low+np.exp(.3+.01*np.arange(N)); v=z[:,t,None]*a+rng.normal(size=(n,N))
            f=s^t; y[:,t,f*N:(f+1)*N]=(v>low).astype(int)+(v>high).astype(int)
        out.append(y)
    return np.array(out)


def fit(target,release=False):
    predict,x,lo,hi,keys=model(release)
    fit=least_squares(lambda p:predict(p)-target, np.clip(x*.85,lo+1e-5,hi-1e-5),bounds=(lo,hi),max_nfev=100,ftol=1e-8,xtol=1e-8,gtol=1e-8)
    if not fit.success or np.any(fit.active_mask): raise RuntimeError('failed or boundary fit')
    return fit,keys,x


def main():
    import hashlib,sys,scipy
    print(f'Python {sys.version.split()[0]}, NumPy {np.__version__}, SciPy {scipy.__version__}')
    y=generate(); assert np.array_equal(y,generate()); target=summaries(y)
    a,k,truth=fit(target); mu=k.index(('mu',1,1,1))
    rmse=np.sqrt(np.mean((a.x-truth)**2)); assert rmse < .16
    assert abs(a.x[mu]-truth[mu])<.15
    print(f'clean: n={len(y)*len(y[0])}; p={len(k)}; nfev={a.nfev}; parameter_RMSE={rmse:.6f}; mu_T2_S_BA={a.x[mu]:.6f}; truth={truth[mu]:.6f}; cost={a.cost:.6f}')
    b,_,_=fit(summaries(generate(shift=.8))); c,kr,_=fit(summaries(generate(shift=.8)),True)
    mur=kr.index(('mu',1,1,1)); assert c.cost < b.cost and abs(c.x[mur]-truth[mu]) < abs(b.x[mu]-truth[mu])
    print(f'DIF: constrained_cost={b.cost:.6f}; released_cost={c.cost:.6f}; constrained_mu={b.x[mu]:.6f}; released_mu={c.x[mur]:.6f}')
    for bad in (0,-1):
        z=y.copy(); z[0,0,0,12 if bad==0 else 0]=bad
        try: summaries(z)
        except ValueError: pass
        else: raise AssertionError('bad mask/category accepted')
    print('PASS: replay, recovery tolerances, DIF sensitivity, mask rejection, ordinary missing rejection')

if __name__=='__main__': main()
