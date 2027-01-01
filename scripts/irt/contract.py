"""Minimal H2 -> H3/H4 estimator output contract with fail-safe gating.

Pure standard-library module. Distinguishes stable trait from transient state,
records auxiliary modality quality, and falls back to a validated baseline
when quality is low or sign consistency fails (e.g., ``wrong_sign`` or
inverted quality signals). Not a validated clinical decision rule.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Any, Mapping


def _check_finite_number(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be numeric")
    fval = float(value)
    if not math.isfinite(fval):
        raise ValueError(f"{name} must be finite")
    return fval


def _check_pair(mean: float | None, sd: float | None, prefix: str) -> None:
    if (mean is None) != (sd is None):
        raise ValueError(f"{prefix}_mean and {prefix}_sd must both be None or both set")
    if mean is not None and sd is not None:
        _check_finite_number(mean, f"{prefix}_mean")
        sd_val = _check_finite_number(sd, f"{prefix}_sd")
        if sd_val < 0.0:
            raise ValueError(f"{prefix}_sd must be non-negative")


@dataclass(frozen=True)
class EstimateOutput:
    """Common interface between H2 estimators and H3/H4 consumers."""

    trait_mean: float | None
    trait_sd: float | None
    state_mean: float | None
    state_sd: float | None
    quality_weight: float
    fallback_active: bool = False
    reason: str = "ok"

    def __post_init__(self) -> None:
        _check_pair(self.trait_mean, self.trait_sd, "trait")
        _check_pair(self.state_mean, self.state_sd, "state")
        if self.trait_mean is None and self.state_mean is None:
            raise ValueError("at least one of trait or state estimate must be provided")
        q = _check_finite_number(self.quality_weight, "quality_weight")
        if not 0.0 <= q <= 1.0:
            raise ValueError("quality_weight must lie in [0, 1]")
        if not isinstance(self.fallback_active, bool):
            raise ValueError("fallback_active must be boolean")
        if not isinstance(self.reason, str) or not self.reason.strip():
            raise ValueError("reason must be a nonempty string")

    def to_dict(self) -> dict[str, Any]:
        """Serialize estimate to a JSON-compatible dictionary."""
        return {
            "trait_mean": self.trait_mean,
            "trait_sd": self.trait_sd,
            "state_mean": self.state_mean,
            "state_sd": self.state_sd,
            "quality_weight": float(self.quality_weight),
            "fallback_active": self.fallback_active,
            "reason": self.reason,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> EstimateOutput:
        """Deserialize and validate an ``EstimateOutput`` from a mapping."""
        return cls(
            trait_mean=payload.get("trait_mean"),
            trait_sd=payload.get("trait_sd"),
            state_mean=payload.get("state_mean"),
            state_sd=payload.get("state_sd"),
            quality_weight=payload["quality_weight"],
            fallback_active=payload.get("fallback_active", False),
            reason=payload.get("reason", "ok"),
        )


def safe_quality_gate(
    estimated_weight: float,
    baseline: EstimateOutput,
    auxiliary: EstimateOutput,
    min_quality: float = 0.1,
    sign_consistent: bool = True,
) -> EstimateOutput:
    """Select auxiliary estimate only when sign and quality checks pass.

    Otherwise returns the baseline estimate with ``fallback_active=True`` and
    ``quality_weight=0.0``.
    """
    threshold = _check_finite_number(min_quality, "min_quality")
    if not 0.0 <= threshold <= 1.0:
        raise ValueError("min_quality must lie in [0, 1]")
    if not isinstance(sign_consistent, bool):
        raise ValueError("sign_consistent must be boolean")

    if not sign_consistent:
        return EstimateOutput(
            trait_mean=baseline.trait_mean,
            trait_sd=baseline.trait_sd,
            state_mean=baseline.state_mean,
            state_sd=baseline.state_sd,
            quality_weight=0.0,
            fallback_active=True,
            reason="auxiliary_sign_mismatch",
        )

    if isinstance(estimated_weight, bool) or not isinstance(estimated_weight, (int, float)):
        weight = math.nan
    else:
        weight = float(estimated_weight)

    if not math.isfinite(weight) or weight < threshold:
        return EstimateOutput(
            trait_mean=baseline.trait_mean,
            trait_sd=baseline.trait_sd,
            state_mean=baseline.state_mean,
            state_sd=baseline.state_sd,
            quality_weight=0.0,
            fallback_active=True,
            reason="auxiliary_low_quality",
        )

    clamped = min(1.0, max(0.0, weight))
    return EstimateOutput(
        trait_mean=auxiliary.trait_mean,
        trait_sd=auxiliary.trait_sd,
        state_mean=auxiliary.state_mean,
        state_sd=auxiliary.state_sd,
        quality_weight=clamped,
        fallback_active=False,
        reason="ok",
    )
