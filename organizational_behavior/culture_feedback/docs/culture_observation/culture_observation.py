"""Doc runtime hooks for culture_observation."""

class DocRuntime:
    doc_key = "culture_observation"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'review', 'archive']
