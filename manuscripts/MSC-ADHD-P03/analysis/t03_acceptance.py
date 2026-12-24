"""Offline guard-band evaluation of T03 bench summaries; never authorizes exposure."""
import math

# All metrics are upper-bounded; differences are absolute, isolation is leakage.
METRICS = (
    *(f"{condition}_{ear}_{metric}" for condition in ("A_L", "A_R", "B", "C")
      for ear in ("L", "R") for metric in ("leq_db", "peak_db")),
    "energy_mismatch_L_db", "energy_mismatch_R_db",
    "leakage_L_to_R_db", "leakage_R_to_L_db",
    "spectral_mismatch_db", "onset_error_ms", "offset_error_ms",
    "latency_jitter_ms", "drift_ms", "stop_delay_ms",
)


def finite_number(value):
    return type(value) in (int, float) and abs(value) <= 1e12 and math.isfinite(value)


# Worst-status precedence applies both within one repeat and across repeats.
STATUS_PRECEDENCE = ("FAIL", "NOT_VERIFIED", "INCONCLUSIVE", "PASS")


def worst_status(statuses):
    values = set(statuses)
    return next(s for s in STATUS_PRECEDENCE if s in values)


def evaluate(measurements, limits):
    """Evaluate measured value +/- expanded uncertainty against frozen upper limit.

    Inputs are mappings: metric -> {value, uncertainty}, metric -> upper limit.
    No defaults: missing or malformed evidence is NOT_VERIFIED. A known failure
    dominates missing data. PASS means numerical acceptance only.
    """
    if not isinstance(measurements, dict) or not isinstance(limits, dict):
        raise ValueError("measurements and limits must be mappings")
    if (measurements.keys() | limits.keys()) - set(METRICS):
        raise ValueError("unknown metric")
    checks = {}
    for key in METRICS:
        m, limit = measurements.get(key), limits.get(key)
        status = "NOT_VERIFIED"
        if isinstance(m, dict):
            v, u = m.get("value"), m.get("uncertainty")
            if all(finite_number(x) for x in (v, u, limit)) and u >= 0:
                signed = key.startswith("leakage_") or key.endswith(("_leq_db", "_peak_db"))
                if signed or (v >= 0 and limit >= 0):
                    if v + u <= limit:
                        status = "PASS"
                    elif v - u > limit:
                        status = "FAIL"
                    else:
                        status = "INCONCLUSIVE"
        checks[key] = status
    overall = worst_status(checks.values())
    return {"numeric_acceptance": overall, "checks": checks,
            "physical_qualification": "NOT_VERIFIED", "participant_ready": False}


def evaluate_repeats(repeats, expected_ids, limits):
    """Combine declared repeat summaries conservatively; never pool measurements.

    expected_ids enumerates the distinct repeat identifiers in the planned bench
    configuration. No minimum number, approved limits, or hardware evidence is
    inferred here. Missing planned repeats remain NOT_VERIFIED; a known failure
    in any available repeat dominates missing evidence. Unplanned repeats and
    duplicate planned identifiers are rejected so a bad repeat cannot disappear
    through replacement or averaging. This is still only numerical acceptance.
    """
    if not isinstance(repeats, dict) or not isinstance(expected_ids, (list, tuple)):
        raise ValueError("repeats and expected identifiers must be a mapping and sequence")
    if (not expected_ids or any(not isinstance(key, str) or not key or key != key.strip()
                               for key in expected_ids)
            or len(set(expected_ids)) != len(expected_ids)):
        raise ValueError("expected repeat identifiers must be unique nonempty strings")
    if repeats.keys() - set(expected_ids):
        raise ValueError("unplanned repeat identifier")
    per_repeat = {}
    for key in expected_ids:
        per_repeat[key] = evaluate(repeats.get(key, {}), limits)
    checks = {
        metric: worst_status(item["checks"][metric] for item in per_repeat.values())
        for metric in METRICS
    }
    return {
        "numeric_acceptance": worst_status(checks.values()),
        "checks": checks,
        "repeat_statuses": {key: item["numeric_acceptance"]
                            for key, item in per_repeat.items()},
        "missing_repeats": [key for key in expected_ids if key not in repeats],
        "physical_qualification": "NOT_VERIFIED",
        "participant_ready": False,
    }
