"""E1.2.6 selective classification under unknown missingness and distribution shift."""
import argparse
import hashlib
import json
import platform
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.stats import beta

import transport_qualification as tq

eq = tq.eq
FAMILIES = tq.FAMILIES
BASE_SHA = "2ca852b71c26cf62413c23bc370c88a3b9df50cb"
MARGINS = (0., .05, .1, .2, .3, .4, .5, .75)
RISK_LIMIT = .4
ALPHA = .05


def mar_probabilities(n, assignment):
    """Time index and randomized arm are always available, even for hidden events."""
    late = np.arange(eq.LENGTH) >= eq.LENGTH // 2
    event = np.broadcast_to(.1 + .4 * late, (n, eq.LENGTH)).copy()
    probe = np.full(n, .3)
    if assignment is not None:
        arm = 2 * assignment - 1
        event += .1 * arm[:, None]
        probe += .2 * arm
    return event, probe


def masked_features(log, scenario, mixture=None):
    if scenario not in ("mar", "unknown_mix"):
        return tq.features(log, scenario)
    events, probe, uniforms, assignment = log
    ep, pp = mar_probabilities(len(events), assignment)
    if scenario == "unknown_mix":
        # Independent latent mixture membership: only realized masks enter features.
        if mixture is None or mixture.shape != (len(events),):
            raise ValueError("missingness mixture requires one independent draw per person")
        ep[mixture == 0] = .3
        pp[mixture == 0] = .3
        ep[mixture == 2] = .1 + .4 * (1 - events[mixture == 2, :, 2])
        pp[mixture == 2] = .1 + .4 * (1 - probe[mixture == 2, 1])
    missing = uniforms[:, :-1] < ep
    probe_missing = uniforms[:, -1] < pp
    observed = events.copy()
    observed[missing] = np.nan
    test = probe.copy()
    test[probe_missing] = np.nan
    x = eq.extract_features(observed, test, missing, probe_missing)
    if assignment is not None:
        arms = [eq.mean_available(x[assignment == arm].reshape(-1, eq.ARM_SIZE, x.shape[1]), axis=1)
                for arm in (0, 1)]
        x = np.column_stack((*arms, arms[1] - arms[0]))
    return x, missing.mean(), probe_missing.mean(), np.isnan(x).mean()


def interval(k, n, alpha=ALPHA):
    """Pointwise two-sided exact binomial interval; undefined denominator stays null."""
    if not n:
        return None
    return [float(beta.ppf(alpha / 2, k, n - k + 1)) if k else 0.,
            float(beta.ppf(1 - alpha / 2, k + 1, n - k)) if k < n else 1.]


def error_upper(k, n, alpha):
    """One-sided Clopper-Pearson; zero acceptances cannot qualify a rule."""
    if not n:
        return None
    return float(beta.ppf(1 - alpha, k + 1, n - k)) if k < n else 1.


def decision(fit, x, radius, margin_floor):
    forced, dist, margin, informative = fit.score(x)
    accepted = informative & (dist <= radius) & (margin > margin_floor)
    return forced, accepted


def calibrate(fit, x, y):
    """Fixed train-only radius and finite margin grid; choose on independent IID mixture."""
    radius = fit.radius
    candidates = []
    for threshold in MARGINS:
        forced, accepted = decision(fit, x, radius, threshold)
        n = int(accepted.sum())
        k = int(np.sum(accepted & (forced != y)))
        upper = error_upper(k, n, ALPHA / len(MARGINS))
        candidates.append(dict(margin=threshold, accepted=n, errors=k, upper=upper,
                               eligible=upper is not None and upper <= RISK_LIMIT))
    eligible = [r for r in candidates if r["eligible"]]
    chosen = max(eligible, key=lambda r: r["accepted"]) if eligible else None
    return dict(radius=radius, chosen_margin=chosen["margin"] if chosen else None,
                candidates=candidates, n=len(y))


def metrics(forced, accepted, y=None, compatible=()):
    n = len(accepted)
    a = int(accepted.sum())
    record = dict(n=n, accepted=a, coverage=a/n, coverage_ci95=interval(a, n),
                  accepted_counts=np.bincount(forced[accepted], minlength=len(FAMILIES)).tolist())
    if y is not None:
        errors = int(np.sum(accepted & (forced != y)))
        correct = int(np.sum(forced == y))
        record.update(forced_accuracy=correct/n, forced_accuracy_ci95=interval(correct, n),
                      accepted_errors=errors,
                      accepted_by_true_family=np.bincount(y[accepted], minlength=len(FAMILIES)).tolist(),
                      errors_by_true_family=np.bincount(y[accepted & (forced != y)], minlength=len(FAMILIES)).tolist(),
                      selective_risk=errors/a if a else None,
                      selective_risk_ci95=interval(errors, a))
    elif compatible:
        record.update(compatible_labels=list(compatible),
                      compatible_accepted=int(np.sum(accepted & np.isin(
                          forced, [FAMILIES.index(v) for v in compatible]))))
    return record


def diagnostic(unit, train_per_family, calibration_n, pilot_n, offset, rng):
    cohort = unit == "cohort"

    def build(family, root, cell, n, params=None):
        size = n * 2 * eq.ARM_SIZE if cohort else n
        return tq.observed_log(size, family, root, cell, rng, n if cohort else None, params)

    def labels(root, n):
        # IID equal-weight family prior: allows binomial bounds conditional on acceptance.
        y = rng(root, 4, offset, 0, 9).integers(len(FAMILIES), size=n)
        return np.bincount(y, minlength=len(FAMILIES))

    def batches(root, counts, cell, parameters=None):
        return [(i, build(f, root, cell+i, int(counts[i]),
                          None if parameters is None else parameters[f]))
                for i, f in enumerate(FAMILIES) if counts[i]]

    def aggregate(logs, scenario, root, cell):
        rows = []
        ys = []
        for i, log in logs:
            mix = rng(root, 4, cell+i, 0, 10).integers(3, size=len(log[0]))
            r = masked_features(log, scenario, mix)
            rows.append(r)
            ys.extend([i]*len(r[0]))
        x = np.concatenate([r[0] for r in rows])
        # Each cohort has the same 40 records, so unit counts give correct weighting.
        stats = np.average([r[1:] for r in rows], axis=0, weights=[len(r[0]) for r in rows])
        return x, np.array(ys), stats

    train, train_y, _ = aggregate(batches(2202, [train_per_family]*len(FAMILIES), offset+10),
                                  "none", 2202, offset+10)
    # Radius fit on training only. Heuristic comparison uses nominal calibration separately.
    fit = tq.NominalCentroid(train, train_y, train)
    cal_counts = labels(1101, calibration_n)
    cal, cal_y, _ = aggregate(batches(1101, cal_counts, offset+20), "none", 1101, offset+20)
    rule = calibrate(fit, cal, cal_y)
    _, cal_dist, cal_margin, _ = fit.score(cal)
    heuristic = (float(np.quantile(cal_dist, .95)), float(np.quantile(cal_margin, .05)))
    pilot_counts = labels(3303, pilot_n)
    nominal = batches(3303, pilot_counts, offset+30)
    nuisance = batches(3303, pilot_counts, offset+30, {f:tq.NUISANCE for f in FAMILIES})
    weak = batches(3303, pilot_counts, offset+30, tq.WEAK)
    scenarios = {
        "nominal": (nominal, "none"), "mcar30": (nominal, "mcar30"),
        "mar": (nominal, "mar"), "mnar": (nominal, "mnar"),
        "unknown_mix": (nominal, "unknown_mix"),
        "nuisance": (nuisance, "none"), "nuisance_mar": (nuisance, "mar"),
        "nuisance_unknown_mix": (nuisance, "unknown_mix"), "weak": (weak, "none"),
    }

    def report(x, y=None, compatible=()):
        forced, accepted = decision(fit, x, rule["radius"], rule["chosen_margin"]
                                    if rule["chosen_margin"] is not None else np.inf)
        _, heuristic_accepted = decision(fit, x, *heuristic)
        return dict(calibrated=metrics(forced, accepted, y, compatible),
                    heuristic=metrics(forced, heuristic_accepted, y, compatible))

    labeled = {}
    for name, (logs, mask) in scenarios.items():
        x, y, stats = aggregate(logs, mask, 3303, offset+30)
        labeled[name] = dict(report(x, y), event_missing=float(stats[0]),
                             probe_missing=float(stats[1]), unknown_aggregate_fraction=float(stats[2]))
    unlabeled = {}
    for i, (name, (carrier, params, compatible, alias)) in enumerate(tq.UNLABELED.items()):
        cell = offset+40+i
        n = 200
        log = build(carrier, 3303, cell, n, params)
        equal = None
        if alias is not None:
            reference = build(alias, 3303, cell, n)
            equal = all(a is None and b is None or np.array_equal(a,b) for a,b in zip(log,reference))
            if not equal:
                raise RuntimeError("claimed boundary equivalence not reproduced")
        x, *_ = masked_features(log, "none")
        unlabeled[name] = dict(report(x, compatible=compatible), alias_exact_observed_logs=equal)
    return dict(train_per_family=train_per_family, calibration_counts=cal_counts.tolist(),
                pilot_counts=pilot_counts.tolist(), calibration=rule,
                fit=dict(active_features=np.flatnonzero(fit.active).tolist(), mean=fit.mean.tolist(),
                         scale=fit.scale.tolist(), centroids=fit.centroids.tolist()),
                heuristic=dict(radius=heuristic[0],margin=heuristic[1]),
                labeled=labeled,unlabeled=unlabeled)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError("use a new pilot output path")
    paths = (Path(__file__),Path(tq.__file__),Path(eq.__file__),
             Path(tq.model.__file__),Path(eq.cp_pilot.__file__))
    hashes = lambda:{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    before = hashes()
    start = time.perf_counter()
    results = {unit:diagnostic(unit, train, cal, pilot, offset, eq.cp_pilot.rng)
               for unit, train, cal, pilot, offset in
               (("individual",400,1000,1000,2100),("cohort",60,500,500,2300))}
    if before != hashes():
        raise RuntimeError("source changed during diagnostic")
    record = dict(stage="PARTIAL_T03",primary_contrast="NOT_RUN",base_sha=BASE_SHA,
                  configuration=dict(families=list(FAMILIES),roots=dict(training=2202,calibration=1101,pilot=3303),
                      cell_offsets=dict(individual=2100,cohort=2300),
                      splits="IID family draws at offset stream 9; train offset+10+j, cal offset+20+j, pilot offset+30+j, unlabeled offset+40+i",
                      mixture_stream=10,mask_stream=7,assignment_stream=8,episodes=eq.LENGTH,arm_size=eq.ARM_SIZE,margin_candidates=list(MARGINS),
                      nominal_risk_limit=RISK_LIMIT,nominal_familywise_alpha=ALPHA,
                      radius="95th percentile of training RMS nearest-centroid distance",
                      threshold="largest calibration coverage subject to Bonferroni-adjusted one-sided exact error bound",
                      mar="event p=.1+.4*late+.1*(2*arm-1) when cohort; probe p=.3+.2*(2*arm-1) when cohort",
                      unknown_mix="independent uniform participant-level mixture of MCAR30, MAR and MNAR, labels unavailable to classifier",
                      nuisance=tq.NUISANCE,weak=tq.WEAK),
                  source_sha256=before,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                  elapsed_seconds=time.perf_counter()-start,results=results,
                  limitations=["Fixed candidate rules conditional on train; independent IID nominal family mixture for calibration and heldout.",
                    "Nominal calibration risk bound applies only to nominal mixture, not every family, unknown mechanism, prevalence or parameter shift.",
                    "Pilot intervals are pointwise exact binomial, conditional on fitted rule and simulation assumptions; scenarios paired, no simultaneous claim.",
                    "No eligible rule or zero accepted implies undefined selective risk, not zero.",
                    "Unlabeled stress tests have no unique truth; coverage alone is not OOD validation.",
                    "Synthetic secondary classification only; no parameter recovery, protocol freeze or final seeds, primary ITT unchanged."])
    args.output.write_text(json.dumps(record,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
