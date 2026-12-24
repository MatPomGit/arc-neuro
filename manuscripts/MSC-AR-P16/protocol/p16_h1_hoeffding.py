"""Conservative bounded-mean H1 candidate; not an approved protocol change."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np
import scipy
from scipy.stats import hypergeom

from p16_h1_boundary import moments, reject_welch


def reject_hoeffding(delta, nr, nw, alpha=.05):
    """One-sided W-R > 0, fixed independent observed scores in [0, 10]."""
    nr, nw = np.asarray(nr), np.asarray(nw)
    if np.any(nr < 1) or np.any(nw < 1) or not 0 < alpha < 1:
        raise ValueError('Invalid observed counts or alpha')
    threshold = np.sqrt(-50 * (1/nr + 1/nw) * np.log(alpha))
    return delta >= threshold


def run():
    root = Path(__file__).resolve().parent
    checkpoint = json.loads((root / 'p16_h1_boundary.json').read_text(encoding='utf-8'))
    rows = []
    for row in checkpoint['rows']:
        nr, nw = row['n_r'], row['n_w']
        rng = np.random.default_rng(row['seed'])
        r = rng.multinomial(nr, row['p_r'], size=row['reps'])
        w = rng.multinomial(nw, row['p_w'], size=row['reps'])
        welch, unavailable = reject_welch(r, w)
        if int(welch.sum()) != row['rejected'] or int(unavailable.sum()) != row['unavailable']:
            raise ValueError('Existing H1 boundary checkpoint did not replay')
        robust = reject_hoeffding(moments(w)[1] - moments(r)[1], nr, nw)
        rows.append(dict(scenario=row['scenario'], seed=row['seed'], n_r=nr, n_w=nw,
                         reps=row['reps'], welch=row['rejected'], hoeffding=int(robust.sum())))
    stream = StringIO()
    with redirect_stdout(stream):
        paired = runpy.run_path(str(root / 'p16_compare.py'))
    observed = json.loads(stream.getvalue())
    baseline = json.loads((root / 'p16_h2_power.json').read_text(encoding='utf-8'))
    if any(observed[k] != baseline[k] for k in observed if k != 'numpy'):
        raise ValueError('Original paired power checkpoint did not replay')
    nr, nw = paired['nr'], paired['nw']
    mr, mw = paired['mr'], paired['mw']
    kr, kw = np.rint(mr[1]*nr).astype(int), np.rint(mw[1]*nw).astype(int)
    fisher = hypergeom.sf(kw-1, nr+nw, kr+kw, nw) <= .05
    if int(fisher.sum()) != baseline['fisher'] or int((fisher & paired['reject'][0]).sum()) != baseline['joint_fisher']:
        raise ValueError('Existing Fisher power checkpoint did not replay')
    robust = reject_hoeffding(mw[0]-mr[0], nr, nw)
    return dict(scope='synthetic bounded H1 candidate, unchanged previous scenarios',
                alpha=.05, score_bounds=[0,10], numpy=np.__version__, scipy=scipy.__version__,
                boundary=rows, paired=dict(seed=observed['seed'], reps=observed['reps'],
                h1_welch=observed['h1'], h1_hoeffding=int(robust.sum()),
                h2_fisher=int(fisher.sum()), joint_welch_fisher=baseline['joint_fisher'],
                joint_hoeffding_fisher=int((robust & fisher).sum())))


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
