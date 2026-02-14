from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ReflectionMetrics:
    success_rate: float
    step_efficiency: float
    recovery_quality: float
    retry_count: int


def evaluate_task(planned_steps: int, actual_steps: int, retries: int, success: bool) -> ReflectionMetrics:
    success_rate = 1.0 if success else 0.0
    step_efficiency = planned_steps / max(actual_steps, 1)
    recovery_quality = 1.0 if (success and retries <= 1) else 0.5 if success else 0.0
    return ReflectionMetrics(
        success_rate=success_rate,
        step_efficiency=step_efficiency,
        recovery_quality=recovery_quality,
        retry_count=retries,
    )
