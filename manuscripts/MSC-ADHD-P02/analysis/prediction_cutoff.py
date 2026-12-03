"""Reference timing and availability checks; no acquisition or facial inference."""
from dataclasses import dataclass
from enum import Enum


class Cutoff(str, Enum):
    ACCEPT = "accept"
    WRONG_SESSION = "wrong_session"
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


def qualify(feature: FeatureTiming, session_id: str,
            presentation_ms: int | None) -> Cutoff:
    """Fail closed; all times are nonnegative integer monotonic session ms.

    Caller must supply the actual presentation time and verified common clock
    domain. This function cannot establish physical display onset.
    """
    if not session_id or feature.session_id != session_id:
        return Cutoff.WRONG_SESSION
    times = (feature.latest_sample_ms, feature.window_end_ms,
             feature.available_ms, presentation_ms)
    if any(t is None for t in times):
        return Cutoff.UNKNOWN_TIME
    if any(type(t) is not int or t < 0 for t in times):
        return Cutoff.INVALID_TIME
    sample, end, available, cutoff = times
    if not sample <= end <= available:
        return Cutoff.INVALID_ORDER
    if max(sample, end, available) >= cutoff:
        return Cutoff.AT_OR_AFTER_CUTOFF
    return Cutoff.ACCEPT


def camera_eligible(state: CameraState, timing: FeatureTiming,
                    session_id: str, presentation_ms: int | None) -> bool:
    """Optional facial features only; never gates core task participation."""
    return state is CameraState.AVAILABLE and (
        qualify(timing, session_id, presentation_ms) is Cutoff.ACCEPT
    )
