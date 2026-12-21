"""Supervise the full E1.21 run without changing its statistical code."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

PROJECTS = {"MSC-APH-P02", "MSC-AGN-P01", "MSC-AD-P01", "MSC-STROKE-P02"}
EFFECTS = {"0.2", "0.3", "0.4"}


def complete(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        projects = data["projects"]
        return (set(projects) == PROJECTS and data["screen_B"] == 200
                and data["validate_B"] == 10000 and data["budget"] == 600
                and data["screen_only"] is False
                and data["config"]["seed"] == 20261220
                and data["checkpoint_config"]["seed"] == 20261220
                and set(data["portfolio"]) == EFFECTS
                and all(p["complete"] is True and len(p["screen"]) == 14
                        and len(p["validation"]) == len(p["shortlist"])
                        and bool(p["shortlist"])
                        and set(p["frontiers"]) == EFFECTS
                        for p in projects.values()))
    except (OSError, ValueError, KeyError, TypeError):
        return False


def retryable(code):
    # Ctrl+C is intentional. Ordinary Python exceptions need diagnosis.
    if code in (-2, 130) or code & 0xffffffff == 0xc000013a:
        return False
    return code == 0 or code < 0 or code & 0xffffffff >= 0x80000000


def run_child(command, log):
    """Keep diagnostics on disk and replay new output without a pipe."""
    with log.open("ab") as writer, log.open("rb") as reader:
        reader.seek(0, 2)
        process = subprocess.Popen(command, stdout=writer,
                                   stderr=subprocess.STDOUT)
        try:
            heartbeat = time.monotonic()
            while True:
                data = reader.read()
                if data:
                    print(data.decode("utf-8", errors="replace"), end="", flush=True)
                result = process.poll()
                if result is not None:
                    print(reader.read().decode("utf-8", errors="replace"),
                          end="", flush=True)
                    return result
                if time.monotonic() - heartbeat >= 60:
                    print("Child running; waiting for next result.", flush=True)
                    heartbeat = time.monotonic()
                time.sleep(1)
        except KeyboardInterrupt:
            # Do not launch another child after an intentional stop.
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.terminate()
                process.wait()
            raise


def supervise(db, out, workers, retries, fresh=False, runner=None):
    if not fresh and not db.is_file():
        raise FileNotFoundError(f"Existing checkpoint not found: {db}")
    runner = runner or Path(__file__).with_name("glmm_e121_optimize.py")
    log = out.with_suffix(out.suffix + ".log")
    for attempt in range(retries + 1):
        command = [sys.executable, "-X", "faulthandler", "-u", str(runner),
                   "--workers", str(workers), "--screen", "200",
                   "--validate", "10000", "--budget", "600",
                   "--db", str(db), "--out", str(out)]
        if not fresh:
            command.append("--resume-e121")
        message = f"Attempt {attempt + 1}/{retries + 1}; workers={workers}"
        print(message, flush=True)
        with log.open("a", encoding="utf-8") as file:
            file.write("\n" + message + "\n")
        previous = out.stat().st_mtime_ns if out.exists() else None
        code = run_child(command, log)
        message = f"Child exit: {code} (0x{code & 0xffffffff:08X})"
        print(message, flush=True)
        with log.open("a", encoding="utf-8") as file:
            file.write("\n" + message + "\n")
        if (code == 0 and complete(out)
                and out.stat().st_mtime_ns != previous):
            print("Full four-project result verified.", flush=True)
            return 0
        if not retryable(code):
            print(f"Stopped for diagnosis. See {log}. SQLite retained.", flush=True)
            return 1
        workers = max(1, workers // 2)
    print(f"Retry limit reached. See {log}. SQLite retained.", flush=True)
    return 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--db", type=Path, default=Path("optimize_e121.sqlite"))
    parser.add_argument("--out", type=Path, default=Path("optimize_e121.json"))
    parser.add_argument("--fresh", action="store_true",
                        help="Use current code checkpoint key instead of archived E1.21 key")
    args = parser.parse_args()
    if args.workers < 1 or args.retries < 0:
        parser.error("workers must be positive and retries nonnegative")
    try:
        return supervise(args.db, args.out, args.workers, args.retries, args.fresh)
    except KeyboardInterrupt:
        print("Stopped by user. SQLite retained.", flush=True)
        return 130


if __name__ == "__main__":
    sys.exit(main())
