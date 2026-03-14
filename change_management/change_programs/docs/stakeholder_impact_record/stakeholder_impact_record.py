"""Doc runtime hooks for stakeholder_impact_record."""

class DocRuntime:
    doc_key = "stakeholder_impact_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'confirm', 'archive']
