"""Descriptive support diagnostics, not the primary GLMM."""


def summarize(rows, groups, bank):
    """Rows: (group, person, item, initial_correct, advice_correct, final_correct).

    Binary-choice tasks only: exactly two options, one correct. The final
    choice must retain the initial answer or accept the advice. Correctness
    alone cannot identify acceptance for tasks with more than two options.
    final_correct=None denotes missing response.
    Baseline counts include all recorded initial decisions for each group/advice
    cell, irrespective of disagreement or final missingness. Group baseline
    accuracy uses the sum of these numerators divided by the summed denominators.
    Missing-outcome bounds assign all missing discordant trials to 0 or 1.
    They describe raw cell proportions, not standardized GLMM predictions.
    """
    groups, bank = set(groups), set(bank)
    if not groups or not bank:
        raise ValueError("Empty group or bank definition")
    cells = {(g, a): [0, 0, 0, set(), set()] for g in groups for a in (0, 1)}
    baseline = {(g, a): [0, 0] for g in groups for a in (0, 1)}
    seen = set()
    person_groups = {}
    for g, person, item, b, a, f in rows:
        if g not in groups or item not in bank or b not in (0, 1) or a not in (0, 1) or f not in (0, 1, None):
            raise ValueError("Invalid trial")
        key = (person, item)
        if key in seen:
            raise ValueError("Duplicate trial")
        seen.add(key)
        if person in person_groups and person_groups[person] != g:
            raise ValueError("Participant assigned to inconsistent groups")
        person_groups[person] = g
        baseline[g, a][0] += int(b)
        baseline[g, a][1] += 1
        if b == a:
            if f is not None and f != b:
                raise ValueError("Concordant binary choice cannot change")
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
        bn, bd = baseline[g, a]
        total = d + missing
        result[g, a] = dict(numerator=n, denominator=d, missing=missing,
                            persons=len(persons), items=sorted(items),
                            coverage=len(items)/len(bank),
                            proportion=n/d if d else None,
                            missing_lower=n/total if total else None,
                            missing_upper=(n+missing)/total if total else None,
                            baseline_numerator=bn, baseline_denominator=bd,
                            baseline_proportion=bn/bd if bd else None)
    return result, all(c["denominator"] and c["coverage"] == 1 for c in result.values())
