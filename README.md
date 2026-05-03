# Automated Compliance Checker for NIST, ISO 27001, and IEC 62443

## Overview
The **Automated Compliance Checker** is a professional-grade security auditing tool designed to scan system configurations and logs against industry-standard compliance frameworks. It simplifies the audit process by automating the evaluation of security controls and providing a visual risk-based dashboard.

## Features
- **Multi-Framework Support**: Maps rules to NIST, ISO 27001, and IEC 62443 simultaneously.
- **YAML-Based Rule Engine**: Modular rules that can be easily updated without changing core code.
- **Risk Scoring System**: Weights findings by severity (High=5, Medium=3, Low=1) to calculate a total risk score.
- **Interactive Dashboard**: Built with Streamlit and Plotly for real-time visualization of compliance gaps.
- **Auto-Remediation**: Provides specific, actionable fix instructions for every non-compliant rule.

## Installation

### Prerequisites
- Python 3.8+
- Pip

### Setup
1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd compliance-checker
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run
To launch the interactive dashboard, run:
```bash
streamlit run app.py
```

The app will start a local server (usually at `http://localhost:8501`). Open this URL in your browser to view the compliance report.

## Project Structure
```text
compliance-checker/
│── app.py                 # Streamlit Dashboard
│── engine/
│   ├── scanner.py          # Configuration and Log loader
│   ├── rule_engine.py      # Core evaluation logic
│   ├── mapper.py           # Compliance mapping
│   └── risk_calculator.py   # Scoring logic
│── rules/
│   └── rules.yaml          # Definition of compliance rules
│── data/
│   ├── sample_config.json   # Mock system settings
│   └── sample_logs.txt      # Mock system audit logs
│── reports/                # Output directory for reports
└── requirements.txt        # Project dependencies
```

## Sample Rules Included
- SSH Root Login Disabled (NIST)
- Password Length Policy (ISO 27001)
- Firewall Status (IEC 62443)
- Centralized Logging (NIST)
- Cryptographic Algorithm Audit (ISO 27001)

## Future Improvements
- [ ] **Live Integration**: Replace sample files with actual SSH/API calls to live servers.
- [ ] **PDF Export**: Generate a formal PDF compliance report for auditors.
- [ ] **Advanced Log Parsing**: Implement Regex-based log analysis for a wider range of security events.
- [ ] **Scheduled Audits**: Integrate with cron for daily compliance snapshots.
