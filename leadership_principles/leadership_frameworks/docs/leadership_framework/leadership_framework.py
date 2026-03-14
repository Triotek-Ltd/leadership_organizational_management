"""Doc runtime hooks for leadership_framework."""

class DocRuntime:
    doc_key = "leadership_framework"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'review', 'approve', 'archive']
