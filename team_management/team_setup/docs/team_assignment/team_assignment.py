"""Doc runtime hooks for team_assignment."""

class DocRuntime:
    doc_key = "team_assignment"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'confirm', 'close', 'archive']
