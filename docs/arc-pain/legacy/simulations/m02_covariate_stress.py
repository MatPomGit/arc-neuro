"""Bounded exploratory sensitivity analysis for ARC-PAIN issue #17.

Synthetic context-level errors, not participant data or a power calculation.
Run from simulations/: python m02_covariate_stress.py --output results/m02_stress
"""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from math import exp, log, log1p, sqrt
from pathlib import Path
from random import Random

import m02_multiseed_recovery as prior

BASE_SHA = "cbcdcc79b09b5200a249d966876311bf109ef68f"
SEEDS = tuple(range(2026101901, 2026101901 + 32))
REPEATS = (4, 16, 64)
NOISE_SD = (0.0, 0.4, 0.8)
ERROR_CORRELATION = 0.8


def sigmoid(z):
    return 1 / (1 + exp(-z)) if z >= 0 else exp(z) / (1 + exp(z))


def scaled_probability(option, kind, weight, scale, inverse_temperature):
    if scale <= 0 or inverse_temperature <= 0:
        raise ValueError("Scale and inverse temperature must be positive")
    return sigmoid(scale * inverse_temperature * prior.utility(option, kind, weight))


def measured_options(options, sd, rng):
    """Correlated additive errors on uncertainty/loss, shared across context repeats.

    No clipping: this is an errors-in-variables stress test on standardized cues,
    not a model of bounded questionnaire measurements.
    """
    if sd < 0:
        raise ValueError("Noise SD must be nonnegative")
    result = []
    for reward, cost, uncertainty, loss, desert in options:
        shared, independent = rng.gauss(0, 1), rng.gauss(0, 1)
        result.append((reward, cost, uncertainty + sd * shared,
                       loss + sd * (ERROR_CORRELATION * shared
                                    + sqrt(1 - ERROR_CORRELATION**2) * independent), desert))
    return result


def choose(losses):
    best = min(losses)
    ties = [i for i, value in enumerate(losses) if value <= best + prior.TIE_TOLERANCE]
    return ties[0], ties


def run(seeds=SEEDS, repeats=REPEATS, noise_sds=NOISE_SD):
    if not seeds or not repeats or not noise_sds or any(n < 1 for n in repeats):
        raise ValueError("Nonempty seeds, repeats and noise levels required")
    if len(set(seeds)) != len(seeds) or any(sd < 0 for sd in noise_sds):
        raise ValueError("Seeds must be unique and noise SD nonnegative")
    options = prior.design()
    candidates = prior.candidates()
    rows, calibration = [], []
    for seed in seeds:
        split = list(range(len(options)))
        Random(seed).shuffle(split)
        test, train = split[:8], split[8:]
        for sd in noise_sds:
            measured = measured_options(options, sd, Random(seed + 100000))
            probabilities = [[sigmoid(t * prior.utility(o, k, w)) for o in measured]
                             for k, w, t in candidates]
            logs = [[(log(max(p, 1e-15)), log1p(-min(p, 1-1e-15))) for p in ps]
                    for ps in probabilities]
            for gi, generator in enumerate(prior.GENERATORS):
                truth = [prior.generating_probability(o, generator) for o in options]
                for n in repeats:
                    # Separate response streams for fit and test; common random numbers
                    # pair noise/sample-size conditions. Prefixes give nested n.
                    train_rng = Random(seed + 200000 + 1009 * gi)
                    test_rng = Random(seed + 400000 + 1009 * gi)
                    # Generate full prefixes per context so increasing n retains observations.
                    train_counts = []
                    test_counts = []
                    for p in truth:
                        train_draws = [train_rng.random() for _ in range(max(repeats))]
                        test_draws = [test_rng.random() for _ in range(max(repeats))]
                        train_counts.append((sum(u < p for u in train_draws[:n]), n))
                        test_counts.append((sum(u < p for u in test_draws[:n]), n))
                    losses = [prior.log_loss_counts(train_counts, train, lp) for lp in logs]
                    winner, ties = choose(losses)
                    families = sorted({candidates[i][0] for i in ties})
                    family, weight, temperature = candidates[winner]
                    null_indices = [i for i, c in enumerate(candidates) if c[0] == "null"]
                    null = min(null_indices, key=lambda i: (losses[i], i))
                    own = [i for i, c in enumerate(candidates) if c[0] == generator]
                    own_fit = min(own, key=lambda i: (losses[i], i)) if own else None
                    ps = probabilities[winner]
                    brier = sum((test_counts[i][0]*(1-ps[i])**2
                                 + (n-test_counts[i][0])*ps[i]**2) for i in test) / (8*n)
                    rows.append(dict(seed=seed, generator=generator, noise_sd=sd,
                        repeats_per_context=n, train_choices=24*n, test_choices=8*n,
                        selected_family=family, selected_weight=weight,
                        selected_inverse_temperature=temperature,
                        tied_families=";".join(families),
                        recovered=int(family == generator and len(families) == 1)
                                  if generator in prior.KINDS else None,
                        family_oracle_weight_abs_error=abs(candidates[own_fit][1]-prior.TRUE_WEIGHT)
                            if generator in prior.KINDS[:-1] else None,
                        family_oracle_temperature_abs_error=abs(candidates[own_fit][2]-prior.TRUE_TEMPERATURE)
                            if generator in prior.KINDS else None,
                        heldout_log_loss=prior.log_loss_counts(test_counts, test, logs[winner]),
                        heldout_null_log_loss=prior.log_loss_counts(test_counts, test, logs[null]),
                        heldout_brier=brier,
                        heldout_truth_probability_rmse=sqrt(sum((ps[i]-truth[i])**2 for i in test)/8)))
                    for i in test:
                        calibration.append(dict(seed=seed, generator=generator, noise_sd=sd,
                            repeats_per_context=n, bin=min(9, int(10*ps[i])),
                            predicted=ps[i], true_probability=truth[i],
                            positives=test_counts[i][0], trials=n))
    return rows, calibration


def summarize(rows, calibration):
    grouped = defaultdict(list)
    for row in rows:
        grouped[(row["generator"], row["noise_sd"], row["repeats_per_context"])].append(row)
    summary = []
    for (generator, sd, n), group in sorted(grouped.items()):
        successes = sum(r["recovered"] or 0 for r in group)
        record = dict(generator=generator, noise_sd=sd, repeats_per_context=n, runs=len(group),
            selection_counts=dict(sorted(Counter(r["selected_family"] for r in group).items())),
            recovery_rate=successes/len(group) if generator in prior.KINDS else None,
            recovery_wilson95=prior.wilson_interval(successes, len(group))
                if generator in prior.KINDS else None)
        for key in ("heldout_log_loss", "heldout_null_log_loss", "heldout_brier",
                    "heldout_truth_probability_rmse", "family_oracle_weight_abs_error",
                    "family_oracle_temperature_abs_error"):
            values = [r[key] for r in group if r[key] is not None]
            record["mean_"+key] = sum(values)/len(values) if values else None
        summary.append(record)
    bins = defaultdict(list)
    for r in calibration:
        bins[(r["generator"], r["noise_sd"], r["repeats_per_context"], r["bin"])].append(r)
    reliability = []
    for (g, sd, n, b), group in sorted(bins.items()):
        reliability.append(dict(generator=g, noise_sd=sd, repeats_per_context=n, bin=b,
            context_predictions=len(group), trials=sum(r["trials"] for r in group),
            mean_predicted=sum(r["predicted"] for r in group)/len(group),
            mean_true_probability=sum(r["true_probability"] for r in group)/len(group),
            observed_fraction=sum(r["positives"] for r in group)/sum(r["trials"] for r in group)))
    return summary, reliability


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("results/m02_stress"))
    args = parser.parse_args()
    rows, calibration = run()
    summary, reliability = summarize(rows, calibration)
    args.output.mkdir(parents=True, exist_ok=True)
    document = dict(classification="exploratory_synthetic_not_human_validation",
        base_source_sha=BASE_SHA, seed_registry=list(SEEDS), repeats=list(REPEATS),
        noise_sd=list(NOISE_SD), uncertainty_loss_error_correlation=ERROR_CORRELATION,
        train_test_contexts=[24, 8], candidate_weights=list(prior.WEIGHTS),
        candidate_inverse_temperatures=list(prior.TEMPERATURES),
        scale_identity="sigmoid(beta*s*U) = sigmoid((beta/c)*(c*s)*U), c > 0",
        source_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                       for p in (Path(__file__), Path(prior.__file__))},
        limitations=["Full-factorial latent design only; old confounded designs remain in prior audit.",
            "Finite-grid MLE with fixed base coefficients, not continuous parameter identification.",
            "Gaussian context-level cue error; shared across repeats, no clipping, not a validated instrument model.",
            "Independent test outcomes and scenario-disjoint split; no held-out people.",
            "Monte Carlo Wilson intervals assume independent seeds, not independent within-seed choices.",
            "Out-of-family mixture recovery is undefined; choosing a family never recovers a mixture.",
            "Parameter errors condition on the known generator family; no confidence coverage claims.",
            "Exploratory, not frozen, preregistered, empirical or submission-ready."], summary=summary)
    (args.output/"summary.json").write_text(json.dumps(document, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    write_csv(args.output/"ledger.csv", rows)
    write_csv(args.output/"calibration.csv", reliability)
    print(f"{len(rows)} fits; {len(summary)} groups; {len(reliability)} reliability bins")


if __name__ == "__main__":
    main()
