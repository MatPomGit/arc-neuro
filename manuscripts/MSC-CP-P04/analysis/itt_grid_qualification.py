"""E1.2.8: paired conditional-probability ITT grid; no classifier or final seeds."""
import argparse
import hashlib
import json
import math
import platform
import sys
import time
from itertools import product
from pathlib import Path

import numpy as np
import scipy

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from cp_pilot import load, rng
import cp_pilot

BASE_SHA = "d9a96baacc5dcbe81dc608228fea088037f69693"
N = 200
CELL_OFFSET = 4000
ROOTS = {"development": 2202, "pilot": 3303}
DEFAULTS = dict(length=40, omega=1., alpha=.08, phi=.02, eta_s=1.5, heterogeneity=0.)
RANGES = dict(length=(20,40,80), omega=(0,.5,1,2), alpha=(0,.04,.08,.16),
              tau=(0,.04,.08,.16), kappa=(0,.02,.04,.08), phi=(0,.02,.05),
              eta_s=(0,1.5,3), heterogeneity=(0,.5))


def scenarios(model):
    """One-factor cells, one shared tau×kappa surface, eta×omega per family."""
    for family,(tau,kappa) in model.FAMILIES.items():
        base = dict(DEFAULTS, tau=tau, kappa=kappa)
        yield family, "base", base
        for field,levels in RANGES.items():
            for value in levels:
                if value != base[field]:
                    yield family, field, dict(base, **{field:value})
        if family == "mixture":
            for t,k in product(RANGES["tau"], RANGES["kappa"]):
                if t != tau and k != kappa:
                    yield family, "tau_x_kappa", dict(base,tau=t,kappa=k)
        for eta,omega in product(RANGES["eta_s"],RANGES["omega"]):
            if eta != base["eta_s"] and omega != base["omega"]:
                yield family, "eta_s_x_omega", dict(base,eta_s=eta,omega=omega)


def summarize(d, structural_null=False):
    d=np.asarray(d)
    if d.shape != (N,) or not np.isfinite(d).all() or np.any(np.abs(d)>1):
        raise FloatingPointError("incomplete or invalid paired probability contrast")
    sd=float(d.std(ddof=1))
    if structural_null and np.any(d!=0):
        raise AssertionError("structural null violated")
    # Any zero variance outside an exact structural null is unqualified.
    candidate=max(1000,math.ceil((100*sd)**2)) if sd or structural_null else None
    if candidate is not None and candidate > 10000:
        candidate=None
    return dict(n=N, mean_pp=float(100*d.mean()), sd=sd, mcse_pp=100*sd/math.sqrt(N),
                candidate_R=candidate, candidate_mcse_pp=(100*sd/math.sqrt(candidate)
                if candidate is not None else None), structural_null=structural_null)


def run(model, historic):
    expected=list(scenarios(model))
    key=lambda f,p:(f, tuple(sorted(p.items())))
    previous={key(c["family"],c["params"]) for c in historic["cells"]}
    expected_keys={key(f,p) for f,_,p in expected}
    if not previous <= expected_keys or len(expected_keys)!=len(expected):
        raise ValueError("historical or planned grid mismatch")
    rows=[]
    for i,(family,scenario,params) in enumerate(expected):
        row=dict(family=family, scenario=scenario, params=params, cell=CELL_OFFSET+i,
                 historical=key(family,params) in previous, splits={})
        for split,root in ROOTS.items():
            try:
                exog=model.batch_exog(N,params["length"],root,row["cell"],rng)
                a=model.batch_rollout(family,"always",exog,**params)
                b=model.batch_rollout(family,"never",exog,**params)
                null=(family=="selection" or params["alpha"]==params["tau"]==params["kappa"]==0)
                if null and (not np.array_equal(a["state"],b["state"]) or
                             not np.array_equal(a["delayed_state"],b["delayed_state"])):
                    raise AssertionError("structural null state equality violated")
                row["splits"][split]=dict(immediate=summarize(a["p"]-b["p"],null),
                    delayed=summarize(a["delayed"]-b["delayed"],null))
            except (FloatingPointError,ValueError,AssertionError) as err:
                row["splits"][split]=dict(failure=str(err))
        rows.append(row)
    # Exact alias controls at shared input and shared parameters, not four labels.
    aliases=[]
    for i,(t,k) in enumerate(product(RANGES["tau"],RANGES["kappa"])):
        exog=model.batch_exog(N,40,2202,4500+i,rng)
        params=dict(DEFAULTS,tau=t,kappa=k)
        for policy in ("always","never"):
            base=model.batch_rollout("mixture",policy,exog,return_observed=True,**params)
            for family in ("transfer","substitution","lost_practice"):
                variant=model.batch_rollout(family,policy,exog,return_observed=True,**params)
                identical=all(np.array_equal(base[field],variant[field]) for field in base)
                aliases.append(dict(tau=t,kappa=k,policy=policy,family=family,identical=identical))
    failed=sum("failure" in v for r in rows for v in r["splits"].values())
    return dict(stage="PARTIAL_T03",primary="paired conditional success probability at immediate probe",
                cells=len(rows),historical_cells=len(previous),new_cells=len(expected)-len(previous),
                roots=ROOTS,n=N, rows=rows, failures=failed,
                aliases=aliases, alias_failures=sum(not a["identical"] for a in aliases),
                limitations=["Full declared one-factor and two interaction surfaces, not arbitrary factorial grid.",
                    "tau×kappa is a parameter surface for the common non-selection recurrence; no unique labels at aliases.",
                    "Selection ignores tau/kappa; alpha=tau=kappa=0 gives policy-independent decay. Both are structural nulls.",
                    "Candidate R conditional on sample SD and engineering precision; no protocol freeze.",
                    "Zero sample variance outside structural null not a qualified R.",
                    "No observed-data parameter recovery or clinical validation. No classification or final seeds."])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    model=load(4)
    historic=Path(__file__).resolve().parents[1]/"results"/"qualification.json"
    files=(Path(__file__),Path(model.__file__),Path(cp_pilot.__file__),historic)
    hashes=lambda:{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
    start=hashes()
    t=time.perf_counter()
    report=run(model,json.loads(historic.read_text()))
    if hashes()!=start:
        raise RuntimeError("source changed")
    report.update(base_sha=BASE_SHA,source_sha256=start,python=platform.python_version(),
                  numpy=np.__version__,scipy=scipy.__version__,elapsed_seconds=time.perf_counter()-t)
    with args.output.open("x",encoding="utf-8") as file:
        json.dump(report,file,indent=2,allow_nan=False)
        file.write("\n")
    if report["failures"] or report["alias_failures"]:
        raise SystemExit(1)


if __name__=="__main__":
    main()

