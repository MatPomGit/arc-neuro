"""Exploratory paired CAT benchmark; synthetic discrete trait/state, no human data.

Run: OPENBLAS_NUM_THREADS=1 python state_benchmark.py
A fixed item-count budget isolates the value of the auxiliary state signal.
"""
import csv
import sys
import numpy as np

GRID = np.linspace(-4, 4, 81)
PRIOR = np.exp(-GRID**2 / 2)
PRIOR /= PRIOR.sum()
POLICIES = ("no_signal", "noisy_fixed_selection", "noisy_signal", "oracle_signal")


def normalize(p):
    return p / p.sum(axis=(1, 2), keepdims=True)


def signal_update(p, observation, accuracy):
    likelihood = np.where(observation[:, None] == np.arange(2), accuracy, 1-accuracy)
    return normalize(p * likelihood[:, None, :])


def gain(p, likelihood):
    """Expected reduction in trait variance for binary responses."""
    flat = p.reshape(len(p), -1)
    py = flat @ likelihood
    ey = (p * GRID[None, :, None]).reshape(len(p), -1) @ likelihood
    mean = p.sum(axis=2) @ GRID
    return (ey - mean[:, None]*py)**2 / np.maximum(py*(1-py), 1e-15)


def run(seed, scenario, n=500, steps=16):
    rng = np.random.default_rng(seed)
    bank = 120
    a = rng.uniform(.7, 1.8, bank)
    b = rng.uniform(-3, 3, bank)
    burden = rng.integers(0, 2, bank)
    # Transition P(high next | low/high current); known common model.
    up = np.array([[.12, .48], [.52, .87]])
    mix = np.array([.04, .45 if scenario != "negative_control" else .04])
    base = 1/(1+np.exp(-a[None, :]*(GRID[:, None]-b[None, :])))
    prob = base[:, None, :]*(1-mix[None, :, None])+ .25*mix[None, :, None]
    likelihood = prob.reshape(len(GRID)*2, bank)
    true = rng.choice(len(GRID), n, p=PRIOR)
    initial = rng.integers(0, 2, n)
    response_u, transition_u, observation_u = rng.random((3, steps+1, n))
    rows = np.arange(n)
    out = {}
    for policy in POLICIES:
        accuracy = {"no_signal":.5, "noisy_fixed_selection":.8 if scenario != "uninformative" else .5,
                    "noisy_signal":.8 if scenario != "uninformative" else .5,
                    "oracle_signal":1.}[policy]
        state = initial.copy()
        p = np.broadcast_to(PRIOR[None,:,None]/2,(n,len(GRID),2)).copy()
        p = signal_update(p, np.where(observation_u[0]<accuracy, state, 1-state), accuracy)
        used = np.zeros((n,bank), bool)
        sequence = []
        high = np.zeros(n)
        for t in range(steps):
            scores = gain(p, likelihood)
            scores[used] = -np.inf
            # Rounding suppresses floating-point tie drift in negative control.
            item = (out["no_signal"][5][t] if policy == "noisy_fixed_selection"
                    else np.argmax(np.round(scores, 13),axis=1))
            sequence.append(item.copy())
            assert not used[rows,item].any()
            used[rows,item] = True
            response = response_u[t] < prob[true,state,item]
            q = prob[:,:,item].transpose(2,0,1)
            p = normalize(p*np.where(response[:,None,None],q,1-q))
            high += state
            trans = up[:,burden[item]].T
            state = (transition_u[t] < trans[rows,state]).astype(int)
            next_high = (p * trans[:,None,:]).sum(axis=2)
            p = np.stack((p.sum(axis=2)-next_high,next_high),axis=2)
            p = signal_update(p,np.where(observation_u[t+1]<accuracy,state,1-state),accuracy)
            assert np.allclose(p.sum(axis=(1,2)),1)
        marginal = p.sum(axis=2)
        estimate = marginal @ GRID
        cdf = marginal.cumsum(axis=1)
        lower = GRID[(cdf>=.025).argmax(axis=1)]
        upper = GRID[(cdf>=.975).argmax(axis=1)]
        out[policy] = ((estimate-GRID[true])**2,
                       (estimate-GRID[true]),
                       (GRID[true]>=lower)&(GRID[true]<=upper), high/steps, used, sequence)
    assert np.array_equal(out["no_signal"][4],out["noisy_fixed_selection"][4])
    assert np.array_equal(out["no_signal"][3],out["noisy_fixed_selection"][3])
    if scenario == "negative_control":
        assert np.array_equal(out["no_signal"][4],out["noisy_signal"][4])
        assert np.allclose(out["no_signal"][0],out["oracle_signal"][0],atol=1e-10)
    if scenario == "uninformative":
        assert np.array_equal(out["no_signal"][4],out["noisy_signal"][4])
        assert np.allclose(out["no_signal"][0],out["noisy_signal"][0],atol=1e-10)
    return out


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["scenario","bank_seed","policy","n","rmse","bias","coverage95","high_state_fraction",
                     "paired_delta_rmse","paired_mc_se"])
    for scenario in ("nominal","uninformative","negative_control"):
        for seed in range(20261222,20261226):
            results=run(seed,scenario)
            ref=results["no_signal"][0]
            for policy in POLICIES:
                sq,err,cover,high,_,_ = results[policy]
                r = np.sqrt(sq.mean())
                r0 = np.sqrt(ref.mean())
                paired = sq/(2*r)-ref/(2*r0)
                data = [scenario,seed,policy,len(sq),r,err.mean(),cover.mean(),high.mean(),
                        r-r0,paired.std(ddof=1)/np.sqrt(len(sq))]
                writer.writerow(data[:4]+[f"{v:.8f}" for v in data[4:]])


if __name__ == "__main__":
    main()
