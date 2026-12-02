"""Synthetic task bank and threshold-specific scoring. No participant interface."""
from itertools import permutations
from random import Random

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


def score(events, complete_until, target, *, flags=(), thresholds=THRESHOLDS):
    """Return {h: (Y or None, reason)}. Seconds relative to unlock.
    Event tuples: (time, sequence, event_id, kind, value).
    Stop/cue/technical events take precedence at an unresolved boundary.
    A verified earlier result survives a later stop; no continuation required.
    complete_until certifies continuous valid telemetry, not merely last event.
    """
    flags = set(flags)
    unknown = flags - set(PRIORITY)
    if unknown:
        raise ValueError(f"Unknown flags: {unknown}")
    structural = set(PRIORITY[:4]) & flags
    if structural:
        reason = next(k for k in PRIORITY if k in structural)
        return {h: (None, reason) for h in thresholds}
    by_id = {}
    for e in events:
        t, seq, eid, kind, value = e
        if t < 0:
            continue
        if kind not in ("action", "SAFETY_STOP", "REFUSAL", "CUE", "TECHNICAL"):
            continue
        if eid in by_id and by_id[eid] != e:
            # Conflict makes chronology at and after the earliest conflict invalid.
            complete_until = min(complete_until, min(t, by_id[eid][0]))
            flags.add("TECHNICAL")
        else:
            by_id[eid] = e
    ordered = sorted(by_id.values(), key=lambda e: (e[0], e[1]))
    # No reliable order for distinct events with the same sequence/time.
    for left, right in zip(ordered, ordered[1:]):
        if left[:2] == right[:2]:
            complete_until = min(complete_until, left[0])
            flags.add("TECHNICAL")
    result = {}
    for h in thresholds:
        value, reason = None, None
        for t, seq, eid, kind, card in ordered:
            if t > h:
                break
            if t > complete_until or (t == complete_until and "TECHNICAL" in flags):
                reason = "TECHNICAL"
                break
            if kind != "action":
                reason = kind
                break
            value = int(card == target)
            break
        if value is None and reason is None:
            if complete_until >= h and not (complete_until == h and "TECHNICAL" in flags):
                value = 0
            else:
                reason = next((k for k in PRIORITY[4:] if k in flags), "INCOMPLETE")
        result[h] = (value, reason if value is None else "OK")
    return result
