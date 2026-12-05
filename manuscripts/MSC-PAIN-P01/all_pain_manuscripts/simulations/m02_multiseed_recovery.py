"""Exploratory M02 finite-sample recovery and misspecification stress test.

Synthetic binary choices only. No participant data or confirmatory inference.
Python 3.10+ standard library. Run from simulations/:
    python m02_multiseed_recovery.py --summary results/m02_multiseed_summary.json
    python m02_multiseed_recovery.py --ledger results/m02_multiseed_ledger.csv
"""
import argparse
import csv
import json
from collections import Counter, defaultdict
from math import exp, log, sqrt
from pathlib import Path
from random import Random

KINDS = ("uncertainty", "backlash", "desert", "effort", "null")
GENERATORS = KINDS + ("mixture",)
WEIGHTS = (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0)
TEMPERATURES = (0.5, 0.75, 1.0, 1.25, 1.5, 2.0)
TRUE_WEIGHT = 1.5
TRUE_TEMPERATURE = 1.25
SEEDS = tuple(range(2026101201, 2026101201 + 64))
REPEATS_PER_CONTEXT = 12
RESPONSE_FLIP_RATES = (0.0, 0.05)
TIE_TOLERANCE = 1e-10


def design():
    from itertools import product
    return list(product((1.5, 2.5), (0.5, 1.5), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0)))


def utility(option, kind, weight):
    reward, cost, uncertainty, loss, desert = option
    base = reward - cost
    if kind == "uncertainty":
        return base - weight * uncertainty
    if kind == "backlash":
        return base - weight * loss
    if kind == "desert":
        return base + 0.75 * desert * cost - weight * desert * max(0.0, reward)
    if kind == "effort":
        return base + weight * cost
    if kind == "null":
        return base
    raise ValueError(kind)


def probability(option, kind, weight, temperature):
    z = temperature * utility(option, kind, weight)
    return 1.0 / (1.0 + exp(-z))


def generating_probability(option, generator):
    if generator == "mixture":
        return 0.5 * probability(option, "uncertainty", TRUE_WEIGHT, TRUE_TEMPERATURE) + 0.5 * probability(option, "backlash", TRUE_WEIGHT, TRUE_TEMPERATURE)
    return probability(option, generator, TRUE_WEIGHT, TRUE_TEMPERATURE)


def candidates():
    # Null is preferred only for EXACT likelihood ties, and all tied families are reported.
    return [(kind, weight, temperature)
            for kind in ("null", "uncertainty", "backlash", "desert", "effort")
            for weight in ((0.0,) if kind == "null" else WEIGHTS)
            for temperature in TEMPERATURES]


def make_designs():
    all_options = design()
    return {
        "full_factorial": all_options,
        "confounded_uncertainty_equals_loss": [o for o in all_options if o[2] == o[3]],
        "no_deservingness_cue": [o for o in all_options if o[4] == 0],
    }


def log_loss_counts(counts, indices, candidate_log_probs):
    total = 0.0
    n = 0
    for i in indices:
        positives, trials = counts[i]
        lp, lq = candidate_log_probs[i]
        total -= positives * lp + (trials - positives) * lq
        n += trials
    return total / n


def wilson_interval(successes, trials, z=1.959963984540054):
    if trials == 0:
        return [None, None]
    p = successes / trials
    denominator = 1 + z*z/trials
    center = (p + z*z/(2*trials)) / denominator
    half = z * sqrt(p*(1-p)/trials + z*z/(4*trials*trials)) / denominator
    return [round(center-half, 6), round(center+half, 6)]


def run(seed_count=64, repeats=REPEATS_PER_CONTEXT, flip_rates=RESPONSE_FLIP_RATES):
    if not 1 <= seed_count <= len(SEEDS) or repeats < 1:
        raise ValueError("Invalid seed count or repeats")
    if not flip_rates or any(not 0 <= rate < 0.5 for rate in flip_rates):
        raise ValueError("Response-flip rates must lie in [0, 0.5)")
    ledger = []
    model_candidates = candidates()
    for design_index, (design_name, options) in enumerate(make_designs().items()):
        cache = []
        for kind, weight, temperature in model_candidates:
            ps = [probability(option, kind, weight, temperature) for option in options]
            cache.append([(log(p), log1p_negative(p)) for p in ps])
        for flip_index, flip_rate in enumerate(flip_rates):
            for generator_index, generator in enumerate(GENERATORS):
                truth = [flip_rate + (1 - 2 * flip_rate) * generating_probability(o, generator) for o in options]
                for seed in SEEDS[:seed_count]:
                    rng = Random(seed + 1000003 * design_index + 10007 * generator_index + 101 * flip_index)
                    indices = list(range(len(options)))
                    rng.shuffle(indices)
                    n_test = max(1, len(indices) // 4)
                    test_indices = indices[:n_test]
                    train_indices = indices[n_test:]
                    counts = []
                    for p in truth:
                        positives = sum(rng.random() < p for _ in range(repeats))
                        counts.append((positives, repeats))
                    losses = [log_loss_counts(counts, train_indices, row) for row in cache]
                    best = min(losses)
                    ties = [i for i, loss in enumerate(losses) if loss <= best + TIE_TOLERANCE]
                    selected_index = ties[0]
                    selected_kind, selected_weight, selected_tau = model_candidates[selected_index]
                    tied_families = sorted({model_candidates[i][0] for i in ties})
                    # Family-oracle fit provides parameter error without conditioning on selected family.
                    if generator in KINDS and generator != "null":
                        own = [i for i, item in enumerate(model_candidates) if item[0] == generator]
                        own_index = min(own, key=lambda i: (losses[i], i))
                        own_weight = model_candidates[own_index][1]
                        own_tau = model_candidates[own_index][2]
                        weight_error = abs(own_weight - TRUE_WEIGHT)
                        tau_error = abs(own_tau - TRUE_TEMPERATURE)
                    else:
                        weight_error = None
                        tau_error = None
                    selected_holdout = log_loss_counts(counts, test_indices, cache[selected_index])
                    null_candidates = [i for i, item in enumerate(model_candidates) if item[0] == "null"]
                    null_index = min(null_candidates, key=lambda i: (losses[i], i))
                    null_holdout = log_loss_counts(counts, test_indices, cache[null_index])
                    oracle_holdout = sum(-counts[i][0] * log(truth[i]) - (repeats-counts[i][0])*log1p_negative(truth[i]) for i in test_indices) / (repeats*len(test_indices))
                    ledger.append({
                        "design": design_name, "generator": generator, "response_flip_rate": flip_rate,
                        "seed": seed, "train_contexts": len(train_indices), "test_contexts": len(test_indices),
                        "repeats_per_context": repeats, "selected_family": selected_kind,
                        "selected_weight": selected_weight, "selected_inverse_temperature": selected_tau,
                        "tied_families": ";".join(tied_families), "family_tie": int(len(tied_families) > 1),
                        "selected_matches_generator": int(selected_kind == generator) if generator in KINDS else None,
                        "recovered": int(selected_kind == generator and len(tied_families) == 1) if generator in KINDS else None,
                        "family_oracle_weight_abs_error": weight_error,
                        "family_oracle_temperature_abs_error": tau_error,
                        "heldout_selected_log_loss": selected_holdout,
                        "heldout_null_log_loss": null_holdout,
                        "heldout_true_distribution_log_loss": oracle_holdout,
                    })
    return ledger


def log1p_negative(p):
    # Probabilities are comfortably interior on the stipulated parameter grid.
    from math import log1p
    return log1p(-p)


def summarize(ledger):
    grouped = defaultdict(list)
    for row in ledger:
        grouped[(row["design"], row["response_flip_rate"], row["generator"])].append(row)
    result = []
    for (design_name, flip_rate, generator), rows in sorted(grouped.items()):
        count = len(rows)
        successes = sum(r["recovered"] for r in rows if r["recovered"] is not None)
        matches = sum(r["selected_matches_generator"] for r in rows if r["selected_matches_generator"] is not None)
        confusion = Counter(r["selected_family"] for r in rows)
        avg = lambda key: round(sum(r[key] for r in rows) / count, 6)
        row = {
            "design": design_name, "response_flip_rate": flip_rate, "generator": generator,
            "runs": count, "selection_counts": dict(sorted(confusion.items())),
            "family_tie_runs": sum(r["family_tie"] for r in rows),
            "selected_match_rate_including_ties": round(matches / count, 6) if generator in KINDS else None,
            "unambiguous_recovery_rate": round(successes / count, 6) if generator in KINDS else None,
            "unambiguous_recovery_wilson95_monte_carlo": wilson_interval(successes, count) if generator in KINDS else None,
            "mean_heldout_selected_log_loss": avg("heldout_selected_log_loss"),
            "mean_heldout_null_log_loss": avg("heldout_null_log_loss"),
            "mean_heldout_true_distribution_log_loss": avg("heldout_true_distribution_log_loss"),
        }
        if generator in KINDS and generator != "null":
            row["mean_family_oracle_weight_abs_error"] = avg("family_oracle_weight_abs_error")
            row["mean_family_oracle_temperature_abs_error"] = avg("family_oracle_temperature_abs_error")
        result.append(row)
    return {
        "classification": "exploratory_synthetic_finite_sample_model_recovery_not_human_validation",
        "protocol": "M02 v0.1 draft, not preregistered or frozen",
        "design": "independently seeded Bernoulli choices, scenario-disjoint 75/25 split; finite grid MLE",
        "seed_start": SEEDS[0], "seed_count": len({r["seed"] for r in ledger}),
        "repeats_per_context": ledger[0]["repeats_per_context"] if ledger else None,
        "true_weight": TRUE_WEIGHT, "true_inverse_temperature": TRUE_TEMPERATURE,
        "candidate_weights": list(WEIGHTS), "candidate_inverse_temperatures": list(TEMPERATURES),
        "response_flip_rates": sorted({r["response_flip_rate"] for r in ledger}),
        "tie_tolerance": TIE_TOLERANCE,
        "tie_policy": "null-first for exact likelihood ties; all tied families explicitly reported",
        "summary": result,
        "limitations": [
            "Exploratory parameter grid and sample sizes were chosen for software stress testing, not power planning.",
            "Response flipping is outcome noise, not covariate measurement error.",
            "Recovery requires a uniquely best family; selected-match rates are misleading when models tie.",
            "Wilson intervals quantify Monte Carlo recovery frequency precision, not confidence about human effects.",
            "Parameter error uses a fit constrained to the known generating family, not post-selection estimates.",
            "A fitted single-family model cannot recover the out-of-family probability mixture by definition.",
            "Inverse temperature is estimable here only because base-utility coefficients are fixed; free utility scale is confounded.",
            "No held-out human behavior, ethics approval, construct validity, or preregistration is implied.",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--summary", type=Path, help="Write compact JSON summary")
    parser.add_argument("--ledger", type=Path, help="Write complete per-seed CSV including failures")
    parser.add_argument("--seeds", type=int, default=64, help="First N independent seeds from fixed registry")
    args = parser.parse_args()
    ledger = run(seed_count=args.seeds)
    summary = summarize(ledger)
    if args.summary:
        args.summary.parent.mkdir(parents=True, exist_ok=True)
        args.summary.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.ledger:
        args.ledger.parent.mkdir(parents=True, exist_ok=True)
        with args.ledger.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(ledger[0]))
            writer.writeheader()
            writer.writerows(ledger)
    if not args.summary and not args.ledger:
        print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
