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
TARGETS = {"A": (("box", "mark"), ("item", "sort")),
           "B": (("drawer", "close"), ("equipment", "arrange"))}
MESSAGE = "Wykonaj zapamiętaną czynność."
SEQUENCES = (("CA", "TB"), ("TA", "CB"), ("CB", "TA"), ("TB", "CA"))
KINDS = {"context", "intention", "resume", "log_loss", "scenario_failure",
         "presentation_failure", "withdrawal"}
STOP = {"log_loss", "scenario_failure", "withdrawal"}
STOP_PRIORITY = {"log_loss": 0, "scenario_failure": 1, "withdrawal": 2}


def _integer(value, low=0, high=R):
    if type(value) is not int or not low <= value <= high:
        raise ValueError("Invalid integer timestamp or parameter")
    return value


@dataclass(frozen=True)
class Event:
    time: int
    kind: str
    correct: bool = True
    object_id: str | None = None
    operation: str | None = None

    def __post_init__(self):
        _integer(self.time)
        if type(self.kind) is not str or self.kind not in KINDS or type(self.correct) is not bool:
            raise ValueError("Invalid event")
        if any(v is not None and (type(v) is not str or not v) for v in (self.object_id, self.operation)):
            raise ValueError("Invalid action identifier")


def _trace(events):
    events = tuple(events)
    if any(not isinstance(e, Event) for e in events):
        raise ValueError("Expected Event")
    if any(a.time > b.time for a, b in zip(events, events[1:])):
        raise ValueError("Unordered trace")
    # At equal times an observation failure takes precedence over actions.
    return tuple(sorted(events, key=lambda e: (e.time, STOP_PRIORITY.get(e.kind, 3))))


@dataclass(frozen=True)
class Observation:
    """Explicit inclusive last trustworthy millisecond; None means no coverage."""
    last_reliable: int | None
    opportunity_confirmed: bool

    def __post_init__(self):
        if self.last_reliable is not None:
            _integer(self.last_reliable)
        if type(self.opportunity_confirmed) is not bool:
            raise ValueError("Invalid opportunity flag")
        if self.opportunity_confirmed and (self.last_reliable is None or self.last_reliable < A):
            raise ValueError("Opportunity cannot be confirmed before its opening")


def _observed(events, observation):
    trace = _trace(events)
    if not isinstance(observation, Observation):
        raise ValueError("Explicit observation required")
    stop = next((e for e in trace if e.kind in STOP), None)
    last = observation.last_reliable
    if stop is not None and last is not None and last >= stop.time:
        raise ValueError("Reliable coverage must end before stop")
    visible = tuple(e for e in trace if last is not None and e.time <= last)
    return trace, visible, stop, last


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


def reminder(condition, events, delay=None, *, observation):
    """Technical display fixture, not a measurement of actual exposure."""
    trace, visible, stop, last = _observed(events, observation)
    if condition == "C":
        if delay is not None:
            raise ValueError("C does not take a time-rule delay")
        planned = next((e.time for e in visible if e.kind == "context"
                        and e.correct and e.time <= CONTEXT_END), None)
    elif condition == "T" and type(delay) is int and delay in DELAYS:
        planned = delay
    else:
        raise ValueError("Invalid condition or delay")
    if planned is None:
        status = "no_context" if last is not None and last >= CONTEXT_END else "context_unobservable"
        return Reminder(None, None, 0, MESSAGE, status)
    if last is None or planned > last:
        return Reminder(planned, None, 0, MESSAGE, "observation_stopped")
    if any(e.kind == "presentation_failure" and e.time == planned for e in visible):
        return Reminder(planned, None, 0, MESSAGE, "presentation_failure")
    duration = min(EXPOSURE, last + 1 - planned)
    return Reminder(planned, planned, duration, MESSAGE,
                    "displayed" if duration == EXPOSURE else "truncated")


@dataclass(frozen=True)
class Outcome:
    y: int | None
    resume_time: int | None
    resumed: bool
    censor: str
    stop_reason: str | None
    repeats: int
    early: int
    late: int
    wrong: int


def classify(events, *, observation, scenario):
    if type(scenario) is not str or scenario not in TARGETS:
        raise ValueError("Invalid scenario")
    trace, visible, stop, last = _observed(events, observation)
    target, resume_target = TARGETS[scenario]
    def matches(event, expected):
        return event.correct and (event.object_id, event.operation) == expected
    actions = [e for e in visible if e.kind == "intention"]
    valid = [e for e in actions if matches(e, target) and A <= e.time < B]
    if valid and not observation.opportunity_confirmed:
        raise ValueError("Confirmed intention conflicts with unconfirmed opportunity")
    y = (1 if valid else 0 if observation.opportunity_confirmed
         and last is not None and last >= B - 1 else None)
    resumed = next((e.time for e in visible
                    if e.kind == "resume" and matches(e, resume_target)), None)
    reason = None if stop is None else stop.kind
    censor = ("event" if resumed is not None else
              "unobserved" if last is None else
              "administrative" if last == R else reason or "incomplete")
    return Outcome(y, last if resumed is None else resumed,
                   resumed is not None, censor, reason,
                   max(0, len(valid) - 1),
                   sum(matches(e, target) and e.time < A for e in actions),
                   sum(matches(e, target) and e.time >= B for e in actions),
                   sum(not matches(e, target) for e in actions))


def evaluate(condition, scenario, period, events, delay=None, *, observation):
    """Evaluate one synthetic occasion; preserve assignment and raw trace."""
    if type(scenario) is not str or scenario not in SCENARIOS or type(period) is not int or period not in (1, 2):
        raise ValueError("Invalid scenario or period")
    trace = _trace(events)
    return {"condition": condition, "scenario": scenario, "period": period,
            "events": trace, "observation": observation,
            "reminder": reminder(condition, trace, delay, observation=observation),
            "outcome": classify(trace, observation=observation, scenario=scenario)}
