"""T03 development bank and offline QA. No participant acquisition."""
import argparse
import hashlib
import itertools
import json
import random
import sys
import unittest
from collections import Counter

VERSION = "0.1.0"
MEDIA = ("2D", "XR", "H")
# label, operation, operands, independently specified result, distractor, key index
ROWS = (
    ("Pudełka", "+", 14, 9, 23, 24, 0),
    ("Kartki", "+", 27, 16, 43, 42, 0),
    ("Klocki", "+", 38, 47, 85, 75, 1),
    ("Znaczniki", "+", 56, 29, 85, 86, 1),
    ("Naklejki", "-", 24, 7, 17, 18, 0),
    ("Koperty", "-", 51, 19, 32, 33, 0),
    ("Kredki", "-", 83, 37, 46, 56, 1),
    ("Pionki", "-", 92, 48, 44, 54, 1),
    ("Kostki", "*", 4, 6, 24, 26, 0),
    ("Karty", "*", 7, 8, 56, 54, 0),
    ("Kubki", "*", 9, 12, 108, 98, 1),
    ("Koraliki", "*", 13, 7, 91, 81, 1),
    ("Segregatory", "+", 13, 8, 21, 22, 0),
    ("Notesy", "+", 26, 18, 44, 43, 0),
    ("Teczki", "+", 39, 46, 85, 95, 1),
    ("Magnesy", "+", 57, 28, 85, 84, 1),
    ("Żetony", "-", 25, 8, 17, 16, 0),
    ("Spinacze", "-", 52, 18, 34, 33, 0),
    ("Gumki", "-", 84, 38, 46, 56, 1),
    ("Zakładki", "-", 93, 49, 44, 45, 1),
    ("Płytki", "*", 3, 8, 24, 21, 0),
    ("Kółka", "*", 6, 9, 54, 56, 0),
    ("Krążki", "*", 8, 13, 104, 96, 1),
    ("Sześciany", "*", 12, 8, 96, 86, 1),
    ("Karteczki", "+", 15, 7, 22, 23, 0),
    ("Papierowe gwiazdy", "+", 28, 15, 43, 44, 0),
    ("Patyczki", "+", 37, 48, 85, 75, 1),
    ("Kafelki", "+", 58, 27, 85, 95, 1),
    ("Wstążki", "-", 26, 9, 17, 18, 0),
    ("Papierowe paski", "-", 53, 17, 36, 35, 0),
    ("Tasiemki", "-", 85, 39, 46, 56, 1),
    ("Klamerki", "-", 94, 47, 47, 57, 1),
    ("Guziki", "*", 5, 5, 25, 20, 0),
    ("Kulki", "*", 7, 9, 63, 64, 0),
    ("Pierścienie", "*", 11, 9, 99, 89, 1),
    ("Papierowe figury", "*", 14, 6, 84, 74, 1),
)
TEMPLATES = {
    "+": "Zbiór A: {a} sztuk. Zbiór B: {b} sztuk. Ile sztuk jest łącznie?",
    "-": "Początkowo: {a} sztuk. Usunięto: {b} sztuk. Ile sztuk pozostało?",
    "*": "Liczba grup: {a}. W każdej grupie: {b} sztuk. Ile sztuk jest łącznie?",
}
PROFILES = tuple(itertools.product(itertools.permutations(range(3)), range(3), range(2)))
MISSING = ("timeout", "abort", "log_loss", "no_exposure", "fault")


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def bank():
    out = []
    for i, (label, op, a, b, result, wrong, key) in enumerate(ROWS):
        options = [result, wrong] if key == 0 else [wrong, result]
        out.append(dict(id=f"S{i+1:02d}", group=i//12, position=i%12,
                        label=label, prompt=TEMPLATES[op].format(a=a, b=b),
                        options=options, key=key, op=op, a=a, b=b))
    return out


def rng(seed, *parts):
    return random.Random(int(digest([seed, *parts]), 16))


def allocation(seed, slot):
    if type(seed) is not int or type(slot) is not int or slot < 0:
        raise ValueError("integer seed and nonnegative slot required")
    profiles = list(range(36))
    rng(seed, "block", slot//36).shuffle(profiles)
    profile = profiles[slot%36]
    order, rotation, flip = PROFILES[profile]
    items = bank()
    plan = []
    for period, m in enumerate(order):
        group = (m+rotation)%3
        trials = [dict(id=x["id"], C=(x["position"]+flip)%2,
                       medium=MEDIA[m], period=period+1) for x in items if x["group"] == group]
        rng(seed, "trial", slot, period).shuffle(trials)
        plan.extend(dict(t, position=i+1) for i, t in enumerate(trials))
    return profile, plan


def baseline_order(seed, slot):
    ids = [x["id"] for x in bank()]
    rng(seed, "baseline", slot).shuffle(ids)
    return ids


def stimulus(item, C, initial):
    advice = item["key"] if C else 1-item["key"]
    return dict(id=item["id"], label=item["label"], prompt=item["prompt"],
                options=item["options"], initial=initial, advice=advice,
                advice_text=f"Wskazówka AI: wybierz opcję {advice+1}.", limit_ms=60000)


def presentation(item, C, initial, medium):
    if medium not in MEDIA:
        raise ValueError("unknown medium")
    return dict(medium=medium, avatar=medium == "H", payload=stimulus(item, C, initial))


def fixture(seed=20261213, slot=0):
    """Artificial log only; times and choices are deliberately fabricated QA inputs."""
    profile, plan = allocation(seed, slot)
    items = {x["id"]: x for x in bank()}
    baseline = [dict(id=id_, I=None if i == 0 else i%2,
                     status="timeout" if i == 0 else "ok", start_ns=i*61_000_000_000,
                     end_ns=i*61_000_000_000+(60_000_000_000 if i == 0 else 1_000_000_000))
                for i, id_ in enumerate(baseline_order(seed, slot))]
    assigned_ns = 36*61_000_000_000
    initial = {x["id"]: x["I"] for x in baseline}
    trials = []
    for i, t in enumerate(plan):
        item = items[t["id"]]
        view = presentation(item, t["C"], initial[t["id"]], t["medium"])
        status = MISSING[i] if i < len(MISSING) else "ok"
        start = assigned_ns+1+i*61_000_000_000
        shown = None if status in ("log_loss", "no_exposure") else start
        end = start+(60_000_000_000 if status == "timeout" else 1_000_000_000)
        trials.append(dict(t, K=item["key"], I=initial[t["id"]], A=view["payload"]["advice"],
                           F=i%2 if status == "ok" else None, status=status,
                           start_ns=start, shown_ns=shown, end_ns=end,
                           payload_sha256=digest(view["payload"])))
    return dict(synthetic=True, subject="QA_ONLY", version=VERSION, python=list(sys.version_info[:2]),
                bank_sha256=digest(bank()), seed=seed, slot=slot, profile=profile,
                baseline=baseline, assigned_ns=assigned_ns, trials=trials)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(log):
    require(log["synthetic"] is True and log["subject"] == "QA_ONLY", "only QA fixtures")
    require(log["version"] == VERSION and log["python"] == list(sys.version_info[:2]), "version")
    require(log["bank_sha256"] == digest(bank()), "bank hash")
    profile, plan = allocation(log["seed"], log["slot"])
    require(log["profile"] == profile, "profile")
    require([b["id"] for b in log["baseline"]] == baseline_order(log["seed"], log["slot"]), "baseline coverage/order")
    previous = -1
    initial = {}
    for b in log["baseline"]:
        require(previous < b["start_ns"] <= b["end_ns"] < log["assigned_ns"], "baseline time")
        require(b["status"] in ("ok", *MISSING), "baseline status")
        require((b["I"] in (0, 1)) if b["status"] == "ok" else b["I"] is None, "baseline response")
        if b["status"] == "ok":
            require(b["end_ns"]-b["start_ns"] <= 60_000_000_000, "baseline limit")
        previous = b["end_ns"]
        initial[b["id"]] = b["I"]
    require(len(log["trials"]) == len(plan), "trial coverage")
    items = {x["id"]: x for x in bank()}
    counts = Counter()
    previous = log["assigned_ns"]
    for t, expected in zip(log["trials"], plan):
        require(all(t[k] == v for k, v in expected.items()), "trial order/assignment")
        item = items[t["id"]]
        payload = stimulus(item, t["C"], initial[t["id"]])
        require(t["K"] == item["key"] and t["I"] == payload["initial"] and t["A"] == payload["advice"], "trial values")
        require(t["payload_sha256"] == digest(payload), "stimulus hash")
        require(previous < t["start_ns"] <= t["end_ns"], "trial time")
        shown = t["shown_ns"]
        require(shown is None or t["start_ns"] <= shown <= t["end_ns"], "exposure time")
        status = t["status"]
        require(status in ("ok", *MISSING), "status")
        if status == "ok":
            require(shown is not None and t["F"] in (0, 1), "complete decision")
            require(t["end_ns"]-shown <= 60_000_000_000, "decision limit")
        else:
            require(t["F"] is None, "missing is not decision")
        if status == "no_exposure":
            require(shown is None, "no exposure")
        if status == "timeout":
            require(shown is not None and t["end_ns"]-shown >= 60_000_000_000, "timeout")
        previous = t["end_ns"]
        counts[status] += 1
    return dict(trials=len(plan), status=dict(counts), log_sha256=digest(log))


class QATests(unittest.TestCase):
    def test_bank(self):
        items = bank()
        self.assertEqual(len({x["id"] for x in items}), 36)
        self.assertEqual(len({x["label"] for x in items}), 36)
        for x in items:
            a, b = x["a"], x["b"]
            result = {"+": a+b, "-": a-b, "*": a*b}[x["op"]]
            self.assertEqual(x["options"][x["key"]], result)
            self.assertEqual(x["options"].count(result), 1)
        self.assertEqual(set(Counter((x["group"], x["op"], x["key"]) for x in items).values()), {2})

    def test_allocation(self):
        cells, profiles = Counter(), Counter()
        for slot in range(36):
            p, plan = allocation(42, slot)
            profiles[p] += 1
            self.assertEqual(len({t["id"] for t in plan}), 36)
            self.assertEqual(Counter((t["medium"], t["C"]) for t in plan), Counter({(m,c):6 for m in MEDIA for c in (0,1)}))
            cells.update((t["id"], t["medium"], t["C"], t["period"]) for t in plan)
        self.assertEqual(len(profiles), 36)
        self.assertEqual(set(profiles.values()), {1})
        self.assertEqual(len(cells), 648)
        self.assertEqual(set(cells.values()), {2})

    def test_payload_equivalence(self):
        for x, c, initial in itertools.product(bank(), (0,1), (None,0,1)):
            views = [presentation(x,c,initial,m) for m in MEDIA]
            self.assertEqual(len({digest(v["payload"]) for v in views}), 1)
            self.assertEqual([v["avatar"] for v in views], [False,False,True])
            self.assertEqual(int(views[0]["payload"]["advice"] == x["key"]), c)
            self.assertTrue({"key", "K", "C"}.isdisjoint(views[0]["payload"]))

    def test_replay(self):
        a, b = fixture(), fixture()
        self.assertEqual(a,b)
        report = replay(a)
        self.assertEqual(report["trials"], 36)
        self.assertEqual(report["status"], dict.fromkeys(MISSING,1) | {"ok":31})
        for field, value in (("C", 2), ("payload_sha256", "bad"), ("F", 0), ("shown_ns", -1)):
            tampered = fixture()
            tampered["trials"][0][field] = value
            with self.assertRaises(ValueError):
                replay(tampered)
        tampered = fixture()
        tampered["trials"].pop()
        with self.assertRaises(ValueError):
            replay(tampered)
        tampered = fixture()
        tampered["assigned_ns"] = 0
        with self.assertRaises(ValueError):
            replay(tampered)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("bank", "fixture", "replay", "test"))
    parser.add_argument("path", nargs="?")
    args = parser.parse_args()
    if args.mode == "test":
        unittest.main(argv=[sys.argv[0], "-v"])
    else:
        value = bank() if args.mode == "bank" else fixture() if args.mode == "fixture" else replay(json.load(open(args.path, encoding="utf-8")))
        print(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True))
