"""Shared synthetic 2PL item-bank contract with provenance hashing.

Pure standard-library module compatible with ``scripts.irt.core``.
Contains no empirical item calibrations or participant data.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import math
import random
from typing import Any, Mapping


@dataclass(frozen=True)
class Item:
    """Single 2PL item with discrimination ``a`` and difficulty ``b``."""

    item_id: str
    a: float
    b: float
    is_anchor: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.item_id, str) or not self.item_id.strip():
            raise ValueError("item_id must be a nonempty string")
        if not (isinstance(self.a, (int, float)) and isinstance(self.b, (int, float))):
            raise ValueError("item parameters must be numeric")
        if isinstance(self.a, bool) or isinstance(self.b, bool):
            raise ValueError("item parameters must not be boolean")
        if not (math.isfinite(self.a) and math.isfinite(self.b)) or self.a <= 0:
            raise ValueError("finite parameters and positive discrimination required")
        if not isinstance(self.is_anchor, bool):
            raise ValueError("is_anchor must be boolean")


@dataclass(frozen=True)
class ItemBank:
    """Immutable, validated collection of 2PL items."""

    items: tuple[Item, ...]
    name: str = "synthetic"

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("bank name must be a nonempty string")
        if not self.items:
            raise ValueError("item bank must not be empty")
        ids = [item.item_id for item in self.items]
        if len(ids) != len(set(ids)):
            raise ValueError("item_id values must be unique")

    def __len__(self) -> int:
        return len(self.items)

    def parameters(self) -> list[tuple[float, float]]:
        """Return ``(a, b)`` pairs compatible with ``scripts.irt.core``."""
        return [(float(item.a), float(item.b)) for item in self.items]

    def anchor_indices(self) -> tuple[int, ...]:
        """Return indices of anchor items."""
        return tuple(i for i, item in enumerate(self.items) if item.is_anchor)

    def to_dict(self) -> dict[str, Any]:
        """Serialize bank into a canonical JSON-compatible dictionary."""
        return {
            "name": self.name,
            "items": [
                {
                    "item_id": item.item_id,
                    "a": float(item.a),
                    "b": float(item.b),
                    "is_anchor": item.is_anchor,
                }
                for item in self.items
            ],
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> ItemBank:
        """Deserialize and validate an ``ItemBank`` from a dictionary."""
        raw_items = payload.get("items")
        if not isinstance(raw_items, list) or not raw_items:
            raise ValueError("payload must contain a nonempty items list")
        items = tuple(
            Item(
                item_id=entry["item_id"],
                a=entry["a"],
                b=entry["b"],
                is_anchor=entry.get("is_anchor", False),
            )
            for entry in raw_items
        )
        return cls(items=items, name=payload.get("name", "synthetic"))

    def sha256(self) -> str:
        """Return deterministic SHA-256 digest of the canonical representation."""
        canonical = json.dumps(self.to_dict(), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def generate_synthetic_bank(
    size: int,
    seed: int,
    a_range: tuple[float, float] = (0.7, 1.8),
    b_range: tuple[float, float] = (-2.5, 2.5),
    anchor_count: int = 0,
    name: str = "synthetic",
) -> ItemBank:
    """Generate a deterministic synthetic 2PL item bank."""
    if not isinstance(size, int) or isinstance(size, bool) or size <= 0:
        raise ValueError("size must be a positive integer")
    if not isinstance(anchor_count, int) or isinstance(anchor_count, bool):
        raise ValueError("anchor_count must be an integer")
    if not 0 <= anchor_count <= size:
        raise ValueError("anchor_count must lie in [0, size]")
    a_lo, a_hi = a_range
    b_lo, b_hi = b_range
    if not (math.isfinite(a_lo) and math.isfinite(a_hi) and 0 < a_lo <= a_hi):
        raise ValueError("invalid a_range")
    if not (math.isfinite(b_lo) and math.isfinite(b_hi) and b_lo <= b_hi):
        raise ValueError("invalid b_range")

    rng = random.Random(seed)
    items = tuple(
        Item(
            item_id=f"I{i:03d}",
            a=rng.uniform(a_lo, a_hi),
            b=rng.uniform(b_lo, b_hi),
            is_anchor=(i < anchor_count),
        )
        for i in range(size)
    )
    return ItemBank(items=items, name=name)
