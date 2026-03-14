"""Action registry seed for engagement_survey."""

from __future__ import annotations


DOC_ID = "engagement_survey"
ALLOWED_ACTIONS = ['create', 'launch', 'close', 'review', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['planned', 'active'], 'transitions_to': None}, 'launch': {'allowed_in_states': ['planned', 'active'], 'transitions_to': None}, 'close': {'allowed_in_states': ['planned', 'active'], 'transitions_to': 'closed'}, 'review': {'allowed_in_states': ['planned', 'active'], 'transitions_to': None}, 'archive': {'allowed_in_states': ['planned', 'active'], 'transitions_to': 'archived'}}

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
