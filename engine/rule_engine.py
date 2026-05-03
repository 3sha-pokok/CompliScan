import yaml

class RuleEngine:
    """Evaluates rules against system configuration and logs."""

    def __init__(self, rules_path):
        self.rules = self._load_rules(rules_path)

    def _load_rules(self, path):
        with open(path, 'r') as f:
            return yaml.safe_load(f)

    def evaluate(self, config, logs):
        """
        Evaluates all rules against the provided configuration and logs.
        Returns a list of findings.
        """
        findings = []
        for rule in self.rules:
            status = "Non-Compliant"
            try:
                # Use a restricted global environment for eval to increase safety
                # In a real production tool, a domain-specific language (DSL)
                # or a dedicated logic engine would be used instead of eval.

                # Pre-check if the required keys exist in config to avoid subscriptable errors
                # This is a simple heuristic; in a larger system, a JSON schema validator would be used.
                if eval(rule['condition'], {"__builtins__": None}, {"config": config, "logs": logs}):
                    status = "Compliant"
            except Exception as e:
                status = "Non-Compliant" # Treat evaluation failures as Non-Compliant for security
                print(f"Error evaluating rule {rule['id']}: {e}")

            findings.append({
                "id": rule['id'],
                "framework": rule['framework'],
                "description": rule['description'],
                "status": status,
                "severity": rule['severity'],
                "remediation": rule['remediation']
            })
        return findings
