"""Technical 2D demonstrator only: local measurements, no participant acquisition."""
import argparse
import sqlite3
import time
try:
    import tkinter as tk
except ImportError:
    tk = None

from simulator import CONTROLS, SCENARIOS, Event, replay
from acquisition import Acquisition, Journal

LABELS = dict(zip(CONTROLS, ("Światło", "Wentylacja", "Ogrzewanie", "Alarm")))
NEUTRAL, HIGHLIGHT = "#e2e8f0", "#facc15"


class Trial:
    def __init__(self, scenario, variant, limit_ms):
        if type(limit_ms) is not int or limit_ms <= 0:
            raise ValueError("invalid technical limit")
        self.scenario, self.variant, self.limit_ms = scenario, variant, limit_ms
        self.reset()

    def reset(self):
        if hasattr(self, "phase") and self.phase != "done":
            raise RuntimeError("finish and record the trial before reset")
        self.events = []
        self.result = replay(self.scenario, self.variant, [], 0)
        self.phase, self.rating = "task", None

    def _check(self, elapsed):
        if self.phase != "task":
            raise RuntimeError("trial already terminated")
        if type(elapsed) is not int or elapsed < self.result["exposure_ms"]:
            raise ValueError("invalid elapsed time")

    def act(self, action, elapsed):
        self._check(elapsed)
        if elapsed >= self.limit_ms:
            self.finish("timeout", self.limit_ms)
            return
        events = [*self.events, Event(elapsed, action)]
        result = replay(self.scenario, self.variant, events, elapsed)
        self.events, self.result = events, result
        if result["success"]:
            self.phase = "rating"

    def finish(self, reason, elapsed):
        self._check(elapsed)
        if elapsed >= self.limit_ms:
            reason, elapsed = "timeout", self.limit_ms
        elif reason == "timeout":
            raise ValueError("timeout before limit")
        self.result = replay(self.scenario, self.variant, self.events, elapsed, reason)
        self.phase = "rating"

    def record(self, rating):
        if self.phase != "rating":
            raise RuntimeError("rating is available only after termination")
        if rating is not None and (type(rating) is not int or not 0 <= rating <= 100):
            raise ValueError("rating outside 0–100")
        self.rating, self.phase = rating, "done"
        import json
        return json.dumps({"schema_version": 1, "data_kind": "synthetic_technical",
                           "limit_ms": self.limit_ms, "mental_demand": rating,
                           "rating_missing": rating is None, "trial": self.result},
                          ensure_ascii=False, sort_keys=True, separators=(",", ":"))


class Panel:
    """One fixed layout shared by both variants; technical clock and journal."""
    def __init__(self, root, trial=None, emit=print, *, journal=None, clock=None, measure=False, session=None):
        self.measure = measure
        self.last_action_timing = None
        self.root, self.emit = root, emit
        if session is None and trial is None:
            raise ValueError("trial required")
        if session is not None and (trial is not None or journal is not None or clock is not None or measure):
            raise ValueError("session owns its trial, journal and clock")
        self.session = session
        self.session_state = "open" if session is not None else None
        self.period = 0
        self.acq = Acquisition(trial, journal, clock) if session is None else None
        self.failed = False
        self.timer = None
        root.title("MSC-AAL-P02 | wyłącznie test techniczny")
        root.geometry("640x440")
        root.resizable(False, False)
        tk.Label(root, text="TEST TECHNICZNY – bez pomiarów uczestników").place(x=20,y=10,width=600,height=25)
        self.instruction = tk.Label(root, text="", wraplength=600)
        self.instruction.place(x=20,y=40,width=600,height=50)
        self.buttons = {}
        for i, action in enumerate(CONTROLS):
            button = tk.Button(root, command=lambda a=action: self.act(a), relief="raised")
            button.place(x=20+310*(i%2), y=100+80*(i//2), width=290,height=64)
            self.buttons[action] = button
        self.ends = {}
        for i, (reason, label) in enumerate((("timeout","Limit"),("withdrawal","Przerwij"),("fault","Awaria"))):
            button = tk.Button(root,text=label,command=lambda r=reason:self.finish(r))
            button.place(x=20+205*i,y=250,width=190,height=30)
            self.ends[reason] = button
        self.prompt = tk.Label(root,text="Próbna ocena wymagań umysłowych (0–100; kotwice robocze)")
        if session is not None:
            self.prompt.config(text="Próbna ocena wymagań umysłowych (0–100 co 5 pkt)")
        self.prompt.place(x=20,y=290,width=600,height=25)
        self.rating = tk.Entry(root,justify="center")
        self.rating.place(x=20,y=320,width=100,height=30)
        self.save = tk.Button(root,text="Zapisz ocenę",command=self.submit)
        self.save.place(x=135,y=320,width=140,height=30)
        self.skip = tk.Button(root,text="Brak odpowiedzi",command=lambda:self.record(None))
        self.skip.place(x=290,y=320,width=150,height=30)
        self.restart = tk.Button(root,text="Reset" if session is None else "Następna próba",command=self.reset)
        self.restart.place(x=455,y=320,width=165,height=30)
        self.status = tk.Label(root,text="")
        self.status.place(x=20,y=365,width=600,height=50)
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.bind("<Destroy>", self._destroyed, add="+")
        if self._guard(self._start_trial):
            self.timer = root.after(20, self._poll)

    @property
    def trial(self):
        return self.acq.trial if self.acq is not None else None

    def _prepare(self, acquisition):
        self.acq = acquisition
        instruction = "Włącz kolejno: " + ", ".join(LABELS[s] for s in SCENARIOS[self.trial.scenario]) + ". Alarm jest zabroniony."
        self.instruction.config(text=instruction)
        self.rating.config(state="normal")
        self.rating.delete(0, tk.END)
        self.render()
        self.root.update_idletasks()

    def _start_trial(self):
        if self.session is None:
            self._prepare(self.acq)
            self.acq.start()
        else:
            self.period = self.session.start_next(before_start=self._prepare)

    @property
    def controller(self):
        return self.session if self.session is not None else self.acq

    def _guard(self, operation):
        if self.failed:
            return False
        try:
            operation()
        except (sqlite3.Error, OSError, RuntimeError, ValueError):
            self.failed = True
            self.render()
            self.status.config(text="Błąd techniczny. Zamknij okno i odzyskaj bazę po zakończeniu procesu.", wraplength=580)
            return False
        return True

    def _destroyed(self, event):
        if event.widget is self.root and self.timer is not None:
            self.root.after_cancel(self.timer)
            self.timer = None

    def _poll(self):
        self.timer = None
        def poll():
            if self.session is not None and self.session.active is None:
                self.render()
            elif self.controller.poll():
                self.render()
        if self._guard(poll) and self.session_state in (None, "open"):
            self.timer = self.root.after(20, self._poll)

    def act(self, action):
        if not self.measure:
            if self._guard(lambda: self.controller.act(action)):
                self.render()
            return
        self.last_action_timing = None
        callback = time.perf_counter_ns()
        if self._guard(lambda: self.controller.act(action)):
            committed = time.perf_counter_ns()
            self.render()
            configured = time.perf_counter_ns()
            self.last_action_timing = (callback, committed, configured)

    def finish(self, reason):
        if self._guard(lambda: self.controller.finish(reason)):
            self.render()

    def submit(self):
        try:
            rating = int(self.rating.get())
            if not 0 <= rating <= 100 or (self.session is not None and rating % 5):
                raise ValueError("rating outside 0–100")
        except ValueError:
            self.status.config(text="Podaj 0–100 co 5 pkt lub brak odpowiedzi." if self.session is not None else
                               "Podaj liczbę całkowitą 0–100 lub wybierz brak odpowiedzi.")
            return
        self.record(rating)

    def record(self, rating):
        def save():
            result = self.controller.record(rating)
            if self.session is not None:
                self.session_state = self.session.report()["state"]
            self.emit(result)
        if self._guard(save):
            self.render()

    def reset(self):
        if self.session is not None:
            if self.failed or self.session_state != "open" or self.session.active is not None or self.session.break_remaining_ms():
                return
            self._guard(self._start_trial)
            return
        if not self._guard(self.acq.reset):
            return
        self._guard(self._start_trial)

    def close(self):
        def finish():
            if self.session is not None:
                if self.session_state == "open":
                    self.session.interrupt()
                    self.session_state = "interrupted"
            else:
                result = self.acq.close()
                if result is not None:
                    self.emit(result)
        self._guard(finish)
        self.root.destroy()

    def render(self):
        phase = self.trial.phase if self.trial is not None else None
        view = self.trial.result["final_view"] if self.trial is not None else None
        active = phase == "task" and not self.failed
        for action, button in self.buttons.items():
            # After termination, suppress outcome feedback until rating is recorded.
            on = dict(view["state"])[action] if active else False
            button.config(text=LABELS[action]+(" | WŁ." if on else " | WYŁ.") if active else LABELS[action],
                          bg=HIGHLIGHT if active and view["highlight"] == action else NEUTRAL,
                          activebackground=HIGHLIGHT if active and view["highlight"] == action else NEUTRAL,
                          state="normal" if active else "disabled")
        for button in self.ends.values():
            button.config(state="normal" if active else "disabled")
        for widget in (self.rating,self.save,self.skip):
            widget.config(state="normal" if phase == "rating" and not self.failed else "disabled")
        ready = phase == "done" and not self.failed
        message = {None: "Brak aktywnej próby.", "task":"Wykonaj zadanie; test zegara monotonicznego.",
                   "rating":"Zapisz ocenę lub brak odpowiedzi.",
                   "done":"Zapis techniczny zakończony. Można zresetować."}[phase]
        if self.session is not None and phase == "done" and not self.failed:
            remaining = self.session.break_remaining_ms()
            ready = ready and self.session_state == "open" and not remaining
            if self.session_state == "open":
                message = f"Przerwa: {(remaining + 999) // 1000} s" if remaining else "Można rozpocząć następną próbę."
            else:
                message = "Sesja zakończona." if self.session_state == "complete" else "Sesja przerwana."
        self.restart.config(state="normal" if ready else "disabled")
        self.status.config(text=message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--technical", action="store_true", required=True)
    parser.add_argument("--scenario", choices=SCENARIOS)
    parser.add_argument("--variant", choices=("S","A"))
    parser.add_argument("--limit-ms", type=int, default=1000)
    parser.add_argument("--db", required=True, help="new local SQLite file outside repository")
    parser.add_argument("--recover", action="store_true", help="recover only after owning process has stopped")
    args = parser.parse_args()
    if args.recover:
        journal = Journal(args.db, create=False)
        try:
            print(f"Recovered: {journal.recover()}")
        finally:
            journal.close()
        return
    if tk is None or args.scenario is None or args.variant is None:
        parser.error("Tkinter, --scenario and --variant are required for the technical GUI")
    trial = Trial(args.scenario,args.variant,args.limit_ms)
    journal = Journal(args.db)
    try:
        root = tk.Tk()
        Panel(root,trial,journal=journal)
        root.mainloop()
    finally:
        journal.close()


if __name__ == "__main__":
    main()
