from __future__ import annotations

from bell.contracts.action_schema import ActionEnvelope, ActionResult, ActionStatus
import time


def execute_browser_action(action: ActionEnvelope) -> ActionResult:
    started = time.time()
    # Placeholder for Playwright execution.
    return ActionResult(
        task_id=action.task_id,
        step_id=action.step_id,
        action_id=action.idempotency_key,
        status=ActionStatus.SUCCESS,
        duration_ms=int((time.time() - started) * 1000),
        observed_state_delta={"browser": "simulated"},
    )
