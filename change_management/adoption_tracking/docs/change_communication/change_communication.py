"""Doc runtime hooks for change_communication."""

class DocRuntime:
    doc_key = "change_communication"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'approve', 'send', 'archive']
