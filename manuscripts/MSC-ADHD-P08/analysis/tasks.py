"""Synthetic task bank and threshold-specific scoring. No participant interface."""
from itertools import permutations
from random import Random
from math import isfinite
from numbers import Real, Integral

FORMS = ("A", "B", "C")
SEQUENCES = tuple(permutations(FORMS))
THRESHOLDS = (20, 30, 45)
PRIORITY = ("DATA_NOT_PERMITTED", "UNDEFINED", "VISIT_ABSENT",
            "OUT_OF_WINDOW", "SAFETY_STOP", "REFUSAL", "CUE",
            "TECHNICAL", "INCOMPLETE")


def task_bank(seed=20261202):
    """Equivalent by construction, not psychometrically validated.
    Each card set is unique; the target is assigned before interruption.
    """
    rng = Random(seed)
    bank = []
    for form in FORMS:
        positions = [0, 1, 2, 3] * 2
        rng.shuffle(positions)
        for slot in range(12):
            cards = [f"{form}-{slot:02d}-{k}" for k in range(4)]
            rng.shuffle(cards)
            pos = positions[slot] if slot < 8 else rng.randrange(4)
            bank.append(dict(form=form, slot=slot, interrupted=slot < 8,
                             interruption_s=10 if slot < 8 else 0,
                             cards=cards, target=cards[pos]))
    return bank


def score(events, complete_until, target, *, flags=(), thresholds=THRESHOLDS,
          allowed_cards=None):
    """Score only certified telemetry; untimed invalidation flags are conservative.
    Event tuple: (seconds from unlock, sequence, ID, kind, value).
    """
    flags = set(flags)
    if flags - set(PRIORITY):
        raise ValueError("Unknown flags")
    if flags:
        reason = next(k for k in PRIORITY if k in flags)
        return {h: (None, reason) for h in thresholds}
    def valid_time(t):
        return isinstance(t, Real) and not isinstance(t, bool) and isfinite(t)
    if not valid_time(complete_until) or complete_until < 0:
        return {h: (None, "TECHNICAL") for h in thresholds}
    if allowed_cards is not None and target not in allowed_cards:
        raise ValueError("Target outside card bank")
    by_id, invalid_at = {}, float("inf")
    for e in events:
        t, seq, eid, kind, value = e
        if not valid_time(t):
            invalid_at = 0
            continue
        if t < 0:
            if kind != "action":
                invalid_at = 0
            continue
        if (not isinstance(seq, Integral) or isinstance(seq, bool) or seq < 0
                or not isinstance(eid, str) or not eid
                or kind not in ("action", "SAFETY_STOP", "REFUSAL", "CUE", "TECHNICAL")
                or (kind == "action" and (not isinstance(value, str) or not value
                    or (allowed_cards is not None and value not in allowed_cards)))):
            invalid_at = min(invalid_at, t)
            continue
        if eid in by_id and by_id[eid] != e:
            invalid_at = min(invalid_at, t, by_id[eid][0])
        else:
            by_id[eid] = e
    ordered = sorted(by_id.values(), key=lambda e: (e[0], e[1]))
    for left, right in zip(ordered, ordered[1:]):
        if left[1] >= right[1]:
            invalid_at = min(invalid_at, left[0])
    result = {}
    for h in thresholds:
        value, reason = None, None
        for t, seq, eid, kind, card in ordered:
            if t > h:
                break
            if t >= invalid_at or t > complete_until:
                reason = "TECHNICAL"
                break
            if kind != "action":
                reason = kind
                break
            value = int(card == target)
            break
        if value is None and reason is None:
            if invalid_at <= h:
                reason = "TECHNICAL"
            elif complete_until >= h:
                value = 0
            else:
                reason = "INCOMPLETE"
        result[h] = (value, reason if value is None else "OK")
    return result
