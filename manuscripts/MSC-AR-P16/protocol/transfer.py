"""Offline synthetic classification for T04; not acquisition software."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Outcome:
    value: int | None
    reason: str
    interruption: str | None = None


def classify(*, observed_ms, correct_ms=None, interruption=None):
    """Times are integer milliseconds relative to availability of action.
    interruption occurs at observed_ms; ties favor interruption.
    Withdrawal suppresses the outcome regardless of timing.
    """
    if type(observed_ms) is not int or observed_ms < 0:
        raise ValueError("invalid observation duration")
    if correct_ms is not None and (type(correct_ms) is not int
            or not 0 <= correct_ms <= observed_ms):
        raise ValueError("invalid response time")
    if interruption not in (None, "safety", "withdrawal", "technical"):
        raise ValueError("invalid interruption")
    if interruption == "withdrawal":
        return Outcome(None, "withdrawal", interruption)
    if (correct_ms is not None and correct_ms <= 30000
            and (interruption is None or correct_ms < observed_ms)):
        return Outcome(1, "correct", interruption)
    if observed_ms > 30000 or (observed_ms == 30000 and interruption is None):
        return Outcome(0, "window_complete", interruption)
    return Outcome(None, interruption or "incomplete", interruption)


def visit_window(elapsed_ms):
    """Elapsed time since T0; proposed inclusive 6–8 day window."""
    if elapsed_ms is None:
        return "absent"
    if type(elapsed_ms) is not int or elapsed_ms < 0:
        raise ValueError("invalid elapsed time")
    day = 86400000
    return "in_window" if 6 * day <= elapsed_ms <= 8 * day else "outside_window"
