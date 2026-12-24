"""Candidate agreement diagnostics for one binary coding dimension.

Use once per class and for independently initiated status, before adjudication.
Rows contain (synthetic or deidentified person ID, code A, code B).
"""
from collections import defaultdict
from random import Random


def agreement(rows):
    counts = [0, 0, 0, 0]  # 00, 01, 10, 11
    missing = 0
    for a, b in rows:
        if any(c is not None and (type(c) is not int or c not in (0, 1)) for c in (a, b)):
            raise ValueError("Binary code must be 0, 1 or None")
        if a is None or b is None:
            missing += 1
        else:
            counts[2 * a + b] += 1
    n00, n01, n10, n11 = counts
    n = sum(counts)
    if n == 0:
        return dict(counts=counts, paired=n, missing=missing, observed=None, kappa=None)
    observed = (n00 + n11) / n
    a1, b1 = n10 + n11, n01 + n11
    # Candidate protocol: constant coding by either rater is unqualified,
    # even if a conventional kappa could numerically be calculated.
    kappa = None
    if 0 < a1 < n and 0 < b1 < n:
        expected = (a1 * b1 + (n - a1) * (n - b1)) / n**2
        kappa = (observed - expected) / (1 - expected)
    return dict(counts=counts, paired=n, missing=missing, observed=observed, kappa=kappa)


def _quantile(values, q):
    rank = (len(values) - 1) * q
    low = int(rank)
    high = min(low + 1, len(values) - 1)
    return values[low] + (rank - low) * (values[high] - values[low])


def cluster_bootstrap(rows, *, reps=2000, seed=24012026):
    """Resample whole persons, preserving repeated observations/cluster multiplicity.

    Percentiles use estimable replicates only; always report their denominator.
    No qualification gate is implied by an interval or a point estimate.
    """
    if type(reps) is not int or reps < 1:
        raise ValueError("reps must be a positive integer")
    groups = defaultdict(list)
    for person, a, b in rows:
        if not isinstance(person, str) or not person:
            raise ValueError("Person must have a nonempty pseudonymous string key")
        groups[person].append((a, b))
    keys = sorted(groups)
    point = agreement(pair for k in keys for pair in groups[k])
    rng = Random(seed)
    values = []
    if len(keys) >= 2:
        for _ in range(reps):
            draw = [rng.choice(keys) for _ in keys]
            stat = agreement(pair for k in draw for pair in groups[k])["kappa"]
            if stat is not None:
                values.append(stat)
    values.sort()
    interval = None
    if len(values) >= 2:
        interval = [_quantile(values, .025), _quantile(values, .975)]
    return dict(point=point, persons=len(keys), reps=reps, estimable=len(values),
                unestimable=reps - len(values), conditional_percentiles=interval,
                seed=seed)
