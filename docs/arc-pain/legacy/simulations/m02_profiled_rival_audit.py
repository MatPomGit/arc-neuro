"""Exploratory M02 expected-log-loss profiles over a finite nuisance grid.

No sampled responses, participants, likelihood fits to empirical data, or
confirmatory inference. Run from simulations/: python m02_profiled_rival_audit.py
"""
import json
from math import exp, log
from m02_identifiability_audit import design, utility

KINDS = ("uncertainty", "backlash", "desert", "effort", "null")
WEIGHTS = (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0)
INVERSE_TEMPERATURES = (0.5, 0.75, 1.0, 1.25, 1.5, 2.0)
TRUE_WEIGHT = 1.5
TRUE_INVERSE_TEMPERATURE = 1.25


def probability(option, kind, weight, inverse_temperature):
    z = inverse_temperature * utility(option, kind, weight)
    return 1.0 / (1.0 + exp(-z))


def bernoulli_kl(p, q):
    if not 0 < p < 1 or not 0 < q < 1:
        raise ValueError("Probabilities must be strictly between zero and one")
    if p == q:
        return 0.0
    return p * log(p / q) + (1 - p) * log((1 - p) / (1 - q))


def profile_rival(true_probabilities, options, rival_kind):
    """Grid minimum of expected KL; NOT the continuous-parameter infimum."""
    if len(true_probabilities) != len(options) or not options:
        raise ValueError("Probability and option vectors must match and be nonempty")
    weights = (0.0,) if rival_kind == "null" else WEIGHTS
    candidates = []
    for weight in weights:
        for temperature in INVERSE_TEMPERATURES:
            gap = sum(
                bernoulli_kl(p, probability(option, rival_kind, weight, temperature))
                for p, option in zip(true_probabilities, options)
            ) / len(options)
            candidates.append((max(0.0, gap), weight, temperature))
    gap, weight, temperature = min(candidates)
    return {
        "expected_kl_nats_per_choice": round(gap, 12),
        "rival_weight": weight,
        "rival_inverse_temperature": temperature,
    }


def audit():
    options = design()
    designs = {
        "full_factorial": options,
        "confounded_uncertainty_equals_loss": [o for o in options if o[2] == o[3]],
        "no_deservingness_cue": [o for o in options if o[4] == 0],
    }
    results = {}
    for name, subset in designs.items():
        generators = {}
        for generator in KINDS[:4]:
            probabilities = [
                probability(o, generator, TRUE_WEIGHT, TRUE_INVERSE_TEMPERATURE)
                for o in subset
            ]
            rivals = {
                kind: profile_rival(probabilities, subset, kind)
                for kind in KINDS if kind != generator
            }
            nearest = min(rivals, key=lambda k: (rivals[k]["expected_kl_nats_per_choice"], k))
            generators[generator] = {
                "nearest_rival": nearest,
                "nearest_rival_gap_nats_per_choice": rivals[nearest]["expected_kl_nats_per_choice"],
                "rivals": rivals,
            }
        mixture = [
            0.5 * probability(o, "uncertainty", TRUE_WEIGHT, TRUE_INVERSE_TEMPERATURE)
            + 0.5 * probability(o, "backlash", TRUE_WEIGHT, TRUE_INVERSE_TEMPERATURE)
            for o in subset
        ]
        mixture_profiles = {kind: profile_rival(mixture, subset, kind) for kind in KINDS}
        mixture_best = min(
            mixture_profiles,
            key=lambda k: (mixture_profiles[k]["expected_kl_nats_per_choice"], k),
        )
        results[name] = {
            "contexts": len(subset),
            "generators": generators,
            "out_of_family_probability_mixture": {
                "definition": "equal arithmetic mixture of uncertainty and backlash choice probabilities",
                "nearest_single_family": mixture_best,
                "minimum_grid_gap_nats_per_choice":
                    mixture_profiles[mixture_best]["expected_kl_nats_per_choice"],
                "rivals": mixture_profiles,
            },
        }
    return {
        "classification": "exploratory_analytic_expected_log_loss_finite_grid_only",
        "evidence": "synthetic_model_probabilities_no_sampled_outcomes",
        "protocol": "M02 draft_not_preregistered",
        "true_weight": TRUE_WEIGHT,
        "true_inverse_temperature": TRUE_INVERSE_TEMPERATURE,
        "rival_weight_grid": list(WEIGHTS),
        "rival_inverse_temperature_grid": list(INVERSE_TEMPERATURES),
        "designs": results,
        "limits": [
            "Grid minima are upper bounds on continuous-parameter minimum KL, not proofs of identification.",
            "True parameters are stipulated, and the null model has no mechanism weight.",
            "Equal-mixture generator is a model-checking stress test, not a measured human mechanism.",
            "Positive expected KL is not finite-sample power, parameter coverage, or human validation.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
