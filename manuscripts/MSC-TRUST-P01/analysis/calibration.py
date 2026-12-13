"""POWER-T03-002: synthetic, paired CR0/CR1 Wald calibration; no human data."""
import argparse
import json
import platform
import unittest
from concurrent.futures import ProcessPoolExecutor
from itertools import product
import numpy as np
import scipy
from scipy.special import expit, logit
from scipy.stats import chi2
import power as p

SEED = 20261214
NULL_REPS = 300
ALT_REPS = 160
# Independent new streams; null overlap is needed for paired comparison.
NULL = [(q, n, 0., NULL_REPS) for q, n in product((.90,.97),(144,288,576,1152))]
ALT = [(q,n,e,ALT_REPS) for q,n,e in product((.90,.97),(288,576,1152),(.25,.40))]
CRIT = chi2.ppf(.95,2)


def beta_for(effect):
    beta = p.coefficients(False)
    beta[[3,4]] += effect
    return beta


def generate(n,q,e,rng):
    # Same DGP as POWER-T03-001 MAR, with a continuous logit effect.
    ids = np.repeat(np.arange(n),36)
    items = np.tile(p.ITEM,n)
    profiles = np.concatenate([rng.permutation(36) for _ in range((n+35)//36)])[:n]
    m,c,t = p.PA[profiles].transpose(1,0,2).reshape(3,-1)
    ability = rng.normal(0,.8,n)
    b = rng.random(n*36) < expit(logit(q)+ability[ids]+p.ITEM_EFFECT[items])
    observed_i = rng.random(n*36) >= .02
    weights = np.array([np.bincount(items[observed_i & (b==1-k)],minlength=36) for k in (0,1)],float)
    if np.any(weights.sum(axis=1)==0):
        return None
    weights /= weights.sum(axis=1,keepdims=True)
    d = observed_i & (b!=c)
    beta = beta_for(e)
    # Algebraically equivalent to design(m,c,items,t) @ beta.
    mu = expit(beta[2*m+c]+np.r_[0.,beta[6:41]][items]+np.r_[0.,beta[41:]][t])
    latent = rng.choice([-1.,1.],n)
    y = rng.random(n*36) < (mu+.9*mu*(1-mu)*latent[ids])
    miss = .05+.05*(m==1)+.10*(m==2)+.03*(c==1)
    obs = d & (rng.random(n*36)>=miss)
    return p.design(m[obs],c[obs],items[obs],t[obs]),y[obs].astype(float),ids[obs],2*m[obs]+c[obs],items[obs],weights


def cr1(g,nobs):
    if g<=1 or nobs<=p.Q:
        raise ValueError('insufficient degrees of freedom')
    return g/(g-1)*(nobs-1)/(nobs-p.Q)


def one(n,q,e,rng):
    data = generate(n,q,e,rng)
    if data is None:
        return (0,)
    x,y,ids,cells,items,w = data
    obs = np.bincount(cells,minlength=6)
    clusters = np.array([len(np.unique(ids[cells==k])) for k in range(6)])
    yes = np.bincount(cells,weights=y,minlength=6)
    g = len(np.unique(ids))
    if g<72 or obs.min()<30 or clusters.min()<20 or min(yes.min(),(obs-yes).min())<5 or len(np.unique(items))<36:
        return (0,)
    try:
        delta,v,stat = p.fit(x,y,ids,n,w)
        factor = cr1(g,len(y))
        truth,_ = p.standardize(beta_for(e),w)
        err=delta-truth
        wstat=float(err@np.linalg.solve(v,err))
        return (2,int(stat>CRIT),int(stat/factor>CRIT),int(wstat<=CRIT),int(wstat/factor<=CRIT),factor,*truth,*err)
    except (ValueError,np.linalg.LinAlgError,FloatingPointError):
        return (1,)


def wilson(k,n):
    if not n:
        return None
    z=1.959963984540054
    r=k/n
    center=(r+z*z/(2*n))/(1+z*z/n)
    radius=z*np.sqrt(r*(1-r)/n+z*z/(4*n*n))/(1+z*z/n)
    return [round(max(0.,center-radius),6),round(min(1.,center+radius),6)]


def run(case):
    q,n,e,reps=case
    ss=np.random.SeedSequence([SEED,int(round(q*100)),n,int(round(e*100))])
    rows=[one(n,q,e,np.random.default_rng(s)) for s in ss.spawn(reps)]
    ok=np.array([r[1:] for r in rows if r[0]==2],float).reshape(-1,9)
    g=len(ok)
    k0,k1,c0,c1=(ok[:,:4].sum(axis=0).astype(int).tolist() if g else [0]*4)
    return dict(q=q,n=n,effect=e,reps=reps,ok=g,coverage_fail=sum(r[0]==0 for r in rows),fit_fail=sum(r[0]==1 for r in rows),
                reject_cr0=k0,reject_cr1=k1,rate_cr0=k0/reps,rate_cr1=k1/reps,
                ci_cr0=wilson(k0,reps),ci_cr1=wilson(k1,reps),conditional_cr0=k0/g if g else None,conditional_cr1=k1/g if g else None,
                joint_coverage_cr0=c0/g if g else None,joint_coverage_cr1=c1/g if g else None,
                median_factor=round(float(np.median(ok[:,4])),6) if g else None,
                truth=np.mean(ok[:,5:7],axis=0).round(6).tolist() if g else None,
                bias=np.mean(ok[:,7:9],axis=0).round(6).tolist() if g else None)


class Tests(unittest.TestCase):
    def test_dgp_parity(self):
        # Verify new generator against the unchanged original for null and original strong effect.
        for e in (0.,.65):
            a=generate(72,.90,e,np.random.default_rng(42))
            b=p.generate(72,.90,'mar',bool(e),np.random.default_rng(42))
            for i in range(6):
                np.testing.assert_array_equal(a[i],b[i])
    def test_correction(self):
        self.assertAlmostEqual(cr1(100,1000),100/99*999/957)
        self.assertGreater(cr1(72,200),cr1(576,2000))
        self.assertAlmostEqual(wilson(0,120)[1],.031019,places=5)
    def test_reproducibility(self):
        case=(.90,144,.25,3)
        a=run(case); self.assertEqual(a,run(case))
        self.assertEqual(a['ok']+a['coverage_fail']+a['fit_fail'],3)
        self.assertLessEqual(a['reject_cr1'],a['reject_cr0'])
        self.assertGreater(a['ok'],0)


if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--test',action='store_true'); ap.add_argument('--batch',choices=('null','alt'),default='null'); ap.add_argument('--workers',type=int,default=1); args=ap.parse_args()
    if args.test:
        unittest.main(argv=['calibration.py'],verbosity=2)
    else:
        cases=NULL if args.batch=='null' else ALT
        if args.workers==1:
            results=list(map(run,cases))
        else:
            with ProcessPoolExecutor(max_workers=args.workers) as pool:
                results=list(pool.map(run,cases))
        print(json.dumps(dict(synthetic=True,batch=args.batch,seed=SEED,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,results=results),indent=2,allow_nan=False))
