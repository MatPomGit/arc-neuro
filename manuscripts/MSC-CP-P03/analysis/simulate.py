"""Paired finite-horizon perturbations under a fixed physical scale."""
import numpy as np
from scipy.optimize import linear_sum_assignment


def matrix(r, delay):
    m = np.zeros((2*(delay+1), 2*(delay+1)))
    m[:2, :2] = .5*np.eye(2)
    m[0, 2*delay+1] += .25*np.exp(r)
    m[1, 2*delay] += .25*np.exp(-r)
    m[2:, :-2] = np.eye(2*delay)
    return m


def gain(r, delay, horizon=30):
    m = matrix(r, delay)
    b = np.eye(len(m))[:, :2]
    return float(max(np.linalg.norm((np.linalg.matrix_power(m, t)@b)[:2], 2)
                     for t in range(horizon+1)))


def rollout(r, delay, impulse, noise, nonlinear=False, asymmetry=0.):
    history = np.zeros((delay+1, 2))
    history[0] = impulse
    states = [impulse.copy()]
    c = .25*np.exp([r, -r])
    for u in noise:
        old = history[0]
        delayed = history[-1, ::-1]
        if nonlinear:
            damping = .5+np.sign(old)*asymmetry/2
            new = (1-damping)*old+c*np.tanh(delayed)+u
        else:
            new = .5*old+c*delayed+u
        history[1:] = history[:-1].copy()
        history[0] = new
        states.append(new)
    return np.asarray(states)


def endpoints(states):
    excess = np.max(np.abs(states), axis=1) > .2
    return int(excess[21:31].sum() >= 8), int(excess[30])


def pilot(n, rng, summarize):
    if n % 8:
        raise ValueError("n must balance orientation, partner and sign")
    differences, endpoint, hits = [], [], [0, 0]
    for i in range(n):
        r = (1 if i%2 else -1)*np.log(4)
        impulse = np.zeros(2)
        impulse[(i//2)%2] = 1 if (i//4)%2 else -1
        noise = rng(3303, 3, 0, i, 0).normal(0, .025, (30, 2))
        a = endpoints(rollout(r, 1, impulse, noise))
        b = endpoints(rollout(0, 1, impulse, noise))
        differences.append(a[0]-b[0]); endpoint.append(a[1]-b[1])
        hits[0] += a[0]; hits[1] += b[0]
    checks = []
    for d in (0, 1, 3, 6):
        base = np.linalg.eigvals(matrix(0, d))
        for r in (-np.log(4), -np.log(2), np.log(2), np.log(4)):
            eig = np.linalg.eigvals(matrix(r, d))
            delta = np.abs(base[:, None]-eig)
            row, col = linear_sum_assignment(delta)
            checks.append(dict(delay=d,r=float(r),spectrum_error=float(delta[row,col].max()),
                               rho=float(np.abs(eig).max()),gain=gain(r,d)))
    return dict(configuration=dict(delay=1, amplitude=1, sigma=.025, H=30, delta=.2,
                                    balanced_orientation_sign_partner=True),
                contrast=summarize(differences), secondary_endpoint=summarize(endpoint),
                persistent_hits_asymmetric=hits[0], persistent_hits_symmetric=hits[1],
                spectral_checks=checks, failures=0,
                limitations=["Nominal risk cell only; source-specific sequential reproduction, "
                             "nonlinear sensitivity and remaining endpoints not qualified.",
                             "Zero pilot variance does not prove a zero population risk."])
