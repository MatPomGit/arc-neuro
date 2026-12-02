"""Deterministic technical fixtures for MSC-AAL-P08; not human data."""
from dataclasses import dataclass
from random import Random

INTERRUPTION = 30000
A, B, R = 10000, 60000, 90000
EXPOSURE = 5000
CONTEXT_END = B - EXPOSURE
DELAYS = (15000, 25000, 35000, 45000)
SCENARIOS = {
    "A": ("segregowanie przedmiotów", "oznacz pudełko", "odłóż kolejny przedmiot"),
    "B": ("układanie wyposażenia", "zamknij szufladę", "ustaw kolejny element"),
}
MESSAGE = "Wykonaj zapamiętaną czynność."
SEQUENCES = (("CA", "TB"), ("TA", "CB"), ("CB", "TA"), ("TB", "CA"))
KINDS = {"context", "intention", "resume", "log_loss", "scenario_failure",
         "presentation_failure", "withdrawal"}
STOP = {"log_loss", "scenario_failure", "withdrawal"}


def _integer(value, low=0, high=R):
    if type(value) is not int or not low <= value <= high:
        raise ValueError("Invalid integer timestamp or parameter")
    return value


@dataclass(frozen=True)
class Event:
    time: int
    kind: str
    correct: bool = True

    def __post_init__(self):
        _integer(self.time)
        if self.kind not in KINDS or type(self.correct) is not bool:
            raise ValueError("Invalid event")


def _trace(events):
    events = tuple(events)
    if any(not isinstance(e, Event) for e in events):
        raise ValueError("Expected Event")
    if any(a.time > b.time for a, b in zip(events, events[1:])):
        raise ValueError("Unordered trace")
    # At equal times an observation failure takes precedence over actions.
    return tuple(sorted(events, key=lambda e: (e.time, e.kind not in STOP)))


def assignments(blocks, seed):
    """Shuffle complete four-person blocks; never infer participant count."""
    _integer(blocks, 1, 100000)
    if type(seed) is not int:
        raise ValueError("Invalid seed")
    rng = Random(seed)
    result = []
    for _ in range(blocks):
        block = list(SEQUENCES)
        rng.shuffle(block)
        result.extend(block)
    return tuple(result)


def reference_delays(seed):
    if type(seed) is not int:
        raise ValueError("Invalid seed")
    values = list(DELAYS)
    Random(seed).shuffle(values)
    return tuple(values)


@dataclass(frozen=True)
class Reminder:
    planned: int | None
    displayed: int | None
    duration: int
    message: str
    status: str


def reminder(condition, events, delay=None):
    """The time rule never reads context to choose its scheduled time."""
    trace = _trace(events)
    if condition == "C":
        if delay is not None:
            raise ValueError("C does not take a time-rule delay")
        planned = next((e.time for e in trace
                        if e.kind == "context" and e.correct
                        and e.time <= CONTEXT_END), None)
    elif condition == "T" and type(delay) is int and delay in DELAYS:
        planned = delay
    else:
        raise ValueError("Invalid condition or delay")
    if planned is None:
        return Reminder(None, None, 0, MESSAGE, "no_context")
    if any(e.kind in STOP and e.time <= planned for e in trace):
        return Reminder(planned, None, 0, MESSAGE, "observation_stopped")
    if any(e.kind == "presentation_failure" and e.time == planned for e in trace):
        return Reminder(planned, None, 0, MESSAGE, "presentation_failure")
    end = min((e.time for e in trace if e.kind in STOP and e.time > planned),
              default=R)
    return Reminder(planned, planned, min(EXPOSURE, end - planned), MESSAGE,
                    "displayed" if end >= planned + EXPOSURE else "truncated")


@dataclass(frozen=True)
class Outcome:
    y: int | None
    resume_time: int
    resumed: bool
    censor: str
    stop_reason: str | None
    repeats: int
    early: int
    late: int
    wrong: int


def classify(events):
    trace = _trace(events)
    stop = next((e for e in trace if e.kind in STOP), None)
    observed = tuple(e for e in trace if stop is None or e.time < stop.time)
    end = R if stop is None else stop.time
    actions = [e for e in observed if e.kind == "intention"]
    valid = [e for e in actions if e.correct and A <= e.time < B]
    scenario_failed = stop is not None and stop.kind == "scenario_failure" and end < B
    y = 1 if valid else (0 if end >= B and not scenario_failed else None)
    resumed = next((e.time for e in observed
                    if e.kind == "resume" and e.correct), None)
    censor = ("event" if resumed is not None else
              "administrative" if stop is None else stop.kind)
    return Outcome(y, end if resumed is None else resumed, resumed is not None,
                   censor, None if stop is None else stop.kind,
                   max(0, len(valid) - 1),
                   sum(e.correct and e.time < A for e in actions),
                   sum(e.correct and e.time >= B for e in actions),
                   sum(not e.correct for e in actions))


def evaluate(condition, scenario, period, events, delay=None):
    """Evaluate one synthetic occasion; preserve assignment and raw trace."""
    if scenario not in SCENARIOS or type(period) is not int or period not in (1, 2):
        raise ValueError("Invalid scenario or period")
    trace = _trace(events)
    return {"condition": condition, "scenario": scenario, "period": period,
            "events": trace, "reminder": reminder(condition, trace, delay),
            "outcome": classify(trace)}
