"""Doc runtime hooks for org_change_case."""

class DocRuntime:
    doc_key = "org_change_case"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'review', 'approve', 'reject', 'implement', 'close', 'archive']
