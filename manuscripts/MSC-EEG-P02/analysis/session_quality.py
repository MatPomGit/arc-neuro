"""Classify technical session evidence, not physical signal validity."""

from collections.abc import Mapping

COMMON = ("connected", "completed", "coverage_verified")
REQUIRED = {
    "BLE": COMMON + ("received", "decoded", "journal_readable"),
    "BrainFlow": COMMON + ("archive_readable", "metadata_consistent"),
}


def classify_session(
    backend: str, started: bool, evidence: Mapping[str, bool | None]
) -> str:
    """Missing evidence is unknown; explicit failure takes precedence."""
    if backend not in REQUIRED:
        raise ValueError("Unsupported backend")
    if type(started) is not bool:
        raise ValueError("started must be boolean")
    if any(value is not None and type(value) is not bool
           for value in evidence.values()):
        raise ValueError("Evidence must be boolean or None")
    if not started:
        return "NOT_STARTED"
    values = [evidence.get(key) for key in REQUIRED[backend]]
    if any(value is False for value in values):
        return "FAIL"
    if any(value is None for value in values):
        return "UNVERIFIED"
    return "PASS"
