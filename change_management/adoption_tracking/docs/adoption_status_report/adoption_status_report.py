"""Doc runtime hooks for adoption_status_report."""

class DocRuntime:
    doc_key = "adoption_status_report"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'publish', 'archive']
