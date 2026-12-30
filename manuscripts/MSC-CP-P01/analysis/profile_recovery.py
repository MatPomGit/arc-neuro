"""E1.2.5 continuous nuisance-optimized profiles; exploratory pilot only."""
import argparse
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import minimize, minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from cp_pilot import load, rng
import cp_pilot
from recovery_sensitivity import synthetic, fresh_calibration
import recovery_sensitivity

BASE_SHA = "83bf324a0c7e51694265fd87532c9d9cc7e7e855"
BOUNDS = ((0., 2.), (np.log(.005), 0.))
KNOTS = (np.linspace(0, 2, 9), np.linspace(np.log(.005), 0, 9))
TRUTHS = ((.3, .05), (1.2, .30))
REPLICAS = 4
# Nominal likelihood ratio reference, not a calibrated interval.
LR = 3.841458820694124
TOL = 1.e-3


def optimum_1d(loss, bounds):
    """Refine sampled local minima over continuous nuisance coordinates."""
    knots = np.linspace(*bounds, 7)
    values = np.array([loss(x) for x in knots])
    if not np.isfinite(values).all():
        raise FloatingPointError("nonfinite profile")
    candidates = [(float(f), float(x)) for x, f in zip(knots, values)]
    for j in range(len(knots)):
        if (j == 0 or values[j] <= values[j-1]) and (j == len(knots)-1 or values[j] <= values[j+1]):
            lo, hi = knots[max(j-1, 0)], knots[min(j+1, len(knots)-1)]
            fit = minimize_scalar(loss, method="bounded", bounds=(lo, hi), options={"xatol": 1.e-6})
            if not fit.success or not np.isfinite(fit.fun):
                raise FloatingPointError("profile nuisance optimization failed")
            candidates.append((float(fit.fun), float(fit.x)))
    return min(candidates)


def profile(loss, index, fixed):
    nuisance = 1-index
    def objective(x):
        point = np.zeros(2)
        point[index], point[nuisance] = fixed, x
        return loss(point)
    value, arg = optimum_1d(objective, BOUNDS[nuisance])
    point = np.zeros(2)
    point[index], point[nuisance] = fixed, arg
    return value, point


def profile_fit(model, observations, b, m, truth):
    def loss(q, nodes=81):
        return -sum(model.free_loglik(obs, b, m, q[0], np.exp(q[1]), nodes)
                    for obs in observations)
    starts = [(0.4, np.log(.1)), (1.2, np.log(.04)), (.8, np.log(.5))]
    fits = [minimize(loss, start, bounds=BOUNDS, method="L-BFGS-B", jac="3-point",
                     options={"ftol": 1.e-11, "gtol": 1.e-5}) for start in starts]
    good = [f for f in fits if f.success and np.isfinite(f.fun)]
    if not good:
        raise FloatingPointError("joint optimization failed")
    best = min(good, key=lambda fit: fit.fun)
    qtruth = [truth[0], np.log(truth[1])]
    profiles = []
    error = abs(loss(best.x, 161)-best.fun)
    for index in (0, 1):
        knots = np.unique(np.r_[KNOTS[index], qtruth[index], best.x[index]])
        rows = []
        for fixed in knots:
            value, point = profile(loss, index, fixed)
            error = max(error, abs(loss(point, 161)-value))
            if value < best.fun-TOL:
                raise FloatingPointError("profile found better joint optimum")
            rows.append({"fixed": float(fixed if index == 0 else np.exp(fixed)),
                         "nuisance": float(np.exp(point[1]) if index == 0 else point[0]),
                         "lr": float(max(0., 2*(value-best.fun)))})
        profiles.append({"parameter": ("A", "k")[index], "points": rows,
                         "boundary_support": [bool(rows[0]["lr"] <= LR), bool(rows[-1]["lr"] <= LR)],
                         "truth_lr": min(row["lr"] for row in rows
                                         if np.isclose(row["fixed"], truth[index], rtol=0, atol=1e-12))})
    error /= sum(len(obs[0]) for obs in observations)
    if error >= TOL:
        raise FloatingPointError("quadrature disagreement")
    return {"mle": [float(best.x[0]), float(np.exp(best.x[1]))], "profiles": profiles,
            "converged_starts": len(good), "quadrature_delta_per_observation": float(error)}


def run():
    model = load(1)
    rows = []
    for cell, truth in enumerate(TRUTHS):
        for i in range(REPLICAS):
            # New pilot-only cell range; each group shares its own calibration.
            b,m = fresh_calibration(model, 1, 200+cell, i)
            group = [synthetic(model, 200+cell, 3303, 10*i+j, truth) for j in range(3)]
            for count in (1, 3):
                row = {"cell": cell, "replica": i, "truth": list(truth), "episodes": count}
                try:
                    row["fit"] = profile_fit(model, group[:count], b, m, truth)
                except (ValueError, FloatingPointError) as err:
                    row.update(fit=None, error=str(err))
                rows.append(row)
    control = synthetic(model, 210, 2202, 0, TRUTHS[0])
    zero = {str(sigma): [model.free_loglik(control, model.B[0], model.M[0], 0., k, sigma=sigma)
                         for k in (.005,.05,.3,1.)] for sigma in (0.,model.SIGMA)}
    summary = {}
    for count in (1,3):
        selected = [r for r in rows if r["episodes"] == count]
        valid = [r for r in selected if r["fit"] is not None]
        summary[str(count)] = {
            "n": len(selected), "failures": len(selected)-len(valid),
            "boundary_support_count": [sum(any(r["fit"]["profiles"][i]["boundary_support"])
                                            for r in valid) for i in (0,1)],
            "truth_within_nominal_reference_count": [sum(r["fit"]["profiles"][i]["truth_lr"]<=LR
                                                         for r in valid) for i in (0,1)],
            "max_quadrature_delta": max((r["fit"]["quadrature_delta_per_observation"] for r in valid), default=None)}
    return {"stage":"PARTIAL_T03", "profile_reference_lr":LR, "summary":summary,
            "null_controls":zero, "rows":rows,
            "limits":["Finite fixed-coordinate grid; nuisance parameters optimized continuously within declared bounds.",
                      "No guarantee of global optimum; pilot uses local-bracket refinement and joint multistarts.",
                      "Nominal chi-square reference is descriptive, not coverage calibration.",
                      "Known observation scale and diffusion; single versus nested three episodes share calibration.",
                      "No final seed or primary endpoint changes."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    paths = [Path(__file__), Path(cp_pilot.__file__), Path(recovery_sensitivity.__file__), Path(load(1).__file__)]
    source = lambda: {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    hashes = source()
    t = time.perf_counter()
    report = run()
    if hashes != source():
        raise RuntimeError("sources changed")
    report.update(base_sha=BASE_SHA, source_sha256=hashes, python=platform.python_version(),
                  numpy=np.__version__, scipy=scipy.__version__, elapsed_seconds=time.perf_counter()-t)
    with args.output.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2, allow_nan=False)
        file.write("\n")


if __name__ == "__main__":
    main()

