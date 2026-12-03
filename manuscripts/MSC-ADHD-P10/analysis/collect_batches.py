"""Validate and combine checkpoint batches without accepting partial results as final."""
import argparse
import json
from pathlib import Path
from batch_generator import digest, source_digest
from checkpoint_validation import expected_methods, validate_checkpoint


def collect(cfg, batches, require_complete=True):
    scenarios = {s["id"]: s for s in cfg["scenarios"]}
    expected = {(sid, n, rep, method)
                for sid, scenario in scenarios.items()
                for n in cfg["sample_sizes"]
                for rep in range(cfg["replications"])
                for method in expected_methods(scenario)}
    rows = {}
    config_hash = digest(cfg)
    sources = set()
    for b in batches:
        checked = validate_checkpoint(cfg, b)
        if rows.keys() & checked.keys():
            raise ValueError("Overlapping checkpoint row")
        rows.update(checked)
        sources.add(b["source_sha256"])
    completed = sum(all((sid, n, i, m) in rows for m in expected_methods(s))
                    for sid, s in scenarios.items() for n in cfg["sample_sizes"]
                    for i in range(cfg["replications"]))
    complete = rows.keys() == expected
    if require_complete and not complete:
        raise ValueError(f"Incomplete benchmark: {len(rows)}/{len(expected)} rows")
    return dict(synthetic=True, complete=complete, config=cfg,
                config_sha256=config_hash,
                source_sha256=next(iter(sources)) if len(sources) == 1 else None,
                source_sha256s=sorted(sources), generator_sha256=source_digest(),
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
