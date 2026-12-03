"""Synthetic screening, not power of the planned GLMM."""
import json
import platform
import numpy as np
import scipy
from scipy.special import expit
from scipy.optimize import brentq
from scipy.stats import t
from numpy.polynomial.hermite import hermgauss


def calibrate(p, sd):
    x, w = hermgauss(40)
    return brentq(lambda a: np.dot(w, expit(a + np.sqrt(2)*sd*x))/np.sqrt(np.pi)-p, -30, 30)


def summary(k, reps, invalid):
    p = k/reps
    z = 1.959963984540054
    center = (p+z*z/(2*reps))/(1+z*z/reps)
    half = z*np.sqrt(p*(1-p)/reps+z*z/(4*reps**2))/(1+z*z/reps)
    return dict(power=round(p, 5), mcse=round(np.sqrt(p*(1-p)/reps), 5),
                ci=[round(center-half, 5), round(center+half, 5)], invalid=int(invalid))


def h1(rng, n, p, delta, reps=1000, su=.5, sv=.3, sb=.0, missing=0., dropout=0.):
    if n % 2 or not 0 < p <= p+delta < 1:
        raise ValueError('even N and valid probabilities required')
    a = (np.arange(n)[:, None]+np.arange(8)[None, :]) % 2
    i0 = calibrate(p, np.hypot(su, sv))
    i1 = calibrate(p+delta, np.sqrt(su**2+sv**2+sb**2))
    successes = invalid = 0
    for _ in range(reps):
        u = rng.normal(0, su, (n, 1)); v = rng.normal(0, sv, (1, 8))
        b = rng.normal(0, sb, (n, 1))
        y = rng.random((n, 8)) < expit(i0+(i1-i0)*a+u+v+b*a)
        seen = (rng.random((n, 8)) >= missing) & (rng.random((n, 1)) >= dropout)
        c0 = (seen & (a==0)).sum(1); c1 = (seen & (a==1)).sum(1)
        ok = (c0>0)&(c1>0)
        d = (y & seen & (a==1)).sum(1)[ok]/c1[ok]-(y & seen & (a==0)).sum(1)[ok]/c0[ok]
        if len(d)<2 or d.std(ddof=1)==0:
            invalid += 1; continue
        successes += d.mean()/(d.std(ddof=1)/np.sqrt(len(d))) > t.ppf(.975, len(d)-1)
    return summary(successes, reps, invalid)


def h2(rng, n, delta, reps=1000, dropout=.1):
    if n % 2 or not 0 <= delta < 2:
        raise ValueError('invalid N or delta')
    successes = invalid = 0
    for _ in range(reps):
        a = 1+rng.binomial(12, .5, n//2)/3
        b = 1+rng.binomial(12, .5+delta/4, n//2)/3
        a = a[rng.random(len(a))>=dropout]; b = b[rng.random(len(b))>=dropout]
        if min(len(a),len(b))<2:
            invalid += 1; continue
        va = a.var(ddof=1)/len(a); vb = b.var(ddof=1)/len(b)
        if va+vb==0:
            invalid += 1; continue
        df = (va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1))
        successes += (b.mean()-a.mean())/np.sqrt(va+vb)>t.ppf(.975,df)
    return summary(successes,reps,invalid)


def run():
    rng=np.random.default_rng(20261203); rows=[]; reps=1000
    for n in (40,80,120,160,240,320):
        for delta in (0.,.05,.10,.15):
            rows.append(dict(kind='H1',n=n,p=.75,delta=delta,su=.5,sv=.3,sb=0.,missing=0.,dropout=0.,**h1(rng,n,.75,delta,reps)))
    for n in (80,160,320):
        for p in (.60,.85):
            rows.append(dict(kind='H1',n=n,p=p,delta=.10,su=1.,sv=.7,sb=.3,missing=.1,dropout=.1,**h1(rng,n,p,.10,reps,1.,.7,.3,.1,.1)))
    for n in (40,80,120,160,240,320):
        for delta in (0.,.2,.4):
            rows.append(dict(kind='H2',n=n,delta=delta,dropout=.1,**h2(rng,n,delta,reps)))
    return dict(seed=20261203,reps=reps,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,rows=rows)


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
