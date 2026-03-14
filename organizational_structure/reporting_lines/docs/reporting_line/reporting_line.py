"""Doc runtime hooks for reporting_line."""

class DocRuntime:
    doc_key = "reporting_line"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'review', 'archive']
