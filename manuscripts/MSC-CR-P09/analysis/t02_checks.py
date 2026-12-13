"""Technical checks and deterministic planning; no participant data."""
from math import ceil, isfinite
from statistics import NormalDist
from pathlib import Path
import re
from t02 import CELLS, ITEMS, schedule


def variants(protocol):
    template = re.search(r'^Szablon: (.+)$', protocol, re.M).group(1)
    fields = ('Sytuacja', 'S', 'Rada', 'Konsekwencja', 'R')
    if any(template.count('[' + field + ']') != 1 for field in fields):
        raise ValueError('invalid template')
    src = re.search(r'^S0: (.+?)\. S1: (.+?)\.$', protocol, re.M).groups()
    frame = tuple(re.search(rf'^R{i}: (.+?)\.$', protocol, re.M).group(1) for i in range(2))
    if len(set(src)) != 2 or len(set(frame)) != 2:
        raise ValueError('identical factor levels')
    result = {}
    for line in protocol.splitlines():
        if not re.match(r'^\| V\d+ \|', line):
            continue
        item, situation, advice, consequence, n, o = (x.strip() for x in line.strip('|').split('|'))
        if not all((situation, advice, consequence, n, o)) or n == o or item in result:
            raise ValueError('invalid vignette')
        result[item] = {}
        for a, b in CELLS:
            values = dict(zip(fields, (situation, src[a], advice, consequence, frame[b])))
            text = re.sub(r'\[([^]]+)\]', lambda m: values[m[1]], template)
            if '[' in text or ']' in text or '..' in text:
                raise ValueError('unresolved placeholder or punctuation')
            result[item][a, b] = (text, (n, o))
        if len({v[0] for v in result[item].values()}) != 4:
            raise ValueError('duplicate variant')
    if set(result) != set(ITEMS):
        raise ValueError('unexpected item IDs')
    if len({v[0] for cells in result.values() for v in cells.values()}) != 32:
        raise ValueError('duplicate bank text')
    return result


def missing_bounds(rows, block_ids, seed=909):
    """Sharp bounds on realized equal-weight contrast; ledger includes absent blocks.

    Not confidence limits. Rows use t02.estimate format; missing rows or None
    mean unobserved, and observed assignments must match the frozen schedule.
    """
    ids = list(block_ids)
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('empty or duplicate block ledger')
    ledger = {(block, slot, item): (a, b) for block in ids
              for slot, row in enumerate(schedule(seed, block)) for item, a, b in row}
    seen = {}
    for block, slot, item, a, b, points in rows:
        key = (block, slot, item)
        if key not in ledger or ledger[key] != (a, b) or key in seen:
            raise ValueError('invalid or duplicate allocation')
        if points is not None and (type(points) is not int or not 0 <= points <= 10):
            raise ValueError('invalid points')
        seen[key] = points
    lo = hi = missing = 0
    for key, (a, b) in ledger.items():
        sign = 1 if a == b else -1
        points = seen.get(key)
        if points is None:
            lo += min(0, 10 * sign)
            hi += max(0, 10 * sign)
            missing += 1
        else:
            lo += sign * points
            hi += sign * points
    scale = 80 * len(ids)
    return {'lower': lo / scale, 'upper': hi / scale, 'missing': missing,
            'planned_rows': len(ledger), 'blocks': len(ids)}


def precision_plan(sd, half_width=.10, block_loss=0.):
    """Normal-approximation planning, loss of complete blocks (not rows)."""
    if not all(isfinite(x) for x in (sd, half_width, block_loss)):
        raise ValueError('nonfinite parameter')
    if sd < 0 or half_width <= 0 or not 0 <= block_loss < 1:
        raise ValueError('invalid planning parameter')
    z = NormalDist().inv_cdf(.975)
    n = max(30, ceil((z * sd / half_width)**2))
    allocated = ceil(n / (1 - block_loss))
    return {'complete_blocks': n, 'allocated_blocks': allocated,
            'participants': 4 * allocated, 'half_width': z * sd / n**.5}


if __name__ == '__main__':
    print('variants', sum(map(len, variants((Path(__file__).parent.parent / 'protocol/t02.md').read_text(encoding='utf-8')).values())))
    for sd in (.1, .2, .3, .5, 1., 2.):
        print(sd, precision_plan(sd, block_loss=.2))
