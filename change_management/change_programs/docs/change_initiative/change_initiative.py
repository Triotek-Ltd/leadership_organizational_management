"""Doc runtime hooks for change_initiative."""

class DocRuntime:
    doc_key = "change_initiative"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'approve', 'activate', 'pause', 'close', 'archive']
