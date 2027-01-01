"""Tests for process supervision only; no statistical results are generated."""
import contextlib
import importlib.util
import json
import sqlite3
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "run_e121", Path(__file__).resolve().parents[1] / "scripts/neurorehab/run_e121.py")
supervisor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(supervisor)


def complete_report():
    return {"screen_B": 200, "validate_B": 10000, "budget": 600,
            "screen_only": False, "config": {"seed": 20261220},
            "checkpoint_config": {"seed": 20261220},
            "portfolio": {effect: [] for effect in supervisor.EFFECTS},
            "projects": {project: {"complete": True, "screen": [{}]*14,
                                   "shortlist": [[40, 40]], "validation": [{}],
                                   "frontiers": {e: [] for e in supervisor.EFFECTS}}
                         for project in supervisor.PROJECTS}}


class Tests(unittest.TestCase):
    def test_completion_and_missing_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "result.json"
            self.assertFalse(supervisor.complete(out))
            data = complete_report()
            out.write_text(json.dumps(data))
            self.assertTrue(supervisor.complete(out))
            data["projects"].pop(next(iter(supervisor.PROJECTS)))
            out.write_text(json.dumps(data))
            self.assertFalse(supervisor.complete(out))

    def test_actual_child_unexpected_exit_then_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db, out, runner = [root / name for name in ("db.sqlite", "out.json", "child.py")]
            with contextlib.closing(sqlite3.connect(db)) as connection:
                with connection:
                    connection.execute("CREATE TABLE fits (b INTEGER PRIMARY KEY)")
                    connection.execute("INSERT INTO fits VALUES (1)")
            report = repr(complete_report())
            runner.write_text(
                "import contextlib, json, os, sys, sqlite3\nfrom pathlib import Path\n"
                "db=Path(sys.argv[sys.argv.index('--db')+1])\n"
                "out=Path(sys.argv[sys.argv.index('--out')+1])\n"
                "assert '--resume-e121' in sys.argv\n"
                "with contextlib.closing(sqlite3.connect(db)) as c:\n"
                "    assert c.execute('SELECT COUNT(*) FROM fits').fetchone()[0]>=1\n"
                "workers=sys.argv[sys.argv.index('--workers')+1]\n"
                "if workers=='4':\n"
                "    with contextlib.closing(sqlite3.connect(db)) as c:\n"
                "        with c: c.execute('INSERT INTO fits VALUES (2)')\n"
                "    print('simulated premature exit', flush=True)\n"
                "    os._exit(0)\n"
                "assert workers=='2'\n"
                "with contextlib.closing(sqlite3.connect(db)) as c:\n"
                "    assert c.execute('SELECT COUNT(*) FROM fits').fetchone()[0]==2\n"
                f"out.write_text(json.dumps({report}))\n")
            self.assertEqual(supervisor.supervise(db, out, 4, 1, runner=runner), 0)
            with contextlib.closing(sqlite3.connect(db)) as connection:
                self.assertEqual(connection.execute("SELECT COUNT(*) FROM fits").fetchone()[0], 2)
            self.assertIn("workers=2", (root / "out.json.log").read_text())

    def test_native_error_retry_and_nonretryable_error(self):
        self.assertTrue(supervisor.retryable(-11))
        self.assertTrue(supervisor.retryable(0xc0000005))
        self.assertFalse(supervisor.retryable(0xc000013a))
        self.assertFalse(supervisor.retryable(1))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db = root / "db.sqlite"
            db.touch()
            with patch.object(supervisor, "run_child", side_effect=[-11, 1]) as run:
                self.assertEqual(supervisor.supervise(db, root/"out.json", 4, 3), 1)
                self.assertEqual(run.call_count, 2)
                self.assertIn("2", run.call_args.args[0])

    def test_retry_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db = root / "db.sqlite"
            db.touch()
            with patch.object(supervisor, "run_child", return_value=0) as run:
                self.assertEqual(supervisor.supervise(db, root/"out.json", 4, 1), 1)
                self.assertEqual(run.call_count, 2)


if __name__ == "__main__":
    unittest.main()
