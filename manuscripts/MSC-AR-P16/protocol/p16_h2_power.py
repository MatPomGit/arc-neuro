"""Compare a full-tail Fisher candidate on the unchanged paired H2 scenario."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np
import scipy
from scipy.stats import hypergeom


def run():
    root = Path(__file__).resolve().parent
    stream = StringIO()
    # Reuse the exact existing generator, not a reconstruction of its draws.
    with redirect_stdout(stream):
        data = runpy.run_path(str(root / 'p16_compare.py'))
    replay = json.loads(stream.getvalue())
    checkpoint = json.loads((root / 'p16_compare.json').read_text(encoding='utf-8'))
    expected = {key: value for key, value in checkpoint.items() if key != 'numpy'}
    if any(replay[key] != value for key, value in expected.items()):
        raise ValueError('Original paired checkpoint did not replay')
    nr, nw = data['nr'], data['nw']
    counts = [data['mr'][1] * nr, data['mw'][1] * nw]
    if any(not np.allclose(k, np.rint(k), rtol=0, atol=1e-10) for k in counts):
        raise ValueError('Nonintegral H2 success counts')
    kr, kw = (np.rint(k).astype(int) for k in counts)
    if np.any((kr < 0) | (kr > nr) | (kw < 0) | (kw > nw)):
        raise ValueError('Invalid observed H2 counts')
    p = hypergeom.sf(kw - 1, nr + nw, kr + kw, nw)
    fisher = p <= .05
    h1, welch = data['reject']
    score = data['score']
    joint = h1 & fisher
    return {**replay, 'scipy': scipy.__version__, 'fisher': int(fisher.sum()),
            'joint_fisher': int(joint.sum()),
            'fisher_welch_discordant': int((fisher != welch).sum()),
            'fisher_score_discordant': int((fisher != score).sum()),
            'joint_fisher_vs_welch': int(joint.sum() - (h1 & welch).sum()),
            'joint_fisher_vs_score': int(joint.sum() - (h1 & score).sum())}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
