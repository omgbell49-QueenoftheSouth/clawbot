from bell.contracts.action_schema import ActionEnvelope, ActionType, validate_action


def test_action_validation_passes_for_valid_action() -> None:
    action = ActionEnvelope(task_id="t1", step_id=1, action_type=ActionType.NOOP, parameters={})
    valid, err = validate_action(action)
    assert valid
    assert err is None
