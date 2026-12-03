"""Resumable deterministic batches, preserving canonical sample sizes and B."""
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
                   for name in ("batch_generator.py", "simulate.py", "recovery.py")})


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
