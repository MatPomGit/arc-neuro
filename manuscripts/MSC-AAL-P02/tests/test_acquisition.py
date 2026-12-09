"""Technical acquisition tests, no participants or empirical outcomes."""
import copy
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PROTOCOL = Path(__file__).resolve().parents[1] / 'protocol'
sys.path.insert(0, str(PROTOCOL))
try:
    from acquisition import Acquisition, Journal, validate
    from interface import Panel, Trial, tk
finally:
    sys.path.pop(0)


class Clock:
    def __init__(self):
        self.ns = 10_000_000_000

    def __call__(self):
        return self.ns

    def advance(self, ms):
        self.ns += ms * 1_000_000


class AcquisitionTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'technical.sqlite'
        self.journal = Journal(self.path)
        self.addCleanup(self.journal.close)
        self.clock = Clock()

    def session(self, scenario='complex_light', variant='A', limit=1000):
        acq = Acquisition(Trial(scenario, variant, limit), self.journal, self.clock)
        acq.start()
        return acq

    def test_exact_replay_and_reset(self):
        acq = self.session()
        def run():
            for action in ('alarm', 'light', 'vent', 'heat'):
                self.clock.advance(13)
                acq.act(action)
            return acq.record(0)
        first = run()
        acq.reset()
        self.clock.advance(500)
        acq.start()
        self.assertEqual(first, run())
        records = self.journal.records()
        self.assertEqual([i for i, _ in records], [1, 2])
        record = records[0][1]
        self.assertEqual(record, records[1][1])
        self.assertEqual(record['trial']['goal_ms'], 52)
        self.assertEqual(record['trial']['critical_errors'], 1)
        self.assertFalse(record['rating_missing'])
        self.assertEqual(record['clock_kind'], 'test')

    def test_deadline_without_actions_and_at_boundary(self):
        acq = self.session(limit=100)
        self.clock.advance(99)
        self.assertFalse(acq.poll())
        self.clock.advance(1)
        acq.act('light')
        self.assertEqual(acq.trial.phase, 'rating')
        record = json.loads(acq.record(None))
        self.assertEqual(record['trial']['trace'], [])
        self.assertEqual(record['trial']['termination'], 'timeout')
        acq.reset()
        acq.start()
        self.clock.advance(150)
        self.assertTrue(acq.poll())
        self.assertEqual(json.loads(acq.record(None))['trial']['exposure_ms'], 100)

    def test_close_and_explicit_fault(self):
        acq = self.session()
        self.clock.advance(40)
        acq.act('light')
        self.clock.advance(7)
        record = json.loads(acq.close())
        self.assertEqual(record['trial']['termination'], 'withdrawal')
        self.assertEqual(record['trial']['exposure_ms'], 47)
        self.assertTrue(record['rating_missing'])
        self.assertIsNone(acq.close())
        acq.reset()
        acq.start()
        self.clock.advance(9)
        acq.finish('fault')
        record = json.loads(acq.record(100))
        self.assertEqual(record['trial']['termination'], 'fault')
        self.assertTrue(record['timing_complete'])
        self.assertEqual(record['mental_demand'], 100)

    def test_process_crash_and_recovery(self):
        code = """
import os, sys
sys.path.insert(0, sys.argv[1])
from acquisition import Acquisition, Journal
from interface import Trial
now = [0]
journal = Journal(sys.argv[2])
a = Acquisition(Trial('complex_light', 'S', 1000), journal, lambda: now[0])
a.start()
now[0] = 123000000
a.act('light')
os._exit(23)
"""
        path = self.path.with_name('crash.sqlite')
        proc = subprocess.run([sys.executable, '-c', code, str(PROTOCOL), str(path)], check=False)
        self.assertEqual(proc.returncode, 23)
        recovered = Journal(path, create=False)
        self.addCleanup(recovered.close)
        self.assertEqual(recovered.recover(), 1)
        record = recovered.records()[0][1]
        self.assertEqual(record['trial']['termination'], 'fault')
        self.assertIsNone(record['trial']['exposure_ms'])
        self.assertEqual(record['exposure_lower_bound_ms'], 123)
        self.assertFalse(record['timing_complete'])
        self.assertTrue(record['recovered'])
        self.assertTrue(record['rating_missing'])
        self.assertEqual(len(record['trial']['trace']), 1)
        self.assertEqual(recovered.recover(), 0)
        self.assertEqual(recovered.records()[0][1], record)

    def test_recovery_after_success_keeps_known_timing(self):
        acq = self.session('simple_light')
        self.clock.advance(11)
        acq.act('light')
        self.assertEqual(self.journal.recover(), 1)
        record = self.journal.records()[0][1]
        self.assertEqual(record['trial']['termination'], 'success')
        self.assertEqual(record['trial']['goal_ms'], 11)
        self.assertTrue(record['timing_complete'])
        self.assertTrue(record['recovered'])
        self.assertTrue(record['rating_missing'])

    def test_failed_write_preserves_committed_state(self):
        acq = self.session()
        self.journal.db.execute("CREATE TRIGGER fail_write BEFORE UPDATE ON trials BEGIN SELECT RAISE(ABORT, 'test failure'); END")
        self.clock.advance(15)
        with self.assertRaises(sqlite3.IntegrityError):
            acq.act('light')
        self.assertEqual(acq.trial.events, [])
        self.assertEqual(self.journal.records()[0][1]['trial']['trace'], [])
        self.journal.db.execute('DROP TRIGGER fail_write')
        acq.act('light')
        self.assertEqual(len(self.journal.records()[0][1]['trial']['trace']), 1)

    def test_validation_detects_inconsistent_record(self):
        acq = self.session('simple_light')
        self.clock.advance(10)
        acq.act('light')
        good = json.loads(acq.record(0))
        for key, value in [('critical_errors', 9), ('goal_ms', 99), ('termination', 'fault')]:
            bad = copy.deepcopy(good)
            bad['trial'][key] = value
            with self.assertRaises(ValueError):
                validate(bad)
        bad = copy.deepcopy(good)
        bad['rating_missing'] = True
        with self.assertRaises(ValueError):
            validate(bad)
        with self.assertRaises(FileExistsError):
            Journal(self.path)

    def test_real_clock_kind_and_backward_test_clock(self):
        acq = Acquisition(Trial('simple_light', 'S', 1000), self.journal)
        acq.start()
        self.assertGreaterEqual(acq.elapsed(), 0)
        acq.act('light')
        self.assertEqual(json.loads(acq.record(None))['clock_kind'], 'monotonic_ns')
        acq = self.session()
        self.clock.advance(-1)
        with self.assertRaises(ValueError):
            acq.act('light')


@unittest.skipIf(tk is None, 'Tkinter unavailable')
class AcquisitionPanelTests(unittest.TestCase):
    def test_timer_and_window_close(self):
        try:
            root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(f'display unavailable: {exc}')
        with tempfile.TemporaryDirectory() as directory:
            journal = Journal(Path(directory) / 'gui.sqlite')
            try:
                clock = Clock()
                panel = Panel(root, Trial('simple_light', 'A', 100), lambda _: None, journal=journal, clock=clock)
                root.update()
                clock.advance(101)
                root.after(40, root.quit)
                root.mainloop()
                self.assertEqual(panel.trial.phase, 'rating')
                panel.rating.insert(0, '0')
                panel.save.invoke()
                panel.restart.invoke()
                clock.advance(12)
                panel.close()
                records = [r for _, r in journal.records()]
                self.assertEqual(records[0]['trial']['termination'], 'timeout')
                self.assertEqual(records[1]['trial']['termination'], 'withdrawal')
                self.assertEqual(records[1]['trial']['exposure_ms'], 12)
            finally:
                journal.close()
                try:
                    root.destroy()
                except tk.TclError:
                    pass


if __name__ == '__main__':
    unittest.main()
