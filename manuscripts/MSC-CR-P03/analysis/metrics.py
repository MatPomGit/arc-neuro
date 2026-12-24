"""Network-level contrasts: influence minus control."""
from statistics import mean


def contrasts(x, control, influence):
    """Return final adoption, trajectory and absolute group gap contrasts."""
    if not x or set(x) != {0, 1}:
        raise ValueError("Both binary groups required")
    if not control or len(control) != len(influence):
        raise ValueError("Trajectories must have equal nonzero length")
    for trajectory in (control, influence):
        if any(len(y) != len(x) or any(v not in (0, 1) for v in y)
               for y in trajectory):
            raise ValueError("Invalid binary trajectory")
    if tuple(control[0]) != tuple(influence[0]):
        raise ValueError("Paired initial states must match")

    def gap(y):
        return abs(mean(v for v, g in zip(y, x) if g == 1)
                   - mean(v for v, g in zip(y, x) if g == 0))

    trajectory = tuple(mean(i) - mean(c)
                       for c, i in zip(control, influence))
    return {
        "final_adoption": trajectory[-1],
        "adoption_trajectory": trajectory,
        "final_group_gap": gap(influence[-1]) - gap(control[-1]),
    }
