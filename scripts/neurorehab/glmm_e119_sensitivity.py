"""Stress-test the E1.18 decision rule at fixed N and fixed critical values.

No participant data. The baseline source and author-reported calibration are
adjacent files. Each scenario has an independent null and alternative sample.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

import argparse
import hashlib
import json
import sqlite3
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import scipy
import statsmodels
from scipy.special import expit
from scipy.sparse import csr_matrix, hstack
from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
from glmm_e118 import PROJECTS, interval

# beta, participant SD, item SD, total trials/person, trial loss, AGN failures
SCENARIOS = {
    "reference": (.4, .7, .4, 20, 0., .03),
    "effect_030": (.3, .7, .4, 20, 0., .03),
    "effect_020": (.2, .7, .4, 20, 0., .03),
    "person_sd_110": (.4, 1.1, .4, 20, 0., .03),
    "item_sd_080": (.4, .7, .8, 20, 0., .03),
    "trials_12": (.4, .7, .4, 12, 0., .03),
    "trials_40": (.4, .7, .4, 40, 0., .03),
    "loss_015": (.4, .7, .4, 20, .15, .03),
    "agn_failure_010": (.4, .7, .4, 20, 0., .10),
    "joint_adverse": (.3, 1.1, .8, 12, .15, .10),
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def replicate(task):
    project, n, scenario, phase, b, seed = task
    beta, person_sd, item_sd, trials, loss, agn_fail = SCENARIOS[scenario]
    try:
        # Fixed scenario ordering defines stable independent streams.
        rng = np.random.default_rng(np.random.SeedSequence(
            [seed, PROJECTS.index(project), n, list(SCENARIOS).index(scenario), phase, b]))
        person, item = np.indices((n, trials)).reshape(2, -1)
        period = (item >= trials // 2).astype(int)
        arm = (person + period) % 2
        side = item % 2
        baseline = rng.normal(size=trials)[item]
        stroke = project == "MSC-STROKE-P02"
        eta = (-.3 + .2 * period + .25 * baseline
               + rng.normal(0, person_sd, n)[person]
               + rng.normal(0, item_sd, trials)[item])
        effect = beta if phase == 1 else 0.
        eta += (-.6 * side + effect * arm * side) if stroke else effect * arm
        y = rng.binomial(1, expit(eta))
        if project == "MSC-AGN-P01":
            y[rng.random(len(y)) < agn_fail] = 0
        # MCAR loss is separate from observable interface failure.
        keep = rng.random(len(y)) >= loss if loss else np.ones(len(y), dtype=bool)
        X = np.column_stack([np.ones(len(y)), arm, period, baseline]
                            + ([1-side, arm*(1-side)] if stroke else []))[keep]
        person, item, y = person[keep], item[keep], y[keep]
        if len(y) == 0 or np.linalg.matrix_rank(X) < X.shape[1]:
            raise ValueError("empty or rank-deficient design")
        rows = np.arange(len(y))
        Z = hstack([csr_matrix((np.ones(len(y)), (rows, person)), shape=(len(y), n)),
                    csr_matrix((np.ones(len(y)), (rows, item)), shape=(len(y), trials))],
                   format="csr")
        model = BinomialBayesMixedGLM(y, X, Z, np.repeat([0, 1], [n, trials]))
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            fit = model.fit_vb(minim_opts={"maxiter": 500})
        est, sd = float(fit.fe_mean[1]), float(fit.fe_sd[1])
        if not (fit.optim_retvals.success and np.isfinite(est)
                and np.isfinite(sd) and sd > 0):
            raise ValueError("nonconvergence/nonfinite")
        return b, est, est / sd, None
    except Exception as exc:
        return b, None, None, repr(exc)


def summarize(rows, threshold, B, null):
    errors = sum(r[2] is not None for r in rows)
    valid = [r for r in rows if r[2] is None]
    k = sum(abs(r[1]) > threshold for r in valid)
    # Worst-case failures for each objective. Report error count separately.
    bounded_k = k + errors if null else k
    return {"B": B, "failures": errors, "rejects_valid": k,
            "rate": bounded_k/B, "ci": interval(bounded_k, B),
            "mean_est": float(np.mean([r[0] for r in valid])) if valid else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--calibration", type=Path,
                        default=Path(__file__).with_name("calibration_e118.json"))
    parser.add_argument("--replications", type=int, default=10000)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--projects", nargs="+", choices=PROJECTS, default=list(PROJECTS))
    parser.add_argument("--scenarios", nargs="+", choices=SCENARIOS, default=list(SCENARIOS))
    parser.add_argument("--seed", type=int, default=20261219)
    parser.add_argument("--db", type=Path, default=Path("sensitivity_e119.sqlite"))
    parser.add_argument("--out", type=Path, default=Path("sensitivity_e119.json"))
    args = parser.parse_args()
    if args.replications < 2 or args.workers < 1:
        parser.error("replications >= 2 and workers >= 1 required")
    calibration = json.loads(args.calibration.read_text())
    source_hash = digest(Path(__file__).with_name("glmm_e118.py"))
    if source_hash != calibration["config"]["code"]:
        parser.error("baseline source SHA-256 does not match calibration")
    if args.seed == calibration["config"]["seed"] or args.seed < 0:
        parser.error("use an independent nonnegative seed")
    selected = {r["project"]: r for r in calibration["results"] if r["qualified"]}
    if any(p not in selected for p in args.projects):
        parser.error("qualified calibration row missing")
    config = {"code": digest(__file__), "baseline_code": source_hash,
              "calibration": digest(args.calibration), "seed": args.seed,
              "numpy": np.__version__, "scipy": scipy.__version__,
              "statsmodels": statsmodels.__version__}
    key = json.dumps(config, sort_keys=True)
    results = []
    with sqlite3.connect(args.db) as db, ProcessPoolExecutor(max_workers=args.workers) as pool:
        db.execute("""CREATE TABLE IF NOT EXISTS fits
                   (config TEXT, project TEXT, scenario TEXT, phase INTEGER, b INTEGER,
                    est REAL, z REAL, error TEXT,
                    PRIMARY KEY(config,project,scenario,phase,b))""")
        db.commit()
        for project in args.projects:
            n, threshold = selected[project]["n"], selected[project]["threshold"]
            for scenario in args.scenarios:
                if scenario == "agn_failure_010" and project != "MSC-AGN-P01":
                    continue
                row = {"project": project, "n": n, "scenario": scenario,
                       "parameters": dict(zip(("beta", "person_sd", "item_sd", "trials",
                                               "mcar_trial_loss", "agn_failure"), SCENARIOS[scenario])),
                       "threshold": threshold}
                for phase, name in enumerate(("alpha", "power")):
                    prefix = (key, project, scenario, phase)
                    done = {r[0] for r in db.execute(
                        "SELECT b FROM fits WHERE config=? AND project=? AND scenario=? AND phase=?", prefix)}
                    tasks = ((project, n, scenario, phase, b, args.seed)
                             for b in range(args.replications) if b not in done)
                    for fit in pool.map(replicate, tasks, chunksize=4):
                        db.execute("INSERT INTO fits VALUES (?,?,?,?,?,?,?,?)", (*prefix, *fit))
                        db.commit()
                    fits = db.execute(
                        """SELECT est,z,error FROM fits WHERE config=? AND project=?
                           AND scenario=? AND phase=? AND b<? ORDER BY b""",
                        (*prefix, args.replications)).fetchall()
                    if len(fits) != args.replications:
                        raise RuntimeError("incomplete checkpoint")
                    row[name] = summarize(fits, threshold, args.replications, phase == 0)
                a, p = row["alpha"], row["power"]
                row["qualified"] = (args.replications >= 10000
                    and a["failures"] == p["failures"] == 0
                    and a["ci"][0] >= .04 and a["ci"][1] <= .06 and p["ci"][0] >= .8)
                results.append(row)
                temp = args.out.with_suffix(args.out.suffix + ".tmp")
                temp.write_text(json.dumps({"config": config, "results": results}, indent=2)+"\n")
                temp.replace(args.out)
                print(project, scenario, n, a["rate"], p["rate"], flush=True)


if __name__ == "__main__":
    main()
