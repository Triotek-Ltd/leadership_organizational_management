"""Doc runtime hooks for team_record."""

class DocRuntime:
    doc_key = "team_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'review', 'archive']
