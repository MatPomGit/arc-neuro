"""Validate and combine checkpoint batches without accepting partial results as final."""
import argparse
import json
from pathlib import Path
from batch import digest, source_digest


def expected_methods(scenario):
    if scenario["observation"] == "interval_gap":
        return {"bounds"}
    return {"AJ", "1-KM", "IPCW-AJ"} if scenario["observe_x"] else {"AJ", "1-KM"}


def collect(cfg, batches, require_complete=True):
    scenarios = {s["id"]: s for s in cfg["scenarios"]}
    expected = {(sid, n, rep, method)
                for sid, scenario in scenarios.items()
                for n in cfg["sample_sizes"]
                for rep in range(cfg["replications"])
                for method in expected_methods(scenario)}
    rows = {}
    config_hash, source_hash = digest(cfg), source_digest()
    for b in batches:
        sid, n = b["scenario"], b["n"]
        start, stop = b["start"], b["stop"]
        if (b.get("synthetic") is not True or b["config_sha256"] != config_hash
                or b.get("source_sha256") != source_hash
                or b["bootstrap"] != cfg["bootstrap"]
                or sid not in scenarios or n not in cfg["sample_sizes"]
                or not 0 <= start < stop <= cfg["replications"]):
            raise ValueError("Incompatible checkpoint")
        keys = {(sid, n, i, m) for i in range(start, stop)
                for m in expected_methods(scenarios[sid])}
        seen = set()
        for row in b["rows"]:
            key = (row["scenario"], row["n"], row["replication"], row["method"])
            if key not in keys or key in seen or key in rows:
                raise ValueError("Unexpected, duplicate or overlapping checkpoint row")
            seen.add(key)
            rows[key] = row
        if seen != keys:
            raise ValueError("Incomplete checkpoint")
    completed = sum(all((sid, n, i, m) in rows for m in expected_methods(s))
                    for sid, s in scenarios.items() for n in cfg["sample_sizes"]
                    for i in range(cfg["replications"]))
    complete = rows.keys() == expected
    if require_complete and not complete:
        raise ValueError(f"Incomplete benchmark: {len(rows)}/{len(expected)} rows")
    return dict(synthetic=True, complete=complete, config=cfg,
                config_sha256=config_hash, source_sha256=source_hash,
                replications=cfg["replications"], bootstrap=cfg["bootstrap"],
                completed_trials=completed,
                planned_trials=len(scenarios)*len(cfg["sample_sizes"])*cfg["replications"],
                rows=[rows[k] for k in sorted(rows)])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--config", type=Path, default=Path(__file__).with_name("config.json"))
    p.add_argument("--directory", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--allow-partial", action="store_true")
    a = p.parse_args()
    if a.output.resolve().parent == a.directory.resolve():
        p.error("Output must be outside checkpoint directory")
    cfg = json.loads(a.config.read_text())
    data = collect(cfg, (json.loads(f.read_text()) for f in sorted(a.directory.glob("*.json"))),
                   require_complete=not a.allow_partial)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    tmp = a.output.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, allow_nan=False)+"\n")
    tmp.replace(a.output)


if __name__ == "__main__":
    main()
