from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from bell.contracts.action_schema import ActionEnvelope, ActionType


class PolicyDecision(str, Enum):
    ALLOW = "allow"
    DENY = "deny"
    CONFIRM = "confirm"


@dataclass(slots=True)
class DecisionResult:
    decision: PolicyDecision
    rule_id: str
    reason: str
    risk: str


HIGH_RISK_ACTIONS = {ActionType.OS_HOTKEY}
MEDIUM_RISK_ACTIONS = {ActionType.BROWSER_CLICK, ActionType.BROWSER_TYPE, ActionType.OS_CLICK}


def evaluate_action_policy(action: ActionEnvelope) -> DecisionResult:
    if action.action_type in HIGH_RISK_ACTIONS:
        return DecisionResult(
            decision=PolicyDecision.CONFIRM,
            rule_id="risk.high.confirm",
            reason="High-risk action requires confirmation mode",
            risk="high",
        )
    if action.action_type in MEDIUM_RISK_ACTIONS:
        return DecisionResult(
            decision=PolicyDecision.ALLOW,
            rule_id="risk.medium.allow",
            reason="Medium-risk action allowed in scaffold",
            risk="medium",
        )
    return DecisionResult(
        decision=PolicyDecision.ALLOW,
        rule_id="risk.low.allow",
        reason="Low-risk action allowed",
        risk="low",
    )
