"""P09 T03: synthetic cross-device replay; no clinical or hardware validation."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import math
import random

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "replay_config.json"
P01 = HERE.parent.parent / "MSC-ADHD-P01/contracts/config/phase0_recovery.example.json"


def load_config():
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    upstream_bytes = P01.read_bytes()
    upstream = json.loads(upstream_bytes)
    if upstream["status"] != "synthetic_example_not_frozen":
        raise ValueError("P01 synthetic contract changed")
    recovery = upstream["recovery"]
    grid = upstream["observation_interval_ms"]
    horizon = recovery["censor_limit_ms"]
    count = recovery["stability_window_updates"]
    if (grid, horizon, count, recovery["latency_origin"]) != (
        1000, 20000, 3, "recovery_monitoring_onset"
    ):
        raise ValueError("P01/T02 mismatch: review before replay")
    return dict(cfg, grid=grid, horizon=horizon, count=count,
                delta=recovery["delta"], p01_sha256=hashlib.sha256(upstream_bytes).hexdigest())


@dataclass(frozen=True)
class Result:
    status: str
    time: float | None = None
    confirmation: float | None = None
    stop: bool = False


@dataclass(frozen=True)
class Pair:
    participant: str
    session: str
    episode: str
    context: int
    a: Result | None
    b: Result | None
    opportunity: str = "eligible"

    @property
    def key(self):
        return self.participant, self.session, self.episode, self.context


VALID = {"observed", "censored"}


def recover(values, cfg, stop_ms=None):
    """Conservative first qualifying run, on the shared physical-time grid."""
    grid, horizon, count = (cfg[k] for k in ("grid", "horizon", "count"))
    if len(values) != horizon // grid:
        raise ValueError("wrong number of updates")
    run = 0
    for i, value in enumerate(values, 1):
        t = i * grid
        if stop_ms is not None and stop_ms <= t:
            return Result("stop", stop=True)
        if value is None or not math.isfinite(value) or value > 0:
            return Result("invalid", stop=stop_ms is not None)
        run = run + 1 if value >= -cfg["delta"] else 0
        if run == count:
            return Result("observed", t - (count - 1) * grid, t, stop_ms is not None)
    return Result("censored", stop=stop_ms is not None)


def track(cfg, onset, *, period=250, offset=0, ppm=0, jitter=0,
          anchor_error=0, gap=None, stop_ms=None, rng=None):
    """Simulated q(t) acquisition; calibrate clock on anchors independent of outcome."""
    rng = rng or random.Random(0)
    if period <= 0 or not math.isfinite(period):
        raise ValueError("invalid period")
    rate = 1 + ppm * 1e-6
    if rate <= 0 or not all(math.isfinite(x) for x in (offset, ppm, jitter, anchor_error)):
        raise ValueError("invalid clock")
    if jitter < 0:
        raise ValueError("negative jitter")
    # Two calibration anchors, two disjoint validation anchors; no recovery values.
    clock = lambda t: offset + rate * t
    raw0, raw1 = clock(-10000) + anchor_error, clock(30000) + anchor_error
    slope = (raw1 - raw0) / 40000
    intercept = raw0 + 10000 * slope
    mapped = lambda raw: (raw - intercept) / slope
    residual = max(abs(mapped(clock(t)) - t) for t in (0, 20000))
    if residual > cfg["anchor_residual_limit_ms"]:
        return Result("invalid", stop=stop_ms is not None)
    samples = []
    t = 0
    while t <= cfg["horizon"]:
        if gap is None or not gap[0] <= t <= gap[1]:
            q = -0.25 if onset is not None and t >= onset else -1.0
            samples.append((mapped(clock(t) + rng.uniform(-jitter, jitter)), t, q))
        t += period
    if any(b[0] <= a[0] for a, b in zip(samples, samples[1:])):
        return Result("invalid", stop=stop_ms is not None)
    # Use last mapped sample at or before each grid point, within age budget.
    # Physical time is a synthetic oracle, not available to the device algorithm.
    # No actual future sample is used in this synthetic experiment.
    values = []
    pos = 0
    last = None
    for end in range(cfg["grid"], cfg["horizon"] + 1, cfg["grid"]):
        while pos < len(samples) and samples[pos][0] <= end + 1e-8 and samples[pos][1] <= end:
            last = samples[pos]
            pos += 1
        values.append(last[2] if last is not None and end - last[0] <= cfg["max_age_ms"] + 1e-8 else None)
    return recover(values, cfg, stop_ms)


def weighted_quantile(blocks, p):
    """Inverse ECDF; exactly equal participant masses even at ties."""
    if not blocks or any(not block for block in blocks):
        raise ValueError("empty blocks")
    if not 0 <= p <= 1:
        raise ValueError("invalid quantile")
    target = Fraction(str(p)) * len(blocks)
    items = sorted((value, Fraction(1, len(block))) for block in blocks for value in block)
    cumulative = Fraction(0)
    for value, weight in items:
        cumulative += weight
        if cumulative >= target:
            return value
    return items[-1][0]


def describe(blocks, e):
    if not blocks:
        return None
    n = len(blocks)
    share = sum(sum(abs(d) <= e for d in block) / len(block) for block in blocks) / n
    radius = math.sqrt(math.log(40) / (2 * n))
    return {"n": n, "pairs": sum(map(len, blocks)),
            "median_abs_ms": weighted_quantile([[abs(d) for d in b] for b in blocks], .5),
            "bias_ms": sum(sum(b) / len(b) for b in blocks) / n,
            "loa_ms": [weighted_quantile(blocks, .025), weighted_quantile(blocks, .975)],
            "share_in_margin": share,
            "hoeffding_95": [max(0., share-radius), min(1., share+radius)] if n >= 2 else None}


def percentile(values, p):
    # Linear percentile of bootstrap distribution, not the empirical weighted ECDF.
    xs = sorted(values)
    i = p * (len(xs)-1)
    lo, hi = math.floor(i), math.ceil(i)
    return xs[lo] + (i-lo) * (xs[hi]-xs[lo])


def summarize(pairs, cfg):
    groups = {c: defaultdict(list) for c in (0, 1)}
    counts = {c: Counter() for c in (0, 1)}
    persons = {c: set() for c in (0, 1)}
    ba = {c: [] for c in (0, 1)}
    seen = set()
    for pair in pairs:
        if pair.key in seen:
            raise ValueError("duplicate pair key")
        seen.add(pair.key)
        if pair.context not in (0, 1) or pair.opportunity not in ("eligible", "not_done", "ineligible"):
            raise ValueError("invalid context/opportunity")
        c = pair.context
        counter = counts[c]
        persons[c].add(pair.participant)
        counter["scheduled"] += 1
        counter[pair.opportunity] += 1
        if pair.opportunity != "eligible":
            if pair.a is not None or pair.b is not None:
                raise ValueError("ineligible opportunity contains outcome")
            continue
        if pair.a is None or pair.b is None:
            raise ValueError("eligible opportunity requires explicit statuses")
        for result in (pair.a, pair.b):
            if result.status not in VALID | {"invalid", "missing", "stop"}:
                raise ValueError("invalid status")
            if type(result.stop) is not bool or (result.status == "stop" and not result.stop):
                raise ValueError("invalid STOP flag")
            if result.status == "observed":
                if (result.time is None or result.confirmation is None
                    or not math.isfinite(result.time) or not math.isfinite(result.confirmation)
                    or not cfg["grid"] <= result.time <= result.confirmation <= cfg["horizon"]
                    or result.time % cfg["grid"] != 0
                    or result.confirmation % cfg["grid"] != 0
                    or result.confirmation - result.time != (cfg["count"]-1)*cfg["grid"]):
                    raise ValueError("invalid observed time")
            elif result.time is not None or result.confirmation is not None:
                raise ValueError("nonobserved status has time")
        a, b = pair.a, pair.b
        counter["status_" + a.status + "_" + b.status] += 1
        counter["stop_flag"] += int(a.stop or b.stop)
        missing = int(a.status in {"invalid", "missing"}) + int(b.status in {"invalid", "missing"})
        counter["one_missing"] += int(missing == 1)
        counter["both_missing"] += int(missing == 2)
        if a.status in VALID and b.status in VALID:
            counter["valid_status_pair"] += 1
            counter["status_disagreement"] += int(a.status != b.status)
        if a.status == b.status == "observed":
            counter["observed_pair"] += 1
            groups[c][pair.participant].append(b.time - a.time)
            ba[c].append({"participant": pair.participant, "mean_ms": (a.time+b.time)/2,
                          "difference_ms": b.time-a.time, "confirmation_difference_ms": b.confirmation-a.confirmation})
    common = sorted(groups[0].keys() & groups[1].keys())
    blocks = {c: [groups[c][i] for i in common] for c in (0, 1)}
    e, m = cfg["e_ms"], cfg["m_ms"]
    report = {"synthetic_only": True, "common_n": len(common), "contexts": {}}
    for c in (0, 1):
        k = counts[c]
        eligible, valid = k["eligible"], k["valid_status_pair"]
        availability = valid/eligible if eligible else None
        discordance = k["status_disagreement"]/valid if valid else None
        report["contexts"][str(c)] = {
            "counts": {**{key: k[key] for key in ("scheduled", "eligible", "not_done", "ineligible",
                        "valid_status_pair", "observed_pair", "status_disagreement", "stop_flag",
                        "one_missing", "both_missing")}, **dict(sorted(k.items()))}, "persons": len(persons[c]),
            "excluded_from_common": len(persons[c]-set(common)),
            "availability": availability, "status_disagreement": discordance,
            "one_missing_fraction": k["one_missing"]/eligible if eligible else None,
            "both_missing_fraction": k["both_missing"]/eligible if eligible else None,
            "observed_pair_fraction": k["observed_pair"]/eligible if eligible else None,
            "quality_gate": availability is not None and discordance is not None
                            and availability >= cfg["availability_min"]
                            and discordance <= cfg["discordance_max"],
            "common": describe(blocks[c], e),
            "all_available": describe(list(groups[c].values()), e),
            "bland_altman": ba[c]}
    report["sensitivity_e"] = {str(e0): {str(c): describe(blocks[c], e0) for c in (0,1)}
                               for e0 in cfg["e_sensitivity_ms"]}
    report["sensitivity_m_ci_only"] = {str(m0): None for m0 in cfg["m_sensitivity_ms"]}
    report.update(D_ms=None, ci95=None, ci90=None, h1_supported=None, stable=None,
                  bootstrap_degenerate=None, ci95_zero_width=None, ci90_zero_width=None,
                  bootstrap_replicates=0)
    if not common:
        return report
    def difference(indices):
        return (weighted_quantile([[abs(d) for d in blocks[1][i]] for i in indices], .5)
                - weighted_quantile([[abs(d) for d in blocks[0][i]] for i in indices], .5))
    n = len(common)
    report["D_ms"] = difference(range(n))
    if n < 2:
        return report
    rng = random.Random(cfg["seed"])
    samples = [difference(rng.choices(range(n), k=n)) for _ in range(cfg["bootstrap"])]
    report["bootstrap_replicates"] = len(samples)
    report["bootstrap_degenerate"] = min(samples) == max(samples)
    report["ci95"] = [percentile(samples, .025), percentile(samples, .975)]
    report["ci90"] = [percentile(samples, .05), percentile(samples, .95)]
    report["ci95_zero_width"] = report["ci95"][0] == report["ci95"][1]
    report["ci90_zero_width"] = report["ci90"][0] == report["ci90"][1]
    if not report["bootstrap_degenerate"] and not report["ci95_zero_width"]:
        report["h1_supported"] = report["ci95"][0] > 0
    if not report["bootstrap_degenerate"] and not report["ci90_zero_width"]:
        report["sensitivity_m_ci_only"] = {str(m0): report["ci90"][0] > -m0 and report["ci90"][1] < m0
                                   for m0 in cfg["m_sensitivity_ms"]}
        report["stable"] = (report["ci90"][0] > -m and report["ci90"][1] < m
                            and all(x["quality_gate"] and
                                    x["common"]["hoeffding_95"][0] >= cfg["agreement_min"]
                                    for x in report["contexts"].values()))
    return report


def scenarios(cfg):
    """Same synthetic latent episode in A and B; perturb B's measured stream."""
    scenarios = {
        "identity": {}, "context_delay": {"delay": 1000},
        "heterogeneous_delay": {"heterogeneous": True},
        "calibrated_clock": {"offset": 500, "ppm": 300},
        "residual_clock": {"anchor_error": 150},
        "jitter": {"jitter": 80}, "low_frequency": {"period": 1500},
        "gap": {"gap": (2000, 4000)}, "one_missing": {"missing": True},
        "censor": {"censor": True}, "early_stop": {"stop_ms": 2000},
        "late_stop": {"stop_ms": 18000}, "selective_loss": {"selective": True},
    }
    for name, options in scenarios.items():
        rng = random.Random(cfg["seed"])
        pairs = []
        for i in range(cfg["participants"]):
            for c in (0, 1):
                for j in range(cfg["episodes"]):
                    onset = 3000 + 1000*((i+j) % 4)
                    a = track(cfg, onset)
                    kw = dict(options) if c else {}
                    delay = kw.pop("delay", 0)
                    if kw.pop("heterogeneous", False):
                        delay = 1000*(i % 3)
                    missing = kw.pop("missing", False)
                    censor = kw.pop("censor", False)
                    selective = kw.pop("selective", False)
                    b = (Result("missing") if missing or (selective and i % 2 == 0)
                         else track(cfg, None if censor else onset+delay, rng=rng, **kw))
                    pairs.append(Pair(str(i), str(c), str(j), c, a, b))
        yield name, pairs


def main():
    cfg = load_config()
    output = {"version": cfg["version"], "synthetic_only": True, "config": cfg,
              "scenarios": {name: summarize(pairs, cfg) for name, pairs in scenarios(cfg)}}
    print(json.dumps(output, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
