"""Synthetic GUI integration; no participant data or physical timing claims."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'protocol'))
try:
    from interface import Panel, HIGHLIGHT, NEUTRAL, tk
    from session import Session, recover, BREAK_MS
    from simulator import SCENARIOS, allocation
finally:
    sys.path.pop(0)


@unittest.skipIf(tk is None, 'Tkinter unavailable')
class SessionGUITests(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(f'display unavailable: {exc}')
        self.addCleanup(self.destroy)
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'gui.sqlite'
        self.now = 0
        self.session = Session(self.path, 20, 7, 0, clock=lambda: self.now)
        self.addCleanup(self.session.close)
        self.emitted = []
        self.panel = Panel(self.root, emit=self.emitted.append, session=self.session)
        self.root.update()

    def destroy(self):
        try:
            self.root.destroy()
        except tk.TclError:
            pass

    def advance(self, ms):
        self.now += ms * 1_000_000
        self.root.after(35, self.root.quit)
        self.root.mainloop()

    def solve(self):
        for action in SCENARIOS[self.panel.trial.scenario]:
            for key, button in self.panel.buttons.items():
                self.assertEqual(button.cget('bg'), HIGHLIGHT if self.panel.trial.variant == 'A' and key == action else NEUTRAL)
            self.now += 10_000_000
            self.panel.buttons[action].invoke()
        self.assertEqual(self.panel.trial.phase, 'rating')
        self.assertTrue(all(b.cget('state') == 'disabled' for b in self.panel.buttons.values()))

    def test_four_trials_break_and_ratings(self):
        order = allocation(self.session.report()['plan']['slot'])
        geometry = [(b.winfo_x(), b.winfo_y(), b.winfo_width(), b.winfo_height()) for b in self.panel.buttons.values()]
        for i, (variant, scenario) in enumerate(order, 1):
            self.assertEqual((self.panel.trial.variant, self.panel.trial.scenario), (variant, scenario))
            self.assertEqual(self.panel.period, i)
            self.assertEqual(geometry, [(b.winfo_x(), b.winfo_y(), b.winfo_width(), b.winfo_height()) for b in self.panel.buttons.values()])
            self.assertEqual(self.panel.rating.get(), '')
            self.solve()
            if i == 2:
                self.panel.skip.invoke()
            else:
                self.panel.rating.insert(0, '49')
                self.panel.save.invoke()
                self.assertFalse(self.panel.failed)
                self.assertEqual(self.panel.trial.phase, 'rating')
                self.panel.rating.delete(0, tk.END)
                self.panel.rating.insert(0, '0')
                self.panel.save.invoke()
            self.assertEqual(len(self.emitted), i)
            self.assertEqual(self.panel.restart.cget('state'), 'disabled')
            if i != 4:
                self.advance(BREAK_MS - 1)
                self.panel.restart.invoke()
                self.assertEqual(len(self.session.journal.records()), i)
                self.advance(1)
                self.assertEqual(self.panel.restart.cget('state'), 'normal')
                self.panel.restart.invoke()
                self.root.update()
                self.assertEqual(self.panel.acq.elapsed(), 0)
        report = self.session.report()
        self.assertEqual(report['state'], 'complete')
        self.assertEqual([t['record']['mental_demand'] for t in report['trials']], [0, None, 0, 0])
        self.panel.close()
        self.assertEqual(self.session.report(), report)

    def test_close_during_task(self):
        self.panel.buttons['alarm'].invoke()
        self.panel.close()
        report = self.session.report()
        self.assertEqual(report['state'], 'interrupted')
        self.assertEqual(report['reason'], 'withdrawal')
        self.assertEqual(report['trials'][0]['record']['trial']['critical_errors'], 1)
        self.assertTrue(report['trials'][0]['record']['rating_missing'])
        self.assertEqual([t['status'] for t in report['trials']], ['done'] + ['not_started'] * 3)

    def test_close_during_rating(self):
        self.solve()
        self.panel.close()
        report = self.session.report()
        self.assertEqual(report['state'], 'interrupted')
        self.assertEqual(report['trials'][0]['record']['trial']['termination'], 'success')
        self.assertTrue(report['trials'][0]['record']['rating_missing'])

    def test_close_during_break(self):
        self.solve()
        self.panel.skip.invoke()
        before = self.session.report()['trials'][0]['record']
        self.panel.close()
        report = self.session.report()
        self.assertEqual(report['state'], 'interrupted')
        self.assertEqual(report['trials'][0]['record'], before)
        self.assertEqual([t['status'] for t in report['trials']], ['done'] + ['not_started'] * 3)

    def test_timeout_and_explicit_fault(self):
        self.advance(self.panel.trial.limit_ms)
        self.assertEqual(self.panel.trial.phase, 'rating')
        self.panel.skip.invoke()
        self.advance(BREAK_MS)
        self.panel.restart.invoke()
        self.panel.ends['fault'].invoke()
        self.panel.rating.insert(0, '35')
        self.panel.save.invoke()
        report = self.session.report()
        self.assertEqual(report['state'], 'interrupted')
        self.assertEqual(report['reason'], 'fault')
        self.assertEqual(report['trials'][0]['record']['trial']['termination'], 'timeout')
        self.assertEqual(report['trials'][1]['record']['mental_demand'], 35)
        self.assertEqual(self.panel.restart.cget('state'), 'disabled')
        self.panel.close()
        self.assertEqual(self.session.report(), report)

    def test_write_failure_disables_panel(self):
        self.solve()
        self.session.journal.db.execute("CREATE TRIGGER fail_write BEFORE UPDATE ON trials BEGIN SELECT RAISE(ABORT, 'test'); END")
        self.panel.skip.invoke()
        self.assertTrue(self.panel.failed)
        self.assertTrue(all(w.cget('state') == 'disabled' for w in (self.panel.save, self.panel.skip, self.panel.restart)))
        self.panel.close()
        self.assertEqual(self.session.report()['trials'][0]['status'], 'rating')
        self.session.journal.db.execute('DROP TRIGGER fail_write')
        report = recover(self.path)  # GUI ended; no further writes by the owner.
        self.assertEqual(report['state'], 'interrupted')
        self.assertTrue(report['trials'][0]['record']['rating_missing'])
        self.assertEqual(recover(self.path), report)


if __name__ == '__main__':
    unittest.main()
