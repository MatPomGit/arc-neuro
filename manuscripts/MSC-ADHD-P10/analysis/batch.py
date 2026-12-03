"""Resumable deterministic batches, preserving canonical sample sizes and B."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from simulate import run_benchmark


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def source_digest():
    root = Path(__file__).resolve().parent
    return digest({name: hashlib.sha256((root / name).read_bytes()).hexdigest()
                   for name in ("batch.py", "simulate.py", "recovery.py")})


def run_batch(cfg, scenario_id, n, start, stop):
    if not 0 <= start < stop <= cfg["replications"] or n not in cfg["sample_sizes"]:
        raise ValueError("Invalid batch")
    scenario = next(s for s in cfg["scenarios"] if s["id"] == scenario_id)
    rows = []
    for rep in range(start, stop):
        # Independent streams by scenario, sample size and replication.
        key = int.from_bytes(hashlib.sha256(scenario_id.encode()).digest()[:4], "big")
        seed = int(np.random.SeedSequence([cfg["seed"], key, n, rep]).generate_state(1, dtype=np.uint64)[0])
        local = dict(cfg, seed=seed, scenarios=[scenario], sample_sizes=[n])
        for row in run_benchmark(local, replications=1):
            rows.append(dict(row, replication=rep))
    return dict(synthetic=True, config_sha256=digest(cfg), source_sha256=source_digest(), scenario=scenario_id,
                n=n, start=start, stop=stop, bootstrap=cfg["bootstrap"], rows=rows)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--config", type=Path, default=Path(__file__).with_name("config.json"))
    p.add_argument("--directory", type=Path, required=True)
    p.add_argument("--scenario", required=True)
    p.add_argument("--n", type=int, required=True)
    p.add_argument("--start", type=int, required=True)
    p.add_argument("--stop", type=int, required=True)
    a = p.parse_args()
    cfg = json.loads(a.config.read_text())
    a.directory.mkdir(parents=True, exist_ok=True)
    path = a.directory / f"{a.scenario}-{a.n}-{a.start}-{a.stop}.json"
    if path.exists():
        old = json.loads(path.read_text())
        if old.get("source_sha256") != source_digest():
            raise ValueError("Incompatible source revision")
        if (old["config_sha256"], old["scenario"], old["n"], old["start"], old["stop"], old["bootstrap"]) != (digest(cfg), a.scenario, a.n, a.start, a.stop, cfg["bootstrap"]):
            raise ValueError("Incompatible checkpoint")
        methods = {"bounds"} if next(s for s in cfg["scenarios"] if s["id"] == a.scenario)["observation"] == "interval_gap" else ({"AJ", "1-KM", "IPCW-AJ"} if next(s for s in cfg["scenarios"] if s["id"] == a.scenario)["observe_x"] else {"AJ", "1-KM"})
        keys = [(r["replication"], r["method"]) for r in old["rows"]]
        expected = {(i,m) for i in range(a.start,a.stop) for m in methods}
        if len(keys) != len(expected) or set(keys) != expected or any(r["scenario"] != a.scenario or r["n"] != a.n for r in old["rows"]):
            raise ValueError("Incomplete checkpoint")
        print(f"REUSED {path}")
        return
    data = run_batch(cfg, a.scenario, a.n, a.start, a.stop)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, allow_nan=False)+"\n")
    tmp.replace(path)
    print(f"SAVED {path}")


if __name__ == "__main__":
    main()
