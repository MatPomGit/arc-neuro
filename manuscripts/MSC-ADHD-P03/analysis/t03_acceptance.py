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
    values = set(checks.values())
    overall = next(s for s in ("FAIL", "NOT_VERIFIED", "INCONCLUSIVE", "PASS") if s in values)
    return {"numeric_acceptance": overall, "checks": checks,
            "physical_qualification": "NOT_VERIFIED", "participant_ready": False}
