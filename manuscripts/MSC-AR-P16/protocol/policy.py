"""Offline synthetic policy model. Not a participant-facing safety system."""
from dataclasses import dataclass
from math import isfinite


def number(value, low, high):
    return type(value) in (int, float) and isfinite(value) and low <= value <= high


@dataclass(frozen=True)
class Config:
    minimum: int
    maximum: int
    low_accuracy: float
    high_accuracy: float
    frustration_signal: float
    stop_threshold: float
    max_blocks: int

    def __post_init__(self):
        if not (type(self.minimum) is int and type(self.maximum) is int
                and self.minimum < self.maximum
                and number(self.low_accuracy, 0, 1)
                and number(self.high_accuracy, 0, 1)
                and self.low_accuracy < self.high_accuracy
                and number(self.frustration_signal, 0, 10)
                and number(self.stop_threshold, 0, 10)
                and self.frustration_signal < self.stop_threshold
                and type(self.max_blocks) is int and self.max_blocks > 0):
            raise ValueError("invalid synthetic configuration")


@dataclass(frozen=True)
class State:
    level: int
    blocks: int = 0
    stopped: bool = False


@dataclass(frozen=True)
class Decision:
    state: State
    reason: str


def step(config, state, group, *, accuracy, frustration, safety_ok,
         stop_requested=False, adverse_event=False):
    """Pure transition at block boundary; all input is synthetic."""
    if state.stopped:
        return Decision(state, "already_stopped")
    if (type(state.level) is not int or
            not config.minimum <= state.level <= config.maximum or
            type(state.blocks) is not int or state.blocks < 0):
        raise ValueError("invalid state")
    def stop(reason):
        return Decision(State(state.level, state.blocks, True), reason)
    if (safety_ok is not True or stop_requested is not False
            or adverse_event is not False
            or not number(frustration, 0, 10)):
        return stop("safety")
    if frustration >= config.stop_threshold:
        return stop("threshold")
    if state.blocks + 1 >= config.max_blocks:
        return stop("block_limit")
    if group not in ("R", "W", "S"):
        return stop("invalid_group")
    if not number(accuracy, 0, 1):
        return stop("invalid_accuracy")
    delta = 0
    reason = "static"
    if group != "S":
        delta = (1 if accuracy >= config.high_accuracy else
                 -1 if accuracy <= config.low_accuracy else 0)
        reason = "performance"
        if frustration >= config.frustration_signal:
            delta = -1 if group == "R" else min(delta, 0)
            reason = "frustration"
    level = max(config.minimum, min(config.maximum, state.level + delta))
    return Decision(State(level, state.blocks + 1), reason)
