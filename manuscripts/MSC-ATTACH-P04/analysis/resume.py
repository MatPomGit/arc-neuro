import argparse
import json
import platform
from pathlib import Path
import numpy as np
import sklearn
from smoke import run

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('replicate', type=int, choices=range(1,20))
    args = parser.parse_args()
    path = Path(__file__).with_name(f'checkpoint-{args.replicate:02d}.json')
    if path.exists():
        raise SystemExit('Checkpoint already exists')
    seed = 20261224 + args.replicate
    result = dict(synthetic=True, replicate=args.replicate, python=platform.python_version(), numpy=np.__version__, sklearn=sklearn.__version__, results=[run(0,seed),run(.6,seed)])
    with path.open('x') as out:
        out.write(json.dumps(result, indent=2, sort_keys=True)+'\n')
