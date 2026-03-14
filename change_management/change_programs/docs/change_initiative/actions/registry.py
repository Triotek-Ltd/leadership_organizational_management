"""Action registry seed for change_initiative."""

from __future__ import annotations


DOC_ID = "change_initiative"
ALLOWED_ACTIONS = ['create', 'submit', 'approve', 'activate', 'pause', 'close', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['proposed', 'approved', 'active', 'paused', 'completed'], 'transitions_to': None}, 'submit': {'allowed_in_states': ['proposed', 'approved', 'active', 'paused', 'completed'], 'transitions_to': 'approved'}, 'approve': {'allowed_in_states': ['proposed', 'approved', 'active', 'paused', 'completed'], 'transitions_to': 'approved'}, 'activate': {'allowed_in_states': ['proposed'], 'transitions_to': 'active'}, 'pause': {'allowed_in_states': ['proposed', 'approved', 'active', 'paused', 'completed'], 'transitions_to': None}, 'close': {'allowed_in_states': ['proposed', 'approved', 'active', 'paused', 'completed'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['proposed', 'approved', 'active', 'paused', 'completed'], 'transitions_to': 'archived'}}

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
