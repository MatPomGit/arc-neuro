"""Finite equal-variance SDT stress grid and beta-binomial design sensitivity.

No participants, semantic validation or observed LLM responses. The simulation
uses complete measurements and a Wald approximation, not the prospective
protocol's bootstrap estimator with missing responses.
"""
from bisect import bisect
from itertools import product
from math import comb, exp, lgamma, sqrt, ceil
from random import Random
from statistics import NormalDist
import json

NORMAL = NormalDist()
SIGNS = (1, -1, -1, 1)  # BI, BC, KI, KC
M = 12
R = 1500
SEED = 20261222
NULL = (.60, .20, .60, .20)
ALT = (.75, .20, .60, .20)
Z = NORMAL.inv_cdf(.975)


def contrast(p):
    return sum(s*x for s,x in zip(SIGNS,p,strict=True))


def frame(d, k, tau):
    """Gaussian evidence and Gaussian heterogeneous criteria, independently."""
    scale=sqrt(1+tau*tau)
    fa=NORMAL.cdf(-k/scale)
    hit=NORMAL.cdf((d-k)/scale)
    dp=NORMAL.inv_cdf(hit)-NORMAL.inv_cdf(fa)
    return hit,fa,dp


def sdt_grid():
    rows=[]
    for d,offset,tb,tk in product((.5,1,1.5,2),(-2,-1,-.5,0,.5,1,2),(0,.5,1),(0,.5,1)):
        h_b,f_b,db=frame(d,d/2+offset,tb)
        h_k,f_k,dk=frame(d,d/2,tk)
        rows.append(dict(d=d,k_offset=offset,tau_b=tb,tau_k=tk,
                         p=[h_b,f_b,h_k,f_k],delta=contrast([h_b,f_b,h_k,f_k]),
                         marginal_dprime_b=db,marginal_dprime_k=dk))
    return rows


def count_pmf(p,rho,m=M):
    """Counts for Bernoulli repetitions with a participant-specific beta rate."""
    if not 0<p<1 or not 0<=rho<=1 or not isinstance(m,int) or m<1:
        raise ValueError('invalid beta-binomial parameters')
    if rho==0:
        return [comb(m,k)*p**k*(1-p)**(m-k) for k in range(m+1)]
    if rho==1:
        return [1-p]+[0]*(m-1)+[p]
    a=p*(1-rho)/rho
    b=(1-p)*(1-rho)/rho
    # Ratio of beta functions via lgamma; sum-normalized against rounding.
    q=[comb(m,k)*exp(lgamma(k+a)+lgamma(m-k+b)-lgamma(m+a+b)
                     -lgamma(a)-lgamma(b)+lgamma(a+b)) for k in range(m+1)]
    z=sum(q)
    return [v/z for v in q]


def variance(p,rho,m=M):
    return p*(1-p)*(1+(m-1)*rho)/m


def approx_power(p,rho,n):
    se=sqrt(sum(variance(x,rho) for x in p)/n)
    mu=contrast(p)/se
    return NORMAL.cdf(-Z-mu)+NORMAL.cdf(mu-Z)


def recruitment(p,rho):
    """Illustrative 80% normal power planning, 10% reserve, per-arm multiples of 20."""
    d=abs(contrast(p))
    if d==0: raise ValueError('no target effect')
    raw=ceil(sum(variance(x,rho) for x in p)*(Z+NORMAL.inv_cdf(.8))**2/d**2)
    return {'complete_per_arm':raw,'recruited_total':4*20*ceil(ceil(raw/.9)/20)}


def thresholds(p,rho):
    q=count_pmf(p,rho)
    acc=0.
    c=[]
    for v in q[:-1]:
        acc+=v
        c.append(acc)
    return c


def simulate_cell(p,rho,n,reps=R,seed=SEED):
    if n<2 or reps<1: raise ValueError('invalid Monte Carlo design')
    rng=Random(seed)
    arms=[thresholds(x,rho) for x in p]
    reject=naive_reject=zero_se=zero_naive_se=0
    sum_delta=sum_sq=0.
    target=contrast(p)
    for _ in range(reps):
        rates=[]
        v=naive_v=0.
        for c in arms:
            counts=[bisect(c,rng.random()) for _ in range(n)]
            s=sum(counts)
            sumsq=sum(k*k for k in counts)
            rate=s/(M*n)
            # Sample variance of participant proportions; independent arms.
            v+=(sumsq-s*s/n)/(M*M*(n-1)*n)
            naive_v+=rate*(1-rate)/(M*n)
            rates.append(rate)
        delta=contrast(rates)
        sum_delta+=delta
        sum_sq+=(delta-target)**2
        if v>0: reject+=abs(delta)>Z*sqrt(v)
        else: zero_se+=1
        if naive_v>0: naive_reject+=abs(delta)>Z*sqrt(naive_v)
        else: zero_naive_se+=1
    return {'reps':reps,'seed':seed,'cluster_reject':reject/reps,'naive_reject':naive_reject/reps,
            'zero_se':zero_se,'zero_naive_se':zero_naive_se,
            'mean_delta':sum_delta/reps,'rmse':sqrt(sum_sq/reps),
            'normal_approx':approx_power(p,rho,n)}


def main():
    rows=sdt_grid()
    trials=[]
    for i,(scenario,rho,n) in enumerate(product(('null','alternative'),(0,.1,.3,.5),(20,40,80,140))):
        p=NULL if scenario=='null' else ALT
        trials.append(dict(scenario=scenario,rho=rho,n_per_arm=n,**simulate_cell(p,rho,n,seed=SEED+i)))
    report=dict(scope='synthetic SDT and beta-binomial design sensitivity, not empirical effects or bootstrap power',
                seed=SEED,stimuli=M,sdt=rows,mc=trials,
                planning=[dict(rho=r,**recruitment(ALT,r)) for r in (0,.1,.3,.5,.8,1)])
    print(json.dumps(report,indent=2,sort_keys=True,allow_nan=False))


if __name__=='__main__':
    main()
