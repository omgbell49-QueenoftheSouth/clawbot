from __future__ import annotations

from bell.contracts.action_schema import ActionEnvelope, ActionType
from bell.perception.world_state import WorldState


def plan_next_action(task_id: str, step_id: int, goal: str, state: WorldState) -> ActionEnvelope:
    """Primary planner placeholder. Replace with DeepSeek integration."""
    if step_id == 1:
        return ActionEnvelope(
            task_id=task_id,
            step_id=step_id,
            action_type=ActionType.BROWSER_NAVIGATE,
            parameters={"url": "https://example.com", "goal": goal},
        )
    return ActionEnvelope(
        task_id=task_id,
        step_id=step_id,
        action_type=ActionType.NOOP,
        parameters={"reason": "No additional steps planned in scaffold"},
    )
