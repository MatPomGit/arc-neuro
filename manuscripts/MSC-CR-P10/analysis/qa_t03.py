"""Synthetic-only QA and reference allocation; standard library."""
import csv
import hashlib
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

CELLS = [('AI', 'AB'), ('AI', 'BA'), ('CTRL', 'AB'), ('CTRL', 'BA')]
DOMAINS = {'SOURCE', 'EVIDENCE', 'INFERENCE', 'DECISION'}


def allocate(roster, seed):
    groups = defaultdict(list)
    seen = set()
    stages = {}
    for school, cls, stage, pid in roster:
        if not all((school, cls, pid)) or stage not in ('P', 'S') or pid in seen:
            raise ValueError('invalid roster or duplicate ID')
        seen.add(pid)
        key = (school, cls)
        if key in stages and stages[key] != stage:
            raise ValueError('mixed stage in class')
        stages[key] = stage
        groups[key].append(pid)
    rng = random.Random(seed)
    out = []
    for key, ids in sorted(groups.items()):
        ids = sorted(ids)
        rng.shuffle(ids)
        q, rem = divmod(len(ids), 4)
        cells = CELLS * q
        if rem == 2:
            cells += rng.choice([[CELLS[0], CELLS[3]], [CELLS[1], CELLS[2]]])
        else:
            cells += rng.sample(CELLS, rem)
        rng.shuffle(cells)
        out.extend((*key, stages[key], pid, *cell) for pid, cell in zip(ids, cells))
    return sorted(out)


def forms(sequence):
    if sequence not in ('AB', 'BA'):
        raise ValueError('invalid sequence')
    return tuple(sequence)


def score(choice, key, adequate):
    if choice is None:
        return None
    if choice not in 'ABC' or len(choice) != 1 or key not in ('A', 'B', 'C') or not isinstance(adequate, bool):
        raise ValueError('invalid response')
    return int(choice == key) * (1 + int(adequate))


def total(scores):
    if len(scores) != 12 or any(x not in (0, 1, 2, None) for x in scores):
        raise ValueError('invalid scores')
    return None if None in scores else sum(scores)


def qa(bank):
    rows = list(csv.DictReader(bank.open(encoding='utf-8'), delimiter='|'))
    assert len(rows) == 24 and len({r['id'] for r in rows}) == 24
    assert len({r['prompt'] for r in rows}) == 24
    for form in 'AB':
        items = [r for r in rows if r['form'] == form]
        assert len(items) == 12 and Counter(r['domain'] for r in items) == dict.fromkeys(DOMAINS, 3)
        assert Counter(r['key'] for r in items) == dict.fromkeys('ABC', 4)
        for row in items:
            assert all(row[k] for k in ('prompt', 'A', 'B', 'C', 'criterion'))
            assert len({row[k] for k in 'ABC'}) == 3
    for pair in range(1, 13):
        a, b = [next(r for r in rows if r['id'] == f'{f}{pair:02}') for f in 'AB']
        assert a['domain'] == b['domain'] and a['prompt'] != b['prompt']
    roster = [(f'fake-school-{s}', f'class-{n}', s, f'{s}-{n}-{i}')
              for s in ('P', 'S') for n in range(1, 26) for i in range(n)]
    a = allocate(roster, 310)
    assert a == allocate(list(reversed(roster)), 310)
    assert a != allocate(roster, 311)
    assert len(a) == len(roster) == len({r[3] for r in a})
    groups = defaultdict(list)
    for school, cls, stage, pid, arm, seq in a:
        groups[school, cls].append((arm, seq))
        assert forms(seq)[0] != forms(seq)[1]
    for group in groups.values():
        c = Counter(group)
        assert max(c[x] for x in CELLS) - min(c[x] for x in CELLS) <= 1
        for i in (0, 1):
            counts = Counter(x[i] for x in group)
            assert abs(sum(1 if x[i] == CELLS[0][i] else -1 for x in group)) <= 1
    for roster_bad in (roster + [roster[0]], [('s', 'c', 'P', '1'), ('s', 'c', 'S', '2')]):
        try:
            allocate(roster_bad, 310)
        except ValueError:
            pass
        else:
            raise AssertionError('bad roster accepted')
    assert [score('A', 'A', True), score('A', 'A', False), score('B', 'A', True), score(None, 'A', False)] == [2, 1, 0, None]
    assert total([2]*12) == 24 and total([0]*12) == 0 and total([None]+[2]*11) is None
    payload = json.dumps(a, ensure_ascii=True, separators=(',', ':')).encode()
    print(f'PASS: 24 items; {len(groups)} synthetic classes; {len(a)} synthetic pupils; seed=310')
    print('allocation_sha256=' + hashlib.sha256(payload).hexdigest())
    print('bank_sha256=' + hashlib.sha256(bank.read_bytes()).hexdigest())


if __name__ == '__main__':
    qa(Path(__file__).resolve().parents[1] / 'protocol' / 'vignettes_t03.psv')
