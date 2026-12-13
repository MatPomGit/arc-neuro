"""Synthetic T02 decision oracle; not the Signal Gate replay or empirical data."""
import unittest
from fractions import Fraction
from itertools import product

GRID = tuple(product((0.25, 0.50, 0.75), (2, 3)))
VALID = {"observed", "nonconfirmation"}


def terminal(updates, tau, delta, w, *, full=True, valid=True):
    """Ordered post-warm-up updates; None = intact structural gap.

    valid=False denotes missing telemetry, required feature/context loss or
    safety interruption before this candidate's terminal decision.
    """
    if not valid:
        return "unavailable", None
    run = []
    tail = 0
    for t, q in updates:
        if t >= tau:
            break
        tail = tail + 1 if q is not None else 0
        if q is not None and q >= -delta:
            run.append(t)
            if len(run) == w:
                return "observed", run[0]
        else:
            run.clear()
    if full and tail >= w:
        return "nonconfirmation", tau
    return "unavailable", None


def gates(grid_rows):
    """Per pair, one (baseline state, deletion states) tuple per eligible event."""
    if set(grid_rows) != set(GRID):
        raise ValueError("full grid required")
    counts = {len(rows) for rows in grid_rows.values()}
    if len(counts) != 1:
        raise ValueError("common eligible denominator required")
    n = counts.pop()
    if not n:
        return None, None
    availability, instability = [], []
    for rows in grid_rows.values():
        availability.append(Fraction(sum(s in VALID for s, _ in rows), n))
        instability.append(Fraction(sum(
            s not in VALID or not ds or any(d != s for d in ds)
            for s, ds in rows), n))
    return min(availability), max(instability)


class CalibrationContractTests(unittest.TestCase):
    def test_strict_boundary(self):
        self.assertEqual(terminal([(1, 0), (2, 0), (3, 0)], 3, .5, 3), ("unavailable", None))
        self.assertEqual(terminal([(1, 0), (2, 0), (3, 0)], 4, .5, 3), ("observed", 1))

    def test_transient_gap_breaks_run(self):
        self.assertEqual(terminal([(1, 0), (2, None), (3, 0), (4, 0)], 5, .5, 2), ("observed", 3))

    def test_trailing_gap_is_missing(self):
        self.assertEqual(terminal([(1, -1), (2, None), (3, None)], 4, .5, 2), ("unavailable", None))
        self.assertEqual(terminal([(1, -1), (2, None), (3, -1)], 4, .5, 2), ("unavailable", None))

    def test_complete_computable_tail(self):
        self.assertEqual(terminal([(1, None), (2, -1), (3, 0)], 4, .5, 2), ("nonconfirmation", 4))

    def test_early_closure(self):
        self.assertEqual(terminal([(1, -1), (2, -1)], 4, .5, 2, full=False), ("unavailable", None))
        self.assertEqual(terminal([(1, 0), (2, 0)], 4, .5, 2, full=False), ("observed", 1))

    def test_invalidity_precedence(self):
        self.assertEqual(terminal([(1, 0), (2, 0)], 4, .5, 2, valid=False), ("unavailable", None))

    def test_worst_grid_and_missing_deletions(self):
        rows = {g: [("observed", ["observed"])] * 10 for g in GRID}
        rows[GRID[0]] = [("unavailable", [])] + rows[GRID[0]][1:]
        rows[GRID[-1]] = [("observed", ["unavailable"]), ("observed", ["nonconfirmation"]), ("observed", [])] + rows[GRID[-1]][3:]
        self.assertEqual(gates(rows), (Fraction(9, 10), Fraction(3, 10)))

    def test_empty_grid(self):
        self.assertEqual(gates({g: [] for g in GRID}), (None, None))

    def test_grid_denominator(self):
        with self.assertRaises(ValueError):
            gates({GRID[0]: []})
        rows = {g: [] for g in GRID}
        rows[GRID[0]] = [("observed", ["observed"])]
        with self.assertRaises(ValueError):
            gates(rows)


if __name__ == "__main__":
    unittest.main()
