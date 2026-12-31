"""E1.2.5: discrete-time nonnormality diagnostics; no final simulations."""
import argparse
import hashlib
import json
import platform
from pathlib import Path

import numpy as np
from simulate import matrix, gain, rollout

BASE_SHA = "83bf324a0c7e51694265fd87532c9d9cc7e7e855"
EPS = (.01, .05, .1, .2)


def grid_bounds(m, refinement=1):
    """Sampled 2-norm pseudospectral radii and lower bound to Kreiss constant."""
    # Nested polar grids including near-unit-circle and large-radius samples.
    radii = np.unique(np.r_[np.linspace(0, 1, 16*refinement+1),
                             1+np.geomspace(.001, 999, 32*refinement+1)])
    phases = 2*np.pi*np.arange(32*refinement)/(32*refinement)
    z = (radii[:, None]*np.exp(1j*phases)).ravel()
    dist = np.abs(z)
    smin = np.linalg.svd(z[:, None, None]*np.eye(len(m))-m,
                        compute_uv=False)[:, -1]
    outside = dist > 1+1e-12
    if np.any(smin[outside] <= 0):
        raise ValueError("outside-unit-disk resolvent singular")
    k = (dist[outside]-1)/smin[outside]
    where = z[outside][np.argmax(k)]
    return dict(sampled_points=len(z), sampled_kreiss=float(k.max()),
                kreiss_lower=max(1., float(k.max())),
                kreiss_argmax=[float(where.real), float(where.imag)],
                pseudospectral_radius_lower={
                    str(e): float(dist[smin <= e].max(initial=0.)) for e in EPS})


def power_diagnostics(m, horizon=30):
    """SVD of C M^t B (physical impulse/readout), distinct from full M^t."""
    b = np.eye(len(m))[:, :2]
    c = b.T
    projected, full = [], []
    directions = []
    power = np.eye(len(m))
    for t in range(horizon+1):
        _, s, vh = np.linalg.svd(c @ power @ b)
        projected.append(float(s[0]))
        v = vh[0].copy()
        v *= 1 if v[np.argmax(np.abs(v))] >= 0 else -1
        directions.append(v)
        full.append(float(np.linalg.norm(power, 2)))
        power = m @ power
    t = int(np.argmax(projected))
    # If ||M^k|| <= 1, any power qk+r is bounded by the maximum over r<k.
    contraction = next((k for k in range(1, horizon+1) if full[k] < 1-1e-10), None)
    return dict(projected_gain=projected[t], projected_peak_step=t,
                projected_direction=directions[t].tolist(),
                projected_gain_by_step=projected,
                augmented_gain=max(full), augmented_peak_step=int(np.argmax(full)),
                augmented_gain_by_step=full, contraction_step=contraction,
                augmented_sup_numerical_upper=max(full[:contraction]) if contraction is not None else None)


def run():
    rows = []
    for delay in (0, 1, 3, 6):
        base = matrix(0, delay)
        for orientation in (1/4, 1/2, 1., 2., 4.):
            r = np.log(orientation)
            m = matrix(r, delay)
            diagonal = np.tile([np.sqrt(orientation), 1/np.sqrt(orientation)], delay+1)
            similar = diagonal[:, None]*base/diagonal[None, :]
            diag = power_diagnostics(m)
            coarse, fine = grid_bounds(m), grid_bounds(m, 2)
            v = np.array(diag["projected_direction"])
            y = rollout(r, delay, v, np.zeros((30, 2)))
            t = diag["projected_peak_step"]
            rows.append(dict(delay=delay, orientation=orientation,
                spectral_radius=float(np.max(np.abs(np.linalg.eigvals(m)))),
                similarity_error=float(np.max(np.abs(m-similar))),
                normality_commutator=float(np.linalg.norm(m.T@m-m@m.T, 2)),
                svd_gain_error=abs(float(np.linalg.norm(y[t]))-diag["projected_gain"]),
                original_gain_error=abs(gain(r, delay)-diag["projected_gain"]),
                powers=diag, coarse=coarse, fine=fine))
    old = Path(__file__).resolve().parents[1]/"results"
    endpoint = json.loads((old/"endpoint-qualification-e123.json").read_text())
    precision = json.loads((old/"precision-qualification-e124.json").read_text())
    # Existing evidence, not recomputed observations.
    evidence = dict(nominal_counts=endpoint["primary_counts"],
        nominal_area=endpoint["endpoints"]["excess_area"],
        nominal_risk_bounds=endpoint["primary_bounds"],
        precision_cells=len(precision["cells"]),
        cells_with_primary_hits=sum(any(c["primary_counts"]) for c in precision["cells"]),
        cells_with_nonzero_area_pairs=sum(c["excess_area"]["nonzero"]>0 for c in precision["cells"]))
    return dict(stage="PARTIAL_T03", horizon=30, epsilons=list(EPS),
        base_sha=BASE_SHA, rows=rows, existing_endpoint_evidence=evidence,
        primary_endpoint="unchanged", decision="OWNER_DECISION_REQUIRED",
        proposed_next="Independently review excess-area as a candidate primary with its own units and MCSE target; retain existing rare-event endpoint until owner decision.",
        limitations=["All results are deterministic linear diagnostics or summaries of earlier exploratory synthetic pilots.",
          "Contraction-based augmented supremum bound is numerical, conditional on exact norm inequality; margin 1e-10, not verified interval arithmetic.",
          "Pseudospectral radii and Kreiss values are lower bounds from finite grids, not exact maxima.",
          "Kreiss controls full augmented powers; it is not a bound for the projected physical gain from below.",
          "SVD direction assumes zero prehistory and unit Euclidean impulse; at tied maxima a direction need not be unique.",
          "Area is state-times-step and not interchangeable with risk in percentage points; no final seeds or endpoint changes."])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    base = Path(__file__).resolve().parents[1]
    paths = [Path(__file__), base/"analysis/simulate.py",
             base/"results/endpoint-qualification-e123.json",
             base/"results/precision-qualification-e124.json"]
    digest = lambda: {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    before = digest()
    data = run()
    if digest() != before:
        raise RuntimeError("source changed")
    data.update(source_sha256=before, python=platform.python_version(), numpy=np.__version__)
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, allow_nan=False)
        handle.write("\n")


if __name__ == "__main__":
    main()
