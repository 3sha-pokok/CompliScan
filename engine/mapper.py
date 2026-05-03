class Mapper:
    """Handles the mapping of rules to specific compliance controls."""

    @staticmethod
    def map_to_control(rule_id):
        """
        Example mapping function. In a full implementation,
        this would return the specific section/clause of the framework.
        """
        mapping = {
            "RULE-001": "NIST SP 800-53 AC-3",
            "RULE-002": "ISO 27001 A.9.4.3",
            "RULE-003": "IEC 62443-4-2 CR 3.1",
            "RULE-004": "NIST SP 800-53 AU-2",
            "RULE-005": "ISO 27001 A.18.1.5",
            "RULE-006": "IEC 62443-4-2 CR 1.1",
            "RULE-007": "NIST SP 800-53 AC-6",
            "RULE-008": "ISO 27001 A.12.4.1",
        }
        return mapping.get(rule_id, "General Security Control")
