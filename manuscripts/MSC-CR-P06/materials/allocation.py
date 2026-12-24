"""Synthetic reference allocator; not a persistent production service."""
import random
from collections import deque
from threading import Lock


class Allocator:
    def __init__(self, seed: int):
        root = random.Random(seed)
        self._rng = {(s, f): random.Random(root.getrandbits(128))
                     for s in (0, 1) for f in "ABC"}
        self._queues = {key: deque() for key in self._rng}
        self._assigned = {}
        self._lock = Lock()

    def assign(self, participant_id: str, stratum: int, baseline: str):
        """Allocate once after eligibility; return (arm, sequence)."""
        key = (stratum, baseline)
        if not isinstance(participant_id, str) or not participant_id.strip():
            raise ValueError("Invalid participant identifier")
        if key not in self._queues:
            raise ValueError("Invalid allocation stratum")
        with self._lock:
            if participant_id in self._assigned:
                previous_key, result = self._assigned[participant_id]
                if previous_key != key:
                    raise ValueError("Conflicting repeat allocation")
                return result
            queue = self._queues[key]
            if not queue:
                rng = self._rng[key]
                remaining = "".join(f for f in "ABC" if f != baseline)
                cells = [(arm, baseline + suffix)
                         for arm in (0, 1)
                         for suffix in (remaining, remaining[::-1])]
                block = cells * rng.choice((1, 2))
                rng.shuffle(block)
                queue.extend(block)
            result = queue.popleft()
            self._assigned[participant_id] = (key, result)
            return result
