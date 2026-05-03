class RiskCalculator:
    """Calculates compliance and risk scores."""

    @staticmethod
    def calculate_scores(findings):
        """
        Calculates the overall compliance percentage and the total risk score.
        """
        weights = {
            "high": 5,
            "medium": 3,
            "low": 1
        }

        total_rules = len(findings)
        if total_rules == 0:
            return 100.0, 0

        compliant_count = sum(1 for f in findings if f['status'] == "Compliant")

        # Risk score is the sum of weights of non-compliant rules
        total_risk_score = sum(weights.get(f['severity'], 0) for f in findings if f['status'] != "Compliant")

        # Compliance score as a percentage of compliant rules
        compliance_percentage = (compliant_count / total_rules) * 100

        return compliance_percentage, total_risk_score
