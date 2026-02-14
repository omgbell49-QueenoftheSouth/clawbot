from __future__ import annotations

from bell.contracts.action_schema import ActionEnvelope, ActionResult, ActionStatus
import time


def execute_os_action(action: ActionEnvelope) -> ActionResult:
    started = time.time()
    # Placeholder for PyAutoGUI execution.
    return ActionResult(
        task_id=action.task_id,
        step_id=action.step_id,
        action_id=action.idempotency_key,
        status=ActionStatus.PARTIAL,
        duration_ms=int((time.time() - started) * 1000),
        error_code="NOT_IMPLEMENTED",
        error_message="OS control is not wired in scaffold",
    )
