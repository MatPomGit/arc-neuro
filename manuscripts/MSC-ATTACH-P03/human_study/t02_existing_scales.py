"""E1.2 synthetic planning only. No questionnaire text or participant data."""
import argparse
import csv
import json
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import minimize
from scipy.special import ndtr, ndtri, eval_hermitenorm, gammaln

SEED = 20270101
SIZES = (200, 400, 600, 800, 1200, 1600, 2400)
EFFECTS = (0., .02, .05, .10)
COUNTS = (10, 6, 6, 4, 4, 6, 3)
GROUP = np.repeat(np.arange(7), COUNTS)
I, J = np.triu_indices(39, 1)
FI, FJ = GROUP[I], GROUP[J]
SAME = FI == FJ
K, L = np.triu_indices(7, 1)
PAIR = np.zeros((7, 7), int)
PAIR[K, L] = PAIR[L, K] = np.arange(len(K))
P = PAIR[FI, FJ]
SCENARIOS = {
    "favorable": (.75, .25, 0., 0.),
    "reference": (.60, .45, .05, .65),
    "adverse": (.45, .75, .15, 1.15),
}
# Factor order ISQ, self outcome, partner outcome, self process,
# partner process, attachment avoidance, attachment anxiety.


def setup(scenario):
    loading, overlap, missing, skew = SCENARIOS[scenario]
    signs = np.array([1, 1, -1, 1, -1, -1, 1])
    f = .20 * np.outer(signs, signs)
    np.fill_diagonal(f, 1.)
    f[0, 5] = f[5, 0] = -overlap
    assert np.linalg.eigvalsh(f).min() > 0
    lam = np.clip(loading + np.tile([-.08, -.04, 0., .04, .08], 8)[:39], .1, .95)
    cut = [ndtri(np.arange(1, k) / k) + skew for k in [9]*10 + [7]*29]
    return f, lam, cut, missing


def generate(rng, n, setup_):
    f, lam, cut, missing = setup_
    latent = rng.standard_normal((n, 7)) @ np.linalg.cholesky(f).T
    continuous = latent[:, GROUP]*lam + rng.standard_normal((n, 39))*np.sqrt(1-lam**2)
    items = np.column_stack([np.searchsorted(t, continuous[:, i])+1 for i, t in enumerate(cut)]).astype(float)
    if missing:
        items[rng.random(items.shape) < missing] = np.nan
    context = rng.standard_normal((n, 2))
    base_latent = np.column_stack([latent[:, 5:], context])
    base_w = np.array([.50, .50, .35, .25])
    base_cov = np.eye(4)
    base_cov[:2, :2] = f[5:, 5:]
    base_signal = base_latent @ base_w / np.sqrt(base_w @ base_cov @ base_w)
    added = np.array([.60, .50, -.35])
    inds = [0, 3, 4]
    cross = f[np.ix_(inds, [5, 6])]
    rem = latent[:, inds] - latent[:, 5:] @ np.linalg.solve(f[5:, 5:], cross.T)
    rem_cov = f[np.ix_(inds, inds)] - cross @ np.linalg.solve(f[5:, 5:], cross.T)
    added_signal = rem @ added / np.sqrt(added @ rem_cov @ added)
    return items, context, base_signal, added_signal


def scores(items, context):
    # Items are generated in their keyed (factor-oriented) direction.
    # Provisional rule for simulation only: >=75% answered per subscale.
    s = []
    for g, k in enumerate(COUNTS):
        x = items[:, GROUP == g]
        count = np.isfinite(x).sum(axis=1)
        v = np.divide(np.nansum(x, axis=1), count, out=np.full(len(x), np.nan), where=count >= np.ceil(.75*k))
        s.append(v)
    return np.column_stack([s[5], s[6], context, s[0], s[3], s[4]])


def impute(x, mean):
    return np.where(np.isfinite(x), x, mean)


def ordinal_moments(items):
    # Gaussian copula score-moment inversion, not WLSMV or polychoric ML.
    # Hermite coefficients of a standardized step-function:
    # E[g(Z) He_k(Z)]/sqrt(k!) = sum phi(t) He_(k-1)(t)/(sd sqrt(k!)).
    a = []
    for i, levels in enumerate([9]*10 + [7]*29):
        x = items[:, i]
        valid = x[np.isfinite(x)]
        if len(valid) < 10 or np.std(valid) <= 0:
            return None
        counts = np.bincount(valid.astype(int), minlength=levels+1)[1:]
        t = ndtri(np.clip(np.cumsum(counts)[:-1]/len(valid), 1e-8, 1-1e-8))
        phi = np.exp(-t*t/2)/np.sqrt(2*np.pi)
        a.append([np.sum(phi*eval_hermitenorm(k-1, t))*np.exp(-.5*gammaln(k+1))/np.std(valid) for k in range(1, 13)])
    a = np.array(a)
    mask = np.isfinite(items).astype(float)
    x = np.nan_to_num(items)
    n = mask.T @ mask
    if n[I, J].min() < 10:
        return None
    sums = x.T @ mask
    ss = (x*x).T @ mask
    cov = x.T@x - sums*sums.T/np.maximum(n,1)
    var = np.maximum(ss-sums*sums/np.maximum(n,1), 0)
    den = np.sqrt(var*var.T)[I,J]
    if np.any(den <= 0):
        return None
    target = np.clip(cov[I,J]/den, -.98, .98)
    weights = a[I]*a[J]
    lo = np.full(len(I), -.98)
    hi = np.full(len(I), .98)
    for _ in range(16):
        mid = (lo+hi)/2
        pred = np.zeros_like(mid)
        for k in range(11,-1,-1):
            pred = (pred+weights[:,k])*mid
        lo = np.where(pred < target, mid, lo)
        hi = np.where(pred < target, hi, mid)
    return (lo+hi)/2


def fit_cfa(items):
    r = ordinal_moments(items)
    if r is None:
        return None
    def objective(x):
        lam, rho = x[:39], x[39:]
        corr = np.where(SAME, 1., rho[P])
        res = lam[I]*lam[J]*corr - r
        grad_l = np.bincount(I, res*lam[J]*corr, 39) + np.bincount(J, res*lam[I]*corr, 39)
        grad_r = np.bincount(P[~SAME], (res*lam[I]*lam[J])[~SAME], len(K))
        return .5*np.dot(res,res), np.r_[grad_l, grad_r]
    fit = minimize(objective, np.r_[np.full(39,.6), np.zeros(len(K))], jac=True,
                   method="L-BFGS-B", bounds=[(.05,.98)]*39+[(-.98,.98)]*len(K),
                   options={"maxiter":300, "ftol":1e-10,"gtol":1e-6})
    lam, rho = fit.x[:39], fit.x[39:]
    f = np.eye(7)
    f[K,L] = f[L,K] = rho
    if not fit.success or np.linalg.eigvalsh(f).min() <= 1e-6 or np.any(lam <= .050001) or np.any(lam >= .979999):
        return None
    return lam, f


def omega(lam):
    # Omega for standardized latent responses, NOT observed ordinal totals.
    return np.array([v.sum()**2/(v.sum()**2+np.sum(1-v*v)) for v in [lam[GROUP==g] for g in range(7)]])


def fit_prediction(train, test, y_train, y_test):
    mean = np.nanmean(train, axis=0)
    x = impute(train, mean)
    z = impute(test, mean)
    x = np.column_stack([np.ones(len(x)), x])
    z = np.column_stack([np.ones(len(z)), z])
    b0 = np.linalg.lstsq(x[:,:5], y_train, rcond=None)[0]
    b3 = np.linalg.lstsq(x, y_train, rcond=None)[0]
    loss_diff = (y_test-z[:,:5]@b0)**2 - (y_test-z@b3)**2
    ss = (y_test-y_test.mean())**2
    delta = loss_diff.mean()/ss.mean()
    # Paired delta-method interval, conditional on fitted training models.
    influence = (loss_diff-delta*ss)/ss.mean()
    se = influence.std(ddof=1)/np.sqrt(len(ss))
    return delta, delta-1.96*se, delta+1.96*se


def run(reps, out):
    rng = np.random.default_rng(SEED)
    measure, pred = [], []
    for name in SCENARIOS:
        spec = setup(name)
        f, lam = spec[:2]
        # Independent large synthetic reference for oracle score-level increment.
        ref_items, ref_context, ref_b, ref_a = generate(rng, 100000, spec)
        ref_x = scores(ref_items, ref_context)
        ref_x = impute(ref_x, np.nanmean(ref_x, axis=0))
        ref_x -= ref_x.mean(axis=0)
        cov = ref_x.T@ref_x/len(ref_x)
        signal_cov = ref_x.T @ np.column_stack([ref_b, ref_a])/len(ref_x)
        for n in SIZES:
            nt = int(.6*n)
            metrics, predictions = [], {effect: [] for effect in EFFECTS}
            for _ in range(reps):
                items, context, b, a = generate(rng, n, spec)
                fit = fit_cfa(items[:nt])
                if fit is not None:
                    lhat, fhat = fit
                    metrics.append([np.sqrt(np.mean((lhat-lam)**2)), (fhat[0,5]-f[0,5])**2,
                                    np.mean(abs(omega(lhat)-omega(lam))),
                                    fhat[0,5]-f[0,5]])
                x = scores(items, context)
                noise = rng.standard_normal(n)
                for effect in EFFECTS:
                    y = np.sqrt(.15)*b+np.sqrt(effect)*a+np.sqrt(.85-effect)*noise
                    predictions[effect].append(fit_prediction(x[:nt],x[nt:],y[:nt],y[nt:]))
            m = np.array(metrics).reshape(-1,4)
            measure.append(dict(scenario=name,n=n,n_train=nt,reps=reps,proper_rate=len(m)/reps,
                loading_rmse=float(np.sqrt(np.mean(m[:,0]**2))) if len(m) else None,
                overlap_rho_rmse=float(np.sqrt(np.mean(m[:,1]))) if len(m) else None,
                omega_mean_abs_error=float(np.mean(m[:,2])) if len(m) else None,
                overlap_abs_error_p95=float(np.quantile(abs(m[:,3]),.95)) if len(m) else None))
            for effect, values in predictions.items():
                v = np.array(values)
                c = signal_cov@np.array([np.sqrt(.15),np.sqrt(effect)])
                oracle = c@np.linalg.solve(cov,c)-c[:4]@np.linalg.solve(cov[:4,:4],c[:4])
                pred.append(dict(scenario=name,n=n,n_train=nt,n_test=n-nt,reps=reps,latent_delta=effect,
                    approximate_oracle_score_delta=float(oracle),mean_test_delta=float(v[:,0].mean()),
                    positive_ci_rate=float(np.mean(v[:,1]>0)),median_ci_width=float(np.median(v[:,2]-v[:,1]))))
            print(name,n,"proper",round(len(m)/reps,3),"positive", [round(i["positive_ci_rate"],3) for i in pred[-4:]],flush=True)
    out.mkdir(parents=True,exist_ok=True)
    for name, rows in [("measurement",measure),("prediction",pred)]:
        with (out / f"e12_{name}.csv").open("w",newline="",encoding="utf-8") as file:
            writer=csv.DictWriter(file,fieldnames=rows[0].keys(), lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({k:round(v,6) if isinstance(v,float) else v for k,v in row.items()})
    (out/"e12_manifest.json").write_text(json.dumps(dict(seed=SEED,reps=reps,python=platform.python_version(),
        numpy=np.__version__,scipy=scipy.__version__,sizes=SIZES,latent_effects=EFFECTS,
        counts=COUNTS,scenarios=SCENARIOS,train_fraction=.6,reference_n=100000),indent=2)+"\n",encoding="utf-8")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reps",type=int,default=300)
    parser.add_argument("--out",type=Path,default=Path(__file__).parent)
    args=parser.parse_args()
    if args.reps<1:
        parser.error("reps must be positive")
    run(args.reps,args.out)
