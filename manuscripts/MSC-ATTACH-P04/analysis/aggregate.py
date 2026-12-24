import hashlib
import json
import math
from pathlib import Path
from statistics import mean, stdev


def load_records(read_bytes):
    rows = {0: [], 0.6: []}
    manifest = {}
    for i in range(20):
        name = "checkpoint.json" if i == 0 else f"checkpoint-{i:02d}.json"
        raw = read_bytes(name)
        j = json.loads(raw)
        assert j["replicate"] == i and j["synthetic"] is True
        assert {r["effect"] for r in j["results"]} == {0, 0.6} and len(j["results"]) == 2
        for r in j["results"]:
            d = r["delta_b"]
            lo, hi = r["ci"]
            assert r["seed"] == 20261224 + i
            assert all(map(math.isfinite, (d, lo, hi))) and lo <= hi
            assert math.isclose(d, r["brier_base"] - r["brier_aug"], abs_tol=1e-12)
            rows[r["effect"]].append((d, lo, hi))
        manifest[name] = hashlib.sha256(raw).hexdigest()
    return rows, manifest


def summarize(records):
    ds = [d for d, _, _ in records]
    n = len(ds)
    return (
        n, mean(ds), stdev(ds), min(ds), max(ds),
        sum(lo > 0 for _, lo, _ in records) / n,
        sum(lo > 0 or hi < 0 for _, lo, hi in records) / n,
        mean(hi - lo for _, lo, hi in records),
    )


def render(rows, manifest):
    lines = ["effect n mean sd min max positive_rejection_rate two_sided_exclusion_rate mean_ci_width"]
    for effect, records in rows.items():
        lines.append(" ".join(map(str, (effect, *summarize(records)))))
    lines.append(json.dumps(manifest, indent=2))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    root = Path(__file__).parent
    print(render(*load_records(lambda name: (root / name).read_bytes())), end="")
