"""E1.2 pilot runner; no final seed is accepted or used."""
import argparse
import hashlib
import importlib.util
import json
import math
import platform
import time
from pathlib import Path

import numpy as np
import scipy

ROOT = Path(__file__).resolve().parents[1]
PILOT = 3303


def rng(root, paper, cell, replica, stream):
    if root not in (1101, 2202, PILOT):
        raise ValueError("Only calibration, development and pilot roots allowed")
    return np.random.default_rng(np.random.SeedSequence(
        root, spawn_key=(paper, cell, replica, stream)))


def load(paper):
    path = ROOT / f"manuscripts/MSC-CP-P{paper:02d}/analysis/simulate.py"
    spec = importlib.util.spec_from_file_location(f"cp{paper}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def summarize(values):
    x = np.asarray(values, dtype=float)
    if len(x) < 2 or not np.isfinite(x).all():
        raise ValueError("Incomplete paired contrast")
    sd = float(x.std(ddof=1))
    return dict(n=len(x), mean_pp=float(100*x.mean()),
                sd=sd, mcse_pp=100*sd/math.sqrt(len(x)),
                candidate_final_n=min(10000, max(1000, math.ceil(sd**2/.01**2))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=int, choices=range(1, 5))
    parser.add_argument("--n", type=int, default=200)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 2 <= args.n <= 200:
        parser.error("pilot only: n must be 2..200")
    source=ROOT / f"manuscripts/MSC-CP-P{args.paper:02d}/analysis/simulate.py"
    paths=(source,Path(__file__))
    hashes=lambda: tuple(hashlib.sha256(p.read_bytes()).hexdigest() for p in paths)
    digests=hashes()
    model = load(args.paper)
    t = time.perf_counter()
    result = model.pilot(args.n, rng, summarize)
    if hashes()!=digests:
        raise RuntimeError("source changed during pilot")
    result.update(paper=args.paper, requested_n=args.n, seed_root=PILOT,
                  status="PARTIAL_T03", elapsed_seconds=time.perf_counter()-t,
                  python=platform.python_version(), numpy=np.__version__,
                  scipy=scipy.__version__,
                  source_sha256=digests[0],runner_sha256=digests[1])
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
