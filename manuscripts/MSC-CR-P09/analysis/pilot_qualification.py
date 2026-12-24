"""Prospective pilot thresholds; no empirical data."""
from t02 import ITEMS, schedule

GROUPS = ("12-14", "15-17")


def qualify(block_groups, responses, paraphrases):
    """Ten planned blocks; responses keyed by (block, slot, item).
    Values are (recognized source, recognized frame, points), or absent.
    Paraphrases keyed by (block, slot), with boolean or None values.
    """
    if set(block_groups.values()) != set(GROUPS) or any(
        list(block_groups.values()).count(g) != 5 for g in GROUPS
    ):
        raise ValueError("expected five blocks per age group")
    ledger = {
        (block, slot, item): (group, a, b)
        for block, group in block_groups.items()
        for slot, row in enumerate(schedule(909, block))
        for item, a, b in row
    }
    people = {(block, slot) for block, slot, _ in ledger}
    if set(responses) - ledger.keys() or set(paraphrases) - people:
        raise ValueError("unknown allocation")
    for a, b, points in responses.values():
        if any(v is not None and (type(v) is not int or v not in (0, 1)) for v in (a, b)):
            raise ValueError("invalid recognition")
        if points is not None and (type(points) is not int or not 0 <= points <= 10):
            raise ValueError("invalid points")
    if any(v is not None and type(v) is not bool for v in paraphrases.values()):
        raise ValueError("invalid paraphrase")
    checks = {}
    def check(name, values, threshold):
        values = list(values)
        n, k = len(values), sum(values)
        checks[name] = dict(correct=k, planned=n, proportion=k/n,
                            passed=100*k >= threshold*n)
    for factor in (0, 1):
        for group in GROUPS:
            check(f"factor{factor}_age_{group}", (
                responses.get(key, (None, None, None))[factor] == info[factor+1]
                for key, info in ledger.items() if info[0] == group), 80)
        for item in ITEMS:
            check(f"factor{factor}_{item}", (
                responses.get(key, (None, None, None))[factor] == info[factor+1]
                for key, info in ledger.items() if key[2] == item), 80)
    check("completeness", (responses.get(key, (None, None, None))[2] is not None
                           for key in ledger), 90)
    for group in GROUPS:
        check(f"paraphrase_{group}", (
            paraphrases.get(key) is True for key in people
            if block_groups[key[0]] == group), 80)
    diagnostics = {}
    for factor in (0, 1):
        def summarize(name, records):
            records = list(records)
            n = len(records)
            correct = sum(responses.get(key, (None, None, None))[factor] == info[factor+1]
                          for key, info in records)
            diagnostics[name] = dict(correct=correct, planned=n, proportion=correct/n)
        for a in (0, 1):
            for b in (0, 1):
                summarize(f"factor{factor}_cell_{a}{b}", ((k, v) for k, v in ledger.items() if v[1:] == (a, b)))
                for group in GROUPS:
                    summarize(f"factor{factor}_age_{group}_cell_{a}{b}", ((k, v) for k, v in ledger.items() if v == (group, a, b)))
        for group in GROUPS:
            for item in ITEMS:
                summarize(f"factor{factor}_age_{group}_{item}", ((k, v) for k, v in ledger.items() if v[0] == group and k[2] == item))
    return {"diagnostics": diagnostics, "status": "PASS" if all(c["passed"] for c in checks.values()) else "REVISE",
            "checks": checks}
