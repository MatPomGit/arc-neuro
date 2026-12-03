"""Offline synthetic policy model. Not a participant-facing safety system."""
from dataclasses import dataclass


def number(value, low, high):
    return type(value) in (int, float) and low <= value <= high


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
    completed: bool = False


@dataclass(frozen=True)
class Decision:
    state: State
    reason: str


def step(config, state, group, *, accuracy, frustration, safety_ok,
         stop_requested=False, adverse_event=False):
    """Pure transition at block boundary; all input is synthetic."""
    if (type(state.level) is not int or
            not config.minimum <= state.level <= config.maximum or
            type(state.blocks) is not int or not 0 <= state.blocks <= config.max_blocks
            or type(state.stopped) is not bool
            or type(state.completed) is not bool
            or (state.stopped and state.completed)
            or (state.completed and state.blocks != config.max_blocks)
            or (not state.completed and not state.stopped and state.blocks == config.max_blocks)):
        raise ValueError("invalid state")
    if state.stopped:
        return Decision(state, "already_stopped")
    if state.completed:
        return Decision(state, "already_completed")
    blocks = state.blocks + 1
    def stop(reason):
        return Decision(State(state.level, blocks, stopped=True), reason)
    if (safety_ok is not True or stop_requested is not False
            or adverse_event is not False
            or not number(frustration, 0, 10)):
        return stop("safety")
    if frustration >= config.stop_threshold:
        return stop("threshold")
    if group not in ("R", "W", "S"):
        return stop("invalid_group")
    if not number(accuracy, 0, 1):
        return stop("invalid_accuracy")
    if blocks == config.max_blocks:
        return Decision(State(state.level, blocks, completed=True), "block_limit")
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
    return Decision(State(level, blocks), reason)
