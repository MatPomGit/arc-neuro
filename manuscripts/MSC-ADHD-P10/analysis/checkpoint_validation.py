"""Validate checkpoint content, independently of the generator's source identity."""
import math

from batch_generator import digest, source_digest
from recovery import true_cif


# Verified migration: the v1 source SHA256 was recomputed from the original
# batch.py, simulate.py and recovery.py. v2 only separates generator and CLI.
# Any change to the generator or either dependency disables v1 compatibility.
LEGACY = "0f3ce79506b2a2749cfc213aaa1df14adacdfb35c20d5658c5299dde797e9834"
COMPATIBLE_GENERATOR = "64645bc10696aee680286cec5f3d22fb3954ad96d75217acd054e0c1777f9bbf"


def compatible_source_digests():
    current = source_digest()
    return {current, LEGACY} if current == COMPATIBLE_GENERATOR else {current}


def expected_methods(scenario):
    if scenario["observation"] == "interval_gap":
        return {"bounds"}
    return {"AJ", "1-KM", "IPCW-AJ"} if scenario["observe_x"] else {"AJ", "1-KM"}


def probability(value):
    return type(value) in (int, float) and 0 <= value <= 1


def validate_row(row, cfg, truth, n):
    required = {"scenario", "n", "replication", "truth", "method",
                "estimate", "lower", "upper", "valid"}
    if not isinstance(row, dict) or not required <= row.keys():
        raise ValueError("Missing checkpoint row fields")
    if (type(row["valid"]) is not bool or not probability(row["truth"])
            or not math.isclose(row["truth"], truth, rel_tol=0, abs_tol=1e-12)):
        raise ValueError("Invalid truth or validity flag")
    estimate, lo, hi = row["estimate"], row["lower"], row["upper"]
    has_interval = probability(lo) and probability(hi) and lo <= hi
    no_interval = lo is None and hi is None
    extras = row.keys() - required
    if row["method"] == "bounds":
        if not (row["valid"] and estimate is None and has_interval and not extras):
            raise ValueError("Invalid identification bounds")
        return
    if not row["valid"]:
        if estimate is not None or not no_interval or extras:
            raise ValueError("Failed point estimate carries results")
        return
    if not probability(estimate) or not (has_interval or no_interval):
        raise ValueError("Invalid point estimate or interval")
    count = row.get("bootstrap_success")
    if (type(count) is not int or not 0 <= count <= cfg["bootstrap"]
            or has_interval != (count >= math.ceil(cfg["bootstrap"] * cfg["min_bootstrap_success"]))):
        raise ValueError("Inconsistent bootstrap success")
    expected = {"bootstrap_success"}
    if row["method"] == "IPCW-AJ":
        expected |= {"max_weight", "min_risk_set_ess"}
        weight, ess = row.get("max_weight"), row.get("min_risk_set_ess")
        if (type(weight) not in (int, float) or not 1 <= weight < math.inf
                or type(ess) not in (int, float) or not 0 < ess <= n + 1e-9):
            raise ValueError("Invalid IPCW diagnostics")
    if extras != expected:
        raise ValueError("Unexpected or missing checkpoint diagnostics")


def validate_checkpoint(cfg, batch, expected_range=None):
    if not isinstance(batch, dict):
        raise ValueError("Invalid checkpoint")
    sid, n = batch.get("scenario"), batch.get("n")
    start, stop = batch.get("start"), batch.get("stop")
    scenarios = {s["id"]: s for s in cfg["scenarios"]}
    if (batch.get("synthetic") is not True or batch.get("config_sha256") != digest(cfg)
            or type(batch.get("source_sha256")) is not str
            or batch["source_sha256"] not in compatible_source_digests()
            or type(batch.get("bootstrap")) is not int
            or batch["bootstrap"] != cfg["bootstrap"]
            or type(sid) is not str or sid not in scenarios
            or type(n) is not int or n not in cfg["sample_sizes"]
            or type(start) is not int or type(stop) is not int
            or not 0 <= start < stop <= cfg["replications"]
            or not isinstance(batch.get("rows"), list)
            or (expected_range is not None and (sid, n, start, stop) != expected_range)):
        raise ValueError("Incompatible checkpoint")
    scenario = scenarios[sid]
    keys = {(sid, n, i, m) for i in range(start, stop) for m in expected_methods(scenario)}
    truth = true_cif(cfg["horizon"], cfg["recovery_rates"], scenario["abandonment_rate"], cfg["p_x"])
    rows = {}
    for row in batch["rows"]:
        validate_row(row, cfg, truth, n)
        if (type(row["scenario"]) is not str or type(row["n"]) is not int
                or type(row["replication"]) is not int or type(row["method"]) is not str):
            raise ValueError("Invalid checkpoint row key")
        key = (row["scenario"], row["n"], row["replication"], row["method"])
        if key not in keys or key in rows:
            raise ValueError("Unexpected or duplicate checkpoint row")
        rows[key] = row
    if rows.keys() != keys:
        raise ValueError("Incomplete checkpoint")
    return rows
