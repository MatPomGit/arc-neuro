"""Read-only checkpoint audit and diagnostic replay; never replaces E1.21 fits."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import platform
import sqlite3

import glmm_e121_optimize as opt

model = opt.model
np = opt.np


class NoNewFits:
    def map(self, fn, tasks, chunksize=4):
        if next(iter(tasks), None) is not None:
            raise ValueError("Incomplete checkpoint for published design")
        return iter(())


def compare(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(compare(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(compare(x, y) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, (float, int)):
        return math.isclose(a, b, rel_tol=1e-10, abs_tol=1e-12)
    return a == b


def audit(db_path, source):
    reported = json.loads(source.read_text(encoding="utf-8"))
    config = reported["checkpoint_config"]
    if (model.digest(Path(opt.__file__).with_name("glmm_e119_sensitivity.py"))
            != config["generator"] or model.digest(Path(opt.__file__).with_name("glmm_e118.py"))
            != config["baseline"]):
        raise ValueError("Generator SHA mismatch")
    key = json.dumps(config, sort_keys=True)
    with sqlite3.connect(db_path.resolve().as_uri() + "?mode=ro", uri=True) as db:
        integrity = db.execute("PRAGMA quick_check").fetchall()
        if integrity != [("ok",)]:
            raise ValueError("SQLite integrity check failed")
        if db.execute("SELECT COUNT(DISTINCT config) FROM fits").fetchone()[0] != 1:
            raise ValueError("Expected one checkpoint configuration")
        groups = [dict(zip(("project", "n", "trials", "stage", "rows", "errors"), r))
                  for r in db.execute(
                      "SELECT project,n,trials,stage,COUNT(*),SUM(error IS NOT NULL) "
                      "FROM fits WHERE config=? GROUP BY project,n,trials,stage "
                      "ORDER BY project,stage,n,trials", (key,))]
        failures = [dict(zip(("project","n","trials","loss","beta","stage","phase","b","error"),r))
                    for r in db.execute(
                        "SELECT project,n,trials,loss,beta,stage,phase,b,error FROM fits "
                        "WHERE config=? AND error IS NOT NULL "
                        "ORDER BY project,n,trials,stage,phase,loss,beta,b", (key,))]
        verified = 0
        for project, data in reported["projects"].items():
            for section, stage in (("screen", 0), ("validation", 1)):
                for expected in data[section]:
                    actual = opt.assess(db, NoNewFits(), key, project, expected["n"],
                                        expected["trials"], stage, expected["B"], config["seed"])
                    if not compare(actual, expected):
                        raise ValueError(f"Report mismatch: {project} {stage} "
                                         f"{expected['n']} {expected['trials']}")
                    verified += 1
            if data["complete"]:
                for effect in opt.EFFECTS:
                    if not compare(opt.frontier(data["validation"],effect),
                                   data["frontiers"][str(effect)]):
                        raise ValueError(f"Frontier mismatch: {project} {effect}")
    return {"checkpoint_sha256": model.digest(db_path),
            "checkpoint_config": config, "report_sha256": model.digest(source),
            "integrity": "ok", "verified_designs": verified,
            "rows": sum(r["rows"] for r in groups),
            "groups": groups, "failures": failures}


def replay_one(task):
    failure, seed = task
    p, n, t, loss, beta, stage, phase, b = (
        failure[k] for k in ("project","n","trials","loss","beta","stage","phase","b"))
    data = {}
    original = model.BinomialBayesMixedGLM.fit_vb
    for method in ("BFGS", "L-BFGS-B"):
        captured = {}
        def instrument(self, *args, **kwargs):
            size = self.k_fep + self.k_vcp + self.k_vc
            kwargs.update(mean=np.zeros(size), sd=np.full(size, np.exp(-0.5)),
                          fit_method=method, minim_opts={"maxiter": 500})
            fit = original(self, *args, **kwargs)
            ret = fit.optim_retvals
            grad = np.asarray(ret.jac)
            captured.update(success=bool(ret.success), status=int(ret.status),
                            message=str(ret.message), iterations=int(ret.nit),
                            gradient_max=float(np.max(np.abs(grad))),
                            estimate=float(fit.fe_mean[1]), sd=float(fit.fe_sd[1]))
            return fit
        model.BinomialBayesMixedGLM.fit_vb = instrument
        try:
            result = opt.fit((p,n,t,loss,beta,stage,phase,b,seed))
            captured["accepted_by_original_gate"] = result[-1] is None
            captured["error"] = result[-1]
        finally:
            model.BinomialBayesMixedGLM.fit_vb = original
        # JSON must remain valid even if the diagnostic returns nonfinite numbers.
        data[method] = {k: (None if isinstance(v,float) and not math.isfinite(v) else v)
                        for k,v in captured.items()}
    return {"failure": failure, "methods": data}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    if args.out.resolve() in (args.db.resolve(), args.report.resolve()):
        parser.error("output must not overwrite an input")
    evidence = audit(args.db, args.report)
    evidence["runtime"] = {"python": platform.python_version(),
                           "platform": platform.system(),
                           "numpy": np.__version__, "scipy": model.scipy.__version__,
                           "statsmodels": model.statsmodels.__version__,
                           "optimizer_source": model.digest(opt.__file__)}
    if args.replay:
        tasks = [(f,evidence["checkpoint_config"]["seed"]) for f in evidence["failures"]]
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            evidence["diagnostic_replays"] = list(pool.map(replay_one,tasks,chunksize=1))
    args.out.write_text(json.dumps(evidence,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(f"Verified {evidence['verified_designs']} designs, {evidence['rows']} checkpoint rows, "
          f"{len(evidence['failures'])} recorded failures")


if __name__ == "__main__":
    main()
