"""Reference timing and availability checks; no acquisition or facial inference."""
from dataclasses import dataclass
from enum import Enum


class Cutoff(str, Enum):
    ACCEPT = "accept"
    WRONG_SESSION = "wrong_session"
    UNKNOWN_CLOCK = "unknown_clock"
    WRONG_CLOCK = "wrong_clock"
    UNKNOWN_TIME = "unknown_time"
    INVALID_TIME = "invalid_time"
    INVALID_ORDER = "invalid_order"
    AT_OR_AFTER_CUTOFF = "at_or_after_cutoff"


class CameraState(str, Enum):
    AVAILABLE = "available"
    DECLINED = "declined"
    DISABLED = "disabled"
    REAR_CAMERA = "rear_camera"
    SENSOR_UNAVAILABLE = "sensor_unavailable"
    TRACKING_FAILURE = "tracking_failure"
    INSUFFICIENT_REFERENCE = "insufficient_reference"
    PROFILE_CHANGED = "profile_changed"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class FeatureTiming:
    session_id: str
    latest_sample_ms: int | None
    window_end_ms: int | None
    available_ms: int | None
    clock_id: str | None


def qualify(feature: FeatureTiming, session_id: str,
            presentation_ms: int | None, *, clock_id: str | None,
            prediction_ms: int | None) -> Cutoff:
    """Fail closed; all times are nonnegative integer monotonic session ms.

    Clock IDs must identify a single monotonic epoch, changing on reset.
    Caller must supply verified provenance and actual prediction completion.
    This function cannot establish physical display onset.
    """
    if not session_id or feature.session_id != session_id:
        return Cutoff.WRONG_SESSION
    if not isinstance(clock_id, str) or not clock_id.strip() or not isinstance(feature.clock_id, str) or not feature.clock_id.strip():
        return Cutoff.UNKNOWN_CLOCK
    if feature.clock_id != clock_id:
        return Cutoff.WRONG_CLOCK
    times = (feature.latest_sample_ms, feature.window_end_ms,
             feature.available_ms, prediction_ms, presentation_ms)
    if any(t is None for t in times):
        return Cutoff.UNKNOWN_TIME
    if any(type(t) is not int or t < 0 for t in times):
        return Cutoff.INVALID_TIME
    sample, end, available, prediction, cutoff = times
    if not sample <= end <= available <= prediction:
        return Cutoff.INVALID_ORDER
    if prediction >= cutoff:
        return Cutoff.AT_OR_AFTER_CUTOFF
    return Cutoff.ACCEPT


def camera_eligible(state: CameraState, timing: FeatureTiming,
                    session_id: str, presentation_ms: int | None, *,
                    clock_id: str | None, prediction_ms: int | None) -> bool:
    """Optional facial features only; never gates core task participation."""
    return state is CameraState.AVAILABLE and (
        qualify(timing, session_id, presentation_ms, clock_id=clock_id,
                prediction_ms=prediction_ms) is Cutoff.ACCEPT
    )


def paired_eligible(common: tuple[FeatureTiming, ...],
                    facial: tuple[FeatureTiming, ...],
                    state: CameraState, session_id: str,
                    presentation_ms: int | None, *, clock_id: str | None,
                    base_prediction_ms: int | None,
                    extended_prediction_ms: int | None) -> bool:
    """Check a shared set of common inputs and all additional facial inputs.

    Both predictions must finish before the same scheduled presentation.
    This checks timing metadata, not actual model inputs, feature values,
    physical display onset, or participant/device qualification. The caller
    must verify that the common inputs really are identical in both models.
    """
    if not common or not facial or state is not CameraState.AVAILABLE:
        return False
    return (
        all(qualify(feature, session_id, presentation_ms, clock_id=clock_id,
                    prediction_ms=prediction_ms) is Cutoff.ACCEPT
            for prediction_ms in (base_prediction_ms, extended_prediction_ms)
            for feature in common)
        and all(camera_eligible(state, feature, session_id, presentation_ms,
                                clock_id=clock_id,
                                prediction_ms=extended_prediction_ms)
                for feature in facial)
    )
