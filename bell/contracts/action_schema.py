from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any
import time
import uuid


SCHEMA_VERSION = "1.0.0"


class ActionStatus(str, Enum):
    SUCCESS = "success"
    FAILURE = "failure"
    PARTIAL = "partial"
    BLOCKED = "blocked"


class ActionType(str, Enum):
    BROWSER_NAVIGATE = "browser.navigate"
    BROWSER_CLICK = "browser.click"
    BROWSER_TYPE = "browser.type"
    OS_HOTKEY = "os.hotkey"
    OS_CLICK = "os.click"
    UNITY_INVOKE = "unity.invoke"
    NOOP = "system.noop"


@dataclass(slots=True)
class ActionEnvelope:
    task_id: str
    step_id: int
    action_type: ActionType
    parameters: dict[str, Any]
    timeout_ms: int = 10_000
    retries: int = 0
    preconditions: list[str] = field(default_factory=list)
    idempotency_key: str = field(default_factory=lambda: str(uuid.uuid4()))
    schema_version: str = SCHEMA_VERSION


@dataclass(slots=True)
class ActionResult:
    task_id: str
    step_id: int
    action_id: str
    status: ActionStatus
    duration_ms: int
    artifacts: dict[str, str] = field(default_factory=dict)
    observed_state_delta: dict[str, Any] = field(default_factory=dict)
    error_code: str | None = None
    error_message: str | None = None
    created_at: float = field(default_factory=time.time)


def validate_action(action: ActionEnvelope) -> tuple[bool, str | None]:
    if action.schema_version != SCHEMA_VERSION:
        return False, f"Unsupported schema_version={action.schema_version}"
    if action.timeout_ms <= 0:
        return False, "timeout_ms must be > 0"
    if action.retries < 0:
        return False, "retries must be >= 0"
    if not action.task_id:
        return False, "task_id must be non-empty"
    return True, None
