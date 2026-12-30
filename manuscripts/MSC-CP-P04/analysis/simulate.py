"""Counterfactual policy rollout with shared exogenous random numbers."""
import numpy as np
from scipy.special import expit

FAMILIES = {"transfer": (.16, 0), "substitution": (0, .04), "lost_practice": (0, 0),
            "mixture": (.16, .04), "selection": (0, 0)}
POLICIES = ("never", "always", "random", "stress")


def draws(cell, replica, rng):
    process = rng(3303, 4, cell, replica, 0)
    obs = rng(3303, 4, cell, replica, 1)
    test = rng(3303, 4, cell, replica, 4)
    return process.beta(3,3), process.gamma(2,.5,40), obs.random((3,40)), test.gamma(2,.5), test.random()


def rollout(family, policy, exog):
    s, z, uniforms, probe, test_uniform = exog
    tau, kappa = FAMILIES[family]
    states, uses, successes = [s], [], []
    for j in range(len(z)):
        available = {"never": False, "always": True, "random": uniforms[0,j]<.5,
                     "stress": z[j]>=1}[policy]
        a = int(available and uniforms[1,j] < expit(-.5+z[j]-1.5*s))
        p0 = expit(-.5+3*s-z[j])
        y = int(uniforms[2,j] < expit(-.5+3*s-z[j]+a))
        y0 = int(uniforms[2,j] < p0)
        if family == "selection":
            s = np.clip(.98*s+.08*y0*(1-s),0,1)
        else:
            s = np.clip(.98*s+.08*(1-a)*y*(1-s)+tau*a*y*(1-s)-kappa*a*s,0,1)
        states.append(s); uses.append(a); successes.append(y)
    p = expit(-.5+3*s-probe)
    return dict(probability=float(p), success=int(test_uniform<p), states=np.asarray(states),
                uptake=float(np.mean(uses)), immediate=float(np.mean(successes)))


def pilot(n, rng, summarize):
    cells = {}
    for cell,family in enumerate(FAMILIES):
        contrasts = {p: [] for p in POLICIES[1:]}
        secondary = {p: [] for p in POLICIES[1:]}
        max_null = 0.
        for i in range(n):
            exog = draws(cell,i,rng)
            ref = rollout(family,"never",exog)
            for policy in POLICIES[1:]:
                row = rollout(family,policy,exog)
                contrasts[policy].append(row["probability"]-ref["probability"])
                secondary[policy].append([row["success"]-ref["success"],
                                          row["immediate"]-ref["immediate"],
                                          row["uptake"],row["states"][-1]-ref["states"][-1]])
                if family == "selection":
                    max_null = max(max_null,float(np.max(np.abs(row["states"]-ref["states"]))))
        cells[family] = dict(contrasts={p:summarize(v) for p,v in contrasts.items()},
                             secondary_mean={p:dict(zip(("success_difference","immediate_difference",
                                                        "uptake","latent_difference"),
                                                        np.mean(v,axis=0).tolist()))
                                             for p,v in secondary.items()},
                             max_structural_null_error=max_null if family=="selection" else None)
    return dict(configuration=dict(episodes=40, probe="independent gamma(2,.5)",
                                   families=FAMILIES, policies=POLICIES),
                cells=cells, failures=0,
                limitations=["Nominal parameter sets only; heterogeneity, delayed probe, observation-based "
                             "family recovery and sensitivity grid not qualified."])
