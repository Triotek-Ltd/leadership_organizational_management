"""Doc runtime hooks for leadership_assessment."""

class DocRuntime:
    doc_key = "leadership_assessment"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'confirm', 'archive']
