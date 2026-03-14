"""Doc runtime hooks for organizational_unit."""

class DocRuntime:
    doc_key = "organizational_unit"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'review', 'archive']
