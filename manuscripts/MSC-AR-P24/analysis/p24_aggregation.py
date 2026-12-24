"""Candidate T02 weekly aggregation for pre-coded synthetic diary records."""

CLASSES = frozenset({
    "situation", "attention", "reappraisal", "acceptance", "response", "support",
})


def aggregate(events):
    """Return exposure share and distinct independent strategy count.

    Each event is (exposure, actions): exposure is 0, 1 or None.
    Each action contains nonempty possible independent-class sets (empty
    set means no independently initiated strategy for that action).
    Use separate actions for distinct behaviours. Unknown values are
    represented by alternative possibilities, not by zero.
    """
    if events is None:
        return None, None
    events = tuple(events)
    if not events:
        return None, None
    exposures = []
    possible = {frozenset()}
    for exposure, actions in events:
        if exposure is not None and (type(exposure) is not int or exposure not in (0, 1)):
            raise ValueError("Exposure must be 0, 1 or None")
        exposures.append(exposure)
        for options in actions:
            options = tuple(options)
            if not options:
                raise ValueError("An action needs at least one possible resolution")
            if any(not isinstance(option, frozenset) or len(option) > 1
                   or not option <= CLASSES for option in options):
                raise ValueError("An action resolution must be empty or one known class")
            # At most 2**6 distinct unions: repeated actions do not multiply counts.
            possible = {prior | option for prior in possible for option in options}
    counts = {len(classes) for classes in possible}
    x = None if None in exposures else sum(exposures) / len(events)
    return x, counts.pop() if len(counts) == 1 else None


def aggregate_week(events, confirmed_days, *, minimum_confirmed=6):
    """Apply the proposed day-completeness gate, not a frozen threshold.

    confirmed_days counts days with an evening confirmation, including
    confirmed days with zero qualifying events. Zero events in a complete
    week still leaves both candidate outcomes unobservable.
    """
    if type(confirmed_days) is not int or not 0 <= confirmed_days <= 7:
        raise ValueError("confirmed_days must be an integer from 0 to 7")
    if type(minimum_confirmed) is not int or minimum_confirmed not in (6, 7):
        raise ValueError("Use the proposed 6/7 gate or 7/7 sensitivity gate")
    if confirmed_days < minimum_confirmed:
        return None, None
    return aggregate(events)
