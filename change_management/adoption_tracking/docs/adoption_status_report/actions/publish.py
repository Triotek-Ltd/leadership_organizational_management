"""Action handler seed for adoption_status_report:publish."""

from __future__ import annotations


DOC_ID = "adoption_status_report"
ACTION_ID = "publish"
ACTION_RULE = {'allowed_in_states': ['draft', 'reviewed', 'published'], 'transitions_to': 'published'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['change_initiative', 'change_communication', 'behavior_issue_case'], 'borrowed_fields': ['initiative identity from change_initiative'], 'inferred_roles': ['case owner']}, 'actors': ['case owner'], 'action_actors': {'create': ['case owner'], 'review': ['case owner'], 'publish': ['case owner'], 'archive': ['case owner']}}

def handle_publish(payload: dict, context: dict | None = None) -> dict:
    context = context or {}
    next_state = ACTION_RULE.get("transitions_to")
    updates = {STATE_FIELD: next_state} if STATE_FIELD and next_state else {}
    return {
        "doc_id": DOC_ID,
        "action_id": ACTION_ID,
        "payload": payload,
        "context": context,
        "allowed_in_states": ACTION_RULE.get("allowed_in_states", []),
        "next_state": next_state,
        "updates": updates,
        "workflow_objective": WORKFLOW_HINTS.get("business_objective"),
    }
