"""M02 exact design-rank and expected-loss audit (synthetic, non-human).

Run from simulations/: python m02_identifiability_audit.py
No empirical data, optimization, or stochastic samples are involved.
"""
import json
from fractions import Fraction
from math import exp, log
from itertools import product


def design():
    return list(product((1.5, 2.5), (0.5, 1.5), (0., 1.), (0., 1.), (0., 1.)))


def features(option):
    reward, cost, uncertainty, loss, desert = option
    return (reward-cost, uncertainty, loss, cost, desert*cost, desert*max(0., reward))


def rank(matrix):
    """Exact rational row rank; no floating point tolerance choices."""
    a = [[Fraction(str(x)) for x in row] for row in matrix]
    if not a:
        return 0
    n, m, pivot_row = len(a), len(a[0]), 0
    for col in range(m):
        pivot = next((r for r in range(pivot_row, n) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [v / scale for v in a[pivot_row]]
        for r in range(n):
            if r != pivot_row and a[r][col]:
                scale = a[r][col]
                a[r] = [v - scale * q for v, q in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == n:
            break
    return pivot_row


def utility(option, kind, weight=1.5):
    reward, cost, uncertainty, loss, desert = option
    base = reward-cost
    if kind == 'uncertainty':
        return base - weight*uncertainty
    if kind == 'backlash':
        return base - weight*loss
    if kind == 'desert':
        return base + 0.75*desert*cost - weight*desert*max(0., reward)
    if kind == 'effort':
        return base + weight*cost
    if kind == 'null':
        return base
    raise ValueError(kind)


def probability(option, kind, weight=1.5, tau=1.25):
    z = tau*utility(option, kind, weight)
    return 1/(1+exp(-z))


def bernoulli_kl(p, q):
    return p*log(p/q) + (1-p)*log((1-p)/(1-q))


def mean_kl(options, true_kind, rival_kind, weight=1.5, tau=1.25):
    return sum(bernoulli_kl(probability(o,true_kind,weight,tau),
                            probability(o,rival_kind,weight,tau)) for o in options)/len(options)


def audit():
    all_options = design()
    sets = {
        'full_factorial': all_options,
        'confounded_uncertainty_equals_loss': [o for o in all_options if o[2] == o[3]],
        'no_deservingness_cue': [o for o in all_options if o[4] == 0],
    }
    results = {}
    for name, options in sets.items():
        results[name] = {
            'contexts': len(options),
            'feature_matrix_columns': ['reward_minus_cost','uncertainty','anticipated_loss','cost','deservingness_times_cost','deservingness_times_positive_reward'],
            'feature_matrix_rank': rank([features(o) for o in options]),
            'kl_uncertainty_to_backlash_nats_per_choice': round(mean_kl(options,'uncertainty','backlash'), 12),
            'kl_desert_to_null_nats_per_choice': round(mean_kl(options,'desert','null'), 12),
        }
    return {
        'classification': 'exact_design_and_expected_log_score_synthetic_only',
        'protocol': 'M02 draft; exploratory analytic stress test, not frozen confirmation',
        'assumptions': {'inverse_temperature': 1.25, 'mechanism_weight': 1.5,
                        'desert_cost_coefficient': 0.75, 'neutral_utility': 0,
                        'choice_model': 'binary_logistic', 'observed_covariates': 'exact'},
        'designs': results,
        'structural_nonidentifiability': [
            'If uncertainty equals anticipated loss in every option, uncertainty and backlash have identical probabilities at equal weight and temperature.',
            'If deservingness is always zero, desert and null have identical probabilities regardless of desert weight.',
            'With freely estimated base-utility scale, only products of inverse temperature and utility coefficients are identified from binary choices.',
            'A full-rank stipulated feature matrix is necessary for coefficient separation in the specified linear logit, not proof of psychological construct validity.'
        ]
    }


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
