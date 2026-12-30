"""E1.2.3 finite-grid recovery diagnostic, not final inference."""
import argparse
import hashlib
import json
import math
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.stats import chi2

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from cp_pilot import load, rng
import cp_pilot

BASE_SHA = "7a9ab72d3297b2123f4af060eb42e1aa8576d912"
ALPHA = .05
AMPLITUDE_GRID = np.array([0., .2, .4, .6, .8, 1., 1.4, 2.])
RATE_GRID = np.sort(np.r_[.005, .02, .05, np.log(2)/8, np.log(4)/8, .3, .6, 1.])
GRID = np.array([(a, k) for a in AMPLITUDE_GRID for k in RATE_GRID])
SCENARIOS = ("one_plugin", "one_oracle", "three_plugin")
# Distinct namespaces from recovery_diagnostics offset 60000 and qualification.
OFFSET = 80000


def cutoff(scores, alpha=ALPHA):
    """Finite-sample rank cutoff; fail if too few independent development groups."""
    scores = np.asarray(scores, dtype=float)
    rank = math.ceil((len(scores)+1)*(1-alpha))
    if rank > len(scores) or rank < 1 or not np.isfinite(scores).all():
        raise ValueError("insufficient valid development scores for requested rank")
    return float(np.sort(scores)[rank-1])


def grid_likelihood(model, obs, b, m):
    return np.array([model.free_loglik(obs,b,m,a,k,81) for a,k in GRID])


def row_diagnostic(model, likelihood, truth, observations, b, m):
    best = int(np.argmax(likelihood))
    # Truth is exactly one of the proposed prototype grid points.
    idx = np.flatnonzero(np.isclose(GRID,truth,rtol=0,atol=1e-14).all(axis=1))
    if len(idx) != 1 or not np.isfinite(likelihood).all():
        raise ValueError("invalid finite-grid recovery likelihood")
    j = int(idx[0])
    delta = 2*(likelihood[best]-likelihood)
    # Verify both truth and fitted grid point at finer quadrature, not just the truth.
    fine = [sum(model.free_loglik(o,b,m,*GRID[i],161) for o in observations)
            for i in (j,best)]
    error = max(abs(fine[0]-likelihood[j]),abs(fine[1]-likelihood[best])) / (len(model.TIMES)*len(observations))
    estimate = GRID[best]
    boundary = bool(estimate[0] in AMPLITUDE_GRID[[0,-1]] or
                    estimate[1] in RATE_GRID[[0,-1]])
    return dict(estimate=estimate.tolist(),boundary=boundary,truth_lr=float(delta[j]),
                grid_lr=delta.tolist(),quadrature_error_per_observation=float(error))


def summarize(rows, threshold, nominal):
    good = [row for row in rows if row["fit"] is not None]
    error = np.array([np.array(row["fit"]["estimate"])-row["truth"] for row in good])
    covered = []
    sizes = []
    widths = []
    for row in good:
        fit = row["fit"]
        support = GRID[np.asarray(fit["grid_lr"]) <= threshold]
        covered.append(fit["truth_lr"]<=threshold)
        sizes.append(len(support))
        widths.append(np.ptp(support,axis=0))
    return dict(n=len(rows),successful=len(good),failures=len(rows)-len(good),
                boundary=sum(row["fit"]["boundary"] for row in good),
                rmse=np.sqrt(np.mean(error**2,axis=0)).tolist() if good else None,
                bias=error.mean(axis=0).tolist() if good else None,
                nominal_joint_covered=sum(row["fit"]["truth_lr"]<=nominal for row in good),
                calibrated_joint_covered=int(sum(covered)),
                average_set_size=float(np.mean(sizes)) if good else None,
                average_projected_width=np.mean(widths,axis=0).tolist() if good else None,
                max_quadrature_error_per_observation=max((r["fit"]["quadrature_error_per_observation"] for r in good),default=None))


def compact(rows, threshold, nominal):
    """Retain every group, its truth LR, set size/width, and point diagnostics."""
    for row in rows:
        fit=row["fit"]
        if fit is None:
            continue
        support=GRID[np.asarray(fit.pop("grid_lr"))<=threshold]
        fit.update(calibrated_set_size=len(support),
                   calibrated_projected_width=np.ptp(support,axis=0).tolist(),
                   calibrated_joint_covered=bool(fit["truth_lr"]<=threshold),
                   nominal_joint_covered=bool(fit["truth_lr"]<=nominal))
    return rows


def run(n=20):
    if n != 20:
        raise ValueError("fixed technical diagnostic: 20 groups per prototype per split")
    model = load(1)
    b, m = model.calibration(rng)
    batches = {}
    for split,root in (("development",2202),("pilot",3303)):
        rows = {name:[] for name in SCENARIOS}
        for label,a in enumerate(model.AMPLITUDES):
            truth = [a,float(np.log(a/.2)/model.T)]
            for group in range(n):
                replicas = [OFFSET+3*group+j for j in range(3)]
                observations = [model.episode(label,root,i,rng) for i in replicas]
                # All three scenarios share first episode; pooled scenario has two additional
                # conditionally independent episodes with the same known generator parameters.
                try:
                    scores = [grid_likelihood(model,o,b[0],m[0]) for o in observations]
                    oracle = grid_likelihood(model,observations[0],model.B[0],model.M[0])
                    each = (("one_plugin",scores[0],observations[:1],b[0],m[0]),
                            ("one_oracle",oracle,observations[:1],model.B[0],model.M[0]),
                            ("three_plugin",sum(scores),observations,b[0],m[0]))
                    for name,ll,obs,b0,m0 in each:
                        fit = row_diagnostic(model,ll,truth,obs,b0,m0)
                        rows[name].append(dict(label=label,replica_indices=replicas[:len(obs)],
                                               truth=truth,fit=fit))
                except (FloatingPointError,ValueError) as exc:
                    # Fail closed: no partial group is used in the diagnostic.
                    raise RuntimeError(f"unqualified group {split}/{label}/{group}") from exc
        batches[split] = rows
    nominal=float(chi2.ppf(1-ALPHA,df=2))
    results={}
    for name in SCENARIOS:
        dev=batches["development"][name]
        eval_rows=batches["pilot"][name]
        by_label=[cutoff([p["fit"]["truth_lr"] for p in dev if p["label"]==j]) for j in range(2)]
        threshold=max(by_label)
        results[name]=dict(development_cutoffs_by_prototype=by_label,calibrated_cutoff=threshold,
                           pilot=summarize(eval_rows,threshold,nominal),
                           pilot_by_prototype=[summarize([p for p in eval_rows if p["label"]==j],threshold,nominal) for j in range(2)],
                           development_rows=compact(dev,threshold,nominal),
                           pilot_rows=compact(eval_rows,threshold,nominal))
    return dict(configuration=dict(groups_per_prototype_per_split=n,root_development=2202,root_pilot=3303,
                                  calibration_root=1101,replica_offset=OFFSET,amplitude_grid=AMPLITUDE_GRID.tolist(),
                                  rate_grid=RATE_GRID.tolist(),grid_points=GRID.tolist(),
                                  quadrature_nodes=81,fine_nodes=161,alpha=ALPHA,nominal_chi2_cutoff=nominal,
                                  calibration_b=float(b[0]),calibration_m=float(m[0]),
                                  true_b=float(model.B[0]),true_m=float(model.M[0])),
                scenarios=results,limitations=[
                    "Finite-grid estimates and joint support, not continuous-grid confidence intervals.",
                    "Calibrated cutoff is the maximum of the two per-prototype development rank cutoffs; conditional on the fixed calibration only, not qualified for general A/k or clinical inference.",
                    "Oracle nuisance parameters are diagnostic only. Three-episode scenario changes the data volume, not the primary single-episode classification estimand.",
                    "Only 20 pilot groups per prototype; coverage resolution 5 percentage points per prototype. No independent full-precision replay or off-family qualification."])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    digest=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    model_path=Path(__file__).with_name("simulate.py")
    provenance=dict(base_sha=BASE_SHA,source_sha256=digest(model_path),script_sha256=digest(__file__),
                    rng_sha256=digest(cp_pilot.__file__),python=platform.python_version(),
                    numpy=np.__version__,scipy=scipy.__version__)
    start=time.monotonic(); cpu=time.process_time()
    result=run()
    result.update(provenance=provenance,state="PARTIAL_T03",elapsed_seconds=time.monotonic()-start,
                  cpu_seconds=time.process_time()-cpu)
    # Output exclusive creation protects historical artifacts.
    with args.output.open("x",encoding="utf-8") as handle:
        json.dump(result,handle,separators=(",",":"),allow_nan=False)
        handle.write("\n")


if __name__=="__main__":
    main()
