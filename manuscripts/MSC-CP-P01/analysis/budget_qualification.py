"""E1.2.8 matched scheduling and observed-data score diagnostics; development only."""
import argparse
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import minimize
from scipy.special import expit

sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
import cp_pilot
from recovery_sensitivity import fresh_calibration

model = cp_pilot.load(1)
BASE_SHA = "d9a96baacc5dcbe81dc608228fea088037f69693"
TRUTHS = ((.3,.05),(.3,.30),(1.2,.05),(1.2,.30))
DESIGNS = {"single_wide": (1,np.linspace(0,16,33)),
           "three_wide": (3,np.linspace(0,16,11)),
           "three_short": (3,np.linspace(0,5,11)),
           "single_short": (1,np.linspace(0,8,33))}
UNION = np.unique(np.concatenate([v[1] for v in DESIGNS.values()]).round(10))
LOG_MIN = np.log(.005)
H = 1e-4
GROUPS = 8


def coordinates(A,k):
    return np.array([A/2,1-np.log(k)/LOG_MIN])


def parameters(q):
    return np.array([2*q[0],np.exp(LOG_MIN*(1-q[1]))])


def generate(truth,cell,replica):
    """Couple accurate OU paths and observations at shared times, independent episodes."""
    A,k = truth
    episodes = []
    for ep in range(3):
        p = cp_pilot.rng(2202,1,cell,3*replica+ep,0)
        o = cp_pilot.rng(2202,1,cell,3*replica+ep,1)
        x = np.empty(len(UNION))
        x[0] = A
        for i, dt in enumerate(np.diff(UNION), 1):
            decay,var = model.transition(k,dt,model.SIGMA)
            x[i] = decay*x[i-1]+np.sqrt(var)*p.normal()
        y = o.random(len(x)) < expit(model.B[0]-x)
        rt = model.M[0]+model.GAMMA*x+model.RTSD*o.normal(size=len(x))
        rt[~y] = np.nan
        episodes.append((y,rt))
    designs = {}
    for name,(n,t) in DESIGNS.items():
        ids = np.searchsorted(UNION,t.round(10))
        if not np.allclose(UNION[ids],t,atol=1e-10,rtol=0):
            raise RuntimeError("unmatched scheduled times")
        designs[name] = [(t,y[ids],rt[ids]) for y,rt in episodes[:n]]
    return designs


def likelihood(episodes,b,m,q,nodes=81,radius=1.25):
    """Same residual OU quadrature as nominal source, for fixed uniform episode schedules."""
    A,k = parameters(q)
    result = 0.
    grid = np.linspace(-radius,radius,nodes)
    w = np.ones(nodes)
    w[[0,-1]] = .5
    # All episodes in a design share their interval and time grid.
    t = episodes[0][0]
    dt = t[1]-t[0]
    if not np.allclose(np.diff(t),dt,rtol=1e-9,atol=1e-10):
        raise ValueError("nonuniform schedule")
    decay,var = model.transition(k,dt,model.SIGMA)
    def density(x):
        lograw = -.5*(grid[None,:]-decay*np.asarray(x)[:,None])**2/var
        raw = np.exp(lograw-lograw.max(axis=1,keepdims=True))*w
        return raw/raw.sum(axis=1,keepdims=True)
    matrix = density(grid)
    initial = density([0.])[0]
    mean = A*np.exp(-k*t)
    for times,y,rt in episodes:
        if not np.array_equal(times,t):
            raise ValueError("mixed schedules")
        def emission(i,x):
            p = expit(b-x)
            if not y[i]:
                return 1-p
            return p*np.exp(-.5*((rt[i]-m-model.GAMMA*x)/model.RTSD)**2)/(np.sqrt(2*np.pi)*model.RTSD)
        ll = np.log(emission(0,mean[0]))
        weight = initial.copy()
        for i in range(1,len(t)):
            weight *= emission(i,mean[i]+grid)
            norm = weight.sum()
            if norm<=0 or not np.isfinite(norm):
                raise FloatingPointError("invalid likelihood")
            ll += np.log(norm)
            if i+1<len(t):
                weight = weight @ matrix
                weight /= norm
        result += ll
    return float(result)


def score(loss,q,h):
    if np.any(q-h<=0) or np.any(q+h>=1):
        raise ValueError("central difference requires interior")
    return np.array([(loss(q+e)-loss(q-e))/(2*h) for e in np.eye(2)*h])


def diagnostic(observations,b,m,truth):
    q = coordinates(*truth)
    loss = lambda q,n=81,r=1.25: likelihood(observations,b,m,q,n,r)
    scores = [score(lambda p:loss(p,n,r),q,h)
              for n,r,h in ((81,1.25,H),(81,1.25,H/2),(161,1.25,H/2),(225,1.75,H/2))]
    relative = lambda a,b: float(np.linalg.norm(a-b)/(1+np.linalg.norm(b)))
    gaps = [relative(a,b) for a,b in zip(scores,scores[1:])]
    values = [loss(q,n,r) for n,r in ((81,1.25),(161,1.25),(225,1.75))]
    ll_gap = max(abs(a-b)/33 for a,b in zip(values,values[1:]))
    return dict(score=scores[-1].tolist(),gaps=gaps,ll_gap_per_observation=float(ll_gap),
                qualified=max(gaps)<.001 and ll_gap<.001)


def estimate(observations,b,m):
    loss = lambda q: -likelihood(observations,b,m,q)
    fits = [minimize(loss,coordinates(*s),method="L-BFGS-B",bounds=[(0.,1.)]*2,
                     jac="3-point",options=dict(ftol=1e-11,gtol=1e-5,maxiter=150))
            for s in ((.4,.1),(1.2,.04),(.8,.5))]
    valid = [f for f in fits if f.success and np.isfinite(f.fun)]
    if not valid:
        return None
    fit = min(valid,key=lambda x:x.fun)
    q = fit.x
    values = [fit.fun,-likelihood(observations,b,m,q,161),-likelihood(observations,b,m,q,225,1.75)]
    gap = max(abs(a-b)/33 for a,b in zip(values,values[1:]))
    if gap>=.001:
        return None
    return dict(estimate=parameters(q).tolist(),boundary=bool(np.min(np.minimum(q,1-q))<.005),
                success_starts=len(valid),gap=float(gap))


def summarize(rows,truth):
    result = {}
    for kind in ("oracle","plugin"):
        qualified = [r[kind] for r in rows if r[kind] is not None and r[kind]["qualified"]]
        result[kind] = dict(n=len(rows),qualified=len(qualified))
        if qualified:
            scores = np.array([r["score"] for r in qualified])
            opg = scores.T@scores/len(scores)
            eig = np.linalg.eigvalsh(opg)
            result[kind].update(mean_score=scores.mean(0).tolist(),opg=opg.tolist(),
                                eigenvalues=eig.tolist(),condition=float(eig[-1]/eig[0]) if eig[0]>1e-12 else None,
                                max_score_gaps=np.max([r["gaps"] for r in qualified],axis=0).tolist(),
                                max_ll_gap=max(r["ll_gap_per_observation"] for r in qualified))
    fits = [r["fit"] for r in rows if r["fit"] is not None]
    result["estimate"] = dict(n=len(rows),successful=len(fits),boundary=sum(f["boundary"] for f in fits),
                              rmse=np.sqrt(np.mean((np.array([f["estimate"] for f in fits])-truth)**2,axis=0)).tolist() if fits else None)
    return result


def run(groups=GROUPS):
    rows = []
    summaries = []
    for i,truth in enumerate(TRUTHS):
        for replica in range(groups):
            b,m = fresh_calibration(model,2,450+i,replica)
            obs = generate(truth,450+i,replica)
            for name,episodes in obs.items():
                findings = {}
                for kind,bc,mc in (("oracle",model.B[0],model.M[0]),("plugin",b,m)):
                    try:
                        findings[kind] = diagnostic(episodes,bc,mc,truth)
                    except (FloatingPointError,ValueError) as err:
                        findings[kind] = None
                        findings[kind+"_error"] = str(err)
                try:
                    findings["fit"] = estimate(episodes,b,m)
                except (FloatingPointError,ValueError) as err:
                    findings["fit"] = None
                    findings["fit_error"] = str(err)
                rows.append(dict(cell=i,replica=replica,design=name,calibration=[b,m],**findings))
        summaries.append({name:summarize([r for r in rows if r["cell"]==i and r["design"]==name],truth)
                          for name in DESIGNS})
    return dict(groups_per_truth=groups,truths=TRUTHS,designs={k:[n,t.tolist()] for k,(n,t) in DESIGNS.items()},
                coordinates="A/2, 1-log(k)/log(.005)",h=H,calibration="100 synthetic trials on target rule, shared per group",
                roots=dict(development=2202,calibration=1101),cells="generator 450+i; calibration fresh_calibration(model,2,450+i,replica)",
                stage="PARTIAL_T03",primary="NOT_RUN",base_sha=BASE_SHA,summary=summaries,rows=rows,
                limitations=["Empirical observed-data oracle score outer product at eight independent groups per truth; conditional on known scale and diffusion. Not path-space FIM or structural identifiability.",
                             "Plug-in score second moment is descriptive under calibration error, not Fisher information at fixed true observation parameters.",
                             "All designs share a calibration and exact OU/observation draws at overlapping times within the same independent episode; budgets are 33 scheduled records, not equal realized RT counts.",
                             "No calibrated profile intervals or final seeds. Estimates are exploratory; failures retained, RMSE only among successful fits."])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError("use new result path")
    paths = [Path(__file__),Path(model.__file__),Path(cp_pilot.__file__),Path(__file__).with_name("recovery_sensitivity.py")]
    hashes = lambda:{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    before = hashes()
    start = time.perf_counter()
    data = run()
    if before!=hashes():
        raise RuntimeError("source changed")
    data.update(source_sha256=before,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                elapsed_seconds=time.perf_counter()-start)
    args.output.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
