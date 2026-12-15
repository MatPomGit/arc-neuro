"""Batched, synthetic qualification of the prespecified GEE/no-RE candidate."""
import argparse
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import platform
import re
import subprocess
import sys

import numpy as np
import scipy
import statsmodels

from validate_f03 import PLAN, case_configs, one, run_metadata, summarize

HERE = Path(__file__).resolve().parent
SOURCES = ("tasks.py", "simulate.py", "estimators.py", "validate_f03.py",
           "qualify_gee.py", "config.json")
PRIMARY = ["null_complete", "null_mar", "base"]
SEED = 20261214


def plan_for(mode):
    common = dict(PLAN, seed=SEED, scenarios=PRIMARY, methods=["gee_no_re"],
                  rep=1000, m=20, b=1000, m_stability=40, b_small=500,
                  rng_domains="disjoint_v1", dataset_fingerprint=True)
    if mode == "qualification":
        return common
    if mode == "stability":
        return dict(common, rep=20, m=40, b=2000, b_small=1000)
    if mode == "sensitivity":
        return dict(common, scenarios=["mnar"], rep=100)
    if mode == "smoke":
        return dict(common, seed=SEED+1, rep=2, m=2, b=9,
                    m_stability=5, b_small=5)
    raise ValueError("unknown mode")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    with path.open("x", encoding="utf-8") as f:
        f.write(json.dumps(value, indent=2, allow_nan=False)+"\n")


def provenance():
    def git(*args):
        return subprocess.check_output(["git", "-C", str(HERE), *args],
                                       text=True).strip()
    sha = git("rev-parse", "HEAD")
    if git("status", "--porcelain", "--", *SOURCES):
        raise ValueError("source files differ from committed checkout")
    for name in SOURCES:
        git("ls-files", "--error-unmatch", name)
    return dict(**run_metadata(sha), synthetic=True, python=sys.version,
                platform=platform.platform(), numpy=np.__version__,
                scipy=scipy.__version__, statsmodels=statsmodels.__version__,
                sources={name: digest(HERE/name) for name in SOURCES})


def execute(mode, start, stop, out, workers):
    plan = plan_for(mode)
    if not 0 <= start < stop <= plan["rep"] or stop-start > 4:
        raise ValueError("invalid batch: use 1–4 replication indices")
    if not 1 <= workers <= 4:
        raise ValueError("workers must be between 1 and 4")
    metadata = provenance()
    out.mkdir(parents=True, exist_ok=False)
    config = json.loads((HERE/"config.json").read_text())
    jobs = [(c, i, plan) for c in case_configs(config, plan)
            for i in range(start, stop)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = [row for group in pool.map(one, jobs) for row in group]
    rows.sort(key=lambda x: (x["scenario"], x["rep"], x["method"]))
    validate_rows(rows, plan)
    summary = summarize(rows, plan=plan, start=start, stop=stop)
    write_json(out/"replicates.json", rows)
    write_json(out/"summary.json", summary)
    write_json(out/"manifest.json", dict(**metadata, mode=mode, plan=plan,
        replication_range=[start, stop], workers=workers,
        artifacts={name: digest(out/name) for name in
                   ("replicates.json", "summary.json")}))


def is_sha(value, size):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{"+str(size)+"}", value) is not None


def validate_rows(rows, plan):
    required = {"scenario", "rep", "method", "truth", "estimate", "lo", "hi",
                "stable", "small_lo", "small_hi", "bootstrap_ok",
                "bootstrap_small_ok", "success", "missing", "point_imputation_failures",
                "bootstrap_failures", "errors", "warnings", "dataset_sha256"}
    if not isinstance(rows, list):
        raise ValueError("invalid replication rows")
    for row in rows:
        if not isinstance(row, dict) or not required <= row.keys():
            raise ValueError("missing replication fields")
        if not is_sha(row["dataset_sha256"], 64) or type(row["success"]) is not bool:
            raise ValueError("invalid replication fingerprint or success")
        if type(row["rep"]) is not int:
            raise ValueError("invalid replication index")
        for key in ("truth", "missing", "estimate", "lo", "hi", "stable",
                    "small_lo", "small_hi"):
            value = row[key]
            if value is None and key not in ("truth", "missing"):
                continue
            if type(value) not in (int, float) or not np.isfinite(value):
                raise ValueError("invalid numeric field")
        if not 0 <= row["missing"] <= 1:
            raise ValueError("invalid missingness")
        if row["success"] and (any(row[k] is None for k in ("estimate", "lo", "hi"))
                               or row["lo"] > row["hi"]):
            raise ValueError("invalid successful interval")
        for key, maximum in (("bootstrap_ok", plan["b"]),
                             ("bootstrap_small_ok", plan["b_small"]),
                             ("bootstrap_failures", plan["b"]),
                             ("point_imputation_failures", plan["m_stability"])):
            if type(row[key]) is not int or not 0 <= row[key] <= maximum:
                raise ValueError("invalid diagnostic count")
        if (row["bootstrap_ok"]+row["bootstrap_failures"] != plan["b"]
                or row["bootstrap_small_ok"] > row["bootstrap_ok"]):
            raise ValueError("inconsistent diagnostic counts")
        for key in ("errors", "warnings"):
            if not isinstance(row[key], dict) or any(
                    not isinstance(k, str) or type(n) is not int or n < 0
                    for k, n in row[key].items()):
                raise ValueError("invalid diagnostic mapping")


def collect(mode, directories, *, complete=True):
    plan = plan_for(mode)
    rows, seen = [], set()
    reference = None
    for folder in directories:
        manifest = json.loads((folder/"manifest.json").read_text())
        identity_fields = ("source_commit", "sources", "python", "numpy", "scipy",
                           "statsmodels", "platform", "thread_environment")
        required = set(identity_fields) | {"mode", "plan", "synthetic",
                                           "replication_range", "artifacts", "workers"}
        if not isinstance(manifest, dict) or not required <= manifest.keys():
            raise ValueError("missing manifest fields")
        if manifest["mode"] != mode or manifest["plan"] != plan or manifest["synthetic"] is not True:
            raise ValueError("incompatible batch plan")
        if (not is_sha(manifest["source_commit"], 40)
                or not isinstance(manifest["sources"], dict)
                or set(manifest["sources"]) != set(SOURCES)
                or not all(is_sha(v, 64) for v in manifest["sources"].values())):
            raise ValueError("invalid source provenance")
        identity = {k: manifest[k] for k in identity_fields}
        if reference is None:
            reference = identity
        if identity != reference:
            raise ValueError("incompatible source or environment")
        artifacts = manifest["artifacts"]
        if not isinstance(artifacts, dict) or set(artifacts) != {"replicates.json", "summary.json"}:
            raise ValueError("invalid artifact manifest")
        for name in ("replicates.json", "summary.json"):
            if digest(folder/name) != artifacts[name]:
                raise ValueError("artifact checksum mismatch")
        span = manifest["replication_range"]
        if (not isinstance(span, list) or len(span) != 2
                or any(type(i) is not int for i in span)):
            raise ValueError("invalid replication range")
        start, stop = span
        if not 0 <= start < stop <= plan["rep"] or stop-start > 4:
            raise ValueError("invalid replication range")
        indices = set(range(start, stop))
        if seen & indices:
            raise ValueError("overlapping batches")
        part = json.loads((folder/"replicates.json").read_text())
        validate_rows(part, plan)
        expected_summary = summarize(part, plan=plan, start=start, stop=stop)
        if json.loads((folder/"summary.json").read_text()) != expected_summary:
            raise ValueError("inconsistent batch summary")
        seen.update(indices)
        rows.extend(part)
    if not seen or (complete and seen != set(range(plan["rep"]))):
        raise ValueError("incomplete replication coverage")
    return sorted(rows, key=lambda x: (x["scenario"], x["rep"], x["method"])), reference


def stability_comparison(low, high):
    def keyed(rows):
        result = {(x["scenario"], x["rep"], x["method"]): x for x in rows}
        if len(result) != len(rows):
            raise ValueError("duplicate stability keys")
        return result
    expected = {(c, i, "gee_no_re") for c in PRIMARY for i in range(20)}
    a, b = keyed(low), keyed(high)
    if not expected <= a.keys() or b.keys() != expected:
        raise ValueError("missing paired stability replicates")
    result = []
    for case in PRIMARY:
        pairs = [(a[k], b[k]) for k in sorted(expected) if k[0] == case]
        valid = [(x, y) for x, y in pairs if x["success"] and y["success"]]
        for x, y in pairs:
            if (not is_sha(x.get("dataset_sha256"), 64)
                    or x["dataset_sha256"] != y.get("dataset_sha256")
                    or x["truth"] != y["truth"] or x["missing"] != y["missing"]):
                raise ValueError("unpaired data")
        center = float(np.mean([abs(x["estimate"]-y["estimate"])
                                for x, y in valid])) if valid else None
        ends = float(np.mean([max(abs(x["lo"]-y["lo"]), abs(x["hi"]-y["hi"]))
                              for x, y in valid])) if valid else None
        result.append(dict(scenario=case, valid=len(valid), total=len(pairs),
                           mean_absolute_estimate_shift=center,
                           mean_maximum_endpoint_shift=ends,
                           decision="PASS" if len(valid)==len(pairs) and
                           center <= PLAN["mi_difference_limit"] and
                           ends <= PLAN["bootstrap_difference_limit"]
                           else "NOT_VERIFIED" if len(valid)!=len(pairs) else "FAIL"))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    batch = sub.add_parser("batch")
    batch.add_argument("--mode", choices=("smoke", "qualification", "stability", "sensitivity"), required=True)
    batch.add_argument("--start", type=int, required=True)
    batch.add_argument("--stop", type=int, required=True)
    batch.add_argument("--workers", type=int, default=1)
    batch.add_argument("--out", type=Path, required=True)
    batch.add_argument("--authorized-budget", action="store_true",
                       help="explicit acknowledgement; does not grant authorization")
    agg = sub.add_parser("aggregate")
    agg.add_argument("--mode", choices=("smoke", "qualification", "stability", "sensitivity"), required=True)
    agg.add_argument("--out", type=Path, required=True)
    agg.add_argument("batches", nargs="+", type=Path)
    check = sub.add_parser("compare-stability")
    check.add_argument("--qualification", nargs="+", type=Path, required=True)
    check.add_argument("--stability", nargs="+", type=Path, required=True)
    check.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.command == "batch":
        if args.mode != "smoke" and not args.authorized_budget:
            parser.error("non-smoke batches require separately authorized computation budget")
        execute(args.mode, args.start, args.stop, args.out, args.workers)
    elif args.command == "aggregate":
        rows, identity = collect(args.mode, args.batches)
        summary = summarize(rows, plan=plan_for(args.mode))
        write_json(args.out, dict(mode=args.mode, plan=plan_for(args.mode),
                                 provenance=identity, summary=summary))
    else:
        low, low_id = collect("qualification", args.qualification, complete=False)
        high, high_id = collect("stability", args.stability)
        if low_id != high_id:
            raise ValueError("stability sources or environments differ")
        write_json(args.out, dict(provenance=low_id,
                                  summary=stability_comparison(low, high)))


if __name__ == "__main__":
    main()
