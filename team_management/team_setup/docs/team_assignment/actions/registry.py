"""Action registry seed for team_assignment."""

from __future__ import annotations


DOC_ID = "team_assignment"
ALLOWED_ACTIONS = ['create', 'update', 'confirm', 'close', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['active', 'ended'], 'transitions_to': None}, 'update': {'allowed_in_states': ['active', 'ended'], 'transitions_to': None}, 'confirm': {'allowed_in_states': ['active', 'ended'], 'transitions_to': None}, 'close': {'allowed_in_states': ['active', 'ended'], 'transitions_to': None}, 'archive': {'allowed_in_states': ['active', 'ended'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'

def get_action_handler_name(action_id: str) -> str:
    return f"handle_{action_id}"

def get_action_module_path(action_id: str) -> str:
    return f"actions/{action_id}.py"

def action_contract(action_id: str) -> dict:
    return {
        "state_field": STATE_FIELD,
        "rule": ACTION_RULES.get(action_id, {}),
    }
