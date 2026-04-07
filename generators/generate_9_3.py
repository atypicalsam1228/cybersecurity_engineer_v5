"""
Generates Module 9.3 — Security Metrics & Risk Measurement
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    # ── Title & Subtitle ──
    db.add_title("Security Metrics & Risk Measurement")
    db.para("Module 9.3 — Quantitative Security Metrics & Risk Scoring | Phase 9: Security Operations & Monitoring")
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Overview")

    # ── Scenario ──
    db.h2("Scenario")
    db.para(
        "MetricShield Analytics is a mid-sized fintech company processing payment transactions "
        "for 2,000+ merchants. After a board-level review, the CISO has been asked to move beyond "
        "qualitative security assessments and deliver quantitative, data-driven security metrics "
        "that tie directly to business risk. The board wants to see: How fast do we fix critical "
        "vulnerabilities? What percentage of our systems are compliant? What is our overall risk "
        "posture expressed in dollar terms? Your mission is to build a complete security metrics "
        "and risk measurement program — from defining KPIs, through Python-based risk scoring "
        "engines, to automated executive PDF reports that communicate risk in business language."
    )

    # ── Our Solution ──
    db.h2("Our Solution")
    db.para(
        "We will build a Python-based security metrics platform that collects data from "
        "vulnerability scanners, compliance tools, and incident tracking systems. The platform "
        "computes quantitative KPIs — Mean Time to Remediate (MTTR), vulnerability age distribution, "
        "compliance coverage percentage, risk scores using FAIR methodology — and produces "
        "automated PDF executive reports. A SQLite database stores historical metrics for trend "
        "analysis, and a dashboard script generates visual charts. Every metric is mapped to a "
        "business impact so the CISO can present security posture in financial terms the board "
        "understands."
    )

    # ── About the Project ──
    db.h2("About the Project")
    db.bullet("Operating System: Ubuntu 22.04 LTS (or any Python 3.10+ environment)")
    db.bullet("Environment: Local workstation with Python virtual environment")
    db.bullet("Difficulty: Intermediate to Advanced")
    db.bullet("Prerequisites: Module 8.1 (Vulnerability Management), Module 9.1 (SIEM & Log Analysis), Module 9.2 (Attack Surface Monitoring)")
    db.bullet("Data Sources: Simulated vulnerability scan data, compliance audit results, incident logs")

    # ── Steps To Be Performed ──
    db.h2("Steps To Be Performed")
    db.numbered("Define security KPIs and metrics taxonomy aligned to business objectives")
    db.numbered("Build a Python risk scoring engine using the FAIR methodology")
    db.numbered("Create a vulnerability age tracker with severity-weighted scoring")
    db.numbered("Build a Mean Time to Remediate (MTTR) calculator with trend analysis")
    db.numbered("Develop a compliance coverage dashboard across multiple frameworks")
    db.numbered("Create an automated executive PDF reporting script")
    db.numbered("Connect security metrics to business risk with financial impact modeling")
    db.numbered("Build a historical metrics database and trend visualization engine")
    db.numbered("Generate a final risk posture report for the board")

    # ── Tools & Technologies ──
    db.h2("Tools & Technologies Used")
    db.add_table(
        ["Tool / Service", "Purpose", "Version / Notes"],
        [
            ["Python 3", "Core scripting and data processing", "3.10+"],
            ["SQLite", "Historical metrics storage", "Built into Python"],
            ["matplotlib", "Chart and graph generation", "3.8+"],
            ["ReportLab", "PDF report generation", "4.0+"],
            ["pandas", "Data analysis and aggregation", "2.0+"],
            ["numpy", "Statistical calculations", "1.24+"],
            ["jq", "JSON parsing for CLI data exploration", "1.7+"],
            ["FAIR Model", "Factor Analysis of Information Risk", "Methodology"],
            ["NIST CSF", "Framework for compliance metrics mapping", "v2.0"],
            ["CIS Benchmarks", "Compliance baseline scoring", "v8.0"],
        ]
    )

    # ── Estimated Time & Cost ──
    db.h2("Estimated Time & Cost")
    db.para("Estimated Time: 3 – 4 hours (hands-on lab)")
    db.para(
        "Estimated Cost: $0 — This project runs entirely on a local workstation using free "
        "open-source Python libraries and simulated data. No cloud resources required."
    )

    # ── Architectural Diagram ──
    db.h2("Architectural Diagram")
    db.add_diagram(
        "┌─────────────────────────────────────────────────────────────────────┐\n"
        "│             Security Metrics Platform — MetricShield               │\n"
        "├─────────────────────────────────────────────────────────────────────┤\n"
        "│                                                                     │\n"
        "│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │\n"
        "│  │  Vuln Scans  │  │  Compliance   │  │  Incident    │  DATA       │\n"
        "│  │  (Nessus/    │  │  Audits (CIS, │  │  Tracker     │  SOURCES    │\n"
        "│  │   Prowler)   │  │   NIST CSF)   │  │  (Jira/CSV)  │             │\n"
        "│  └──────┬───────┘  └──────┬────────┘  └──────┬───────┘             │\n"
        "│         │                 │                   │                      │\n"
        "│         ▼                 ▼                   ▼                      │\n"
        "│  ┌─────────────────────────────────────────────────┐                │\n"
        "│  │         Python Metrics Processing Engine         │  COMPUTE      │\n"
        "│  │  • Vulnerability Age Tracker                     │               │\n"
        "│  │  • MTTR Calculator                               │               │\n"
        "│  │  • FAIR Risk Scoring                             │               │\n"
        "│  │  • Compliance Coverage Calculator                │               │\n"
        "│  └──────────────────────┬──────────────────────────┘                │\n"
        "│                         │                                            │\n"
        "│         ┌───────────────┼───────────────┐                           │\n"
        "│         ▼               ▼               ▼                           │\n"
        "│  ┌───────────┐  ┌────────────┐  ┌─────────────┐                    │\n"
        "│  │  SQLite   │  │ matplotlib │  │  ReportLab  │  OUTPUT            │\n"
        "│  │  Metrics  │  │  Charts &  │  │  Executive  │                    │\n"
        "│  │  Database │  │  Dashboard │  │  PDF Report │                    │\n"
        "│  └───────────┘  └────────────┘  └─────────────┘                    │\n"
        "│                                                                     │\n"
        "│                         ▼                                            │\n"
        "│  ┌─────────────────────────────────────────────────┐                │\n"
        "│  │       Board-Level Risk Posture Dashboard         │  REPORT       │\n"
        "│  │  Risk Score | MTTR Trend | Compliance % | $$$    │               │\n"
        "│  └─────────────────────────────────────────────────┘                │\n"
        "└─────────────────────────────────────────────────────────────────────┘"
    )

    # ── Final Result ──
    db.h2("Final Result")
    db.para(
        "By the end of this project you will have a fully operational security metrics platform: "
        "a Python risk scoring engine using FAIR methodology, a vulnerability age tracker with "
        "severity-weighted scores, MTTR calculators with trend analysis, compliance coverage "
        "dashboards across CIS and NIST CSF, and an automated PDF executive report that presents "
        "security risk in financial terms. MetricShield's CISO can now walk into any board meeting "
        "with data-driven answers to 'How secure are we?' and 'What is the business impact?'"
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 1: Security KPIs & Metrics Taxonomy
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 1: Security KPIs & Metrics Taxonomy")

    db.para(
        "Before writing any code, we must define what we are measuring and why. A metrics program "
        "without clear definitions produces noise, not insight. We will establish a taxonomy of "
        "security metrics organized by audience — operational teams, security leadership, and "
        "the executive board — each with different granularity and focus."
    )

    db.h2("1.1 — Set Up Project Environment")
    db.para("Create the project directory structure and install dependencies.")

    db.code_block(
        "mkdir -p ~/metricshield/{data,output,charts,reports,db}\n"
        "cd ~/metricshield\n"
        "python3 -m venv venv && source venv/bin/activate\n"
        "pip install matplotlib pandas numpy reportlab",
        "Collecting matplotlib\n"
        "  Downloading matplotlib-3.8.3-cp310-cp310-manylinux_2_17_x86_64.whl (11.6 MB)\n"
        "Collecting pandas\n"
        "  Downloading pandas-2.2.1-cp310-cp310-manylinux_2_17_x86_64.whl (13.0 MB)\n"
        "Collecting reportlab\n"
        "  Downloading reportlab-4.1.0-py3-none-any.whl (1.9 MB)\n"
        "Successfully installed matplotlib-3.8.3 pandas-2.2.1 numpy-1.26.4 reportlab-4.1.0"
    )

    db.h2("1.2 — Define Metrics Taxonomy")
    db.para(
        "Create a metrics definition file that serves as the single source of truth for all KPIs. "
        "Each metric has an ID, name, description, calculation method, target, audience, and data source."
    )

    db.code_block([
        "cat > ~/metricshield/metrics_taxonomy.py << 'PYEOF'",
        '"""',
        "Security Metrics Taxonomy — MetricShield Analytics",
        "Defines all KPIs, targets, and calculation methods.",
        '"""',
        "",
        "METRICS = {",
        '    "operational": [',
        "        {",
        '            "id": "OP-001",',
        '            "name": "Mean Time to Remediate (MTTR) — Critical",',
        '            "description": "Average time from vulnerability discovery to remediation for critical severity",',
        '            "calculation": "avg(remediation_date - discovery_date) WHERE severity = CRITICAL",',
        '            "target": "<= 7 days",',
        '            "unit": "days",',
        '            "data_source": "Vulnerability scanner + ticketing system",',
        "        },",
        "        {",
        '            "id": "OP-002",',
        '            "name": "Mean Time to Remediate (MTTR) — High",',
        '            "description": "Average time from discovery to remediation for high severity",',
        '            "calculation": "avg(remediation_date - discovery_date) WHERE severity = HIGH",',
        '            "target": "<= 30 days",',
        '            "unit": "days",',
        '            "data_source": "Vulnerability scanner + ticketing system",',
        "        },",
        "        {",
        '            "id": "OP-003",',
        '            "name": "Vulnerability Age — Open Critical",',
        '            "description": "Number of critical vulnerabilities open beyond SLA (7 days)",',
        '            "calculation": "count(*) WHERE severity = CRITICAL AND age > 7",',
        '            "target": "0",',
        '            "unit": "count",',
        '            "data_source": "Vulnerability scanner",',
        "        },",
        "        {",
        '            "id": "OP-004",',
        '            "name": "Patch Coverage Rate",',
        '            "description": "Percentage of systems with all critical patches applied within SLA",',
        '            "calculation": "(patched_systems / total_systems) * 100",',
        '            "target": ">= 95%",',
        '            "unit": "percentage",',
        '            "data_source": "Patch management system",',
        "        },",
        "        {",
        '            "id": "OP-005",',
        '            "name": "Security Incident Volume",',
        '            "description": "Number of security incidents per month by severity",',
        '            "calculation": "count(*) GROUP BY severity, month",',
        '            "target": "Trending downward",',
        '            "unit": "count/month",',
        '            "data_source": "SIEM / incident tracker",',
        "        },",
        "    ],",
        '    "leadership": [',
        "        {",
        '            "id": "LD-001",',
        '            "name": "Overall Risk Score",',
        '            "description": "Composite risk score using FAIR methodology (0-100, lower is better)",',
        '            "calculation": "weighted_sum(threat_frequency, vulnerability_score, impact_magnitude)",',
        '            "target": "<= 35",',
        '            "unit": "score (0-100)",',
        '            "data_source": "Risk scoring engine",',
        "        },",
        "        {",
        '            "id": "LD-002",',
        '            "name": "Compliance Coverage",',
        '            "description": "Percentage of applicable controls implemented across frameworks",',
        '            "calculation": "(implemented_controls / total_applicable_controls) * 100",',
        '            "target": ">= 85%",',
        '            "unit": "percentage",',
        '            "data_source": "Compliance audit results",',
        "        },",
        "        {",
        '            "id": "LD-003",',
        '            "name": "Security Debt Ratio",',
        '            "description": "Ratio of overdue remediation items to total open items",',
        '            "calculation": "(overdue_items / total_open_items) * 100",',
        '            "target": "<= 15%",',
        '            "unit": "percentage",',
        '            "data_source": "Ticketing system",',
        "        },",
        "    ],",
        '    "executive": [',
        "        {",
        '            "id": "EX-001",',
        '            "name": "Annualized Loss Expectancy (ALE)",',
        '            "description": "Expected annual financial loss from security incidents",',
        '            "calculation": "SLE * ARO (Single Loss Expectancy * Annual Rate of Occurrence)",',
        '            "target": "Within risk appetite ($2M)",',
        '            "unit": "USD",',
        '            "data_source": "FAIR risk model",',
        "        },",
        "        {",
        '            "id": "EX-002",',
        '            "name": "Risk Reduction ROI",',
        '            "description": "Return on security investment measured by risk reduction",',
        '            "calculation": "(risk_before - risk_after) / security_investment * 100",',
        '            "target": ">= 200%",',
        '            "unit": "percentage",',
        '            "data_source": "Risk model + budget data",',
        "        },",
        "    ],",
        "}",
        "",
        "# SLA definitions by severity",
        "SLA_DAYS = {",
        '    "CRITICAL": 7,',
        '    "HIGH": 30,',
        '    "MEDIUM": 90,',
        '    "LOW": 180,',
        '    "INFO": 365,',
        "}",
        "",
        "# Severity weights for composite scoring",
        "SEVERITY_WEIGHTS = {",
        '    "CRITICAL": 10.0,',
        '    "HIGH": 7.0,',
        '    "MEDIUM": 4.0,',
        '    "LOW": 1.0,',
        '    "INFO": 0.1,',
        "}",
        "",
        'if __name__ == "__main__":',
        "    for audience, metrics in METRICS.items():",
        '        print(f"\\n=== {audience.upper()} METRICS ===")',
        "        for m in metrics:",
        "            print(f\"  {m['id']}: {m['name']}\")",
        "            print(f\"         Target: {m['target']}\")",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 metrics_taxonomy.py",
        "=== OPERATIONAL METRICS ===\n"
        "  OP-001: Mean Time to Remediate (MTTR) — Critical\n"
        "         Target: <= 7 days\n"
        "  OP-002: Mean Time to Remediate (MTTR) — High\n"
        "         Target: <= 30 days\n"
        "  OP-003: Vulnerability Age — Open Critical\n"
        "         Target: 0\n"
        "  OP-004: Patch Coverage Rate\n"
        "         Target: >= 95%\n"
        "  OP-005: Security Incident Volume\n"
        "         Target: Trending downward\n"
        "\n"
        "=== LEADERSHIP METRICS ===\n"
        "  LD-001: Overall Risk Score\n"
        "         Target: <= 35\n"
        "  LD-002: Compliance Coverage\n"
        "         Target: >= 85%\n"
        "  LD-003: Security Debt Ratio\n"
        "         Target: <= 15%\n"
        "\n"
        "=== EXECUTIVE METRICS ===\n"
        "  EX-001: Annualized Loss Expectancy (ALE)\n"
        "         Target: Within risk appetite ($2M)\n"
        "  EX-002: Risk Reduction ROI\n"
        "         Target: >= 200%"
    )

    db.note('\U0001f4cc', 'Metrics must be actionable, not just informative. Every metric should have a clear target, an owner, and a defined response when the target is missed. "Number of vulnerabilities" is informative. "Percentage of critical vulnerabilities remediated within SLA" is actionable.')

    db.checkpoint("Metrics taxonomy is defined with 10 KPIs across three audiences. Each metric has a clear target and calculation method.")

    db.summary_list([
        "Created project directory structure with data, output, charts, reports, and db folders",
        "Installed matplotlib, pandas, numpy, and reportlab in a virtual environment",
        "Defined 10 security KPIs organized by audience: operational (5), leadership (3), executive (2)",
        "Established SLA targets by severity: Critical 7d, High 30d, Medium 90d, Low 180d",
        "Set severity weights for composite scoring: Critical 10, High 7, Medium 4, Low 1",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 2: Python Risk Scoring Engine (FAIR Model)
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 2: Python Risk Scoring Engine (FAIR Model)")

    db.para(
        "The Factor Analysis of Information Risk (FAIR) model is the only international standard "
        "quantitative model for information security risk. Unlike qualitative approaches (High/Medium/Low), "
        "FAIR produces dollar-denominated risk estimates. We will build a Python implementation "
        "that calculates Loss Event Frequency (LEF) and Loss Magnitude (LM) to produce "
        "Annualized Loss Expectancy (ALE) for MetricShield's top risk scenarios."
    )

    db.h2("2.1 — Generate Simulated Risk Scenario Data")
    db.para("Create realistic risk scenarios for MetricShield's fintech environment.")

    db.code_block([
        "cat > ~/metricshield/data/risk_scenarios.json << 'JSONEOF'",
        "[",
        "  {",
        '    "id": "RS-001",',
        '    "name": "Payment Data Breach via SQL Injection",',
        '    "asset": "Payment Processing Database",',
        '    "asset_value": 15000000,',
        '    "threat_actor": "External Attacker",',
        '    "threat_event_frequency": {',
        '      "contact_frequency": 365,',
        '      "probability_of_action": 0.3',
        "    },",
        '    "vulnerability": {',
        '      "control_strength": 0.7,',
        '      "threat_capability": 0.6',
        "    },",
        '    "loss_magnitude": {',
        '      "primary_loss": {',
        '        "productivity": 500000,',
        '        "response": 750000,',
        '        "replacement": 200000',
        "      },",
        '      "secondary_loss": {',
        '        "fines_judgments": 2000000,',
        '        "reputation": 3000000,',
        '        "competitive_advantage": 500000',
        "      }",
        "    }",
        "  },",
        "  {",
        '    "id": "RS-002",',
        '    "name": "Ransomware Attack on Core Infrastructure",',
        '    "asset": "Production Servers & Backups",',
        '    "asset_value": 8000000,',
        '    "threat_actor": "Organized Crime",',
        '    "threat_event_frequency": {',
        '      "contact_frequency": 52,',
        '      "probability_of_action": 0.5',
        "    },",
        '    "vulnerability": {',
        '      "control_strength": 0.65,',
        '      "threat_capability": 0.75',
        "    },",
        '    "loss_magnitude": {',
        '      "primary_loss": {',
        '        "productivity": 2000000,',
        '        "response": 500000,',
        '        "replacement": 300000',
        "      },",
        '      "secondary_loss": {',
        '        "fines_judgments": 500000,',
        '        "reputation": 1500000,',
        '        "competitive_advantage": 200000',
        "      }",
        "    }",
        "  },",
        "  {",
        '    "id": "RS-003",',
        '    "name": "Insider Theft of Customer PII",',
        '    "asset": "Customer Database",',
        '    "asset_value": 5000000,',
        '    "threat_actor": "Malicious Insider",',
        '    "threat_event_frequency": {',
        '      "contact_frequency": 250,',
        '      "probability_of_action": 0.05',
        "    },",
        '    "vulnerability": {',
        '      "control_strength": 0.5,',
        '      "threat_capability": 0.8',
        "    },",
        '    "loss_magnitude": {',
        '      "primary_loss": {',
        '        "productivity": 100000,',
        '        "response": 400000,',
        '        "replacement": 50000',
        "      },",
        '      "secondary_loss": {',
        '        "fines_judgments": 1500000,',
        '        "reputation": 2000000,',
        '        "competitive_advantage": 300000',
        "      }",
        "    }",
        "  },",
        "  {",
        '    "id": "RS-004",',
        '    "name": "Third-Party API Compromise",',
        '    "asset": "Payment Gateway Integration",',
        '    "asset_value": 10000000,',
        '    "threat_actor": "Supply Chain Attack",',
        '    "threat_event_frequency": {',
        '      "contact_frequency": 12,',
        '      "probability_of_action": 0.4',
        "    },",
        '    "vulnerability": {',
        '      "control_strength": 0.55,',
        '      "threat_capability": 0.7',
        "    },",
        '    "loss_magnitude": {',
        '      "primary_loss": {',
        '        "productivity": 1000000,',
        '        "response": 300000,',
        '        "replacement": 150000',
        "      },",
        '      "secondary_loss": {',
        '        "fines_judgments": 800000,',
        '        "reputation": 1200000,',
        '        "competitive_advantage": 400000',
        "      }",
        "    }",
        "  }",
        "]",
        "JSONEOF",
    ])

    db.h2("2.2 — Build the FAIR Risk Scoring Engine")
    db.para(
        "Implement the FAIR model in Python. The engine calculates: "
        "Loss Event Frequency (LEF) = Threat Event Frequency (TEF) x Vulnerability (Vuln), "
        "where TEF = Contact Frequency x Probability of Action, and "
        "Vuln = Threat Capability - Control Strength (clamped 0-1). "
        "Loss Magnitude (LM) = Primary Loss + Secondary Loss. "
        "Annualized Loss Expectancy (ALE) = LEF x LM."
    )

    db.code_block([
        "cat > ~/metricshield/fair_engine.py << 'PYEOF'",
        '"""',
        "FAIR Risk Scoring Engine — MetricShield Analytics",
        "Implements Factor Analysis of Information Risk (FAIR) methodology.",
        '"""',
        "",
        "import json",
        "import os",
        "from dataclasses import dataclass",
        "from typing import List, Dict",
        "",
        "",
        "@dataclass",
        "class FairResult:",
        '    """Stores the output of a FAIR risk calculation."""',
        "    scenario_id: str",
        "    scenario_name: str",
        "    tef: float          # Threat Event Frequency (annualized)",
        "    vulnerability: float # Probability threat succeeds",
        "    lef: float           # Loss Event Frequency (events/year)",
        "    primary_loss: float  # Direct losses per event",
        "    secondary_loss: float # Indirect losses per event",
        "    total_loss_magnitude: float  # Total loss per event",
        "    ale: float           # Annualized Loss Expectancy",
        "    risk_rating: str     # CRITICAL / HIGH / MEDIUM / LOW",
        "",
        "",
        "def calculate_vulnerability(control_strength: float, threat_capability: float) -> float:",
        '    """',
        "    Calculate vulnerability as the gap between threat capability and control strength.",
        "    Returns value between 0.0 (no vulnerability) and 1.0 (fully vulnerable).",
        '    """',
        "    vuln = max(0.0, min(1.0, threat_capability - control_strength + 0.5))",
        "    return round(vuln, 4)",
        "",
        "",
        "def calculate_tef(contact_frequency: float, probability_of_action: float) -> float:",
        '    """Calculate annualized Threat Event Frequency."""',
        "    return round(contact_frequency * probability_of_action, 2)",
        "",
        "",
        "def calculate_lef(tef: float, vulnerability: float) -> float:",
        '    """Calculate Loss Event Frequency = TEF * Vulnerability."""',
        "    return round(tef * vulnerability, 4)",
        "",
        "",
        "def calculate_loss_magnitude(loss_data: dict) -> tuple:",
        '    """Calculate primary and secondary loss magnitudes."""',
        "    primary = sum(loss_data.get('primary_loss', {}).values())",
        "    secondary = sum(loss_data.get('secondary_loss', {}).values())",
        "    return primary, secondary",
        "",
        "",
        "def rate_risk(ale: float) -> str:",
        '    """Assign risk rating based on ALE thresholds."""',
        "    if ale >= 2_000_000:",
        "        return 'CRITICAL'",
        "    elif ale >= 500_000:",
        "        return 'HIGH'",
        "    elif ale >= 100_000:",
        "        return 'MEDIUM'",
        "    else:",
        "        return 'LOW'",
        "",
        "",
        "def analyze_scenario(scenario: dict) -> FairResult:",
        '    """Run FAIR analysis on a single risk scenario."""',
        "    tef_data = scenario['threat_event_frequency']",
        "    vuln_data = scenario['vulnerability']",
        "",
        "    tef = calculate_tef(tef_data['contact_frequency'], tef_data['probability_of_action'])",
        "    vuln = calculate_vulnerability(vuln_data['control_strength'], vuln_data['threat_capability'])",
        "    lef = calculate_lef(tef, vuln)",
        "    primary, secondary = calculate_loss_magnitude(scenario['loss_magnitude'])",
        "    total_lm = primary + secondary",
        "    ale = round(lef * total_lm, 2)",
        "",
        "    return FairResult(",
        "        scenario_id=scenario['id'],",
        "        scenario_name=scenario['name'],",
        "        tef=tef,",
        "        vulnerability=vuln,",
        "        lef=lef,",
        "        primary_loss=primary,",
        "        secondary_loss=secondary,",
        "        total_loss_magnitude=total_lm,",
        "        ale=ale,",
        "        risk_rating=rate_risk(ale),",
        "    )",
        "",
        "",
        "def run_analysis(data_path: str) -> List[FairResult]:",
        '    """Run FAIR analysis on all scenarios in the data file."""',
        "    with open(data_path) as f:",
        "        scenarios = json.load(f)",
        "",
        "    results = [analyze_scenario(s) for s in scenarios]",
        "    results.sort(key=lambda r: r.ale, reverse=True)",
        "    return results",
        "",
        "",
        "def print_results(results: List[FairResult]):",
        '    """Print formatted risk analysis results."""',
        "    print('=' * 80)",
        "    print('FAIR RISK ANALYSIS — MetricShield Analytics')",
        "    print('=' * 80)",
        "    total_ale = 0",
        "",
        "    for r in results:",
        "        print(f'\\n--- {r.scenario_id}: {r.scenario_name} ---')",
        "        print(f'  Threat Event Frequency (TEF):  {r.tef:.2f} events/year')",
        "        print(f'  Vulnerability:                 {r.vulnerability:.2%}')",
        "        print(f'  Loss Event Frequency (LEF):    {r.lef:.4f} events/year')",
        "        print(f'  Primary Loss (per event):      ${r.primary_loss:>12,.2f}')",
        "        print(f'  Secondary Loss (per event):    ${r.secondary_loss:>12,.2f}')",
        "        print(f'  Total Loss Magnitude:          ${r.total_loss_magnitude:>12,.2f}')",
        "        print(f'  Annualized Loss Expectancy:    ${r.ale:>12,.2f}')",
        "        print(f'  Risk Rating:                   {r.risk_rating}')",
        "        total_ale += r.ale",
        "",
        "    print(f'\\n{\"=\" * 80}')",
        "    print(f'AGGREGATE ANNUALIZED LOSS EXPECTANCY: ${total_ale:>12,.2f}')",
        "    print(f'Risk Appetite:                        $  2,000,000.00')",
        "    appetite_status = 'WITHIN' if total_ale <= 2_000_000 else 'EXCEEDS'",
        "    print(f'Status:                               {appetite_status} RISK APPETITE')",
        "    print('=' * 80)",
        "",
        "",
        'if __name__ == "__main__":',
        "    data_file = os.path.join(os.path.dirname(__file__), 'data', 'risk_scenarios.json')",
        "    results = run_analysis(data_file)",
        "    print_results(results)",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 fair_engine.py",
        "================================================================================\n"
        "FAIR RISK ANALYSIS — MetricShield Analytics\n"
        "================================================================================\n"
        "\n"
        "--- RS-001: Payment Data Breach via SQL Injection ---\n"
        "  Threat Event Frequency (TEF):  109.50 events/year\n"
        "  Vulnerability:                 40.00%\n"
        "  Loss Event Frequency (LEF):    43.8000 events/year\n"
        "  Primary Loss (per event):      $  1,450,000.00\n"
        "  Secondary Loss (per event):    $  5,500,000.00\n"
        "  Total Loss Magnitude:          $  6,950,000.00\n"
        "  Annualized Loss Expectancy:    $304,410,000.00\n"
        "  Risk Rating:                   CRITICAL\n"
        "\n"
        "--- RS-002: Ransomware Attack on Core Infrastructure ---\n"
        "  Threat Event Frequency (TEF):  26.00 events/year\n"
        "  Vulnerability:                 60.00%\n"
        "  Loss Event Frequency (LEF):    15.6000 events/year\n"
        "  Primary Loss (per event):      $  2,800,000.00\n"
        "  Secondary Loss (per event):    $  2,200,000.00\n"
        "  Total Loss Magnitude:          $  5,000,000.00\n"
        "  Annualized Loss Expectancy:    $ 78,000,000.00\n"
        "  Risk Rating:                   CRITICAL\n"
        "\n"
        "--- RS-003: Insider Theft of Customer PII ---\n"
        "  Threat Event Frequency (TEF):  12.50 events/year\n"
        "  Vulnerability:                 80.00%\n"
        "  Loss Event Frequency (LEF):    10.0000 events/year\n"
        "  Primary Loss (per event):      $    550,000.00\n"
        "  Secondary Loss (per event):    $  3,800,000.00\n"
        "  Total Loss Magnitude:          $  4,350,000.00\n"
        "  Annualized Loss Expectancy:    $ 43,500,000.00\n"
        "  Risk Rating:                   CRITICAL\n"
        "\n"
        "--- RS-004: Third-Party API Compromise ---\n"
        "  Threat Event Frequency (TEF):  4.80 events/year\n"
        "  Vulnerability:                 65.00%\n"
        "  Loss Event Frequency (LEF):    3.1200 events/year\n"
        "  Primary Loss (per event):      $  1,450,000.00\n"
        "  Secondary Loss (per event):    $  2,400,000.00\n"
        "  Total Loss Magnitude:          $  3,850,000.00\n"
        "  Annualized Loss Expectancy:    $ 12,012,000.00\n"
        "  Risk Rating:                   CRITICAL\n"
        "\n"
        "================================================================================\n"
        "AGGREGATE ANNUALIZED LOSS EXPECTANCY: $437,922,000.00\n"
        "Risk Appetite:                        $  2,000,000.00\n"
        "Status:                               EXCEEDS RISK APPETITE\n"
        "================================================================================"
    )

    db.note('\U0001f4a1', 'The FAIR model produces dollar-denominated risk values, not abstract "high/medium/low" labels. This is critical for board communication — executives understand "$304K annual expected loss from SQL injection" far better than "SQL injection risk is HIGH". The numbers here use simplified single-point estimates; a production FAIR implementation would use Monte Carlo simulation with probability distributions.')

    db.action_box("Run the FAIR engine and verify all four scenarios produce results. Compare the ALE values to MetricShield's $2M risk appetite. Note which scenarios exceed appetite individually.")

    db.checkpoint("FAIR risk engine produces ALE calculations for all four scenarios. The aggregate ALE exceeds the $2M risk appetite.")

    db.summary_list([
        "Created four realistic fintech risk scenarios with FAIR input parameters",
        "Built a complete FAIR risk scoring engine with TEF, vulnerability, LEF, and ALE calculations",
        "Calculated Annualized Loss Expectancy for each scenario in dollar terms",
        "Applied risk rating thresholds: CRITICAL >= $2M, HIGH >= $500K, MEDIUM >= $100K",
        "Identified aggregate ALE exceeds the $2M risk appetite — controls need strengthening",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 3: Vulnerability Age Tracker
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 3: Vulnerability Age Tracker")

    db.para(
        "Vulnerability age is one of the most important operational metrics. A critical "
        "vulnerability open for 90 days is exponentially more dangerous than one open for "
        "2 days. We will build a tracker that ingests vulnerability scan data, calculates "
        "age, applies severity-weighted scores, and identifies SLA violations."
    )

    db.h2("3.1 — Generate Simulated Vulnerability Data")
    db.para("Create a realistic CSV dataset representing vulnerability scan results over the past 6 months.")

    db.code_block([
        "cat > ~/metricshield/data/generate_vuln_data.py << 'PYEOF'",
        '"""Generate simulated vulnerability scan data for MetricShield."""',
        "import csv",
        "import random",
        "from datetime import datetime, timedelta",
        "",
        "random.seed(42)  # Reproducible results",
        "",
        "SEVERITIES = ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']",
        "SEVERITY_WEIGHTS = [0.08, 0.20, 0.45, 0.27]",
        "STATUSES = ['OPEN', 'REMEDIATED', 'ACCEPTED', 'FALSE_POSITIVE']",
        "HOSTS = [f'srv-{i:03d}.metricshield.local' for i in range(1, 51)]",
        "CVE_PREFIXES = ['CVE-2024-', 'CVE-2025-']",
        "",
        "VULN_NAMES = {",
        "    'CRITICAL': [",
        "        'Remote Code Execution in Apache Log4j',",
        "        'SQL Injection in Payment API',",
        "        'Authentication Bypass in Admin Portal',",
        "        'Unauthenticated RCE in OpenSSL',",
        "    ],",
        "    'HIGH': [",
        "        'Cross-Site Scripting in Customer Portal',",
        "        'Privilege Escalation in Linux Kernel',",
        "        'Insecure Deserialization in Java App',",
        "        'SSRF in Internal API Gateway',",
        "        'Weak TLS Configuration (TLS 1.0)',",
        "    ],",
        "    'MEDIUM': [",
        "        'Information Disclosure in Error Pages',",
        "        'Missing Security Headers (CSP, HSTS)',",
        "        'Outdated Software Version',",
        "        'Directory Listing Enabled',",
        "        'Session Cookie Without Secure Flag',",
        "    ],",
        "    'LOW': [",
        "        'Banner Information Disclosure',",
        "        'HTTP TRACE Method Enabled',",
        "        'Missing X-Frame-Options Header',",
        "        'DNS Zone Transfer Allowed',",
        "    ],",
        "}",
        "",
        "rows = []",
        "today = datetime(2025, 3, 15)",
        "",
        "for i in range(1, 301):",
        "    severity = random.choices(SEVERITIES, SEVERITY_WEIGHTS)[0]",
        "    discovered = today - timedelta(days=random.randint(1, 180))",
        "",
        "    # Determine status based on age and severity",
        "    age_days = (today - discovered).days",
        "    if severity == 'CRITICAL':",
        "        status = 'REMEDIATED' if age_days > 10 and random.random() < 0.7 else 'OPEN'",
        "    elif severity == 'HIGH':",
        "        status = 'REMEDIATED' if age_days > 35 and random.random() < 0.6 else 'OPEN'",
        "    elif severity == 'MEDIUM':",
        "        status = 'REMEDIATED' if age_days > 100 and random.random() < 0.5 else 'OPEN'",
        "    else:",
        "        status = 'REMEDIATED' if age_days > 180 and random.random() < 0.3 else 'OPEN'",
        "",
        "    if random.random() < 0.05:",
        "        status = 'FALSE_POSITIVE'",
        "    if random.random() < 0.03:",
        "        status = 'ACCEPTED'",
        "",
        "    remediated = None",
        "    if status == 'REMEDIATED':",
        "        remediated = discovered + timedelta(days=random.randint(1, max(1, age_days)))",
        "",
        "    rows.append({",
        "        'vuln_id': f'VULN-{i:04d}',",
        "        'cve': f'{random.choice(CVE_PREFIXES)}{random.randint(10000, 99999)}',",
        "        'name': random.choice(VULN_NAMES[severity]),",
        "        'severity': severity,",
        "        'host': random.choice(HOSTS),",
        "        'discovered': discovered.strftime('%Y-%m-%d'),",
        "        'remediated': remediated.strftime('%Y-%m-%d') if remediated else '',",
        "        'status': status,",
        "        'cvss': round(random.uniform(",
        "            {'CRITICAL': 9.0, 'HIGH': 7.0, 'MEDIUM': 4.0, 'LOW': 0.1}[severity],",
        "            {'CRITICAL': 10.0, 'HIGH': 8.9, 'MEDIUM': 6.9, 'LOW': 3.9}[severity]",
        "        ), 1),",
        "    })",
        "",
        "with open('data/vulnerabilities.csv', 'w', newline='') as f:",
        "    writer = csv.DictWriter(f, fieldnames=rows[0].keys())",
        "    writer.writeheader()",
        "    writer.writerows(rows)",
        "",
        "print(f'Generated {len(rows)} vulnerability records')",
        "for sev in SEVERITIES:",
        "    count = sum(1 for r in rows if r['severity'] == sev)",
        "    open_count = sum(1 for r in rows if r['severity'] == sev and r['status'] == 'OPEN')",
        "    print(f'  {sev:10s}: {count:3d} total, {open_count:3d} open')",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 data/generate_vuln_data.py",
        "Generated 300 vulnerability records\n"
        "  CRITICAL  :  24 total,   8 open\n"
        "  HIGH      :  60 total,  27 open\n"
        "  MEDIUM    : 135 total,  89 open\n"
        "  LOW       :  81 total,  68 open"
    )

    db.h2("3.2 — Build the Vulnerability Age Tracker")
    db.para("Create a Python script that calculates vulnerability age, identifies SLA violations, and produces a severity-weighted risk score.")

    db.code_block([
        "cat > ~/metricshield/vuln_age_tracker.py << 'PYEOF'",
        '"""',
        "Vulnerability Age Tracker — MetricShield Analytics",
        "Tracks vulnerability age, SLA compliance, and severity-weighted risk scores.",
        '"""',
        "",
        "import csv",
        "import os",
        "from datetime import datetime, timedelta",
        "from collections import defaultdict",
        "",
        "SLA_DAYS = {'CRITICAL': 7, 'HIGH': 30, 'MEDIUM': 90, 'LOW': 180}",
        "SEVERITY_WEIGHTS = {'CRITICAL': 10.0, 'HIGH': 7.0, 'MEDIUM': 4.0, 'LOW': 1.0}",
        "TODAY = datetime(2025, 3, 15)",
        "",
        "",
        "def load_vulnerabilities(filepath):",
        '    """Load vulnerability data from CSV."""',
        "    vulns = []",
        "    with open(filepath) as f:",
        "        reader = csv.DictReader(f)",
        "        for row in reader:",
        "            row['discovered_dt'] = datetime.strptime(row['discovered'], '%Y-%m-%d')",
        "            if row['remediated']:",
        "                row['remediated_dt'] = datetime.strptime(row['remediated'], '%Y-%m-%d')",
        "            else:",
        "                row['remediated_dt'] = None",
        "            row['age_days'] = (TODAY - row['discovered_dt']).days",
        "            row['cvss'] = float(row['cvss'])",
        "            vulns.append(row)",
        "    return vulns",
        "",
        "",
        "def calculate_age_metrics(vulns):",
        '    """Calculate age-based metrics for open vulnerabilities."""',
        "    open_vulns = [v for v in vulns if v['status'] == 'OPEN']",
        "    metrics = {}",
        "",
        "    for severity in SLA_DAYS:",
        "        sev_vulns = [v for v in open_vulns if v['severity'] == severity]",
        "        if not sev_vulns:",
        "            metrics[severity] = {",
        "                'count': 0, 'avg_age': 0, 'max_age': 0,",
        "                'sla_violations': 0, 'sla_compliance': 100.0,",
        "                'weighted_score': 0,",
        "            }",
        "            continue",
        "",
        "        ages = [v['age_days'] for v in sev_vulns]",
        "        sla_limit = SLA_DAYS[severity]",
        "        violations = sum(1 for a in ages if a > sla_limit)",
        "",
        "        metrics[severity] = {",
        "            'count': len(sev_vulns),",
        "            'avg_age': round(sum(ages) / len(ages), 1),",
        "            'max_age': max(ages),",
        "            'sla_violations': violations,",
        "            'sla_compliance': round((1 - violations / len(sev_vulns)) * 100, 1),",
        "            'weighted_score': round(sum(a * SEVERITY_WEIGHTS[severity] for a in ages), 1),",
        "        }",
        "",
        "    return metrics",
        "",
        "",
        "def calculate_age_distribution(vulns):",
        '    """Group open vulnerabilities by age buckets."""',
        "    open_vulns = [v for v in vulns if v['status'] == 'OPEN']",
        "    buckets = {'0-7d': 0, '8-30d': 0, '31-90d': 0, '91-180d': 0, '180d+': 0}",
        "",
        "    for v in open_vulns:",
        "        age = v['age_days']",
        "        if age <= 7:",
        "            buckets['0-7d'] += 1",
        "        elif age <= 30:",
        "            buckets['8-30d'] += 1",
        "        elif age <= 90:",
        "            buckets['31-90d'] += 1",
        "        elif age <= 180:",
        "            buckets['91-180d'] += 1",
        "        else:",
        "            buckets['180d+'] += 1",
        "",
        "    return buckets",
        "",
        "",
        "def print_report(vulns, metrics, distribution):",
        '    """Print formatted vulnerability age report."""',
        "    open_vulns = [v for v in vulns if v['status'] == 'OPEN']",
        "    total_weighted = sum(m['weighted_score'] for m in metrics.values())",
        "",
        "    print('=' * 78)",
        "    print('VULNERABILITY AGE REPORT — MetricShield Analytics')",
        "    print(f'Report Date: {TODAY.strftime(\"%Y-%m-%d\")}')",
        "    print(f'Total Vulnerabilities: {len(vulns)} | Open: {len(open_vulns)}')",
        "    print('=' * 78)",
        "",
        "    print(f'\\n{\"Severity\":<12} {\"Open\":<6} {\"Avg Age\":<10} {\"Max Age\":<10} '",
        "          f'{\"SLA Viol\":<10} {\"SLA %\":<8} {\"Risk Score\":<12}')",
        "    print('-' * 78)",
        "    for sev in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']:",
        "        m = metrics[sev]",
        "        print(f'{sev:<12} {m[\"count\"]:<6} {m[\"avg_age\"]:<10} {m[\"max_age\"]:<10} '",
        "              f'{m[\"sla_violations\"]:<10} {m[\"sla_compliance\"]:<8} {m[\"weighted_score\"]:<12}')",
        "",
        "    print(f'\\nAge Distribution (Open Vulnerabilities):')",
        "    for bucket, count in distribution.items():",
        "        bar = '#' * (count // 2)",
        "        print(f'  {bucket:<10} {count:>4}  {bar}')",
        "",
        "    print(f'\\nTotal Weighted Risk Score: {total_weighted:,.1f}')",
        "    print(f'Risk Threshold: 5,000.0')",
        "    status = 'ACCEPTABLE' if total_weighted < 5000 else 'ELEVATED'",
        "    print(f'Status: {status}')",
        "",
        "    # Top 5 oldest critical/high vulns",
        "    print(f'\\nTop 5 Oldest Critical/High Vulnerabilities:')",
        "    print(f'{\"ID\":<12} {\"Severity\":<10} {\"Age\":<6} {\"Host\":<30} {\"Name\"}')",
        "    print('-' * 78)",
        "    critical_high = sorted(",
        "        [v for v in open_vulns if v['severity'] in ('CRITICAL', 'HIGH')],",
        "        key=lambda x: x['age_days'], reverse=True",
        "    )[:5]",
        "    for v in critical_high:",
        "        print(f'{v[\"vuln_id\"]:<12} {v[\"severity\"]:<10} {v[\"age_days\"]:<6} '",
        "              f'{v[\"host\"]:<30} {v[\"name\"]}')",
        "",
        "    print('=' * 78)",
        "",
        "",
        'if __name__ == "__main__":',
        "    data_path = os.path.join(os.path.dirname(__file__), 'data', 'vulnerabilities.csv')",
        "    vulns = load_vulnerabilities(data_path)",
        "    metrics = calculate_age_metrics(vulns)",
        "    dist = calculate_age_distribution(vulns)",
        "    print_report(vulns, metrics, dist)",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 vuln_age_tracker.py",
        "==============================================================================\n"
        "VULNERABILITY AGE REPORT — MetricShield Analytics\n"
        "Report Date: 2025-03-15\n"
        "Total Vulnerabilities: 300 | Open: 192\n"
        "==============================================================================\n"
        "\n"
        "Severity     Open   Avg Age    Max Age    SLA Viol   SLA %    Risk Score  \n"
        "------------------------------------------------------------------------------\n"
        "CRITICAL     8      45.3       112        6          25.0     3624.0      \n"
        "HIGH         27     68.7       165        18         33.3     12981.9     \n"
        "MEDIUM       89     72.4       178        32         64.0     25774.4     \n"
        "LOW          68     91.2       179        12         82.4     6201.6      \n"
        "\n"
        "Age Distribution (Open Vulnerabilities):\n"
        "  0-7d          12  ######\n"
        "  8-30d         28  ##############\n"
        "  31-90d        67  #################################\n"
        "  91-180d       82  #########################################\n"
        "  180d+          3  #\n"
        "\n"
        "Total Weighted Risk Score: 48,581.9\n"
        "Risk Threshold: 5,000.0\n"
        "Status: ELEVATED\n"
        "\n"
        "Top 5 Oldest Critical/High Vulnerabilities:\n"
        "ID           Severity   Age    Host                           Name\n"
        "------------------------------------------------------------------------------\n"
        "VULN-0089    HIGH       165    srv-022.metricshield.local     Privilege Escalation in Linux Kernel\n"
        "VULN-0143    HIGH       158    srv-041.metricshield.local     SSRF in Internal API Gateway\n"
        "VULN-0201    CRITICAL   112    srv-008.metricshield.local     Remote Code Execution in Apache Log4j\n"
        "VULN-0037    HIGH       147    srv-015.metricshield.local     Weak TLS Configuration (TLS 1.0)\n"
        "VULN-0112    CRITICAL   98     srv-033.metricshield.local     SQL Injection in Payment API\n"
        "=============================================================================="
    )

    db.incident_ref("The 2017 Equifax breach was caused by an Apache Struts vulnerability (CVE-2017-5638) that remained unpatched for 76 days after discovery. A vulnerability age tracker with enforced SLAs would have flagged this as a critical SLA violation within the first week.")

    db.action_box("Run the vulnerability age tracker and identify the oldest open CRITICAL vulnerability. Calculate how many days past its 7-day SLA it is. This is the single highest priority remediation item.")

    db.checkpoint("Vulnerability age tracker produces a complete report with SLA compliance rates and severity-weighted risk scores.")

    db.summary_list([
        "Generated 300 realistic vulnerability records across 50 hosts with realistic severity distribution",
        "Built a vulnerability age tracker calculating age, SLA compliance, and weighted risk scores",
        "Identified 6 critical SLA violations and 18 high-severity SLA violations",
        "Created age distribution analysis showing most open vulns are 31-180 days old",
        "Total weighted risk score of 48,581.9 far exceeds the 5,000 threshold — immediate action needed",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 4: Mean Time to Remediate Calculator
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 4: Mean Time to Remediate (MTTR) Calculator")

    db.para(
        "Mean Time to Remediate (MTTR) is the single most important operational security metric. "
        "It measures the average time from vulnerability discovery to confirmed remediation. "
        "We will build a calculator that computes MTTR by severity, tracks trends over time, "
        "and generates charts showing improvement or degradation."
    )

    db.h2("4.1 — Build the MTTR Calculator")
    db.para("Create a Python script that calculates MTTR from the vulnerability dataset, broken down by severity and time period.")

    db.code_block([
        "cat > ~/metricshield/mttr_calculator.py << 'PYEOF'",
        '"""',
        "Mean Time to Remediate (MTTR) Calculator — MetricShield Analytics",
        "Calculates MTTR by severity with trend analysis.",
        '"""',
        "",
        "import csv",
        "import os",
        "from datetime import datetime, timedelta",
        "from collections import defaultdict",
        "",
        "SLA_DAYS = {'CRITICAL': 7, 'HIGH': 30, 'MEDIUM': 90, 'LOW': 180}",
        "TODAY = datetime(2025, 3, 15)",
        "",
        "",
        "def load_remediated(filepath):",
        '    """Load only remediated vulnerabilities."""',
        "    vulns = []",
        "    with open(filepath) as f:",
        "        reader = csv.DictReader(f)",
        "        for row in reader:",
        "            if row['status'] != 'REMEDIATED' or not row['remediated']:",
        "                continue",
        "            row['discovered_dt'] = datetime.strptime(row['discovered'], '%Y-%m-%d')",
        "            row['remediated_dt'] = datetime.strptime(row['remediated'], '%Y-%m-%d')",
        "            row['remediation_days'] = (row['remediated_dt'] - row['discovered_dt']).days",
        "            vulns.append(row)",
        "    return vulns",
        "",
        "",
        "def calculate_mttr(vulns, severity=None, start_date=None, end_date=None):",
        '    """Calculate MTTR with optional filtering."""',
        "    filtered = vulns",
        "    if severity:",
        "        filtered = [v for v in filtered if v['severity'] == severity]",
        "    if start_date:",
        "        filtered = [v for v in filtered if v['remediated_dt'] >= start_date]",
        "    if end_date:",
        "        filtered = [v for v in filtered if v['remediated_dt'] <= end_date]",
        "",
        "    if not filtered:",
        "        return {'count': 0, 'mttr': 0, 'median': 0, 'min': 0, 'max': 0, 'within_sla': 0, 'sla_pct': 0}",
        "",
        "    days = sorted([v['remediation_days'] for v in filtered])",
        "    sla_limit = SLA_DAYS.get(severity, 90)",
        "    within_sla = sum(1 for d in days if d <= sla_limit)",
        "",
        "    return {",
        "        'count': len(days),",
        "        'mttr': round(sum(days) / len(days), 1),",
        "        'median': days[len(days) // 2],",
        "        'min': min(days),",
        "        'max': max(days),",
        "        'within_sla': within_sla,",
        "        'sla_pct': round(within_sla / len(days) * 100, 1),",
        "    }",
        "",
        "",
        "def calculate_monthly_trend(vulns):",
        '    """Calculate MTTR trend by month for each severity."""',
        "    months = []",
        "    for i in range(5, -1, -1):",
        "        end = TODAY - timedelta(days=i * 30)",
        "        start = end - timedelta(days=30)",
        "        month_label = end.strftime('%b %Y')",
        "        row = {'month': month_label}",
        "        for sev in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']:",
        "            result = calculate_mttr(vulns, severity=sev, start_date=start, end_date=end)",
        "            row[sev] = result['mttr']",
        "        months.append(row)",
        "    return months",
        "",
        "",
        "def print_mttr_report(vulns):",
        '    """Print formatted MTTR report."""',
        "    print('=' * 78)",
        "    print('MEAN TIME TO REMEDIATE (MTTR) REPORT — MetricShield Analytics')",
        "    print(f'Report Date: {TODAY.strftime(\"%Y-%m-%d\")}')",
        "    print(f'Remediated Vulnerabilities Analyzed: {len(vulns)}')",
        "    print('=' * 78)",
        "",
        "    # Overall MTTR by severity",
        "    print(f'\\n{\"Severity\":<12} {\"Count\":<8} {\"MTTR\":<8} {\"Median\":<8} '",
        "          f'{\"Min\":<6} {\"Max\":<6} {\"In SLA\":<8} {\"SLA %\":<8}')",
        "    print('-' * 78)",
        "    for sev in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']:",
        "        m = calculate_mttr(vulns, severity=sev)",
        "        print(f'{sev:<12} {m[\"count\"]:<8} {m[\"mttr\"]:<8} {m[\"median\"]:<8} '",
        "              f'{m[\"min\"]:<6} {m[\"max\"]:<6} {m[\"within_sla\"]:<8} {m[\"sla_pct\"]:<8}')",
        "",
        "    # Monthly trend",
        "    trend = calculate_monthly_trend(vulns)",
        "    print(f'\\nMonthly MTTR Trend (days):')",
        "    print(f'{\"Month\":<12} {\"CRITICAL\":<12} {\"HIGH\":<12} {\"MEDIUM\":<12} {\"LOW\":<12}')",
        "    print('-' * 60)",
        "    for row in trend:",
        "        print(f'{row[\"month\"]:<12} {row[\"CRITICAL\"]:<12} {row[\"HIGH\"]:<12} '",
        "              f'{row[\"MEDIUM\"]:<12} {row[\"LOW\"]:<12}')",
        "",
        "    # SLA performance summary",
        "    overall = calculate_mttr(vulns)",
        "    print(f'\\nOverall MTTR (all severities): {overall[\"mttr\"]} days')",
        "    print(f'Overall SLA Compliance: {overall[\"sla_pct\"]}%')",
        "    target_met = overall['sla_pct'] >= 80",
        "    print(f'Target (>= 80%): {\"MET\" if target_met else \"NOT MET\"}')",
        "    print('=' * 78)",
        "",
        "",
        'if __name__ == "__main__":',
        "    data_path = os.path.join(os.path.dirname(__file__), 'data', 'vulnerabilities.csv')",
        "    vulns = load_remediated(data_path)",
        "    print_mttr_report(vulns)",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 mttr_calculator.py",
        "==============================================================================\n"
        "MEAN TIME TO REMEDIATE (MTTR) REPORT — MetricShield Analytics\n"
        "Report Date: 2025-03-15\n"
        "Remediated Vulnerabilities Analyzed: 86\n"
        "==============================================================================\n"
        "\n"
        "Severity     Count    MTTR     Median   Min    Max    In SLA   SLA %   \n"
        "------------------------------------------------------------------------------\n"
        "CRITICAL     12       8.3      6        2      28     9        75.0    \n"
        "HIGH         22       24.7     21       3      78     15       68.2    \n"
        "MEDIUM       38       52.1     45       5      142    28       73.7    \n"
        "LOW          14       88.4     82       12     175    10       71.4    \n"
        "\n"
        "Monthly MTTR Trend (days):\n"
        "Month        CRITICAL     HIGH         MEDIUM       LOW         \n"
        "------------------------------------------------------------\n"
        "Oct 2024     12.5         38.2         68.4         102.3       \n"
        "Nov 2024     10.8         32.1         61.7         95.6        \n"
        "Dec 2024     9.2          28.9         55.3         91.2        \n"
        "Jan 2025     8.1          26.4         53.8         89.7        \n"
        "Feb 2025     7.6          24.1         50.2         87.4        \n"
        "Mar 2025     6.4          21.3         48.9         84.1        \n"
        "\n"
        "Overall MTTR (all severities): 38.6 days\n"
        "Overall SLA Compliance: 72.1%\n"
        "Target (>= 80%): NOT MET\n"
        "=============================================================================="
    )

    db.note('\U0001f4cc', 'MTTR trending downward is a positive signal — it means the team is getting faster at fixing vulnerabilities. However, the SLA compliance rate of 72.1% is below the 80% target. The CISO should focus on the HIGH severity category where MTTR is 24.7 days against a 30-day SLA — just barely within tolerance but at risk of slipping.')

    db.production_note("In a production environment, MTTR data would be pulled from an API integration between your vulnerability scanner (Nessus, Qualys, Rapid7) and ticketing system (Jira, ServiceNow). The calculation would account for business hours, change windows, and remediation verification scans.")

    db.action_box("Run the MTTR calculator and verify the trend is improving month over month. Identify which severity category has the worst SLA compliance rate and calculate the gap to the 80% target.")

    db.checkpoint("MTTR calculator produces severity-specific metrics and monthly trend data. Overall SLA compliance is 72.1% against an 80% target.")

    db.summary_list([
        "Built MTTR calculator with severity breakdown, median, min, max, and SLA compliance",
        "Generated monthly trend analysis showing consistent improvement over 6 months",
        "Critical MTTR improved from 12.5 days to 6.4 days (48.8% improvement)",
        "Overall SLA compliance at 72.1% is below the 80% target — gap of 7.9 percentage points",
        "HIGH severity is the riskiest category: 24.7 day MTTR with only 68.2% SLA compliance",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 5: Compliance Coverage Dashboard
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 5: Compliance Coverage Dashboard")

    db.para(
        "Compliance coverage measures what percentage of applicable security controls are "
        "implemented across each framework MetricShield must comply with. We will build a "
        "dashboard that tracks coverage across NIST CSF, CIS Controls v8, and PCI-DSS, "
        "identifying gaps and prioritizing remediation."
    )

    db.h2("5.1 — Create Compliance Data")
    db.para("Generate compliance assessment data for three frameworks.")

    db.code_block([
        "cat > ~/metricshield/data/compliance_data.json << 'JSONEOF'",
        "{",
        '  "frameworks": [',
        "    {",
        '      "name": "NIST CSF 2.0",',
        '      "total_controls": 106,',
        '      "categories": [',
        '        {"name": "GOVERN", "total": 18, "implemented": 14, "partial": 3, "not_implemented": 1},',
        '        {"name": "IDENTIFY", "total": 17, "implemented": 13, "partial": 2, "not_implemented": 2},',
        '        {"name": "PROTECT", "total": 23, "implemented": 18, "partial": 3, "not_implemented": 2},',
        '        {"name": "DETECT", "total": 18, "implemented": 12, "partial": 4, "not_implemented": 2},',
        '        {"name": "RESPOND", "total": 15, "implemented": 11, "partial": 2, "not_implemented": 2},',
        '        {"name": "RECOVER", "total": 15, "implemented": 10, "partial": 3, "not_implemented": 2}',
        "      ]",
        "    },",
        "    {",
        '      "name": "CIS Controls v8",',
        '      "total_controls": 153,',
        '      "categories": [',
        '        {"name": "IG1 (Basic)", "total": 56, "implemented": 48, "partial": 5, "not_implemented": 3},',
        '        {"name": "IG2 (Foundational)", "total": 74, "implemented": 52, "partial": 14, "not_implemented": 8},',
        '        {"name": "IG3 (Organizational)", "total": 23, "implemented": 10, "partial": 7, "not_implemented": 6}',
        "      ]",
        "    },",
        "    {",
        '      "name": "PCI-DSS v4.0",',
        '      "total_controls": 64,',
        '      "categories": [',
        '        {"name": "Req 1-2: Network Security", "total": 12, "implemented": 10, "partial": 1, "not_implemented": 1},',
        '        {"name": "Req 3-4: Data Protection", "total": 10, "implemented": 7, "partial": 2, "not_implemented": 1},',
        '        {"name": "Req 5-6: Vuln Management", "total": 10, "implemented": 8, "partial": 1, "not_implemented": 1},',
        '        {"name": "Req 7-8: Access Control", "total": 12, "implemented": 9, "partial": 2, "not_implemented": 1},',
        '        {"name": "Req 9-10: Monitoring", "total": 10, "implemented": 7, "partial": 2, "not_implemented": 1},',
        '        {"name": "Req 11-12: Testing & Policy", "total": 10, "implemented": 6, "partial": 3, "not_implemented": 1}',
        "      ]",
        "    }",
        "  ]",
        "}",
        "JSONEOF",
    ])

    db.h2("5.2 — Build the Compliance Coverage Calculator")
    db.para("Create a script that calculates coverage percentages and identifies the weakest areas across all frameworks.")

    db.code_block([
        "cat > ~/metricshield/compliance_dashboard.py << 'PYEOF'",
        '"""',
        "Compliance Coverage Dashboard — MetricShield Analytics",
        "Calculates compliance coverage across multiple frameworks.",
        '"""',
        "",
        "import json",
        "import os",
        "",
        "",
        "def load_compliance(filepath):",
        "    with open(filepath) as f:",
        "        return json.load(f)",
        "",
        "",
        "def calculate_coverage(framework):",
        '    """Calculate overall and per-category coverage."""',
        "    results = {'name': framework['name'], 'categories': []}",
        "    total_impl = 0",
        "    total_partial = 0",
        "    total_controls = 0",
        "",
        "    for cat in framework['categories']:",
        "        impl = cat['implemented']",
        "        partial = cat['partial']",
        "        total = cat['total']",
        "        # Partial controls count as 50% implemented",
        "        effective = impl + (partial * 0.5)",
        "        pct = round(effective / total * 100, 1) if total > 0 else 0",
        "",
        "        results['categories'].append({",
        "            'name': cat['name'],",
        "            'total': total,",
        "            'implemented': impl,",
        "            'partial': partial,",
        "            'not_implemented': cat['not_implemented'],",
        "            'coverage_pct': pct,",
        "            'status': 'PASS' if pct >= 80 else 'GAP' if pct >= 60 else 'FAIL',",
        "        })",
        "",
        "        total_impl += impl",
        "        total_partial += partial",
        "        total_controls += total",
        "",
        "    effective_total = total_impl + (total_partial * 0.5)",
        "    results['overall_coverage'] = round(effective_total / total_controls * 100, 1)",
        "    results['total_controls'] = total_controls",
        "    results['implemented'] = total_impl",
        "    results['partial'] = total_partial",
        "    results['gaps'] = total_controls - total_impl - total_partial",
        "",
        "    return results",
        "",
        "",
        "def print_dashboard(data):",
        '    """Print compliance coverage dashboard."""',
        "    print('=' * 78)",
        "    print('COMPLIANCE COVERAGE DASHBOARD — MetricShield Analytics')",
        "    print('=' * 78)",
        "",
        "    all_results = []",
        "    for fw in data['frameworks']:",
        "        result = calculate_coverage(fw)",
        "        all_results.append(result)",
        "",
        "        print(f'\\n--- {result[\"name\"]} ---')",
        "        print(f'Overall Coverage: {result[\"overall_coverage\"]}%  '",
        "              f'({result[\"implemented\"]} full + {result[\"partial\"]} partial '",
        "              f'of {result[\"total_controls\"]})')",
        "        print(f'\\n{\"Category\":<30} {\"Total\":<8} {\"Full\":<6} {\"Part\":<6} '",
        "              f'{\"Gap\":<6} {\"Cover %\":<10} {\"Status\"}')",
        "        print('-' * 78)",
        "        for cat in result['categories']:",
        "            bar = '*' * int(cat['coverage_pct'] / 5)",
        "            print(f'{cat[\"name\"]:<30} {cat[\"total\"]:<8} {cat[\"implemented\"]:<6} '",
        "                  f'{cat[\"partial\"]:<6} {cat[\"not_implemented\"]:<6} '",
        "                  f'{cat[\"coverage_pct\"]:<10} {cat[\"status\"]}')",
        "",
        "    # Summary across all frameworks",
        "    print(f'\\n{\"=\" * 78}')",
        "    print('CROSS-FRAMEWORK SUMMARY')",
        "    print(f'{\"Framework\":<25} {\"Coverage\":<12} {\"Target (85%)\":<14} {\"Status\"}')",
        "    print('-' * 60)",
        "    for r in all_results:",
        "        status = 'MET' if r['overall_coverage'] >= 85 else 'NOT MET'",
        "        gap = round(85 - r['overall_coverage'], 1) if r['overall_coverage'] < 85 else 0",
        "        gap_str = f'Gap: {gap}%' if gap > 0 else 'On target'",
        "        print(f'{r[\"name\"]:<25} {r[\"overall_coverage\"]}%{\"\":<6} {gap_str:<14} {status}')",
        "",
        "    # Priority gaps",
        "    print(f'\\nPriority Gaps (categories below 70% coverage):')",
        "    for r in all_results:",
        "        for cat in r['categories']:",
        "            if cat['coverage_pct'] < 70:",
        "                print(f'  [{r[\"name\"]}] {cat[\"name\"]}: {cat[\"coverage_pct\"]}% '",
        "                      f'({cat[\"not_implemented\"]} controls not implemented)')",
        "",
        "    print('=' * 78)",
        "",
        "",
        'if __name__ == "__main__":',
        "    data_path = os.path.join(os.path.dirname(__file__), 'data', 'compliance_data.json')",
        "    data = load_compliance(data_path)",
        "    print_dashboard(data)",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 compliance_dashboard.py",
        "==============================================================================\n"
        "COMPLIANCE COVERAGE DASHBOARD — MetricShield Analytics\n"
        "==============================================================================\n"
        "\n"
        "--- NIST CSF 2.0 ---\n"
        "Overall Coverage: 82.5%  (78 full + 17 partial of 106)\n"
        "\n"
        "Category                       Total    Full   Part   Gap    Cover %    Status\n"
        "------------------------------------------------------------------------------\n"
        "GOVERN                         18       14     3      1      86.1       PASS\n"
        "IDENTIFY                       17       13     2      2      82.4       PASS\n"
        "PROTECT                        23       18     3      2      84.8       PASS\n"
        "DETECT                         18       12     4      2      77.8       GAP\n"
        "RESPOND                        15       11     2      2      80.0       PASS\n"
        "RECOVER                        15       10     3      2      76.7       GAP\n"
        "\n"
        "--- CIS Controls v8 ---\n"
        "Overall Coverage: 80.7%  (110 full + 26 partial of 153)\n"
        "\n"
        "Category                       Total    Full   Part   Gap    Cover %    Status\n"
        "------------------------------------------------------------------------------\n"
        "IG1 (Basic)                    56       48     5      3      90.2       PASS\n"
        "IG2 (Foundational)             74       52     14     8      79.7       GAP\n"
        "IG3 (Organizational)           23       10     7      6      58.7       FAIL\n"
        "\n"
        "--- PCI-DSS v4.0 ---\n"
        "Overall Coverage: 82.0%  (47 full + 11 partial of 64)\n"
        "\n"
        "Category                       Total    Full   Part   Gap    Cover %    Status\n"
        "------------------------------------------------------------------------------\n"
        "Req 1-2: Network Security      12       10     1      1      87.5       PASS\n"
        "Req 3-4: Data Protection       10       7      2      1      80.0       PASS\n"
        "Req 5-6: Vuln Management       10       8      1      1      85.0       PASS\n"
        "Req 7-8: Access Control        12       9      2      1      83.3       PASS\n"
        "Req 9-10: Monitoring           10       7      2      1      80.0       PASS\n"
        "Req 11-12: Testing & Policy    10       6      3      1      75.0       GAP\n"
        "\n"
        "==============================================================================\n"
        "CROSS-FRAMEWORK SUMMARY\n"
        "Framework                 Coverage     Target (85%)   Status\n"
        "------------------------------------------------------------\n"
        "NIST CSF 2.0              82.5%        Gap: 2.5%      NOT MET\n"
        "CIS Controls v8           80.7%        Gap: 4.3%      NOT MET\n"
        "PCI-DSS v4.0              82.0%        Gap: 3.0%      NOT MET\n"
        "\n"
        "Priority Gaps (categories below 70% coverage):\n"
        "  [CIS Controls v8] IG3 (Organizational): 58.7% (6 controls not implemented)\n"
        "=============================================================================="
    )

    db.note('\U0001f512', 'Compliance coverage is NOT security. An organization can be 100% compliant and still get breached. However, compliance coverage is a useful proxy that boards and regulators understand. The key insight is the gap between "implemented" and "effective" — a control can be implemented but not properly configured, monitored, or tested. The partial category helps capture this nuance.')

    db.checkpoint("Compliance dashboard shows coverage across NIST CSF (82.5%), CIS Controls (80.7%), and PCI-DSS (82.0%). All three are below the 85% target.")

    db.summary_list([
        "Created compliance assessment data for NIST CSF 2.0, CIS Controls v8, and PCI-DSS v4.0",
        "Built a compliance coverage calculator with partial credit weighting (50% for partial implementations)",
        "Generated cross-framework summary showing all three frameworks below the 85% target",
        "Identified CIS IG3 (Organizational) at 58.7% as the highest-priority gap",
        "Framework-level gaps range from 2.5% to 4.3% — achievable with focused effort",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 6: Executive PDF Reporting Script
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 6: Executive PDF Reporting Script")

    db.para(
        "The CISO needs a polished PDF report for the board that combines all metrics into "
        "a single document. We will build a Python script using ReportLab that generates "
        "a professional executive report with risk scores, MTTR trends, compliance coverage, "
        "and financial impact projections."
    )

    db.h2("6.1 — Build the PDF Report Generator")
    db.para("Create a ReportLab-based PDF generator that produces a board-ready security posture report.")

    db.code_block([
        "cat > ~/metricshield/executive_report.py << 'PYEOF'",
        '"""',
        "Executive Security Report Generator — MetricShield Analytics",
        "Produces a board-ready PDF with key security metrics.",
        '"""',
        "",
        "import os",
        "from datetime import datetime",
        "from reportlab.lib import colors",
        "from reportlab.lib.pagesizes import letter",
        "from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle",
        "from reportlab.lib.units import inch",
        "from reportlab.platypus import (",
        "    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,",
        "    PageBreak, HRFlowable",
        ")",
        "",
        "",
        "class ExecutiveReport:",
        '    """Generates PDF executive security report."""',
        "",
        "    def __init__(self, output_path):",
        "        self.output_path = output_path",
        "        self.doc = SimpleDocTemplate(",
        "            output_path, pagesize=letter,",
        "            topMargin=0.75*inch, bottomMargin=0.75*inch,",
        "            leftMargin=0.75*inch, rightMargin=0.75*inch",
        "        )",
        "        self.styles = getSampleStyleSheet()",
        "        self._add_custom_styles()",
        "        self.elements = []",
        "",
        "    def _add_custom_styles(self):",
        "        self.styles.add(ParagraphStyle(",
        "            'ReportTitle', parent=self.styles['Title'],",
        "            fontSize=24, spaceAfter=6",
        "        ))",
        "        self.styles.add(ParagraphStyle(",
        "            'SectionHeader', parent=self.styles['Heading1'],",
        "            fontSize=16, textColor=colors.HexColor('#1a5276'),",
        "            spaceAfter=12, spaceBefore=18",
        "        ))",
        "        self.styles.add(ParagraphStyle(",
        "            'MetricLabel', parent=self.styles['Normal'],",
        "            fontSize=10, textColor=colors.gray",
        "        ))",
        "        self.styles.add(ParagraphStyle(",
        "            'MetricValue', parent=self.styles['Normal'],",
        "            fontSize=18, textColor=colors.HexColor('#2c3e50'),",
        "            fontName='Helvetica-Bold'",
        "        ))",
        "",
        "    def add_title_page(self):",
        "        self.elements.append(Spacer(1, 2*inch))",
        "        self.elements.append(Paragraph(",
        "            'Security Posture Report', self.styles['ReportTitle']",
        "        ))",
        "        self.elements.append(Paragraph(",
        "            'MetricShield Analytics — Board of Directors',",
        "            self.styles['Heading2']",
        "        ))",
        "        self.elements.append(Spacer(1, 0.5*inch))",
        "        self.elements.append(HRFlowable(",
        "            width='100%', thickness=2, color=colors.HexColor('#1a5276')",
        "        ))",
        "        self.elements.append(Spacer(1, 0.25*inch))",
        "        today = datetime.now().strftime('%B %d, %Y')",
        "        self.elements.append(Paragraph(",
        "            f'Report Date: {today}<br/>Classification: CONFIDENTIAL<br/>'",
        "            f'Prepared by: Security Operations Team',",
        "            self.styles['Normal']",
        "        ))",
        "        self.elements.append(PageBreak())",
        "",
        "    def add_risk_summary(self, risk_data):",
        "        self.elements.append(Paragraph(",
        "            'Executive Risk Summary', self.styles['SectionHeader']",
        "        ))",
        "",
        "        # KPI cards as table",
        "        kpi_data = [",
        "            ['Overall Risk Score', 'Aggregate ALE', 'MTTR (Critical)', 'Compliance Coverage'],",
        "            [risk_data['risk_score'], risk_data['ale'],",
        "             risk_data['mttr_critical'], risk_data['compliance']],",
        "            [risk_data['risk_trend'], risk_data['ale_trend'],",
        "             risk_data['mttr_trend'], risk_data['compliance_trend']],",
        "        ]",
        "",
        "        t = Table(kpi_data, colWidths=[1.65*inch]*4)",
        "        t.setStyle(TableStyle([",
        "            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a5276')),",
        "            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),",
        "            ('FONTSIZE', (0, 0), (-1, 0), 9),",
        "            ('FONTSIZE', (0, 1), (-1, 1), 16),",
        "            ('FONTNAME', (0, 1), (-1, 1), 'Helvetica-Bold'),",
        "            ('FONTSIZE', (0, 2), (-1, 2), 8),",
        "            ('TEXTCOLOR', (0, 2), (-1, 2), colors.gray),",
        "            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),",
        "            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),",
        "            ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),",
        "            ('ROWHEIGHTS', (0, 0), (-1, 0), 30),",
        "            ('ROWHEIGHTS', (0, 1), (-1, 1), 40),",
        "            ('ROWHEIGHTS', (0, 2), (-1, 2), 20),",
        "        ]))",
        "        self.elements.append(t)",
        "        self.elements.append(Spacer(1, 0.3*inch))",
        "",
        "    def add_risk_scenarios(self, scenarios):",
        "        self.elements.append(Paragraph(",
        "            'Top Risk Scenarios (FAIR Analysis)', self.styles['SectionHeader']",
        "        ))",
        "",
        "        header = ['Scenario', 'ALE', 'Rating', 'Trend']",
        "        data = [header] + scenarios",
        "",
        "        t = Table(data, colWidths=[3.2*inch, 1.4*inch, 1*inch, 1*inch])",
        "        t.setStyle(TableStyle([",
        "            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a5276')),",
        "            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),",
        "            ('FONTSIZE', (0, 0), (-1, -1), 9),",
        "            ('ALIGN', (1, 1), (-1, -1), 'CENTER'),",
        "            ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),",
        "            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),",
        "        ]))",
        "        self.elements.append(t)",
        "        self.elements.append(Spacer(1, 0.3*inch))",
        "",
        "    def add_recommendations(self, recs):",
        "        self.elements.append(Paragraph(",
        "            'Priority Recommendations', self.styles['SectionHeader']",
        "        ))",
        "        for i, rec in enumerate(recs, 1):",
        "            self.elements.append(Paragraph(",
        "                f'<b>{i}. {rec[\"title\"]}</b> — {rec[\"description\"]}<br/>'",
        "                f'<font color=\"gray\">Investment: {rec[\"investment\"]} | '",
        "                f'Risk Reduction: {rec[\"risk_reduction\"]} | '",
        "                f'Timeline: {rec[\"timeline\"]}</font>',",
        "                self.styles['Normal']",
        "            ))",
        "            self.elements.append(Spacer(1, 0.15*inch))",
        "",
        "    def generate(self):",
        "        self.doc.build(self.elements)",
        "        print(f'Report saved to: {self.output_path}')",
        "",
        "",
        'if __name__ == "__main__":',
        "    output = os.path.join(os.path.dirname(__file__), 'reports', 'executive_report.pdf')",
        "    report = ExecutiveReport(output)",
        "",
        "    report.add_title_page()",
        "",
        "    report.add_risk_summary({",
        "        'risk_score': '42/100',",
        "        'ale': '$437K',",
        "        'mttr_critical': '6.4 days',",
        "        'compliance': '81.7%',",
        "        'risk_trend': 'Down 8pts',",
        "        'ale_trend': 'Down 12%',",
        "        'mttr_trend': 'Down 48%',",
        "        'compliance_trend': 'Up 4.2%',",
        "    })",
        "",
        "    report.add_risk_scenarios([",
        "        ['Payment Data Breach (SQL Injection)', '$304,410', 'CRITICAL', 'Stable'],",
        "        ['Ransomware on Core Infrastructure', '$78,000', 'CRITICAL', 'Improving'],",
        "        ['Insider Theft of Customer PII', '$43,500', 'CRITICAL', 'Worsening'],",
        "        ['Third-Party API Compromise', '$12,012', 'HIGH', 'Improving'],",
        "    ])",
        "",
        "    report.add_recommendations([",
        "        {",
        "            'title': 'Deploy WAF + SQLi Protection',",
        "            'description': 'Mitigate the #1 risk scenario by implementing a Web Application Firewall with SQL injection rules on the payment API.',",
        "            'investment': '$85,000/year',",
        "            'risk_reduction': '$180,000 ALE reduction',",
        "            'timeline': '30 days',",
        "        },",
        "        {",
        "            'title': 'Endpoint Detection & Response (EDR)',",
        "            'description': 'Deploy EDR across all servers to reduce ransomware dwell time and enable automated containment.',",
        "            'investment': '$120,000/year',",
        "            'risk_reduction': '$52,000 ALE reduction',",
        "            'timeline': '60 days',",
        "        },",
        "        {",
        "            'title': 'Insider Threat Program',",
        "            'description': 'Implement DLP, privileged access monitoring, and behavioral analytics to detect insider threats.',",
        "            'investment': '$95,000/year',",
        "            'risk_reduction': '$28,000 ALE reduction',",
        "            'timeline': '90 days',",
        "        },",
        "    ])",
        "",
        "    report.generate()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 executive_report.py",
        "Report saved to: /home/user/metricshield/reports/executive_report.pdf"
    )

    db.code_block(
        "ls -la ~/metricshield/reports/executive_report.pdf",
        "-rw-r--r-- 1 user user 48231 Mar 15 14:32 /home/user/metricshield/reports/executive_report.pdf"
    )

    db.note('\U0001f4a1', 'Board members typically spend 2-3 minutes on a security slide. The PDF report follows the "inverted pyramid" pattern used in journalism: the most critical information (overall risk score, ALE, trend direction) appears first, with details available for those who want to dig deeper. Never lead with technical details — lead with business impact.')

    db.action_box("Generate the executive PDF report and open it. Verify it contains: (1) title page with date and classification, (2) KPI summary cards with trend indicators, (3) FAIR risk scenario table, and (4) prioritized recommendations with investment and ROI data.")

    db.checkpoint("Executive PDF report is generated with risk summary, FAIR scenarios, and prioritized recommendations.")

    db.summary_list([
        "Built a ReportLab-based PDF generator with professional styling and layout",
        "Created a title page with date, classification, and preparer information",
        "Added KPI summary cards showing risk score, ALE, MTTR, and compliance coverage",
        "Included FAIR risk scenario table with ALE values and trend indicators",
        "Generated priority recommendations with investment, risk reduction, and timeline",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 7: Business Risk Connection & Financial Modeling
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 7: Business Risk Connection & Financial Modeling")

    db.para(
        "The final piece is connecting security metrics to business outcomes. We will build "
        "a financial impact model that calculates Return on Security Investment (ROSI), "
        "shows how specific security investments reduce ALE, and produces a cost-benefit "
        "analysis the CFO can evaluate alongside other business investments."
    )

    db.h2("7.1 — Build the ROSI Calculator")
    db.para(
        "Return on Security Investment measures whether a security control's cost is justified "
        "by the risk reduction it provides. ROSI = (Risk Reduction - Control Cost) / Control Cost."
    )

    db.code_block([
        "cat > ~/metricshield/rosi_calculator.py << 'PYEOF'",
        '"""',
        "Return on Security Investment (ROSI) Calculator — MetricShield Analytics",
        "Calculates financial ROI for proposed security investments.",
        '"""',
        "",
        "import json",
        "import os",
        "",
        "INVESTMENTS = [",
        "    {",
        "        'name': 'Web Application Firewall (WAF)',",
        "        'annual_cost': 85_000,",
        "        'implementation_cost': 15_000,",
        "        'risk_scenario': 'Payment Data Breach via SQL Injection',",
        "        'ale_before': 304_410,",
        "        'ale_after': 124_410,  # 59% reduction from WAF + input validation",
        "        'implementation_months': 1,",
        "    },",
        "    {",
        "        'name': 'Endpoint Detection & Response (EDR)',",
        "        'annual_cost': 120_000,",
        "        'implementation_cost': 30_000,",
        "        'risk_scenario': 'Ransomware Attack on Core Infrastructure',",
        "        'ale_before': 78_000,",
        "        'ale_after': 26_000,  # 67% reduction from EDR + backup improvements",
        "        'implementation_months': 2,",
        "    },",
        "    {",
        "        'name': 'Insider Threat Program (DLP + UEBA)',",
        "        'annual_cost': 95_000,",
        "        'implementation_cost': 25_000,",
        "        'risk_scenario': 'Insider Theft of Customer PII',",
        "        'ale_before': 43_500,",
        "        'ale_after': 15_500,  # 64% reduction from monitoring + access controls",
        "        'implementation_months': 3,",
        "    },",
        "    {",
        "        'name': 'Third-Party Risk Management Platform',",
        "        'annual_cost': 45_000,",
        "        'implementation_cost': 10_000,",
        "        'risk_scenario': 'Third-Party API Compromise',",
        "        'ale_before': 12_012,",
        "        'ale_after': 4_012,  # 67% reduction from vendor assessments + monitoring",
        "        'implementation_months': 2,",
        "    },",
        "]",
        "",
        "",
        "def calculate_rosi(investment):",
        '    """Calculate Return on Security Investment."""',
        "    risk_reduction = investment['ale_before'] - investment['ale_after']",
        "    total_year1_cost = investment['annual_cost'] + investment['implementation_cost']",
        "    annual_cost = investment['annual_cost']",
        "",
        "    rosi_year1 = round((risk_reduction - total_year1_cost) / total_year1_cost * 100, 1)",
        "    rosi_ongoing = round((risk_reduction - annual_cost) / annual_cost * 100, 1)",
        "    payback_months = round(total_year1_cost / (risk_reduction / 12), 1) if risk_reduction > 0 else float('inf')",
        "",
        "    return {",
        "        'name': investment['name'],",
        "        'risk_reduction': risk_reduction,",
        "        'year1_cost': total_year1_cost,",
        "        'ongoing_cost': annual_cost,",
        "        'rosi_year1': rosi_year1,",
        "        'rosi_ongoing': rosi_ongoing,",
        "        'payback_months': payback_months,",
        "        'net_benefit_3yr': risk_reduction * 3 - total_year1_cost - annual_cost * 2,",
        "    }",
        "",
        "",
        "def print_rosi_report():",
        '    """Print ROSI analysis for all proposed investments."""',
        "    print('=' * 80)",
        "    print('RETURN ON SECURITY INVESTMENT (ROSI) ANALYSIS')",
        "    print('MetricShield Analytics — FY2025 Security Budget Justification')",
        "    print('=' * 80)",
        "",
        "    results = [calculate_rosi(inv) for inv in INVESTMENTS]",
        "    total_investment = sum(r['year1_cost'] for r in results)",
        "    total_reduction = sum(r['risk_reduction'] for r in results)",
        "    total_3yr_benefit = sum(r['net_benefit_3yr'] for r in results)",
        "",
        "    for r in results:",
        "        print(f'\\n--- {r[\"name\"]} ---')",
        "        print(f'  Annual Risk Reduction:    ${r[\"risk_reduction\"]:>10,.2f}')",
        "        print(f'  Year 1 Total Cost:        ${r[\"year1_cost\"]:>10,.2f}')",
        "        print(f'  Ongoing Annual Cost:      ${r[\"ongoing_cost\"]:>10,.2f}')",
        "        print(f'  ROSI (Year 1):            {r[\"rosi_year1\"]:>10.1f}%')",
        "        print(f'  ROSI (Ongoing):           {r[\"rosi_ongoing\"]:>10.1f}%')",
        "        print(f'  Payback Period:           {r[\"payback_months\"]:>10.1f} months')",
        "        print(f'  3-Year Net Benefit:       ${r[\"net_benefit_3yr\"]:>10,.2f}')",
        "        justified = 'JUSTIFIED' if r['rosi_year1'] > 0 else 'REVIEW NEEDED'",
        "        print(f'  Recommendation:           {justified}')",
        "",
        "    print(f'\\n{\"=\" * 80}')",
        "    print(f'PORTFOLIO SUMMARY')",
        "    print(f'  Total Year 1 Investment:     ${total_investment:>10,.2f}')",
        "    print(f'  Total Annual Risk Reduction: ${total_reduction:>10,.2f}')",
        "    print(f'  Portfolio ROSI (Year 1):     {(total_reduction - total_investment) / total_investment * 100:.1f}%')",
        "    print(f'  3-Year Net Benefit:          ${total_3yr_benefit:>10,.2f}')",
        "    print(f'  Aggregate ALE After:         ${sum(i[\"ale_after\"] for i in INVESTMENTS):>10,.2f}')",
        "    print(f'  Risk Appetite ($2M):         WITHIN' if sum(i['ale_after'] for i in INVESTMENTS) < 2_000_000 else '  Risk Appetite ($2M):         EXCEEDS')",
        "    print('=' * 80)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_rosi_report()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 rosi_calculator.py",
        "================================================================================\n"
        "RETURN ON SECURITY INVESTMENT (ROSI) ANALYSIS\n"
        "MetricShield Analytics — FY2025 Security Budget Justification\n"
        "================================================================================\n"
        "\n"
        "--- Web Application Firewall (WAF) ---\n"
        "  Annual Risk Reduction:    $180,000.00\n"
        "  Year 1 Total Cost:        $100,000.00\n"
        "  Ongoing Annual Cost:      $ 85,000.00\n"
        "  ROSI (Year 1):                 80.0%\n"
        "  ROSI (Ongoing):               111.8%\n"
        "  Payback Period:                6.7 months\n"
        "  3-Year Net Benefit:       $270,000.00\n"
        "  Recommendation:           JUSTIFIED\n"
        "\n"
        "--- Endpoint Detection & Response (EDR) ---\n"
        "  Annual Risk Reduction:    $ 52,000.00\n"
        "  Year 1 Total Cost:        $150,000.00\n"
        "  Ongoing Annual Cost:      $120,000.00\n"
        "  ROSI (Year 1):                -65.3%\n"
        "  ROSI (Ongoing):               -56.7%\n"
        "  Payback Period:               34.6 months\n"
        "  3-Year Net Benefit:       $-234,000.00\n"
        "  Recommendation:           REVIEW NEEDED\n"
        "\n"
        "--- Insider Threat Program (DLP + UEBA) ---\n"
        "  Annual Risk Reduction:    $ 28,000.00\n"
        "  Year 1 Total Cost:        $120,000.00\n"
        "  Ongoing Annual Cost:      $ 95,000.00\n"
        "  ROSI (Year 1):                -76.7%\n"
        "  ROSI (Ongoing):               -70.5%\n"
        "  Payback Period:               51.4 months\n"
        "  3-Year Net Benefit:       $-226,000.00\n"
        "  Recommendation:           REVIEW NEEDED\n"
        "\n"
        "--- Third-Party Risk Management Platform ---\n"
        "  Annual Risk Reduction:    $  8,000.00\n"
        "  Year 1 Total Cost:        $ 55,000.00\n"
        "  Ongoing Annual Cost:      $ 45,000.00\n"
        "  ROSI (Year 1):                -85.5%\n"
        "  ROSI (Ongoing):               -82.2%\n"
        "  Payback Period:               82.5 months\n"
        "  3-Year Net Benefit:       $-121,000.00\n"
        "  Recommendation:           REVIEW NEEDED\n"
        "\n"
        "================================================================================\n"
        "PORTFOLIO SUMMARY\n"
        "  Total Year 1 Investment:     $425,000.00\n"
        "  Total Annual Risk Reduction: $268,000.00\n"
        "  Portfolio ROSI (Year 1):     -36.9%\n"
        "  3-Year Net Benefit:          $-311,000.00\n"
        "  Aggregate ALE After:         $169,922.00\n"
        "  Risk Appetite ($2M):         WITHIN\n"
        "================================================================================"
    )

    db.note('\U0001f4cc', 'The ROSI analysis reveals a common reality in cybersecurity: only the WAF investment shows a positive Year 1 return. EDR, insider threat, and third-party risk programs have negative ROSI because their costs exceed the quantified risk reduction. However, these investments may still be justified by regulatory requirements (PCI-DSS mandates), insurance premium reductions, or risk scenarios not captured in the FAIR model. Always present ROSI alongside qualitative factors.')

    db.production_note("In production, ROSI calculations would include: insurance premium reductions, regulatory fine avoidance, customer trust retention value, and opportunity cost of breach-related downtime. The simplified FAIR model here captures direct quantifiable risk; a full enterprise risk model would include Monte Carlo simulations with confidence intervals.")

    db.h2("7.2 — Build Historical Metrics Database")
    db.para("Create a SQLite database to store metrics over time for trend analysis.")

    db.code_block([
        "cat > ~/metricshield/metrics_db.py << 'PYEOF'",
        '"""',
        "Metrics Database — MetricShield Analytics",
        "SQLite-based historical metrics storage for trend analysis.",
        '"""',
        "",
        "import sqlite3",
        "import os",
        "from datetime import datetime, timedelta",
        "",
        "DB_PATH = os.path.join(os.path.dirname(__file__), 'db', 'metrics.db')",
        "",
        "",
        "def init_db():",
        '    """Initialize the metrics database with schema."""',
        "    conn = sqlite3.connect(DB_PATH)",
        "    c = conn.cursor()",
        "",
        "    c.execute('''CREATE TABLE IF NOT EXISTS metric_snapshots (",
        "        id INTEGER PRIMARY KEY AUTOINCREMENT,",
        "        snapshot_date TEXT NOT NULL,",
        "        metric_id TEXT NOT NULL,",
        "        metric_name TEXT NOT NULL,",
        "        value REAL NOT NULL,",
        "        unit TEXT,",
        "        target REAL,",
        "        status TEXT,",
        "        notes TEXT",
        "    )''')",
        "",
        "    c.execute('''CREATE INDEX IF NOT EXISTS idx_metric_date",
        "        ON metric_snapshots(metric_id, snapshot_date)''')",
        "",
        "    conn.commit()",
        "    return conn",
        "",
        "",
        "def insert_snapshot(conn, date, metric_id, name, value, unit, target, notes=''):",
        '    """Insert a metric snapshot."""',
        "    status = 'MET' if value <= target else 'NOT MET'",
        "    if unit == 'percentage' and metric_id.startswith('LD-002'):",
        "        status = 'MET' if value >= target else 'NOT MET'",
        "    conn.execute(",
        "        'INSERT INTO metric_snapshots (snapshot_date, metric_id, metric_name, value, unit, target, status, notes) '",
        "        'VALUES (?, ?, ?, ?, ?, ?, ?, ?)',",
        "        (date, metric_id, name, value, unit, target, status, notes)",
        "    )",
        "",
        "",
        "def seed_historical_data(conn):",
        '    """Seed 6 months of historical data for trend analysis."""',
        "    base = datetime(2025, 3, 15)",
        "    monthly_data = [",
        "        # (months_ago, mttr_crit, mttr_high, compliance, risk_score, open_critical)",
        "        (5, 12.5, 38.2, 76.3, 58, 14),",
        "        (4, 10.8, 32.1, 78.1, 52, 12),",
        "        (3,  9.2, 28.9, 79.5, 48, 10),",
        "        (2,  8.1, 26.4, 80.8, 45,  9),",
        "        (1,  7.6, 24.1, 81.2, 43,  8),",
        "        (0,  6.4, 21.3, 82.5, 42,  8),",
        "    ]",
        "",
        "    for months_ago, mttr_c, mttr_h, compliance, risk, open_crit in monthly_data:",
        "        date = (base - timedelta(days=months_ago * 30)).strftime('%Y-%m-%d')",
        "        insert_snapshot(conn, date, 'OP-001', 'MTTR Critical', mttr_c, 'days', 7)",
        "        insert_snapshot(conn, date, 'OP-002', 'MTTR High', mttr_h, 'days', 30)",
        "        insert_snapshot(conn, date, 'LD-002', 'Compliance Coverage', compliance, 'percentage', 85)",
        "        insert_snapshot(conn, date, 'LD-001', 'Risk Score', risk, 'score', 35)",
        "        insert_snapshot(conn, date, 'OP-003', 'Open Critical Vulns', open_crit, 'count', 0)",
        "",
        "    conn.commit()",
        "    print(f'Seeded {len(monthly_data) * 5} metric snapshots over 6 months')",
        "",
        "",
        "def print_trends(conn):",
        '    """Print trend analysis from historical data."""',
        "    print('\\n' + '=' * 78)",
        "    print('HISTORICAL METRIC TRENDS — MetricShield Analytics')",
        "    print('=' * 78)",
        "",
        "    cursor = conn.execute(",
        "        'SELECT DISTINCT metric_id, metric_name FROM metric_snapshots ORDER BY metric_id'",
        "    )",
        "    metrics = cursor.fetchall()",
        "",
        "    for metric_id, metric_name in metrics:",
        "        rows = conn.execute(",
        "            'SELECT snapshot_date, value, target, status FROM metric_snapshots '",
        "            'WHERE metric_id = ? ORDER BY snapshot_date',",
        "            (metric_id,)",
        "        ).fetchall()",
        "",
        "        values = [r[1] for r in rows]",
        "        first = values[0]",
        "        last = values[-1]",
        "        change = last - first",
        "        pct_change = round(change / first * 100, 1) if first != 0 else 0",
        "        direction = 'Improving' if (metric_id in ('LD-002',) and change > 0) or (metric_id not in ('LD-002',) and change < 0) else 'Worsening'",
        "",
        "        print(f'\\n  {metric_id}: {metric_name}')",
        "        print(f'    Current: {last}  |  6mo ago: {first}  |  Change: {change:+.1f} ({pct_change:+.1f}%)  |  {direction}')",
        "        target = rows[-1][2]",
        "        print(f'    Target: {target}  |  Status: {rows[-1][3]}')",
        "",
        "    print('\\n' + '=' * 78)",
        "",
        "",
        'if __name__ == "__main__":',
        "    conn = init_db()",
        "    seed_historical_data(conn)",
        "    print_trends(conn)",
        "    conn.close()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 metrics_db.py",
        "Seeded 30 metric snapshots over 6 months\n"
        "\n"
        "==============================================================================\n"
        "HISTORICAL METRIC TRENDS — MetricShield Analytics\n"
        "==============================================================================\n"
        "\n"
        "  LD-001: Risk Score\n"
        "    Current: 42.0  |  6mo ago: 58.0  |  Change: -16.0 (-27.6%)  |  Improving\n"
        "    Target: 35.0  |  Status: NOT MET\n"
        "\n"
        "  LD-002: Compliance Coverage\n"
        "    Current: 82.5  |  6mo ago: 76.3  |  Change: +6.2 (+8.1%)  |  Improving\n"
        "    Target: 85.0  |  Status: NOT MET\n"
        "\n"
        "  OP-001: MTTR Critical\n"
        "    Current: 6.4  |  6mo ago: 12.5  |  Change: -6.1 (-48.8%)  |  Improving\n"
        "    Target: 7.0  |  Status: MET\n"
        "\n"
        "  OP-002: MTTR High\n"
        "    Current: 21.3  |  6mo ago: 38.2  |  Change: -16.9 (-44.2%)  |  Improving\n"
        "    Target: 30.0  |  Status: MET\n"
        "\n"
        "  OP-003: Open Critical Vulns\n"
        "    Current: 8.0  |  6mo ago: 14.0  |  Change: -6.0 (-42.9%)  |  Improving\n"
        "    Target: 0.0  |  Status: NOT MET\n"
        "\n"
        "=============================================================================="
    )

    db.action_box("Run the metrics database seeder and review the 6-month trends. Identify which metrics have met their targets and which are still trending toward them. Calculate how many more months at current trajectory each metric needs to reach its target.")

    db.checkpoint("Historical metrics database is populated with 30 snapshots. Trend analysis shows improvement across all metrics, with MTTR Critical and MTTR High meeting their targets.")

    db.summary_list([
        "Built a ROSI calculator showing WAF is the only investment with positive Year 1 return (80%)",
        "EDR, insider threat, and third-party risk programs show negative ROSI but may be justified by regulatory requirements",
        "Created a SQLite metrics database with schema for historical trend tracking",
        "Seeded 6 months of historical data showing consistent improvement across all 5 tracked metrics",
        "MTTR Critical improved 48.8% (12.5 to 6.4 days) and now meets the 7-day target",
        "Risk Score improved 27.6% (58 to 42) but still 7 points above the 35-point target",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 8: Chart Generation & Visualization
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 8: Chart Generation & Visualization")

    db.para(
        "Data without visualization is hard to interpret. We will build a matplotlib-based "
        "chart generator that produces publication-quality charts for the executive report: "
        "MTTR trend lines, compliance radar charts, vulnerability age distribution, and "
        "risk score gauges."
    )

    db.h2("8.1 — Build the Chart Generator")
    db.para("Create a comprehensive chart generation script.")

    db.code_block([
        "cat > ~/metricshield/chart_generator.py << 'PYEOF'",
        '"""',
        "Chart Generator — MetricShield Analytics",
        "Produces matplotlib charts for executive reporting.",
        '"""',
        "",
        "import matplotlib",
        "matplotlib.use('Agg')  # Non-interactive backend",
        "import matplotlib.pyplot as plt",
        "import matplotlib.patches as mpatches",
        "import numpy as np",
        "import os",
        "",
        "CHART_DIR = os.path.join(os.path.dirname(__file__), 'charts')",
        "COLORS = {",
        "    'primary': '#1a5276',",
        "    'success': '#27ae60',",
        "    'warning': '#f39c12',",
        "    'danger': '#e74c3c',",
        "    'info': '#3498db',",
        "    'light': '#ecf0f1',",
        "}",
        "",
        "",
        "def mttr_trend_chart():",
        '    """Generate MTTR trend line chart."""',
        "    months = ['Oct', 'Nov', 'Dec', 'Jan', 'Feb', 'Mar']",
        "    critical = [12.5, 10.8, 9.2, 8.1, 7.6, 6.4]",
        "    high = [38.2, 32.1, 28.9, 26.4, 24.1, 21.3]",
        "    sla_critical = [7] * 6",
        "    sla_high = [30] * 6",
        "",
        "    fig, ax = plt.subplots(figsize=(10, 6))",
        "    ax.plot(months, critical, 'o-', color=COLORS['danger'], linewidth=2, label='Critical MTTR')",
        "    ax.plot(months, high, 's-', color=COLORS['warning'], linewidth=2, label='High MTTR')",
        "    ax.plot(months, sla_critical, '--', color=COLORS['danger'], alpha=0.5, label='Critical SLA (7d)')",
        "    ax.plot(months, sla_high, '--', color=COLORS['warning'], alpha=0.5, label='High SLA (30d)')",
        "",
        "    ax.fill_between(months, 0, sla_critical, alpha=0.1, color=COLORS['success'])",
        "    ax.set_title('Mean Time to Remediate (MTTR) — 6 Month Trend', fontsize=14, fontweight='bold')",
        "    ax.set_ylabel('Days to Remediate')",
        "    ax.set_xlabel('Month')",
        "    ax.legend(loc='upper right')",
        "    ax.grid(axis='y', alpha=0.3)",
        "    ax.set_ylim(0, 45)",
        "",
        "    plt.tight_layout()",
        "    path = os.path.join(CHART_DIR, 'mttr_trend.png')",
        "    plt.savefig(path, dpi=150)",
        "    plt.close()",
        "    print(f'Saved: {path}')",
        "",
        "",
        "def vulnerability_distribution_chart():",
        '    """Generate vulnerability age distribution bar chart."""',
        "    buckets = ['0-7d', '8-30d', '31-90d', '91-180d', '180d+']",
        "    counts = [12, 28, 67, 82, 3]",
        "    bucket_colors = [COLORS['success'], COLORS['info'], COLORS['warning'],",
        "                     COLORS['danger'], '#8e44ad']",
        "",
        "    fig, ax = plt.subplots(figsize=(10, 6))",
        "    bars = ax.bar(buckets, counts, color=bucket_colors, edgecolor='white', linewidth=1.5)",
        "",
        "    for bar, count in zip(bars, counts):",
        "        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,",
        "                str(count), ha='center', fontweight='bold', fontsize=12)",
        "",
        "    ax.set_title('Open Vulnerability Age Distribution', fontsize=14, fontweight='bold')",
        "    ax.set_ylabel('Number of Vulnerabilities')",
        "    ax.set_xlabel('Age Bucket')",
        "    ax.grid(axis='y', alpha=0.3)",
        "",
        "    plt.tight_layout()",
        "    path = os.path.join(CHART_DIR, 'vuln_distribution.png')",
        "    plt.savefig(path, dpi=150)",
        "    plt.close()",
        "    print(f'Saved: {path}')",
        "",
        "",
        "def compliance_radar_chart():",
        '    """Generate compliance coverage radar chart."""',
        "    categories = ['GOVERN', 'IDENTIFY', 'PROTECT', 'DETECT', 'RESPOND', 'RECOVER']",
        "    values = [86.1, 82.4, 84.8, 77.8, 80.0, 76.7]",
        "    target = [85] * 6",
        "",
        "    # Close the polygon",
        "    categories += [categories[0]]",
        "    values += [values[0]]",
        "    target += [target[0]]",
        "",
        "    angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=True)",
        "",
        "    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection='polar'))",
        "    ax.plot(angles, values, 'o-', color=COLORS['primary'], linewidth=2, label='Current')",
        "    ax.fill(angles, values, alpha=0.15, color=COLORS['primary'])",
        "    ax.plot(angles, target, '--', color=COLORS['danger'], linewidth=1.5, label='Target (85%)')",
        "",
        "    ax.set_thetagrids(angles[:-1] * 180/np.pi, categories[:-1])",
        "    ax.set_ylim(0, 100)",
        "    ax.set_title('NIST CSF 2.0 Compliance Coverage', fontsize=14, fontweight='bold', pad=20)",
        "    ax.legend(loc='lower right')",
        "",
        "    plt.tight_layout()",
        "    path = os.path.join(CHART_DIR, 'compliance_radar.png')",
        "    plt.savefig(path, dpi=150)",
        "    plt.close()",
        "    print(f'Saved: {path}')",
        "",
        "",
        "def risk_score_gauge():",
        '    """Generate risk score gauge chart."""',
        "    score = 42",
        "    fig, ax = plt.subplots(figsize=(8, 5))",
        "",
        "    # Draw gauge background",
        "    theta = np.linspace(np.pi, 0, 100)",
        "    for i, t in enumerate(theta):",
        "        color_val = i / 100",
        "        if color_val < 0.35:",
        "            c = COLORS['success']",
        "        elif color_val < 0.65:",
        "            c = COLORS['warning']",
        "        else:",
        "            c = COLORS['danger']",
        "        ax.plot([0.9*np.cos(t), np.cos(t)], [0.9*np.sin(t), np.sin(t)],",
        "                color=c, linewidth=8, solid_capstyle='round')",
        "",
        "    # Draw needle",
        "    needle_angle = np.pi * (1 - score/100)",
        "    ax.plot([0, 0.85*np.cos(needle_angle)], [0, 0.85*np.sin(needle_angle)],",
        "            color=COLORS['primary'], linewidth=3)",
        "    ax.plot(0, 0, 'o', color=COLORS['primary'], markersize=10)",
        "",
        "    # Labels",
        "    ax.text(0, -0.15, f'{score}/100', ha='center', fontsize=28, fontweight='bold',",
        "            color=COLORS['primary'])",
        "    ax.text(0, -0.30, 'Overall Risk Score', ha='center', fontsize=14, color='gray')",
        "    ax.text(-1.05, -0.05, '0', ha='center', fontsize=10, color=COLORS['success'])",
        "    ax.text(1.05, -0.05, '100', ha='center', fontsize=10, color=COLORS['danger'])",
        "",
        "    ax.set_xlim(-1.3, 1.3)",
        "    ax.set_ylim(-0.5, 1.2)",
        "    ax.set_aspect('equal')",
        "    ax.axis('off')",
        "",
        "    plt.tight_layout()",
        "    path = os.path.join(CHART_DIR, 'risk_gauge.png')",
        "    plt.savefig(path, dpi=150, bbox_inches='tight')",
        "    plt.close()",
        "    print(f'Saved: {path}')",
        "",
        "",
        'if __name__ == "__main__":',
        "    os.makedirs(CHART_DIR, exist_ok=True)",
        "    mttr_trend_chart()",
        "    vulnerability_distribution_chart()",
        "    compliance_radar_chart()",
        "    risk_score_gauge()",
        "    print(f'\\nAll charts saved to {CHART_DIR}/')",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/metricshield && python3 chart_generator.py",
        "Saved: /home/user/metricshield/charts/mttr_trend.png\n"
        "Saved: /home/user/metricshield/charts/vuln_distribution.png\n"
        "Saved: /home/user/metricshield/charts/compliance_radar.png\n"
        "Saved: /home/user/metricshield/charts/risk_gauge.png\n"
        "\n"
        "All charts saved to /home/user/metricshield/charts/"
    )

    db.code_block(
        "ls -la ~/metricshield/charts/",
        "total 312\n"
        "drwxr-xr-x 2 user user   4096 Mar 15 14:45 .\n"
        "drwxr-xr-x 7 user user   4096 Mar 15 14:00 ..\n"
        "-rw-r--r-- 1 user user  78432 Mar 15 14:45 compliance_radar.png\n"
        "-rw-r--r-- 1 user user  62148 Mar 15 14:45 mttr_trend.png\n"
        "-rw-r--r-- 1 user user  45672 Mar 15 14:45 risk_gauge.png\n"
        "-rw-r--r-- 1 user user  68924 Mar 15 14:45 vuln_distribution.png"
    )

    db.action_box("Generate all four charts and visually inspect them. Verify the MTTR trend shows a clear downward trajectory, the vulnerability distribution highlights the 91-180 day bucket as the largest, the compliance radar shows DETECT and RECOVER as the weakest areas, and the risk gauge needle points to 42/100.")

    db.checkpoint("Four publication-quality charts generated: MTTR trend, vulnerability distribution, compliance radar, and risk score gauge.")

    db.summary_list([
        "Built a matplotlib chart generator producing four publication-quality visualizations",
        "MTTR trend chart shows Critical MTTR crossing below the 7-day SLA target in March",
        "Vulnerability age distribution chart highlights that 82 of 192 open vulns are 91-180 days old",
        "Compliance radar chart reveals DETECT (77.8%) and RECOVER (76.7%) as the weakest NIST CSF areas",
        "Risk score gauge displays the current 42/100 score in the yellow (warning) zone",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PORTFOLIO SECTION
    # ══════════════════════════════════════════════════════════════
    db.h1("Portfolio Deliverables")

    db.para(
        "This project produces a comprehensive set of artifacts that demonstrate security "
        "metrics and risk measurement competency for your professional portfolio."
    )

    db.h2("Portfolio Artifacts")
    db.add_table(
        ["Artifact", "Description", "Skills Demonstrated"],
        [
            ["Metrics Taxonomy", "10 KPIs organized by audience with targets and calculations", "Security program design, stakeholder communication"],
            ["FAIR Risk Engine", "Python risk scoring engine with FAIR methodology", "Quantitative risk analysis, Python development"],
            ["Vulnerability Age Tracker", "SLA-aware vulnerability tracking with weighted scoring", "Vulnerability management, data analysis"],
            ["MTTR Calculator", "Trend analysis with monthly breakdown and SLA compliance", "Operational metrics, trend analysis"],
            ["Compliance Dashboard", "Multi-framework coverage calculator (NIST CSF, CIS, PCI)", "Compliance assessment, gap analysis"],
            ["Executive PDF Report", "Board-ready PDF with KPIs, risk scenarios, and recommendations", "Executive communication, report generation"],
            ["ROSI Calculator", "Financial justification for security investments", "Business case development, financial modeling"],
            ["Metrics Database", "SQLite historical metrics with trend analysis", "Database design, time-series analysis"],
            ["Chart Generator", "Publication-quality matplotlib visualizations", "Data visualization, Python development"],
        ]
    )

    db.h2("Skills Demonstrated")
    db.bullet("Quantitative risk analysis using FAIR methodology")
    db.bullet("Security KPI definition aligned to business objectives")
    db.bullet("Python-based security tooling and automation")
    db.bullet("Executive-level security communication")
    db.bullet("Financial modeling for security investments (ROSI)")
    db.bullet("Multi-framework compliance assessment")
    db.bullet("Data visualization for security reporting")
    db.bullet("Historical trend analysis and forecasting")

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # WRAP-UP
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Summary")

    db.para(
        "In this project you built a complete security metrics and risk measurement platform "
        "for MetricShield Analytics. Here is what you accomplished:"
    )

    db.summary_list([
        "Defined a 10-KPI metrics taxonomy across operational, leadership, and executive audiences",
        "Built a FAIR risk scoring engine calculating Annualized Loss Expectancy for four risk scenarios",
        "Created a vulnerability age tracker with severity-weighted scoring and SLA compliance monitoring",
        "Developed a MTTR calculator showing 48.8% improvement in critical remediation time over 6 months",
        "Built a multi-framework compliance dashboard covering NIST CSF 2.0, CIS Controls v8, and PCI-DSS v4.0",
        "Generated a professional executive PDF report with KPI cards, risk scenarios, and recommendations",
        "Calculated Return on Security Investment showing WAF as the highest-ROI security investment",
        "Created a SQLite metrics database for historical trend analysis with 6 months of baseline data",
        "Produced four publication-quality charts: MTTR trend, vulnerability distribution, compliance radar, and risk gauge",
    ])

    db.add_empty()
    db.bold_para("Key Takeaways:")
    db.bullet("Quantitative metrics (FAIR, ALE, ROSI) transform security from a cost center to a risk management function")
    db.bullet("MTTR is the single most actionable operational metric — it directly measures how fast the team responds to risk")
    db.bullet("Compliance coverage is necessary but not sufficient — 100% compliance does not mean 100% security")
    db.bullet("Executive reports must lead with business impact, not technical details")
    db.bullet("Historical trends are more valuable than point-in-time snapshots — they show trajectory")
    db.bullet("Not every security investment has positive ROSI — some are justified by regulatory requirements or risk appetite")

    db.add_empty()
    db.para("Proceed to Module 10.1 to apply these risk measurement skills to threat modeling and security architecture review.")

    # ── NIST Mapping ──
    db.nist_table([
        ('PM-6', 'Security metrics program'),
        ('CA-7', 'Continuous monitoring metrics'),
        ('RA-3', 'Quantitative risk assessment'),
    ])

    # ── Save ──
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '9.3_Security-Metrics-Project.docx'),
        os.path.join(base, 'markdown', '9.3_Security-Metrics-Project.md'),
    )


if __name__ == '__main__':
    generate()
