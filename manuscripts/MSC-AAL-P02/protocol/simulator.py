"""Technical reference model for MSC-AAL-P02; no participant data."""
from dataclasses import dataclass
from random import Random

CONTROLS = ("light", "vent", "heat", "alarm")
# Fixed labels, positions and available actions in both variants.
SCENARIOS = {
    "simple_light": ("light",),
    "simple_vent": ("vent",),
    "complex_light": ("light", "vent", "heat"),
    "complex_vent": ("vent", "light", "heat"),
}
WILLIAMS = ((0, 1, 3, 2), (1, 2, 0, 3), (2, 3, 1, 0), (3, 0, 2, 1))
CONDITIONS = (("S", 0), ("A", 0), ("S", 1), ("A", 1))


def allocation(index):
    """Eight allocation slots cross scenario identity with interface."""
    if type(index) is not int or index < 0:
        raise ValueError("invalid allocation index")
    row, rotation = index % 4, (index // 4) % 2
    result = []
    for condition in WILLIAMS[row]:
        variant, complexity = CONDITIONS[condition]
        names = tuple(n for n, steps in SCENARIOS.items()
                      if (len(steps) > 1) == bool(complexity))
        result.append((variant, names[(int(variant == "A") + rotation) % 2]))
    return tuple(result)


def allocation_schedule(n, seed):
    """Return prospective slot IDs; full blocks of 8, optional balanced final 4.

    Use a separately recorded seed for each cohort. No participant outcomes
    enter this technical generator; preserve the generated schedule itself.
    """
    if type(n) is not int or n <= 0 or n % 20:
        raise ValueError("n must be a positive multiple of 20")
    if type(seed) is not int or seed < 0:
        raise ValueError("seed must be a nonnegative integer")
    rng = Random(seed)
    slots = []
    for _ in range(n // 8):
        block = list(range(8))
        rng.shuffle(block)
        slots.extend(block)
    if n % 8:
        rotated = set(rng.sample(range(4), 2))
        block = [row + 4 * (row in rotated) for row in range(4)]
        rng.shuffle(block)
        slots.extend(block)
    return tuple(slots)


@dataclass(frozen=True)
class Event:
    time_ms: int
    action: str


def presentation(scenario, variant, position=0):
    """Return fixed control layout and context highlight before any action."""
    if scenario not in SCENARIOS or variant not in ("S", "A"):
        raise ValueError("unknown scenario or variant")
    steps = SCENARIOS[scenario]
    if type(position) is not int or not 0 <= position <= len(steps):
        raise ValueError("invalid scenario position")
    state = tuple((control, control in steps[:position]) for control in CONTROLS)
    highlight = steps[position] if variant == "A" and position < len(steps) else None
    return {"controls": CONTROLS, "state": state, "highlight": highlight}


def replay(scenario, variant, events, end_ms, reason="timeout"):
    """Replay explicit relative timestamps, never the system clock.

    All times are synthetic technical inputs, not human measurements.
    """
    if scenario not in SCENARIOS or variant not in ("S", "A"):
        raise ValueError("unknown scenario or variant")
    if type(end_ms) is not int or end_ms < 0:
        raise ValueError("invalid end time")
    if reason not in ("timeout", "withdrawal", "fault"):
        raise ValueError("invalid termination reason")
    steps = SCENARIOS[scenario]
    state = dict.fromkeys(CONTROLS, False)
    position = errors = previous = 0
    trace = []
    goal_ms = None
    for event in events:
        if goal_ms is not None:
            raise ValueError("event after success")
        if (type(event.time_ms) is not int or
                not previous <= event.time_ms <= end_ms):
            raise ValueError("invalid event timestamp")
        if event.action not in CONTROLS:
            raise ValueError("unknown control")
        previous = event.time_ms
        expected = steps[position]
        highlight = presentation(scenario, variant, position)["highlight"]
        # Alarm is a prohibited action. Other out-of-order actions are
        # rejected by the same state machine in both variants.
        critical = event.action == "alarm"
        errors += int(critical)
        accepted = event.action == expected
        if accepted:
            state[event.action] = True
            position += 1
        trace.append({"time_ms": event.time_ms, "action": event.action,
                      "controls": CONTROLS, "highlight": highlight,
                      "accepted": accepted, "critical": critical,
                      "state": tuple(state.items())})
        if position == len(steps):
            goal_ms = event.time_ms
    if goal_ms is not None and end_ms != goal_ms:
        raise ValueError("successful trial must end at goal")
    return {"scenario": scenario, "variant": variant,
            "initial_view": presentation(scenario, variant),
            "final_view": presentation(scenario, variant, position),
            "trace": trace, "state": tuple(state.items()),
            "success": goal_ms is not None, "critical_errors": errors,
            "exposure_ms": end_ms, "goal_ms": goal_ms,
            "termination": "success" if goal_ms is not None else reason}
