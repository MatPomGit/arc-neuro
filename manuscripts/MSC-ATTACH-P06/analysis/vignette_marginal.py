"""Restricted, synthetic marginal-score diagnostic, not full IRT fitting.

Known synthetic item thresholds, loadings and condition locations are identical
in both candidates. Only the residual correlation is selected on training people.
A separate oracle-correlation exercise selects a single threshold shift.
"""
import json
from itertools import product

import numpy as np
from numpy.polynomial.hermite import hermgauss

from vignette_synthetic import LOADINGS, RHO, SCENARIOS, THRESHOLDS, VIGNETTES, generate, means

ONE = (-1.0, 1.0)
TWO = (-0.99, -0.95, -0.8, -0.5, 0.0, 0.5, 0.8, 0.95, 0.99)
DIF = (-0.5, 0.0, 0.5)
CELLS = tuple(product(VIGNETTES, range(len(LOADINGS))))


def encode(data):
    """Align the same 48 item/cell positions by person; None denotes missing."""
    if data.get("synthetic") is not True or data.get("scenario") not in SCENARIOS:
        raise ValueError("Synthetic generator input required")
    rows, counts, train = [], [], []
    ids = set()
    for person in data["people"]:
        if person["person"] in ids or person["split"] not in ("train", "test"):
            raise ValueError("Invalid person or split")
        ids.add(person["person"])
        cells = {tuple(r["vignette"]): r["responses"] for r in person["rows"]}
        if len(person["rows"]) != len(VIGNETTES) or set(cells) != set(VIGNETTES):
            raise ValueError("Incomplete or duplicated vignette design")
        row = np.zeros((len(CELLS), len(THRESHOLDS) + 1))
        for index, (v, j) in enumerate(CELLS):
            if len(cells[v]) != len(LOADINGS):
                raise ValueError("Invalid item count")
            y = cells[v][j]
            if y is not None:
                if type(y) is not int or not 1 <= y <= row.shape[1]:
                    raise ValueError("Invalid response category")
                row[index, y - 1] = 1
        rows.append(row.ravel())
        counts.append(int(row.sum()))
        train.append(person["split"] == "train")
    return np.array(rows), np.array(counts), np.array(train, dtype=bool)


def quadrature(rho, order):
    """Gauss-Hermite integration over independent standard normals."""
    if not -1 <= rho <= 1 or order < 2:
        raise ValueError("Invalid correlation or quadrature order")
    nodes, weights = hermgauss(order)
    nodes *= np.sqrt(2)
    weights = np.log(weights / np.sqrt(np.pi))
    if abs(rho) == 1:
        return nodes, rho * nodes, weights
    left, independent = np.meshgrid(nodes, nodes, indexing="ij")
    return (left.ravel(),
            (rho * left + np.sqrt(1 - rho ** 2) * independent).ravel(),
            (weights[:, None] + weights[None, :]).ravel())


def log_category_probs(location, shift=0.0):
    """Stable log of successive logistic CDF differences."""
    cuts = np.asarray(THRESHOLDS)[:, None] + shift - location
    def log_sig(x):
        return -np.logaddexp(0.0, -x)
    middle = log_sig(cuts[1:]) + log_sig(-cuts[:-1])
    middle += np.log(-np.expm1(cuts[:-1] - cuts[1:]))
    return np.vstack((log_sig(cuts[:1]), middle, log_sig(-cuts[-1:])))


def block_log_scores(encoded, scenario, rho, order, shift=0.0):
    u, a, log_weights = quadrature(rho, order)
    terms = []
    for vignette, j in CELLS:
        factor = j // 3
        location = LOADINGS[j] * ((u, a)[factor] + means(vignette, scenario)[factor])
        terms.append(log_category_probs(location, shift if vignette[0] == 1 and j == 0 else 0.0))
    log_joint = encoded @ np.vstack(terms)
    # Whole-person block likelihood, not an itemwise marginal product.
    return np.logaddexp.reduce(log_joint + log_weights, axis=1)


def fit_grid(data, order):
    """Choose one-factor sign and two-factor rho using training blocks only."""
    x, counts, train = encode(data)
    valid = counts > 0
    if not (train & valid).any() or not (~train & valid).any():
        raise ValueError("Both splits need observed responses")
    scored = {rho: block_log_scores(x, data["scenario"], rho, order)
              for rho in ONE + TWO}
    def choose(grid):
        return max(grid, key=lambda rho: float(scored[rho][train & valid].sum()))
    one, two = choose(ONE), choose(TWO)
    test = ~train & valid
    delta = (scored[two][test] - scored[one][test]) / counts[test]
    return {"one_rho": one, "two_rho": two, "delta": float(delta.mean()),
            "test_people": int(test.sum()), "test_answers": int(counts[test].sum())}


def fit_dif(data, order):
    """With true residual rho held fixed, select DIF shift on the training split."""
    x, counts, train = encode(data)
    valid = counts > 0
    test = ~train & valid
    if not (train & valid).any() or not test.any():
        raise ValueError("Both splits need observed responses")
    rho = -1.0 if data["scenario"] == "one" else RHO[data["scenario"]]
    scored = {shift: block_log_scores(x, data["scenario"], rho, order, shift)
              for shift in DIF}
    selected = max(DIF, key=lambda shift: float(scored[shift][train & valid].sum()))
    delta = (scored[selected][test] - scored[0.0][test]) / counts[test]
    return {"selected_shift": selected, "delta": float(delta.mean()),
            "test_people": int(test.sum()), "test_answers": int(counts[test].sum())}


def report(replicates=6, order=61):
    """Fixed development grid; seeds are unique across datasets."""
    results = []
    for n, scenario in product((40, 400), SCENARIOS):
        for _ in range(replicates):
            seed = 202612241000 + len(results)
            data = generate(n, seed, scenario)
            results.append({"task": "rank", "n": n, "scenario": scenario,
                            "seed": seed, **fit_grid(data, order)})
    for n, shift in product((40, 400), (0.0, 0.5)):
        for _ in range(replicates):
            seed = 202612242000 + len(results)
            data = generate(n, seed, "rho80", shift)
            results.append({"task": "dif", "n": n, "scenario": "rho80",
                            "seed": seed, "true_shift": shift, **fit_dif(data, order)})
    # Separate numerical check on all correlation candidates, on a fresh small sample.
    errors = []
    for i, scenario in enumerate(SCENARIOS):
        data = generate(40, 202612243000 + i, scenario)
        x, counts, _ = encode(data)
        for rho in ONE + TWO:
            low = block_log_scores(x, scenario, rho, order)
            high = block_log_scores(x, scenario, rho, 2 * order - 1)
            errors.append(float(np.max(np.abs(low - high) / counts)))
    return {"synthetic": True, "qualification": "development_diagnostic_only",
            "numpy": np.__version__, "quadrature_order": order,
            "comparison_order": 2 * order - 1, "replicates_per_cell": replicates,
            "max_quadrature_difference_nats_per_answer": max(errors),
            "one_rho_grid": ONE, "two_rho_grid": TWO, "dif_shift_grid": DIF,
            "results": results}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, allow_nan=False))
