"""Doc runtime hooks for delegation_record."""

class DocRuntime:
    doc_key = "delegation_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'approve', 'revoke', 'archive']
