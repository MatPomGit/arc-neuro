"""Descriptive support diagnostics, not the primary GLMM."""


def summarize(rows, groups, bank):
    """Rows: (group, person, item, initial_correct, advice_correct, final_correct).

    Correctness is binary; final_correct=None denotes missing response.
    """
    groups, bank = set(groups), set(bank)
    if not groups or not bank:
        raise ValueError("Empty group or bank definition")
    cells = {(g, a): [0, 0, 0, set(), set()] for g in groups for a in (0, 1)}
    seen = set()
    for g, person, item, b, a, f in rows:
        if g not in groups or item not in bank or b not in (0, 1) or a not in (0, 1) or f not in (0, 1, None):
            raise ValueError("Invalid trial")
        key = (person, item)
        if key in seen:
            raise ValueError("Duplicate trial")
        seen.add(key)
        if b == a:
            continue
        cell = cells[g, a]
        if f is None:
            cell[2] += 1
            continue
        cell[0] += int(f == a)
        cell[1] += 1
        cell[3].add(person)
        cell[4].add(item)
    result = {}
    for (g, a), (n, d, missing, persons, items) in cells.items():
        result[g, a] = dict(numerator=n, denominator=d, missing=missing,
                            persons=len(persons), items=sorted(items),
                            coverage=len(items)/len(bank),
                            proportion=n/d if d else None)
    return result, all(c["denominator"] and c["coverage"] == 1 for c in result.values())
