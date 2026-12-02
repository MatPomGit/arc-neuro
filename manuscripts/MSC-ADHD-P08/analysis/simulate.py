"""Synthetic longitudinal DGP and Monte Carlo runner, never empirical data."""
import argparse
import csv
import json
from pathlib import Path
import platform
import sys
import hashlib
import numpy as np
import scipy
import statsmodels
from scipy.special import expit
from scipy.optimize import brentq
from numpy.polynomial.hermite import hermgauss

from tasks import SEQUENCES
from estimators import NAMES, estimate

Q,W = hermgauss(41)
Q *= np.sqrt(2)
W /= np.sqrt(np.pi)


def fixed(arm,visit,stratum,form,slot,cfg,shift):
    return (-0.4+0.4*stratum+np.array([-.15,0,.15])[form]
            +.25*(slot-3.5)/3.5+cfg["practice"]*visit
            +cfg["form_time"]*(form-1)*visit
            +arm*(shift+cfg["arm_practice"]*visit+
                  cfg["form_arm"]*(form-1)))


def risk(a,t,cfg,shift):
    s,f,j = np.meshgrid(np.arange(2),np.arange(3),np.arange(8),indexing="ij")
    eta = fixed(a,t,s,f,j,cfg,shift)
    sd = np.hypot(cfg["sd_person"],cfg["sd_visit"])
    return float(np.mean(np.sum(expit(eta[...,None]+sd*Q)*W,axis=-1)))


def calibrate(cfg):
    """Independent 41-point quadrature truth for Y30; solve marginal RD."""
    shifts = [0.]
    target = [0.,cfg["effect"],cfg["effect"]*cfg["retention"]]
    for t in (1,2):
        control = risk(0,t,cfg,0.)
        shifts.append(brentq(lambda z:risk(1,t,cfg,z)-control-target[t],-20,20))
    truth = np.array([risk(1,2,cfg,shifts[2])-risk(0,2,cfg,0),
                      risk(1,1,cfg,shifts[1])-risk(0,1,cfg,0)])
    return np.asarray(shifts),np.r_[truth,truth[0]-truth[1]]


def generate(cfg,rng):
    n = cfg["n"]
    if n < 8 or n%4:
        raise ValueError("n must be >=8 and divisible by 4")
    # Balanced age/medication proxy strata, treatment randomized within stratum.
    stratum = np.repeat([0,1],n//2)
    arm = np.tile(np.repeat([0,1],n//4),2)
    for s in (0,1):
        ids = np.flatnonzero(stratum==s)
        arm[ids] = rng.permutation(arm[ids])
    seq = np.empty(n,int)
    for a in (0,1):
        ids = np.flatnonzero(arm==a)
        seq[ids] = rng.permutation(np.resize(np.arange(6),len(ids)))
    forms = np.asarray([[ord(c)-65 for c in SEQUENCES[k]] for k in seq])
    a = arm[:,None,None]
    t = np.arange(3)[None,:,None]
    s = stratum[:,None,None]
    f = forms[:,:,None]
    j = np.arange(8)[None,None,:]
    shifts,truth = calibrate(cfg)
    # No treatment effect before randomization.
    eta = fixed(a,t,s,f,j,cfg,shifts[t])
    eta = np.where(t==0,fixed(0,t,s,f,j,cfg,0.),eta)
    eta += rng.normal(0,cfg["sd_person"],(n,1,1))
    eta += rng.normal(0,cfg["sd_visit"],(n,3,1))
    y30 = rng.binomial(1,expit(eta)).astype(float)
    # One coherent synthetic event history per slot; Y30 exactly calibrated.
    correct = (y30==1) | ((y30==0)&(rng.random(y30.shape)<.25))
    time = np.where(y30==1,rng.uniform(0,30,y30.shape),
                    np.where(correct,rng.uniform(30,45,y30.shape),
                             rng.uniform(0,45,y30.shape)))
    outcomes = {h:(correct & (time<=h)).astype(float) for h in (20,30,45)}
    # Baseline missing slots MCAR; follow-up attrition conditioned on observed
    # baseline and observed previous outcomes for MAR, latent Y for MNAR.
    rate = cfg["missing"]
    absent = np.zeros((n,3,8),bool)
    missing = rng.random((n,3,8)) < rate/4
    if cfg["mechanism"] not in ("MCAR","MAR","MNAR"):
        raise ValueError("Unknown missingness mechanism")
    drop = np.zeros(n,bool)
    visible = np.where(missing[:,0,:],np.nan,y30[:,0,:])
    prior = (np.nansum(visible,axis=1)+.5)/(np.isfinite(visible).sum(axis=1)+1)
    for v in (1,2):
        if rate==0:
            prob = np.zeros(n)
        else:
            z = np.full(n,np.log(rate/(1-rate)))
            if cfg["mechanism"]!="MCAR":
                z += 1.2*(.5-prior)+.3*arm
            if cfg["mechanism"]=="MNAR":
                z += 1.5*(.5-y30[:,v,:].mean(axis=1))
            prob = expit(z)
        drop |= rng.random(n)<prob
        absent[:,v,:] = drop[:,None]
        visible = np.where(missing[:,v,:]|absent[:,v,:],np.nan,y30[:,v,:])
        prior = (np.nansum(visible,axis=1)+.5)/(np.isfinite(visible).sum(axis=1)+1)
    missing |= absent
    reason = np.where(absent,"VISIT_ABSENT",np.where(missing,"TECHNICAL","OK"))
    for h in outcomes:
        outcomes[h][missing]=np.nan
    data = {"arm":arm,"stratum":stratum,"forms":forms,"y":outcomes[30],
            "reason":reason}
    return data,truth,outcomes


def run_case(cfg,rng,rep,m,b,method,delta=(0.,0.)):
    estimates,lower,upper,truths,successes = [],[],[],[],[]
    failures = 0
    rates,thresholds = [],[]
    for _ in range(rep):
        data,truth,outcomes = generate(cfg,rng)
        rates.append(float(np.isnan(data["y"]).mean()))
        thresholds.append([float(np.nanmean(outcomes[h])) for h in (20,30,45)])
        try:
            center,lo,hi,ok=estimate(data,rng,m=m,b=b,method=method,delta=delta)
        except (RuntimeError,ValueError,np.linalg.LinAlgError):
            failures+=1
            continue
        estimates.append(center);lower.append(lo);upper.append(hi)
        truths.append(truth);successes.append(ok)
    rows=[]
    for i,name in enumerate(NAMES):
        row={"scenario":cfg["name"],"method":method,"contrast":name,
             "delta0":delta[0],"delta1":delta[1],"n":cfg["n"],"rep":rep,
             "successful":len(estimates),"failed":failures,
             "missing_fraction":float(np.mean(rates)),
             "truth":float(calibrate(cfg)[1][i])}
        if estimates:
            e,l,u,t = map(np.asarray,(estimates,lower,upper,truths))
            err=e[:,i]-t[:,i]
            coverage=np.mean((l[:,i]<=t[:,i])&(t[:,i]<=u[:,i]))
            reject=np.mean((l[:,i]>0)|(u[:,i]<0))
            row.update(bias=float(np.mean(err)),rmse=float(np.sqrt(np.mean(err**2))),
                       coverage=float(coverage),rejection=float(reject),
                       rejection_kind="type_I" if abs(row["truth"])<1e-9 else "power",
                       mcse_coverage=float(np.sqrt(coverage*(1-coverage)/len(e))),
                       bootstrap_mean_success=float(np.mean(successes)))
        rows.append(row)
    return rows,{"scenario":cfg["name"],"observed_rates_20_30_45":
                 np.nanmean(thresholds,axis=0).tolist()}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--config",default=str(Path(__file__).with_name("config.json")))
    parser.add_argument("--mode",choices=("smoke","full","sensitivity"),default="smoke")
    parser.add_argument("--out",required=True)
    parser.add_argument("--method",choices=("glmm","gee"),default="glmm")
    args=parser.parse_args()
    path=Path(args.config);config=json.loads(path.read_text())
    mode=config[args.mode]
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    cases=[{**config["defaults"],**case} for case in config["cases"]]
    cases=[c for c in cases if c["name"] in mode["cases"]] if mode["cases"] else cases
    rows=[];diagnostics=[]
    deltas=[(0.,0.)] if args.mode!="sensitivity" else [(a,b) for a in (-1.,0.,1.) for b in (-1.,0.,1.)]
    for i,case in enumerate(cases):
        for k,delta in enumerate(deltas):
            rng=np.random.default_rng(np.random.SeedSequence([config["seed"],i,k]))
            result,diag=run_case(case,rng,mode["rep"],mode["m"],mode["b"],args.method,delta)
            rows.extend(result);diagnostics.append({**diag,"delta":delta})
    fields=list(dict.fromkeys(k for row in rows for k in row))
    with (out/"summary.csv").open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)
    source_files=["tasks.py","simulate.py","estimators.py"]
    manifest={"synthetic":True,"mode":args.mode,"method":args.method,"seed":config["seed"],
              "config_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
              "sources":{name:hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest() for name in source_files},
              "parameters":mode,"python":sys.version,"platform":platform.platform(),
              "numpy":np.__version__,"scipy":scipy.__version__,"statsmodels":statsmodels.__version__,
              "diagnostics":diagnostics}
    (out/"manifest.json").write_text(json.dumps(manifest,indent=2,allow_nan=False)+"\n")
    print(f"Synthetic scenarios: {len(cases)}; rows: {len(rows)}; failed fits: {sum(r['failed'] for r in rows)//3}")
    return 0 if all(r["successful"]>0 for r in rows) else 2


if __name__=="__main__":
    raise SystemExit(main())
