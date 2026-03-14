"""Doc runtime hooks for behavior_issue_case."""

class DocRuntime:
    doc_key = "behavior_issue_case"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'assign', 'review', 'escalate', 'close', 'archive']
