"""Export supplied results only; never execute a simulation."""
import hashlib
import json
import platform
import re
from importlib.metadata import version
from pathlib import Path


def canonical_json(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False,
                       allow_nan=False) + "\n").encode("utf-8")


def export_result(path, *, revision, result):
    """Write one self-contained manifest/result file without overwriting."""
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Full Git revision required")
    payload = canonical_json(result)
    document = {
        "schema_version": 1,
        "revision": revision,
        "environment": {"python": platform.python_version(),
                        "scipy": version("scipy")},
        "result_sha256": hashlib.sha256(payload).hexdigest(),
        "result": result,
    }
    data = canonical_json(document)
    with Path(path).open("xb") as handle:
        handle.write(data)
    return hashlib.sha256(data).hexdigest()
