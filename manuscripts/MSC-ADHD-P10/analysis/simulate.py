"""Synthetic recovery generator and benchmark; no participant data."""
import argparse
import json
from pathlib import Path
import numpy as np
from recovery import (true_cif, kaplan_meier, aalen_johansen, ipcw_aj,
                      identification_bounds, bootstrap_ci)


def generate_episodes(n, cfg, scenario, rng):
    x = rng.binomial(1, cfg["p_x"], n)
    def clock(rates):
        rates = np.broadcast_to(np.asarray(rates, float), (n,))
        return np.divide(rng.exponential(size=n), rates,
                         out=np.full(n, np.inf), where=rates > 0)
    recovery = clock(np.asarray(cfg["recovery_rates"])[x])
    abandon = clock(scenario["abandonment_rate"])
    censor = clock(np.asarray(scenario["censor_rates"])[x])
    h = cfg["horizon"]
    latent = np.minimum(recovery, abandon)
    kind = np.where(recovery <= abandon, 1, 2)
    if scenario["observation"] == "interval_gap":
        # Scheduled inspections disclose terminal state, not latent time.
        step = cfg["observation_interval"]
        left, right = cfg["gap"]
        upper = np.ceil(latent/step)*step
        lower = upper-step
        gap = (latent > left) & (latent <= right)
        lower[gap], upper[gap] = left, right
        status = np.where((kind == 1) & (upper <= h), 1,
                          np.where((lower >= h) | (kind == 2), 0, -1))
        return {"status": status, "lower": lower, "upper": upper}
    time = np.minimum(np.minimum(latent, censor), h)
    observed = (latent <= censor) & (latent <= h)
    event = np.where(observed, kind, 0)
    loss = (censor < latent) & (censor < h)
    return {"time": time, "event": event, "loss": loss,
            "x": x if scenario["observe_x"] else None}


def run_benchmark(cfg, replications=None, bootstrap=None):
    rng = np.random.default_rng(cfg["seed"])
    m = cfg["replications"] if replications is None else replications
    b = cfg["bootstrap"] if bootstrap is None else bootstrap
    if m < 1 or b < 1:
        raise ValueError("Positive replication counts required")
    h = cfg["horizon"]
    rows = []
    for scenario in cfg["scenarios"]:
        truth = true_cif(h, cfg["recovery_rates"],
                         scenario["abandonment_rate"], cfg["p_x"])
        for n in cfg["sample_sizes"]:
            for rep in range(m):
                data = generate_episodes(n, cfg, scenario, rng)
                common = dict(scenario=scenario["id"], n=n, replication=rep,
                              truth=truth)
                if "status" in data:
                    lo, hi = identification_bounds(data["status"])
                    rows.append(dict(common, method="bounds", lower=lo, upper=hi,
                                     estimate=None, valid=True))
                    continue
                t, e = data["time"], data["event"]
                methods = {
                    "1-KM": lambda i: kaplan_meier(t[i], e[i], h),
                    "AJ": lambda i: aalen_johansen(t[i], e[i], h)}
                if data["x"] is not None:
                    methods["IPCW-AJ"] = lambda i: ipcw_aj(
                        t[i], e[i], data["x"][i], data["loss"][i], h)[0]
                for name, estimator in methods.items():
                    try:
                        point = estimator(np.arange(n))
                        ci, count = bootstrap_ci(estimator, n, rng, b,
                            cfg["alpha"], cfg["min_bootstrap_success"])
                        diagnostics = (ipcw_aj(t, e, data["x"], data["loss"], h)[1]
                                       if name == "IPCW-AJ" else {})
                        rows.append(dict(common, method=name, estimate=point,
                            lower=ci[0] if ci else None, upper=ci[1] if ci else None,
                            bootstrap_success=count, valid=True, **diagnostics))
                    except (ValueError, FloatingPointError):
                        rows.append(dict(common, method=name, estimate=None,
                                         lower=None, upper=None, valid=False))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path,
                        default=Path(__file__).with_name("config.json"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--replications", type=int)
    parser.add_argument("--bootstrap", type=int)
    args = parser.parse_args()
    cfg = json.loads(args.config.read_text())
    rows = run_benchmark(cfg, args.replications, args.bootstrap)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"synthetic": True, "config": cfg,
        "replications": cfg["replications"] if args.replications is None else args.replications,
        "bootstrap": cfg["bootstrap"] if args.bootstrap is None else args.bootstrap,
        "rows": rows}, indent=2, allow_nan=False)+"\n")
