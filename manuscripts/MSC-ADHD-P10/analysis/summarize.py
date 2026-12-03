"""Summarize synthetic benchmark rows without executing simulations."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import math
import numpy as np


def summarize(rows, expected, coverage_target=.01, bias_target=.005):
    groups = defaultdict(list)
    for row in rows:
        groups[(row["scenario"], row["n"], row["method"])].append(row)
    result = []
    for (scenario, n, method), group in sorted(groups.items()):
        if len(group) != expected or len({r["replication"] for r in group}) != expected:
            raise ValueError("Incomplete or duplicate replications")
        truth = group[0]["truth"]
        if any(r["truth"] != truth for r in group):
            raise ValueError("Inconsistent truth")
        out = dict(scenario=scenario, n=n, method=method, truth=truth,
                   planned=expected)
        intervals = [r for r in group if r["valid"] and
                     r["lower"] is not None and r["upper"] is not None]
        k = len(intervals)
        contained = sum(r["lower"] <= truth <= r["upper"] for r in intervals)
        p = contained/k if k else None
        out.update(valid_intervals=k, interval_success=k/expected)
        if method == "bounds":
            out.update(truth_containment=p,
                       mean_width=float(np.mean([r["upper"]-r["lower"]
                                                  for r in intervals])) if k else None)
        else:
            points = [r["estimate"] for r in group if r["valid"] and
                      r["estimate"] is not None]
            m = len(points)
            bias = float(np.mean(points)-truth) if m else None
            se = float(np.std(points, ddof=1)/math.sqrt(m)) if m > 1 else None
            cov_se = math.sqrt(p*(1-p)/k) if k else None
            out.update(valid_points=m, point_failures=expected-m,
                       interval_failures=expected-k, bias=bias,
                       absolute_bias=abs(bias) if bias is not None else None,
                       mcse_bias=se, coverage=p, mcse_coverage=cov_se,
                       precision_pass=se is not None and cov_se is not None
                       and se <= bias_target and cov_se <= coverage_target)
            weights = [r["max_weight"] for r in group if "max_weight" in r]
            ess = [r["min_risk_set_ess"] for r in group if "min_risk_set_ess" in r]
            if weights:
                out.update(max_weight=max(weights), min_risk_set_ess=min(ess))
        result.append(out)
    return result


def paired_bias_contrast(rows, seed, bootstrap=999):
    groups = defaultdict(lambda: defaultdict(dict))
    for r in rows:
        if r["method"] in ("AJ", "1-KM") and r["valid"] and r["estimate"] is not None:
            groups[(r["scenario"], r["n"])][r["method"]][r["replication"]] = r["estimate"]-r["truth"]
    rng = np.random.default_rng(seed)
    result = []
    for (scenario, n), methods in sorted(groups.items()):
        a, b = methods["AJ"], methods["1-KM"]
        common = sorted(a.keys() & b.keys())
        if not common:
            continue
        x, y = np.array([a[i] for i in common]), np.array([b[i] for i in common])
        delta = float(abs(x.mean())-abs(y.mean()))
        ci = None
        if len(common) > 1:
            draws = []
            for _ in range(bootstrap):
                idx = rng.integers(0, len(common), len(common))
                draws.append(abs(x[idx].mean())-abs(y[idx].mean()))
            ci = list(map(float, np.quantile(draws, [.025, .975])))
        result.append(dict(scenario=scenario, n=n, paired=len(common),
                           aj_minus_km_absolute_bias=delta, ci=ci))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    if data.get("synthetic") is not True:
        raise ValueError("Only synthetic benchmark data are supported")
    if data.get("complete") is False:
        raise ValueError("Incomplete checkpoint collection cannot produce final summary")
    cfg = data["config"]
    result = dict(synthetic=True, replications=data["replications"],
                  summary=summarize(data["rows"], data["replications"],
                                    cfg["mcse_coverage_max"], cfg["mcse_bias_max"]),
                  paired_contrasts=paired_bias_contrast(data["rows"], cfg["seed"]))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
