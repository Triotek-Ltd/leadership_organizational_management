"""Doc runtime hooks for team_checkin."""

class DocRuntime:
    doc_key = "team_checkin"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'review', 'archive']
