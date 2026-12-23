"""Design-stage Monte Carlo for a participant-clustered marginal SART trend.

No patient/participant observations. Results qualify only the stated generators.
Run from manuscript root: python analysis/sart_design.py --out analysis/design_results.csv
"""
from __future__ import annotations

import argparse
import csv
import itertools
from pathlib import Path
import platform
import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.special import expit
from scipy.stats import t
from numpy.polynomial.hermite import hermgauss

SEED = 20261223
BLOCKS = 6
TRIALS = 10
X = np.linspace(0, 1, BLOCKS)
WEIGHTS = (X-X.mean()) / np.sum((X-X.mean())**2)
# baseline marginal error, SD random intercept, SD random slope, retention model
PROFILES = {
    "low": (0.10, 0.45, 0.35, "complete"),
    "reference": (0.25, 0.85, 0.60, "complete"),
    "adverse_mcar": (0.40, 1.10, 0.90, "mcar"),
    "adverse_mnar": (0.40, 1.10, 0.90, "mnar"),
}
SIZES = tuple(range(20, 261, 20))
ENDPOINTS = (0.0, 0.025, 0.05)


def population_curve(alpha, beta, intercept_sd, slope_sd):
    nodes, weights = hermgauss(40)
    variance = intercept_sd**2 + (slope_sd*X)**2
    values = alpha + beta*X[:, None] + np.sqrt(2*variance)[:, None]*nodes
    return expit(values) @ weights / np.sqrt(np.pi)


def calibrate(baseline, effect, intercept_sd, slope_sd):
    alpha = brentq(lambda a: population_curve(a, 0, intercept_sd, slope_sd)[0]-baseline, -12, 12)
    # The null concerns the linear probability projection, not merely endpoint equality.
    if effect == 0:
        beta = brentq(lambda b: population_curve(alpha, b, intercept_sd, slope_sd) @ WEIGHTS, -12, 12)
    else:
        beta = brentq(lambda b: population_curve(alpha, b, intercept_sd, slope_sd)[-1]-baseline-effect, -12, 12)
    return alpha, beta, population_curve(alpha, beta, intercept_sd, slope_sd)


def wilson(success, total):
    z = 1.959963984540054
    p = success/total
    den = 1+z*z/total
    center = (p+z*z/(2*total))/den
    half = z*np.sqrt(p*(1-p)/total+z*z/(4*total*total))/den
    return float(center-half), float(center+half)


def estimates(scores, complete):
    """Mean within-person slope and t interval. No missing trajectory is treated as zero."""
    n = complete.sum(axis=1)
    total = np.where(complete, scores, 0).sum(axis=1)
    safe_n = np.maximum(1, n)
    means = total/safe_n
    ss = np.where(complete, (scores-means[:, None])**2, 0).sum(axis=1)
    se = np.sqrt(ss / np.maximum(1, n-1)/safe_n)
    valid = (n >= 2) & (se > 0) & np.isfinite(se)
    half = t.ppf(.975, np.maximum(1,n-1))*se
    return means, means-half, means+half, valid, n


def score_bounds(errors, observed):
    """Finite-sample score bounds with arbitrary unobserved trial outcomes in [0,1]."""
    rates = errors/TRIALS
    contributions = rates*WEIGHTS
    lower = np.where(observed, contributions, np.minimum(WEIGHTS,0)).sum(axis=-1)
    upper = np.where(observed, contributions, np.maximum(WEIGHTS,0)).sum(axis=-1)
    return lower, upper


def simulate(profile, effect, n, reps, seed):
    baseline, intercept_sd, slope_sd, dropout = PROFILES[profile]
    alpha,beta,curve=calibrate(baseline,effect,intercept_sd,slope_sd)
    truth=float(curve@WEIGHTS)
    rng=np.random.default_rng(seed)
    b=rng.normal(0,intercept_sd,(reps,n,1))
    s=rng.normal(0,slope_sd,(reps,n,1))
    probabilities=expit(alpha+b+(beta+s)*X)
    errors=rng.binomial(TRIALS,probabilities)
    scores=(errors/TRIALS)@WEIGHTS
    if dropout == 'complete':
        complete=np.ones((reps,n),bool)
    elif dropout == 'mcar':
        complete=rng.random((reps,n))>=.15
    else:
        # Stress scenario: dropout before the final two blocks preferentially occurs
        # where the (unobserved) person-specific upward slope is large. It is not a
        # model of observed SART attrition or a claim that 15% actually discontinue.
        prob=expit(-1.85+1.25*s[...,0]/slope_sd)
        complete=rng.random((reps,n))>=prob
    means,lo,hi,valid,retained=estimates(scores,complete)
    # In dropout scenarios assume the first four blocks were recorded and the last
    # two were not. This permits worst-case finite-sample bounds using partial data.
    observed=np.broadcast_to(complete[...,None], errors.shape).copy()
    observed[...,:4]=True
    bound_lo,bound_hi=score_bounds(errors,observed)
    mean_lo,mean_hi=bound_lo.mean(axis=1),bound_hi.mean(axis=1)
    full_score=scores.mean(axis=1)
    bound_covered=int(np.sum((mean_lo-1e-12<=full_score)&(full_score<=mean_hi+1e-12)))
    positive=int(np.sum(valid & (lo>0)))
    rejection=int(np.sum(valid & ((lo>0)|(hi<0))))
    coverage=int(np.sum(valid & (lo<=truth)&(truth<=hi)))
    lower,upper=wilson(positive,reps)
    rlo,rhi=wilson(rejection,reps)
    return dict(profile=profile,design_endpoint=effect,n=n,reps=reps,seed=seed,
                truth=truth,endpoint=float(curve[-1]-curve[0]),baseline=float(curve[0]),
                mean_complete=float(retained.mean()),valid=int(valid.sum()),
                bias=float(np.mean(means[valid]-truth)),rmse=float(np.sqrt(np.mean((means[valid]-truth)**2))),
                directional_power=positive/reps,power_lower=lower,power_upper=upper,
                reject_two_sided=rejection/reps,reject_lower=rlo,reject_upper=rhi,
                coverage=coverage/reps, finite_bound_lower=float(mean_lo.mean()),
                finite_bound_upper=float(mean_hi.mean()), finite_bounds_cover_full=bound_covered)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--reps',type=int,default=2000)
    args=parser.parse_args()
    if args.reps<1: parser.error('positive repetitions required')
    cases=list(itertools.product(PROFILES,ENDPOINTS,SIZES))
    rows=[simulate(profile,effect,n,args.reps,SEED+i) for i,(profile,effect,n) in enumerate(cases)]
    with args.out.open('w',newline='',encoding='utf-8') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
    print(f'{len(rows)} conditions × {args.reps} repetitions; Python {platform.python_version()}, NumPy {np.__version__}, SciPy {scipy.__version__}')
    for profile in PROFILES:
        chosen=[r['n'] for r in rows if r['profile']==profile and r['design_endpoint']==.05 and r['power_lower']>=.80]
        print(profile,'first N with lower power bound >=.80:',min(chosen) if chosen else 'not reached')

if __name__=='__main__': main()
