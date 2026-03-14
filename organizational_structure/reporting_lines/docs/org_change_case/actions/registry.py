"""Action registry seed for org_change_case."""

from __future__ import annotations


DOC_ID = "org_change_case"
ALLOWED_ACTIONS = ['create', 'submit', 'review', 'approve', 'reject', 'implement', 'close', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['proposed', 'in_review', 'approved', 'rejected', 'implemented'], 'transitions_to': None}, 'submit': {'allowed_in_states': ['proposed', 'in_review', 'approved', 'rejected', 'implemented'], 'transitions_to': 'in_review'}, 'review': {'allowed_in_states': ['proposed', 'in_review', 'approved', 'rejected', 'implemented'], 'transitions_to': 'in_review'}, 'approve': {'allowed_in_states': ['proposed', 'in_review', 'approved', 'rejected', 'implemented'], 'transitions_to': 'approved'}, 'reject': {'allowed_in_states': ['proposed', 'in_review', 'approved', 'rejected', 'implemented'], 'transitions_to': 'rejected'}, 'implement': {'allowed_in_states': ['proposed', 'in_review', 'approved', 'rejected', 'implemented'], 'transitions_to': None}, 'close': {'allowed_in_states': ['proposed', 'in_review', 'approved', 'rejected', 'implemented'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['proposed', 'in_review', 'approved', 'rejected', 'implemented'], 'transitions_to': 'archived'}}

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
