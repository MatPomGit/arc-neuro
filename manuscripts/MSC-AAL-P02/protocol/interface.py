"""Technical 2D demonstrator only: scripted time, no participant acquisition."""
import argparse
import json
try:
    import tkinter as tk
except ImportError:
    tk = None

from simulator import CONTROLS, SCENARIOS, Event, replay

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
        return json.dumps({"schema_version": 1, "data_kind": "synthetic_technical",
                           "limit_ms": self.limit_ms, "mental_demand": rating,
                           "rating_missing": rating is None, "trial": self.result},
                          ensure_ascii=False, sort_keys=True, separators=(",", ":"))


class Panel:
    """One fixed layout shared by both variants; no real-world clock or devices."""
    def __init__(self, root, trial, emit=print):
        self.root, self.trial, self.emit = root, trial, emit
        self.elapsed = 0
        root.title("MSC-AAL-P02 | wyłącznie test techniczny")
        root.geometry("640x440")
        root.resizable(False, False)
        tk.Label(root, text="TEST TECHNICZNY – bez pomiarów uczestników").place(x=20,y=10,width=600,height=25)
        instruction = "Włącz kolejno: " + ", ".join(LABELS[s] for s in SCENARIOS[trial.scenario]) + ". Alarm jest zabroniony."
        tk.Label(root, text=instruction, wraplength=600).place(x=20,y=40,width=600,height=50)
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
        self.prompt.place(x=20,y=290,width=600,height=25)
        self.rating = tk.Entry(root,justify="center")
        self.rating.place(x=20,y=320,width=100,height=30)
        self.save = tk.Button(root,text="Zapisz ocenę",command=self.submit)
        self.save.place(x=135,y=320,width=140,height=30)
        self.skip = tk.Button(root,text="Brak odpowiedzi",command=lambda:self.record(None))
        self.skip.place(x=290,y=320,width=150,height=30)
        self.restart = tk.Button(root,text="Reset",command=self.reset)
        self.restart.place(x=455,y=320,width=165,height=30)
        self.status = tk.Label(root,text="")
        self.status.place(x=20,y=365,width=600,height=50)
        self.render()

    def act(self, action):
        self.elapsed = min(self.elapsed + 100, self.trial.limit_ms)
        self.trial.act(action,self.elapsed)
        self.render()

    def finish(self, reason):
        if reason == "timeout":
            self.elapsed = self.trial.limit_ms
        self.trial.finish(reason,self.elapsed)
        self.render()

    def submit(self):
        try:
            rating = int(self.rating.get())
            self.record(rating)
        except ValueError:
            self.status.config(text="Podaj liczbę całkowitą 0–100 lub wybierz brak odpowiedzi.")

    def record(self, rating):
        self.emit(self.trial.record(rating))
        self.render()

    def reset(self):
        self.trial.reset()
        self.elapsed = 0
        self.rating.config(state="normal")
        self.rating.delete(0,tk.END)
        self.render()

    def render(self):
        phase = self.trial.phase
        view = self.trial.result["final_view"]
        active = phase == "task"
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
            widget.config(state="normal" if phase == "rating" else "disabled")
        self.restart.config(state="normal" if phase == "done" else "disabled")
        self.status.config(text={"task":"Wykonaj zadanie; czas symulowany.","rating":"Zapisz ocenę lub brak odpowiedzi.",
                                 "done":"Zapis techniczny zakończony. Można zresetować."}[phase])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--technical", action="store_true", required=True)
    parser.add_argument("--scenario", choices=SCENARIOS, required=True)
    parser.add_argument("--variant", choices=("S","A"), required=True)
    parser.add_argument("--limit-ms", type=int, default=1000)
    args = parser.parse_args()
    if tk is None:
        parser.error("Tkinter is required for the technical GUI")
    root = tk.Tk()
    Panel(root,Trial(args.scenario,args.variant,args.limit_ms))
    root.mainloop()


if __name__ == "__main__":
    main()
