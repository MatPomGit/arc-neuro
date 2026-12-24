"""Explicitly invoked synthetic analysis; importing runs no experiments."""
from statistics import stdev

from paired import paired, stream_seed
from metrics import contrasts
from precision import planned_replicates, summarize


def replicate(topology, seed, phase, index, **config):
    if phase not in ("planning", "main") or index < 0:
        raise ValueError("Invalid phase or replicate index")
    return contrasts(*paired(topology, stream_seed(seed, f"{phase}:{index}"),
                             **config))


def analyze(topology, seed, **config):
    """Run one configuration with separate planning and main seed domains."""
    pilot = [replicate(topology, seed, "planning", i, **config)["final_adoption"]
             for i in range(200)]
    sd = stdev(pilot)
    n = planned_replicates(sd)
    main = [replicate(topology, seed, "main", i, **config) for i in range(n)]
    primary = summarize(row["final_adoption"] for row in main)
    return {
        "topology": topology, "seed": seed, "config": config,
        "planning_n": 200, "planning_sd": sd, "main_n": n,
        "primary": primary, "precision_met": primary["half_width"] <= .01,
        "group_gap": summarize(row["final_group_gap"] for row in main),
        "trajectory": [summarize(values) for values in
                       zip(*(row["adoption_trajectory"] for row in main))],
    }
