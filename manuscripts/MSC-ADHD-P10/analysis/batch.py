"""CLI for validated, resumable synthetic benchmark batches."""
import argparse
import json
from pathlib import Path
from batch_generator import digest, source_digest, run_batch
from checkpoint_validation import validate_checkpoint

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
        validate_checkpoint(cfg, old, (a.scenario, a.n, a.start, a.stop))
        print(f"REUSED {path}")
        return
    data = run_batch(cfg, a.scenario, a.n, a.start, a.stop)
    validate_checkpoint(cfg, data, (a.scenario, a.n, a.start, a.stop))
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, allow_nan=False)+"\n")
    tmp.replace(path)
    print(f"SAVED {path}")


if __name__ == "__main__":
    main()
