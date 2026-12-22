"""Exploratory mobile-hint policy benchmark; no recorded gaze or participants."""
import argparse
import json
from pathlib import Path
from statistics import NormalDist

import numpy as np

K = 12
P_HARD = .45
CAL_SEED, TEST_SEED = 2026122201, 2026122202
Z = NormalDist().inv_cdf(.95)
# Quality 0/1/2 = low/medium/high. Distributions are conditional on need.
NOMINAL = dict(quality_needed=(.20, .35, .45), quality_easy=(.20, .35, .45),
               sensitivity=(.60, .75, .90), false_positive=(.55, .27, .07),
               benefit=.18, cost=.08, late_thresholds=(6,6))
SCENARIOS = {
    "nominal": {},
    "need_low_quality": {"quality_needed": (.70, .20, .10)},
    "reversed_quality": {"sensitivity": (.90, .75, .60),
                         "false_positive": (.07, .27, .55)},
    "joint_shift": {"quality_needed": (.70, .20, .10),
                    "sensitivity": (.90, .75, .60),
                    "false_positive": (.07, .27, .55)},
    "weak_help": {"benefit": .03},
    "costly_interruptions": {"cost": .18},
    "no_effect": {"benefit": 0., "cost": 0.},
    "heterogeneous_need_onset": {"late_thresholds": (3,9)},
    "favorable_gate": {"quality_needed": (.10,.05,.85), "quality_easy": (.85,.10,.05),
                       "sensitivity": (.20,.50,.90), "false_positive": (.95,.50,.07),
                       "benefit": .05, "cost": .18},
    "all_low_quality": {"quality_needed": (1., 0., 0.), "quality_easy": (1., 0., 0.)},
}
POLICIES = ("static", "reactive", "gate_medium", "gate_high", "time_only", "oracle")
FIELDS = ("false", "missed", "needed", "hints", "active", "completed", "incorrect")


def config(name):
    return {**NOMINAL, **SCENARIOS[name]}


def state(need, hint, c):
    """Correct touch and incorrect touch are disjoint terminal outcomes."""
    correct = .04 if need else .22
    correct += (c["benefit"] if need else -c["cost"]) if hint else 0
    incorrect = .025 if need else .015
    if not 0 <= correct <= 1 - incorrect:
        raise ValueError("invalid terminal probabilities")
    return correct, incorrect


def action(policy, t, need, quality, detected):
    if policy == "static":
        return False
    if policy == "reactive":
        return detected
    if policy == "gate_medium":
        return detected and quality >= 1
    if policy == "gate_high":
        return detected and quality >= 2
    if policy == "time_only":
        return t >= 6
    if policy == "oracle":
        return need
    raise ValueError(policy)


def exact(c, policy):
    """Discrete absorbing-process expectation, independently of Monte Carlo."""
    totals = dict.fromkeys(FIELDS, 0.)
    for hard, hard_weight in ((False, 1-P_HARD), (True, P_HARD)):
        for late in c["late_thresholds"]:
            active = hard_weight/2
            for t in range(K):
                need = hard or t >= late
                quality = c["quality_needed" if need else "quality_easy"]
                rates = c["sensitivity" if need else "false_positive"]
                h = sum(qp * obs_prob * action(policy, t, need, q, obs)
                        for q, qp in enumerate(quality)
                        for obs, obs_prob in ((True, rates[q]), (False, 1-rates[q])))
                totals["active"] += active
                totals["needed"] += active * need
                totals["false"] += active*h*(not need)
                totals["missed"] += active*(1-h)*need
                totals["hints"] += active*h
                p0, e0 = state(need, False, c)
                p1, e1 = state(need, True, c)
                pc, pe = h*p1+(1-h)*p0, h*e1+(1-h)*e0
                totals["completed"] += active*pc
                totals["incorrect"] += active*pe
                active *= 1-pc-pe
    return totals


def draws(seed, n):
    rng = np.random.default_rng(seed)
    return (rng.random(n) < P_HARD, rng.random((3, n, K)), rng.integers(0,2,n))


def simulate(c, policy, stream):
    hard, (uq, ud, ue), late_index = stream
    late = np.array(c["late_thresholds"])[late_index]
    n = len(hard)
    totals = {field: np.zeros(n, dtype=np.int16) for field in FIELDS}
    active = np.ones(n, dtype=bool)
    for t in range(K):
        need = hard | (t >= late)
        probabilities = np.where(need[:, None], c["quality_needed"], c["quality_easy"])
        q = (uq[:, t, None] >= np.cumsum(probabilities, axis=1)[:, :2]).sum(axis=1)
        rates = np.where(need, np.array(c["sensitivity"])[q], np.array(c["false_positive"])[q])
        detected = ud[:, t] < rates
        if policy == "static":
            hint = np.zeros(n, dtype=bool)
        elif policy == "reactive":
            hint = detected
        elif policy == "gate_medium":
            hint = detected & (q >= 1)
        elif policy == "gate_high":
            hint = detected & (q >= 2)
        elif policy == "time_only":
            hint = np.full(n, t >= 6)
        elif policy == "oracle":
            hint = need.copy()
        else:
            raise ValueError(policy)
        hint &= active
        totals["active"] += active
        totals["needed"] += active & need
        totals["false"] += hint & ~need
        totals["missed"] += active & need & ~hint
        totals["hints"] += hint
        correct = np.where(need, .04, .22) + hint*np.where(need, c["benefit"], -c["cost"])
        incorrect = np.where(need, .025, .015)
        completed = active & (ue[:, t] < correct)
        wrong = active & (ue[:, t] >= correct) & (ue[:, t] < correct+incorrect)
        totals["completed"] += completed
        totals["incorrect"] += wrong
        active &= ~(completed | wrong)
    return totals


def metrics(values):
    return {"false_per_planned": values["false"]/K, "missed_per_needed": (
            values["missed"]/values["needed"] if values["needed"] else None),
            "coverage_needed": 1-values["missed"]/values["needed"] if values["needed"] else None,
            "hints_per_planned": values["hints"]/K, "active_per_planned": values["active"]/K,
            "completion": values["completed"], "incorrect": values["incorrect"],
            "timeout": 1-values["completed"]-values["incorrect"]}


def mean_fields(values):
    return {k: float(v.mean()) for k, v in values.items()}


def paired(a, b):
    d = a-b
    mean, se = float(d.mean()), float(d.std(ddof=1)/np.sqrt(len(d)))
    return {"difference": mean, "se": se, "lower_onesided": mean-Z*se,
            "upper_onesided": mean+Z*se}


def comparison(values, reactive, static):
    h1 = paired(values["false"]/K, reactive["false"]/K)
    h2 = paired(values["completed"], static["completed"])
    return {"h1": h1, "h2": h2,
            "conjunction_mc": h1["upper_onesided"] < 0 and h2["lower_onesided"] > -.05,
            "completion_vs_reactive": paired(values["completed"], reactive["completed"])}


def choose(cal):
    """Frozen selection on disjoint nominal calibration, not on any test outcomes."""
    m = {p: metrics(mean_fields(v)) for p,v in cal.items()}
    # A nontrivial gate must retain >=25% of needed opportunities and not
    # reduce simulated completion >5 pp vs static. Illustrative, not validated.
    eligible = [p for p in ("gate_medium", "gate_high")
                if m[p]["coverage_needed"] >= .25 and m[p]["completion"]-m["static"]["completion"] >= -.05]
    if not eligible:
        raise ValueError("no qualifying candidate gate")
    return min(eligible, key=lambda p: (m[p]["false_per_planned"], p)), m


def run(n=8192, cal_n=4096):
    cal_stream = draws(CAL_SEED, cal_n)
    selected, cal = choose({p:simulate(config("nominal"),p,cal_stream) for p in POLICIES})
    stream = draws(TEST_SEED, n)
    results = []
    max_standardized = 0.
    for name in SCENARIOS:
        c=config(name)
        sim={p:simulate(c,p,stream) for p in POLICIES}
        for p in POLICIES:
            ex=exact(c,p)
            observed=mean_fields(sim[p])
            for f in FIELDS:
                se=float(sim[p][f].std(ddof=1)/np.sqrt(n))
                err=abs(observed[f]-ex[f])
                if se == 0:
                    if err > 1e-12:
                        raise AssertionError((name,p,f,err))
                else:
                    max_standardized=max(max_standardized,err/se)
            results.append({"scenario":name,"policy":p,"exact":metrics(ex),
                            "simulated":metrics(observed),
                            "comparison":comparison(sim[p],sim["reactive"],sim["static"])})
    return {"calibration_seed":CAL_SEED,"test_seed":TEST_SEED,"numpy":np.__version__,
            "calibration_trials":cal_n,"test_trials":n,"scheduled_points":K,
            "nominal":NOMINAL,"scenario_overrides":SCENARIOS,"selected_gate":selected,
            "calibration":cal,"test_results":results,
            "max_mc_standardized_error_over_raw_fields":max_standardized}


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    args.out.write_text(json.dumps(run(),indent=2)+"\n",encoding="utf-8")
