"""Doc runtime hooks for engagement_survey."""

class DocRuntime:
    doc_key = "engagement_survey"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'launch', 'close', 'review', 'archive']
