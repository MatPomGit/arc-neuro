"""Run discovered manuscript tests on isolated GitHub-hosted CI.

Only actual compatibility and external dependency exceptions are declared in config.
The shared environment is for CI, not a reconstruction of historical results.
"""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = ("requirements-ci.txt", "requirements-lock.txt", "requirements.txt")


def discover(root, policy=None):
    if policy is None:
        config = root / "config/manuscript-ci.json"
        policy = json.loads(config.read_text(encoding="utf-8")) if config.is_file() else {}
    suites = {p.parent for p in (root / "manuscripts").rglob("test_*.py") if p.is_file()}
    for relative in policy.get("shared_suites", []):
        suite = root / relative
        if (not suite.resolve().is_relative_to(root.resolve())
                or not suite.is_dir()
                or not any(p.is_file() for p in suite.glob("test_*.py"))):
            raise ValueError(f"Missing or invalid shared manuscript suite: {relative}")
        suites.add(suite)
    return sorted(suites)


def requirements(path):
    return {line.strip() for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.lstrip().startswith("#")}


def manifest_for(suite):
    return next((suite / name for name in MANIFESTS if (suite / name).is_file()), None)


def run(*args, env=None, cwd=ROOT):
    subprocess.run([str(arg) for arg in args], cwd=cwd, env=env, check=True)


def environment(folder, manifests):
    run(sys.executable, "-m", "venv", folder)
    python = folder / "bin/python"
    args = [arg for path in manifests for arg in ("-r", path)]
    if args:
        run(python, "-m", "pip", "install", "--disable-pip-version-check", *args)
    run(python, "-m", "pip", "check")
    return python


def suite_workdirs(root, policy, suites):
    workdirs = {}
    for suite_path, cwd_path in policy.get("suite_workdirs", {}).items():
        suite = root / suite_path
        cwd = root / cwd_path
        if suite not in suites or not cwd.is_dir() or cwd != suite.parent:
            raise ValueError(f"Invalid suite working directory: {suite_path}")
        workdirs[suite] = cwd
    return workdirs


def main():
    policy = json.loads((ROOT / "config/manuscript-ci.json").read_text(encoding="utf-8"))
    suites = discover(ROOT, policy)
    if not suites:
        raise ValueError("No manuscript test suites discovered")
    shared_manifest = ROOT / policy["shared_requirements"]
    compatibility = {ROOT / path for path in policy["compatibility_suites"]}
    external = {ROOT / path: module for path, module in policy["external_suites"].items()}
    if not (compatibility | set(external)) <= set(suites):
        raise ValueError("Stale manuscript CI exception")
    workdirs = suite_workdirs(ROOT, policy, suites)
    manifests = {suite: manifest_for(suite) for suite in suites}
    shared_requirements = requirements(shared_manifest)
    # Compatible PyMC requirements share one environment; incompatible specs
    # fail installation rather than silently dropping a suite.
    pymc = {suite: manifest for suite, manifest in manifests.items()
            if manifest and suite not in compatibility and suite not in external
            and any(re.match(r"(?i)^pymc(?:[<>=!~;\[]|$)", line)
                    for line in requirements(manifest))}
    with tempfile.TemporaryDirectory(prefix="arc-manuscript-ci-", dir=os.environ.get("RUNNER_TEMP")) as tmp:
        temp = Path(tmp)
        shared = environment(temp / "shared", [shared_manifest])
        joint = environment(temp / "pymc", sorted(set(pymc.values()))) if pymc else None
        for index, suite in enumerate(suites):
            python = shared
            manifest = manifests[suite]
            if suite in external:
                module = external[suite]
                available = subprocess.run(
                    [str(shared), "-c", "import importlib.util,sys; sys.exit(importlib.util.find_spec(sys.argv[1]) is None)", module],
                    cwd=ROOT, check=False)
                if available.returncode:
                    print(f"UNAVAILABLE: {suite.relative_to(ROOT)} ({module})", flush=True)
                    continue
            if suite in compatibility:
                print(f"COMPATIBILITY: {suite.relative_to(ROOT)} (not pinned reproduction)", flush=True)
            elif suite in pymc:
                python = joint
            elif manifest and not requirements(manifest) <= shared_requirements:
                python = environment(temp / f"suite-{index}", [manifest])
            print(f"Testing {suite.relative_to(ROOT)}", flush=True)
            run(python, "-B", "-m", "unittest", "discover", "-s", suite, "-p", "test_*.py", "-v",
                cwd=workdirs.get(suite, ROOT))

        # Reference checks are discovered by their existing file conventions.
        manuscripts = ROOT / "manuscripts"
        for index, core in enumerate(sorted(manuscripts.rglob("browser_demo/core.test.mjs"))):
            manifest = temp / f"demo-{index}.json"
            run(shared, "-B", core.parent.parent / "export_demo.py", manifest, "--seed", "42")
            run("node", "--check", core.parent / "app.mjs")
            run("node", "--test", core, env={**os.environ, "ANX_DEMO_MANIFEST": str(manifest)})
        browser_tests = sorted(set(manuscripts.rglob("browser_demo/e2e.py")) |
                               set(manuscripts.rglob("browser_e2e.py")))
        if browser_tests:
            chrome = shutil.which("google-chrome")
            if not chrome:
                raise RuntimeError("Chromium executable unavailable")
            for script in browser_tests:
                run(shared, "-B", script, env={**os.environ, "ANX_CHROME": chrome})
        for provenance in sorted(manuscripts.rglob("reference/environment.py")):
            run(shared, "-B", provenance)


if __name__ == "__main__":
    main()
