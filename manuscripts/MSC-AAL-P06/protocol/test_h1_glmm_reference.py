"""Independent tiny-design product quadrature reference, not a fitting method."""
import unittest
from itertools import product

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.special import expit

from h1_glmm import problem, simulate


def reference_nll(y, a, p, c, beta, sd, order):
    """Integrate participant effects conditional on each scenario-node tuple."""
    nodes, weights = hermgauss(order)
    nodes, weights = np.sqrt(2)*nodes, weights/np.sqrt(np.pi)
    uv = np.array(list(product(range(order), repeat=2)))
    participant_weights = weights[uv].prod(axis=1)
    scenario_indices = np.array(list(product(range(order), repeat=a.shape[1])))
    scenario_weights = weights[scenario_indices].prod(axis=1)
    v = sd[1]*nodes[scenario_indices]
    likelihood = np.ones(len(v))
    for i in range(len(a)):
        fixed = beta[0]+beta[1]*a[i]+beta[2]*p+beta[3]*c
        participant = sd[0]*nodes[uv[:, 0], None]+sd[2]*nodes[uv[:, 1], None]*a[i]
        eta = fixed+v[:, None, :]+participant[None, :, :]
        probability = expit((2*y[i]-1)*eta).prod(axis=2)
        likelihood *= probability @ participant_weights
    return float(-np.log(likelihood @ scenario_weights))


def comparison():
    a = (np.arange(4)[:, None]+np.arange(3)[None, :]) % 2
    p, c = np.array([0, 1, 0]), np.array([0, 0, 1])
    beta = np.array([.8, .5, .4, -.3])
    y = simulate(np.random.default_rng(42), a, p, c, beta, [.8, .5, .3], np.zeros(3))
    objective = problem(y, a, p, c, True)
    rows = []
    for sd in ([.3, .3, .2], [.8, .5, .3], [1.5, 1., .8]):
        low = reference_nll(y, a, p, c, beta, sd, 10)
        high = reference_nll(y, a, p, c, beta, sd, 14)
        laplace = objective(np.r_[beta, np.log(sd)])[0]
        rows.append((low, high, laplace))
    return rows


class ReferenceTests(unittest.TestCase):
    def test_tiny_crossed_quadrature(self):
        for low, high, laplace in comparison():
            self.assertLess(abs(low-high), .001)
            self.assertLess(abs(laplace-high), .4)
        # A near-zero variance fixture must recover the independent likelihood.
        a = (np.arange(4)[:, None]+np.arange(3)[None, :]) % 2
        p, c = np.array([0, 1, 0]), np.array([0, 0, 1])
        beta = np.array([.8, .5, .4, -.3])
        y = simulate(np.random.default_rng(42), a, p, c, beta, [.8, .5, .3], np.zeros(3))
        sd = np.full(3, .01)
        self.assertAlmostEqual(problem(y, a, p, c, True)(np.r_[beta, np.log(sd)])[0],
                               reference_nll(y, a, p, c, beta, sd, 10), places=6)


if __name__ == '__main__':
    unittest.main()
