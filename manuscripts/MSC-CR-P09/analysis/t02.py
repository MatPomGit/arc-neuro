"""Prospective balanced vignette design; no empirical data."""
from collections import defaultdict
from random import Random
from statistics import mean, stdev, NormalDist
from math import sqrt

CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))
ITEMS = tuple(f'V{i:02}' for i in range(1, 9))


def schedule(seed, block):
    """Four allocations per block; each item appears once per cell."""
    rng = Random(f'{seed}:{block}')
    items = list(ITEMS)
    rng.shuffle(items)
    rows = []
    for shift in range(4):
        row = [(item, *CELLS[(i + shift) % 4]) for i, item in enumerate(items)]
        rng.shuffle(row)
        rows.append(row)
    rng.shuffle(rows)
    return rows


def estimate(rows):
    """Rows: (block, slot, item, source, frame, points); None is missing.

    Complete randomization blocks only. Equal item and block weights;
    block-cluster normal CI, valid asymptotically for independent blocks.
    """
    blocks = defaultdict(dict)
    for block, slot, item, a, b, points in rows:
        if slot not in range(4) or item not in ITEMS or (a, b) not in CELLS:
            raise ValueError('invalid allocation')
        if points is not None and (type(points) is not int or not 0 <= points <= 10):
            raise ValueError('invalid points')
        key = (slot, item)
        if key in blocks[block]:
            raise ValueError('duplicate observation')
        blocks[block][key] = (a, b, points)
    effects = []
    for data in blocks.values():
        if len(data) != 32 or any(v[2] is None for v in data.values()):
            continue
        for slot in range(4):
            if any(sum(data[slot, item][:2] == cell for item in ITEMS) != 2 for cell in CELLS):
                raise ValueError('unbalanced slot')
        contrasts = []
        for item in ITEMS:
            cells = {(data[s, item][0], data[s, item][1]): data[s, item][2] / 10 for s in range(4)}
            if set(cells) != set(CELLS):
                raise ValueError('unbalanced item')
            contrasts.append(cells[1, 1] - cells[1, 0] - cells[0, 1] + cells[0, 0])
        effects.append(mean(contrasts))
    n = len(effects)
    if n < 2:
        raise ValueError('at least two complete blocks required')
    point = mean(effects)
    se = stdev(effects) / sqrt(n)
    z = NormalDist().inv_cdf(.975)
    return {'estimate': point, 'se': se, 'ci': (point-z*se, point+z*se),
            'complete_blocks': n, 'excluded_blocks': len(blocks)-n}
