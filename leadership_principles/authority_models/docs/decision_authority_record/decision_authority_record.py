"""Doc runtime hooks for decision_authority_record."""

class DocRuntime:
    doc_key = "decision_authority_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'review', 'approve', 'archive']
