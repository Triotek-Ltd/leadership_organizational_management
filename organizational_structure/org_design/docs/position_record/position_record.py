"""Doc runtime hooks for position_record."""

class DocRuntime:
    doc_key = "position_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'review', 'archive']
