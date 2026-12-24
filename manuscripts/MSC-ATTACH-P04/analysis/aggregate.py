import hashlib
import json
import math
from pathlib import Path
from statistics import mean, stdev

root = Path(__file__).parent
rows = {0: [], 0.6: []}
manifest = {}
for i in range(20):
    p = root / ('checkpoint.json' if i == 0 else f'checkpoint-{i:02d}.json')
    raw = p.read_bytes()
    j = json.loads(raw)
    assert j['replicate'] == i and j['synthetic'] is True
    assert {r['effect'] for r in j['results']} == {0, 0.6} and len(j['results']) == 2
    for r in j['results']:
        d = r['delta_b']
        lo, hi = r['ci']
        assert r['seed'] == 20261224 + i
        assert all(map(math.isfinite, (d, lo, hi))) and lo <= hi
        assert math.isclose(d, r['brier_base'] - r['brier_aug'], abs_tol=1e-12)
        rows[r['effect']].append((d, lo, hi))
    manifest[p.name] = hashlib.sha256(raw).hexdigest()
for effect, records in rows.items():
    ds = [d for d, _, _ in records]
    print(effect, len(ds), mean(ds), stdev(ds), min(ds), max(ds), sum(lo > 0 or hi < 0 for _, lo, hi in records)/len(ds), mean(hi-lo for _, lo, hi in records))
print(json.dumps(manifest, indent=2))
