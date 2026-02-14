from __future__ import annotations

import argparse
import json
import uuid
from dataclasses import asdict

from bell.contracts.action_schema import ActionType, validate_action
from bell.execution.browser_controller import execute_browser_action
from bell.execution.os_controller import execute_os_action
from bell.execution.policy_engine import PolicyDecision, evaluate_action_policy
from bell.memory.memory_manager import connect, log_task_end, log_task_start
from bell.perception.dom_parser import extract_dom_state
from bell.perception.screen_capture import capture_screen_state
from bell.perception.unity_bridge import poll_unity_state
from bell.perception.world_state import WorldStateMerger
from bell.reasoning.deepseek_router import plan_next_action
from bell.reflection.reflection_engine import evaluate_task


def run(goal: str, max_steps: int = 5) -> str:
    task_id = str(uuid.uuid4())
    conn = connect()
    log_task_start(conn, task_id, goal)

    retries = 0
    completed = False

    for step_id in range(1, max_steps + 1):
        state = WorldStateMerger.merge(
            [capture_screen_state(), extract_dom_state(), poll_unity_state()]
        )
        action = plan_next_action(task_id=task_id, step_id=step_id, goal=goal, state=state)

        valid, error = validate_action(action)
        if not valid:
            retries += 1
            continue

        decision = evaluate_action_policy(action)
        conn.execute(
            "INSERT INTO policy_events(task_id, action_id, decision, rule_id, reason, timestamp) VALUES (?, ?, ?, ?, ?, strftime('%s','now'))",
            (task_id, action.idempotency_key, decision.decision.value, decision.rule_id, decision.reason),
        )
        conn.commit()

        if decision.decision == PolicyDecision.DENY:
            retries += 1
            continue
        if decision.decision == PolicyDecision.CONFIRM:
            # Scaffold default: skip confirmed actions.
            retries += 1
            continue

        if action.action_type in {ActionType.BROWSER_NAVIGATE, ActionType.BROWSER_CLICK, ActionType.BROWSER_TYPE, ActionType.NOOP}:
            result = execute_browser_action(action)
        else:
            result = execute_os_action(action)

        conn.execute(
            "INSERT INTO actions(id, task_id, action_type, parameters, outcome, timestamp) VALUES (?, ?, ?, ?, ?, strftime('%s','now'))",
            (
                result.action_id,
                task_id,
                action.action_type.value,
                json.dumps(action.parameters),
                result.status.value,
            ),
        )
        conn.commit()

        if action.action_type == ActionType.NOOP:
            completed = True
            break

    metrics = evaluate_task(planned_steps=max_steps, actual_steps=step_id, retries=retries, success=completed)
    conn.execute(
        "INSERT INTO reflections(task_id, insight, improvement, metrics_json, timestamp) VALUES (?, ?, ?, ?, strftime('%s','now'))",
        (
            task_id,
            "Scaffold reflection generated",
            "Implement real tool adapters and model routing",
            json.dumps(asdict(metrics)),
        ),
    )
    conn.commit()

    final_status = "success" if completed else "partial"
    log_task_end(conn, task_id, final_status, f"completed={completed}, retries={retries}")
    conn.close()
    return task_id


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Bell V2 scaffold autonomous loop")
    parser.add_argument("--goal", required=True, help="High-level task objective")
    parser.add_argument("--max-steps", type=int, default=5)
    args = parser.parse_args()

    task_id = run(goal=args.goal, max_steps=args.max_steps)
    print(f"Bell task finished: {task_id}")


if __name__ == "__main__":
    main()
