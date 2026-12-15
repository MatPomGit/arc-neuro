"""Summarize matched engineering runs, not hardware qualification."""
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class RunSummary:
    run_id: str
    profile_id: str
    build_id: str
    scenario_id: str
    camera_on: bool
    hard_checks_passed: bool
    frame_p95_ms: float
    schedule_abs_p95_ms: float
    eligible_occasions: int
    usable_camera_occasions: int


@dataclass(frozen=True)
class PairDelta:
    frame_p95_delta_ms: float
    schedule_abs_p95_delta_ms: float
    camera_usable: int
    camera_eligible: int

    @property
    def camera_coverage(self) -> float | None:
        if self.camera_eligible == 0:
            return None
        return self.camera_usable / self.camera_eligible


def _validate(run: RunSummary) -> None:
    for value in (run.run_id, run.profile_id, run.build_id, run.scenario_id):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("missing run identity")
    if type(run.camera_on) is not bool or run.hard_checks_passed is not True:
        raise ValueError("unknown camera condition or hard checks not passed")
    for value in (run.frame_p95_ms, run.schedule_abs_p95_ms):
        if type(value) not in (int, float) or not isfinite(value) or value < 0:
            raise ValueError("invalid timing summary")
    n, k = run.eligible_occasions, run.usable_camera_occasions
    if type(n) is not int or type(k) is not int or not 0 <= k <= n:
        raise ValueError("invalid opportunity counts")
    if not run.camera_on and k != 0:
        raise ValueError("camera-off run reports usable camera occasions")


def paired_benchmark_delta(off: RunSummary, on: RunSummary) -> PairDelta:
    """Return camera-on minus camera-off timing and on-run coverage.

    Input IDs must refer to the same engineering device/profile, frozen
    build/configuration and deterministic scenario. Hard checks must be
    established by the P01 benchmark; this function cannot establish them.
    Rejected pairs remain in the upstream audit denominator. No numerical
    acceptance thresholds or physical display-latency claims are implied.
    """
    _validate(off)
    _validate(on)
    if off.camera_on or not on.camera_on or off.run_id == on.run_id:
        raise ValueError("expected distinct off/on runs")
    if (off.profile_id, off.build_id, off.scenario_id) != (
        on.profile_id, on.build_id, on.scenario_id
    ):
        raise ValueError("unmatched engineering conditions")
    return PairDelta(
        on.frame_p95_ms - off.frame_p95_ms,
        on.schedule_abs_p95_ms - off.schedule_abs_p95_ms,
        on.usable_camera_occasions,
        on.eligible_occasions,
    )
