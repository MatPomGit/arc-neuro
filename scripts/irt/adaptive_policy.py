"""H3 adaptive item-selection policy consuming the H2 ``EstimateOutput`` contract.

Pure standard-library module. Selects the next 2PL item via Fisher information
using the gated ``EstimateOutput`` from ``scripts.irt.contract``:
- When ``fallback_active`` is ``True`` or uncertainty exceeds ``max_sd``, the
  policy falls back to safe trait-only selection (or ``fixed_theta``).
- When the gated estimate is valid and confident, optional state shift is
  applied conservatively only if ``use_state=True`` and ``state_mean`` is set.

No clinical recommendations or empirical performance claims are implied.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Mapping, Sequence

from scripts.irt.contract import EstimateOutput
from scripts.irt.core import select


@dataclass(frozen=True)
class SelectionDecision:
    """Auditable output of the H3 item-selection step."""

    item_index: int | None
    target_theta: float
    mode: str
    reason: str


def select_next_item(
    bank_params: Sequence[tuple[float, float]],
    responses: Mapping[int, int],
    estimate_out: EstimateOutput,
    fixed_theta: float = 0.0,
    max_trait_sd: float = 1.0,
    use_state: bool = False,
) -> SelectionDecision:
    """Choose next item index while honoring H2 fail-safe fallback flags."""
    if isinstance(fixed_theta, bool) or not isinstance(fixed_theta, (int, float)):
        raise ValueError("fixed_theta must be numeric")
    if not math.isfinite(fixed_theta):
        raise ValueError("fixed_theta must be finite")
    if isinstance(max_trait_sd, bool) or not isinstance(max_trait_sd, (int, float)):
        raise ValueError("max_trait_sd must be numeric")
    if not math.isfinite(max_trait_sd) or max_trait_sd <= 0.0:
        raise ValueError("max_trait_sd must be positive and finite")
    if not isinstance(use_state, bool):
        raise ValueError("use_state must be boolean")

    if estimate_out.fallback_active:
        target = float(fixed_theta) if estimate_out.trait_mean is None else float(estimate_out.trait_mean)
        return SelectionDecision(
            item_index=select(bank_params, responses, target),
            target_theta=target,
            mode="fallback_baseline",
            reason=estimate_out.reason,
        )

    if estimate_out.trait_mean is None or estimate_out.trait_sd is None:
        target = float(fixed_theta)
        return SelectionDecision(
            item_index=select(bank_params, responses, target),
            target_theta=target,
            mode="fallback_missing_trait",
            reason="trait_missing",
        )

    if estimate_out.trait_sd > max_trait_sd:
        target = float(fixed_theta)
        return SelectionDecision(
            item_index=select(bank_params, responses, target),
            target_theta=target,
            mode="fallback_high_uncertainty",
            reason="trait_sd_above_limit",
        )

    if use_state and estimate_out.state_mean is not None:
        target = float(estimate_out.trait_mean) + float(estimate_out.quality_weight) * float(
            estimate_out.state_mean
        )
        mode = "adaptive_trait_state"
        reason = "ok"
    else:
        target = float(estimate_out.trait_mean)
        mode = "adaptive_trait"
        reason = "ok"

    return SelectionDecision(
        item_index=select(bank_params, responses, target),
        target_theta=target,
        mode=mode,
        reason=reason,
    )
