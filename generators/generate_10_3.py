"""
Generates Module 10.3 — Security Strategy & Roadmaps
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    # ── Title & Subtitle ──
    db.add_title("Security Strategy & Roadmaps")
    db.para("Module 10.3 — Security Strategy & Roadmap Development | Phase 10: Security Architecture & Strategy")
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Overview")

    db.h2("Scenario")
    db.para(
        "StratShield Corp is a healthcare technology company with 1,200 employees that recently "
        "suffered a ransomware breach. The attack encrypted 40% of production systems, exfiltrated "
        "patient records, and caused 72 hours of downtime costing $3.8M in direct losses and "
        "regulatory exposure. The board has fired the previous CISO and hired you as the new "
        "security leader. Your mandate: assess the current security posture, identify gaps "
        "against NIST CSF, build a risk-based 12-month security roadmap, create a budget "
        "justification that the CFO will approve, define measurable success metrics, and prepare "
        "a board-level presentation that communicates risk in business terms. You have 30 days "
        "to deliver the strategy before the next board meeting."
    )

    db.h2("Our Solution")
    db.para(
        "We will build a comprehensive security strategy following a structured approach: "
        "(1) assess current posture with a NIST CSF gap analysis, (2) prioritize initiatives "
        "using a risk-based framework that separates quick wins from strategic investments, "
        "(3) create a phased 12-month roadmap with dependencies and milestones, (4) build "
        "a detailed budget justification with ROI calculations, (5) define KPIs and success "
        "metrics for each initiative, and (6) create an executive presentation that communicates "
        "risk and strategy at the board level. The deliverables will serve as a template for "
        "any organization building a security program from scratch or recovering from a breach."
    )

    db.h2("About the Project")
    db.bullet("Operating System: Any (strategy and documentation focused with Python tooling)")
    db.bullet("Environment: Local workstation with Python 3.10+")
    db.bullet("Difficulty: Advanced (Strategic)")
    db.bullet("Prerequisites: Module 9.3 (Security Metrics), Module 10.1 (Threat Modeling), Module 10.2 (Zero Trust Architecture)")
    db.bullet("Context: Post-breach recovery, healthcare industry (HIPAA compliance)")

    db.h2("Steps To Be Performed")
    db.numbered("Assess current security posture and document breach lessons learned")
    db.numbered("Conduct a NIST CSF gap analysis across all five functions")
    db.numbered("Prioritize security initiatives using risk-based scoring (quick wins vs strategic)")
    db.numbered("Build a risk-based 12-month security roadmap with dependencies")
    db.numbered("Create a detailed budget justification with ROI and risk reduction projections")
    db.numbered("Define success metrics and KPIs for each roadmap initiative")
    db.numbered("Create an executive board presentation")
    db.numbered("Develop board-level risk communication materials")

    db.h2("Tools & Technologies Used")
    db.add_table(
        ["Tool / Service", "Purpose", "Version / Notes"],
        [
            ["Python 3", "Strategy modeling, gap analysis, report generation", "3.10+"],
            ["NIST CSF 2.0", "Cybersecurity framework for gap analysis", "v2.0 (2024)"],
            ["NIST SP 800-53", "Control catalog for mitigation mapping", "Rev 5"],
            ["HIPAA Security Rule", "Healthcare compliance requirements", "45 CFR 164"],
            ["ReportLab", "PDF executive presentation generation", "4.0+"],
            ["matplotlib", "Chart generation for presentations", "3.8+"],
            ["pandas", "Data analysis for metrics and budgeting", "2.0+"],
            ["FAIR Model", "Risk quantification for budget justification", "Methodology"],
            ["JSON", "Structured strategy and roadmap data", "Standard format"],
        ]
    )

    db.h2("Estimated Time & Cost")
    db.para("Estimated Time: 4 – 5 hours (strategic planning exercise)")
    db.para(
        "Estimated Cost: $0 — This project is a strategic planning exercise using free "
        "open-source Python tools. No cloud resources required."
    )

    db.h2("Architectural Diagram")
    db.add_diagram(
        "┌─────────────────────────────────────────────────────────────────────────┐\n"
        "│          Security Strategy Development Process — StratShield            │\n"
        "├─────────────────────────────────────────────────────────────────────────┤\n"
        "│                                                                         │\n"
        "│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐               │\n"
        "│  │   Breach      │    │   NIST CSF   │    │   Business   │  INPUTS      │\n"
        "│  │   Lessons     │    │   Gap        │    │   Context    │               │\n"
        "│  │   Learned     │    │   Analysis   │    │   & Risk     │               │\n"
        "│  └──────┬───────┘    └──────┬───────┘    └──────┬───────┘               │\n"
        "│         │                   │                    │                        │\n"
        "│         ▼                   ▼                    ▼                        │\n"
        "│  ┌─────────────────────────────────────────────────────┐                 │\n"
        "│  │          Risk-Based Prioritization Engine            │  ANALYSIS      │\n"
        "│  │  • Impact Score  • Effort Score  • Quick Win Flag   │                 │\n"
        "│  │  • Dependency Map  • Compliance Alignment           │                 │\n"
        "│  └──────────────────────┬──────────────────────────────┘                 │\n"
        "│                         │                                                 │\n"
        "│         ┌───────────────┼───────────────┐                                │\n"
        "│         ▼               ▼               ▼                                │\n"
        "│  ┌───────────┐  ┌────────────┐  ┌─────────────┐                         │\n"
        "│  │  12-Month │  │  Budget    │  │  Success    │  OUTPUTS                │\n"
        "│  │  Roadmap  │  │  Justi-    │  │  Metrics    │                         │\n"
        "│  │  (Phased) │  │  fication  │  │  & KPIs     │                         │\n"
        "│  └───────────┘  └────────────┘  └─────────────┘                         │\n"
        "│                         │                                                 │\n"
        "│                         ▼                                                 │\n"
        "│  ┌─────────────────────────────────────────────────────┐                 │\n"
        "│  │         Board-Level Executive Presentation           │  DELIVERABLE   │\n"
        "│  │  Risk Posture | Strategy | Budget | Metrics | Ask    │                │\n"
        "│  └─────────────────────────────────────────────────────┘                 │\n"
        "└─────────────────────────────────────────────────────────────────────────┘"
    )

    db.h2("Final Result")
    db.para(
        "By the end of this project you will have a complete security strategy package: "
        "a post-breach lessons learned document, NIST CSF gap analysis showing current vs "
        "target maturity, a prioritized initiative list with quick wins and strategic investments, "
        "a 12-month phased roadmap with dependencies and milestones, a budget justification "
        "with ROI calculations, measurable KPIs for each initiative, and a board-ready executive "
        "presentation. StratShield's new CISO can walk into the board meeting with confidence."
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 1: Post-Breach Assessment & Lessons Learned
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 1: Post-Breach Assessment & Lessons Learned")

    db.para(
        "Before building the roadmap, we must understand what failed. The ransomware breach "
        "exposed fundamental weaknesses in StratShield's security program. We will document "
        "the breach timeline, root cause analysis, and lessons learned that will directly "
        "inform the strategy."
    )

    db.h2("1.1 — Document the Breach Timeline")
    db.para("Create a structured breach analysis.")

    db.code_block([
        "mkdir -p ~/stratshield/{data,output,reports,charts}",
        "cat > ~/stratshield/data/breach_analysis.json << 'JSONEOF'",
        "{",
        '  "incident_id": "INC-2025-001",',
        '  "incident_type": "Ransomware (LockBit 3.0)",',
        '  "discovery_date": "2025-01-15T02:30:00Z",',
        '  "containment_date": "2025-01-16T18:00:00Z",',
        '  "recovery_date": "2025-01-18T06:00:00Z",',
        '  "total_downtime_hours": 72,',
        '  "timeline": [',
        '    {"date": "2024-12-20", "event": "Phishing email delivered to finance team (malicious Excel macro)"},',
        '    {"date": "2024-12-20", "event": "Employee opens attachment — Cobalt Strike beacon installed"},',
        '    {"date": "2024-12-21", "event": "Attacker enumerates Active Directory via BloodHound"},',
        '    {"date": "2024-12-28", "event": "Lateral movement to domain controller via Pass-the-Hash"},',
        '    {"date": "2025-01-05", "event": "Attacker gains Domain Admin credentials"},',
        '    {"date": "2025-01-10", "event": "Data exfiltration begins — 47GB of patient records to cloud storage"},',
        '    {"date": "2025-01-14", "event": "Attacker disables Windows Defender via GPO"},',
        '    {"date": "2025-01-15", "event": "Ransomware deployed across 40% of systems at 02:30 AM"},',
        '    {"date": "2025-01-15", "event": "SOC alerted by automated backup failure notification"},',
        '    {"date": "2025-01-16", "event": "Containment achieved — affected systems isolated"},',
        '    {"date": "2025-01-18", "event": "Recovery from offline backups — 72 hours total downtime"}',
        "  ],",
        '  "impact": {',
        '    "financial": {',
        '      "downtime_cost": 2100000,',
        '      "incident_response": 450000,',
        '      "legal_regulatory": 800000,',
        '      "reputation_marketing": 350000,',
        '      "ransom_paid": 0,',
        '      "total": 3800000',
        "    },",
        '    "data_exposed": {',
        '      "patient_records": 125000,',
        '      "employee_records": 1200,',
        '      "financial_records": 8500',
        "    },",
        '    "systems_affected": {',
        '      "encrypted": 340,',
        '      "total_systems": 850,',
        '      "percentage": 40',
        "    }",
        "  },",
        '  "root_causes": [',
        '    {"id": "RC-01", "cause": "No email security gateway — malicious attachment not blocked", "control_gap": "SI-8"},',
        '    {"id": "RC-02", "cause": "Macro execution enabled by default in Office", "control_gap": "CM-7"},',
        '    {"id": "RC-03", "cause": "Flat network — no segmentation between workstations and servers", "control_gap": "SC-7"},',
        '    {"id": "RC-04", "cause": "No EDR — Cobalt Strike beacon undetected for 26 days", "control_gap": "SI-4"},',
        '    {"id": "RC-05", "cause": "Excessive Domain Admin privileges (18 members)", "control_gap": "AC-6"},',
        '    {"id": "RC-06", "cause": "No MFA on admin accounts — Pass-the-Hash successful", "control_gap": "IA-2"},',
        '    {"id": "RC-07", "cause": "Backups connected to domain — attacker could have encrypted them", "control_gap": "CP-9"},',
        '    {"id": "RC-08", "cause": "No DLP — 47GB exfiltration undetected", "control_gap": "SC-7"},',
        '    {"id": "RC-09", "cause": "Security alerts ignored — SOC understaffed (1 analyst for 850 systems)", "control_gap": "IR-4"},',
        '    {"id": "RC-10", "cause": "No incident response plan tested — response was ad hoc", "control_gap": "IR-8"}',
        "  ],",
        '  "lessons_learned": [',
        '    "Phishing remains the #1 initial access vector — invest in email security AND user training",',
        '    "26-day dwell time is unacceptable — EDR would have detected Cobalt Strike within hours",',
        '    "Network segmentation would have prevented lateral movement from workstation to DC",',
        '    "MFA on privileged accounts would have blocked the Pass-the-Hash attack",',
        '    "Offline/immutable backups saved the organization — backups connected to domain are at risk",',
        '    "1 SOC analyst for 850 systems is critically understaffed — alerts were ignored for weeks",',
        '    "Incident response must be practiced — tabletop exercises quarterly minimum"',
        "  ]",
        "}",
        "JSONEOF",
    ])

    db.h2("1.2 — Generate Breach Analysis Report")
    db.para("Create a Python script to analyze the breach data and produce a structured report.")

    db.code_block([
        "cat > ~/stratshield/breach_report.py << 'PYEOF'",
        '"""',
        "Breach Analysis Report — StratShield Corp",
        "Analyzes the ransomware incident and extracts strategic insights.",
        '"""',
        "",
        "import json",
        "import os",
        "",
        "",
        "def generate_report():",
        "    data_path = os.path.join(os.path.dirname(__file__), 'data', 'breach_analysis.json')",
        "    with open(data_path) as f:",
        "        breach = json.load(f)",
        "",
        "    print('=' * 80)",
        "    print('POST-BREACH ANALYSIS — StratShield Corp')",
        "    print(f'Incident: {breach[\"incident_id\"]} — {breach[\"incident_type\"]}')",
        "    print('=' * 80)",
        "",
        "    # Timeline",
        "    print('\\nINCIDENT TIMELINE')",
        "    print('-' * 60)",
        "    for entry in breach['timeline']:",
        "        print(f'  {entry[\"date\"]}  {entry[\"event\"]}')",
        "",
        "    # Dwell time calculation",
        "    print(f'\\n  Initial Access: 2024-12-20')",
        "    print(f'  Detection:      2025-01-15')",
        "    print(f'  Dwell Time:     26 days')",
        "    print(f'  Containment:    39.5 hours after detection')",
        "    print(f'  Recovery:       72 hours total downtime')",
        "",
        "    # Financial impact",
        "    impact = breach['impact']['financial']",
        "    print(f'\\nFINANCIAL IMPACT')",
        "    print('-' * 60)",
        "    print(f'  Downtime Cost:            ${impact[\"downtime_cost\"]:>12,}')",
        "    print(f'  Incident Response:        ${impact[\"incident_response\"]:>12,}')",
        "    print(f'  Legal & Regulatory:       ${impact[\"legal_regulatory\"]:>12,}')",
        "    print(f'  Reputation & Marketing:   ${impact[\"reputation_marketing\"]:>12,}')",
        "    print(f'  Ransom Paid:              ${impact[\"ransom_paid\"]:>12,}')",
        "    print(f'  ──────────────────────────────────────')",
        "    print(f'  TOTAL:                    ${impact[\"total\"]:>12,}')",
        "",
        "    # Data exposure",
        "    data = breach['impact']['data_exposed']",
        "    print(f'\\nDATA EXPOSED')",
        "    print(f'  Patient Records:   {data[\"patient_records\"]:>8,}')",
        "    print(f'  Employee Records:  {data[\"employee_records\"]:>8,}')",
        "    print(f'  Financial Records: {data[\"financial_records\"]:>8,}')",
        "    print(f'  HIPAA Notification Required: YES (>500 records)')",
        "",
        "    # Root causes",
        "    print(f'\\nROOT CAUSES ({len(breach[\"root_causes\"])} identified)')",
        "    print('-' * 60)",
        "    for rc in breach['root_causes']:",
        "        print(f'  {rc[\"id\"]}: {rc[\"cause\"]}')",
        "        print(f'         NIST Control Gap: {rc[\"control_gap\"]}')",
        "",
        "    # Lessons learned",
        "    print(f'\\nLESSONS LEARNED')",
        "    print('-' * 60)",
        "    for i, lesson in enumerate(breach['lessons_learned'], 1):",
        "        print(f'  {i}. {lesson}')",
        "",
        "    print('=' * 80)",
        "",
        "",
        'if __name__ == "__main__":',
        "    generate_report()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/stratshield && python3 breach_report.py",
        "================================================================================\n"
        "POST-BREACH ANALYSIS — StratShield Corp\n"
        "Incident: INC-2025-001 — Ransomware (LockBit 3.0)\n"
        "================================================================================\n"
        "\n"
        "INCIDENT TIMELINE\n"
        "------------------------------------------------------------\n"
        "  2024-12-20  Phishing email delivered to finance team (malicious Excel macro)\n"
        "  2024-12-20  Employee opens attachment — Cobalt Strike beacon installed\n"
        "  2024-12-21  Attacker enumerates Active Directory via BloodHound\n"
        "  2024-12-28  Lateral movement to domain controller via Pass-the-Hash\n"
        "  2025-01-05  Attacker gains Domain Admin credentials\n"
        "  2025-01-10  Data exfiltration begins — 47GB of patient records to cloud storage\n"
        "  2025-01-14  Attacker disables Windows Defender via GPO\n"
        "  2025-01-15  Ransomware deployed across 40% of systems at 02:30 AM\n"
        "  2025-01-15  SOC alerted by automated backup failure notification\n"
        "  2025-01-16  Containment achieved — affected systems isolated\n"
        "  2025-01-18  Recovery from offline backups — 72 hours total downtime\n"
        "\n"
        "  Initial Access: 2024-12-20\n"
        "  Detection:      2025-01-15\n"
        "  Dwell Time:     26 days\n"
        "  Containment:    39.5 hours after detection\n"
        "  Recovery:       72 hours total downtime\n"
        "\n"
        "FINANCIAL IMPACT\n"
        "------------------------------------------------------------\n"
        "  Downtime Cost:            $   2,100,000\n"
        "  Incident Response:        $     450,000\n"
        "  Legal & Regulatory:       $     800,000\n"
        "  Reputation & Marketing:   $     350,000\n"
        "  Ransom Paid:              $           0\n"
        "  ──────────────────────────────────────\n"
        "  TOTAL:                    $   3,800,000\n"
        "\n"
        "DATA EXPOSED\n"
        "  Patient Records:    125,000\n"
        "  Employee Records:     1,200\n"
        "  Financial Records:    8,500\n"
        "  HIPAA Notification Required: YES (>500 records)\n"
        "\n"
        "ROOT CAUSES (10 identified)\n"
        "------------------------------------------------------------\n"
        "  RC-01: No email security gateway — malicious attachment not blocked\n"
        "         NIST Control Gap: SI-8\n"
        "  RC-02: Macro execution enabled by default in Office\n"
        "         NIST Control Gap: CM-7\n"
        "  RC-03: Flat network — no segmentation between workstations and servers\n"
        "         NIST Control Gap: SC-7\n"
        "  RC-04: No EDR — Cobalt Strike beacon undetected for 26 days\n"
        "         NIST Control Gap: SI-4\n"
        "  RC-05: Excessive Domain Admin privileges (18 members)\n"
        "         NIST Control Gap: AC-6\n"
        "  RC-06: No MFA on admin accounts — Pass-the-Hash successful\n"
        "         NIST Control Gap: IA-2\n"
        "  RC-07: Backups connected to domain — attacker could have encrypted them\n"
        "         NIST Control Gap: CP-9\n"
        "  RC-08: No DLP — 47GB exfiltration undetected\n"
        "         NIST Control Gap: SC-7\n"
        "  RC-09: Security alerts ignored — SOC understaffed (1 analyst for 850 systems)\n"
        "         NIST Control Gap: IR-4\n"
        "  RC-10: No incident response plan tested — response was ad hoc\n"
        "         NIST Control Gap: IR-8\n"
        "\n"
        "LESSONS LEARNED\n"
        "------------------------------------------------------------\n"
        "  1. Phishing remains the #1 initial access vector — invest in email security AND user training\n"
        "  2. 26-day dwell time is unacceptable — EDR would have detected Cobalt Strike within hours\n"
        "  3. Network segmentation would have prevented lateral movement from workstation to DC\n"
        "  4. MFA on privileged accounts would have blocked the Pass-the-Hash attack\n"
        "  5. Offline/immutable backups saved the organization — backups connected to domain are at risk\n"
        "  6. 1 SOC analyst for 850 systems is critically understaffed — alerts were ignored for weeks\n"
        "  7. Incident response must be practiced — tabletop exercises quarterly minimum\n"
        "================================================================================"
    )

    db.incident_ref("StratShield's 26-day dwell time is close to the 2024 industry median of 21 days (Mandiant M-Trends). The fastest-recovering organizations have dwell times under 7 days, driven by EDR + 24/7 SOC coverage. Every additional day of dwell time exponentially increases attacker impact.")

    db.checkpoint("Breach analysis complete with timeline, $3.8M financial impact, 10 root causes mapped to NIST controls, and 7 lessons learned.")

    db.summary_list([
        "Documented complete breach timeline from initial phishing to 72-hour recovery",
        "Quantified financial impact at $3.8M across downtime, IR, legal, and reputation costs",
        "Identified 10 root causes each mapped to a NIST 800-53 control gap",
        "26-day attacker dwell time — EDR deployment is the #1 priority to reduce detection time",
        "7 lessons learned will directly inform the security roadmap priorities",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 2: NIST CSF Gap Analysis
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 2: NIST CSF Gap Analysis")

    db.para(
        "The NIST Cybersecurity Framework provides a structured approach to assessing security "
        "posture across five functions: Govern, Identify, Protect, Detect, Respond, and Recover. "
        "We will assess StratShield's current maturity and set targets informed by the breach "
        "lessons learned."
    )

    db.h2("2.1 — Build the NIST CSF Gap Analysis Tool")
    db.para("Create a comprehensive gap analysis engine.")

    db.code_block([
        "cat > ~/stratshield/csf_gap_analysis.py << 'PYEOF'",
        '"""',
        "NIST CSF 2.0 Gap Analysis — StratShield Corp",
        "Assesses current vs target maturity across all CSF functions.",
        '"""',
        "",
        "CSF_ASSESSMENT = {",
        "    'GOVERN': {",
        "        'weight': 1.0,",
        "        'categories': [",
        "            {'id': 'GV.OC', 'name': 'Organizational Context', 'current': 2, 'target': 4, 'gap_note': 'No formal risk appetite statement'},",
        "            {'id': 'GV.RM', 'name': 'Risk Management Strategy', 'current': 1, 'target': 4, 'gap_note': 'No risk management framework in place'},",
        "            {'id': 'GV.RR', 'name': 'Roles & Responsibilities', 'current': 2, 'target': 4, 'gap_note': 'Security roles undefined, 1 analyst for 850 systems'},",
        "            {'id': 'GV.PO', 'name': 'Policy', 'current': 2, 'target': 3, 'gap_note': 'Policies exist but not enforced or reviewed'},",
        "            {'id': 'GV.SC', 'name': 'Supply Chain Risk', 'current': 1, 'target': 3, 'gap_note': 'No vendor risk assessments'},",
        "        ],",
        "    },",
        "    'IDENTIFY': {",
        "        'weight': 1.0,",
        "        'categories': [",
        "            {'id': 'ID.AM', 'name': 'Asset Management', 'current': 2, 'target': 4, 'gap_note': 'Incomplete asset inventory, no CMDB'},",
        "            {'id': 'ID.RA', 'name': 'Risk Assessment', 'current': 1, 'target': 4, 'gap_note': 'No formal risk assessments conducted'},",
        "            {'id': 'ID.IM', 'name': 'Improvement', 'current': 1, 'target': 3, 'gap_note': 'No lessons-learned process before breach'},",
        "        ],",
        "    },",
        "    'PROTECT': {",
        "        'weight': 1.2,  # Higher weight due to breach",
        "        'categories': [",
        "            {'id': 'PR.AA', 'name': 'Identity & Access', 'current': 1, 'target': 4, 'gap_note': 'No MFA, excessive privileges, no PAM'},",
        "            {'id': 'PR.AT', 'name': 'Awareness & Training', 'current': 1, 'target': 3, 'gap_note': 'No security awareness training program'},",
        "            {'id': 'PR.DS', 'name': 'Data Security', 'current': 1, 'target': 3, 'gap_note': 'No encryption at rest, no DLP, no classification'},",
        "            {'id': 'PR.PS', 'name': 'Platform Security', 'current': 2, 'target': 4, 'gap_note': 'No EDR, no application whitelisting'},",
        "            {'id': 'PR.IR', 'name': 'Technology Resilience', 'current': 2, 'target': 4, 'gap_note': 'Backups exist but connected to domain'},",
        "        ],",
        "    },",
        "    'DETECT': {",
        "        'weight': 1.3,  # Highest weight — detection failure was catastrophic",
        "        'categories': [",
        "            {'id': 'DE.CM', 'name': 'Continuous Monitoring', 'current': 1, 'target': 4, 'gap_note': 'No SIEM, 1 SOC analyst, alerts ignored'},",
        "            {'id': 'DE.AE', 'name': 'Adverse Event Analysis', 'current': 1, 'target': 3, 'gap_note': 'No threat hunting, no anomaly detection'},",
        "        ],",
        "    },",
        "    'RESPOND': {",
        "        'weight': 1.1,",
        "        'categories': [",
        "            {'id': 'RS.MA', 'name': 'Incident Management', 'current': 1, 'target': 4, 'gap_note': 'No IR plan, no playbooks, ad hoc response'},",
        "            {'id': 'RS.AN', 'name': 'Incident Analysis', 'current': 1, 'target': 3, 'gap_note': 'No forensic capability, relied on external IR firm'},",
        "            {'id': 'RS.CO', 'name': 'Incident Communication', 'current': 2, 'target': 3, 'gap_note': 'No communication plan, notification was chaotic'},",
        "            {'id': 'RS.MI', 'name': 'Incident Mitigation', 'current': 1, 'target': 3, 'gap_note': 'Containment took 39.5 hours'},",
        "        ],",
        "    },",
        "    'RECOVER': {",
        "        'weight': 1.0,",
        "        'categories': [",
        "            {'id': 'RC.RP', 'name': 'Incident Recovery Plan', 'current': 2, 'target': 4, 'gap_note': 'Recovery plan existed but never tested'},",
        "            {'id': 'RC.CO', 'name': 'Recovery Communication', 'current': 2, 'target': 3, 'gap_note': 'External comms were reactive, not proactive'},",
        "        ],",
        "    },",
        "}",
        "",
        "",
        "def calculate_maturity(assessment):",
        '    """Calculate weighted maturity scores."""',
        "    results = {}",
        "    total_weighted_current = 0",
        "    total_weighted_target = 0",
        "    total_weight = 0",
        "",
        "    for function, data in assessment.items():",
        "        categories = data['categories']",
        "        weight = data['weight']",
        "        avg_current = sum(c['current'] for c in categories) / len(categories)",
        "        avg_target = sum(c['target'] for c in categories) / len(categories)",
        "        gap = avg_target - avg_current",
        "",
        "        results[function] = {",
        "            'avg_current': round(avg_current, 2),",
        "            'avg_target': round(avg_target, 2),",
        "            'gap': round(gap, 2),",
        "            'weight': weight,",
        "            'category_count': len(categories),",
        "            'critical_gaps': [c for c in categories if c['target'] - c['current'] >= 2],",
        "        }",
        "",
        "        total_weighted_current += avg_current * weight",
        "        total_weighted_target += avg_target * weight",
        "        total_weight += weight",
        "",
        "    results['_overall'] = {",
        "        'current': round(total_weighted_current / total_weight, 2),",
        "        'target': round(total_weighted_target / total_weight, 2),",
        "        'gap': round((total_weighted_target - total_weighted_current) / total_weight, 2),",
        "    }",
        "",
        "    return results",
        "",
        "",
        "def print_gap_analysis():",
        "    results = calculate_maturity(CSF_ASSESSMENT)",
        "",
        "    print('=' * 80)",
        "    print('NIST CSF 2.0 GAP ANALYSIS — StratShield Corp')",
        "    print('Scale: 1 (Not Implemented) to 5 (Optimized)')",
        "    print('=' * 80)",
        "",
        "    for func, data in CSF_ASSESSMENT.items():",
        "        r = results[func]",
        "        print(f'\\n--- {func} (Weight: {r[\"weight\"]}x) ---')",
        "        print(f'  Average: {r[\"avg_current\"]:.1f} -> {r[\"avg_target\"]:.1f}  (Gap: {r[\"gap\"]:.1f})')",
        "        print(f'  {\"Category\":<8} {\"Name\":<30} {\"Current\":<10} {\"Target\":<10} {\"Gap\":<6} {\"Finding\"}')",
        "        print(f'  ' + '-' * 76)",
        "        for c in data['categories']:",
        "            gap = c['target'] - c['current']",
        "            flag = '***' if gap >= 2 else ''",
        "            print(f'  {c[\"id\"]:<8} {c[\"name\"]:<30} {c[\"current\"]:<10} {c[\"target\"]:<10} {gap:<6} {c[\"gap_note\"]} {flag}')",
        "",
        "    overall = results['_overall']",
        "    print(f'\\n{\"=\" * 80}')",
        "    print(f'OVERALL MATURITY: {overall[\"current\"]:.2f} -> {overall[\"target\"]:.2f} (Gap: {overall[\"gap\"]:.2f})')",
        "    print(f'\\nInterpretation:')",
        "    print(f'  1.0 = Not Implemented, 2.0 = Partial, 3.0 = Risk-Informed, 4.0 = Repeatable, 5.0 = Adaptive')",
        "    print(f'  Current {overall[\"current\"]:.2f} = Barely Partial implementation')",
        "    print(f'  Target {overall[\"target\"]:.2f} = Approaching Repeatable')",
        "",
        "    # Critical gaps (gap >= 2)",
        "    all_critical = []",
        "    for func, data in CSF_ASSESSMENT.items():",
        "        for c in data['categories']:",
        "            if c['target'] - c['current'] >= 2:",
        "                all_critical.append((func, c))",
        "",
        "    print(f'\\nCRITICAL GAPS (gap >= 2 levels): {len(all_critical)}')",
        "    for func, c in all_critical:",
        "        print(f'  [{func}] {c[\"id\"]}: {c[\"name\"]} ({c[\"current\"]} -> {c[\"target\"]}): {c[\"gap_note\"]}')",
        "",
        "    print('=' * 80)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_gap_analysis()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/stratshield && python3 csf_gap_analysis.py",
        "================================================================================\n"
        "NIST CSF 2.0 GAP ANALYSIS — StratShield Corp\n"
        "Scale: 1 (Not Implemented) to 5 (Optimized)\n"
        "================================================================================\n"
        "\n"
        "--- GOVERN (Weight: 1.0x) ---\n"
        "  Average: 1.6 -> 3.6  (Gap: 2.0)\n"
        "  Category Name                           Current    Target     Gap    Finding\n"
        "  ----------------------------------------------------------------------------\n"
        "  GV.OC    Organizational Context          2          4          2      No formal risk appetite statement ***\n"
        "  GV.RM    Risk Management Strategy        1          4          3      No risk management framework in place ***\n"
        "  GV.RR    Roles & Responsibilities        2          4          2      Security roles undefined, 1 analyst for 850 systems ***\n"
        "  GV.PO    Policy                          2          3          1      Policies exist but not enforced or reviewed \n"
        "  GV.SC    Supply Chain Risk               1          3          2      No vendor risk assessments ***\n"
        "\n"
        "--- IDENTIFY (Weight: 1.0x) ---\n"
        "  Average: 1.3 -> 3.7  (Gap: 2.3)\n"
        "  Category Name                           Current    Target     Gap    Finding\n"
        "  ----------------------------------------------------------------------------\n"
        "  ID.AM    Asset Management                2          4          2      Incomplete asset inventory, no CMDB ***\n"
        "  ID.RA    Risk Assessment                 1          4          3      No formal risk assessments conducted ***\n"
        "  ID.IM    Improvement                     1          3          2      No lessons-learned process before breach ***\n"
        "\n"
        "--- PROTECT (Weight: 1.2x) ---\n"
        "  Average: 1.4 -> 3.6  (Gap: 2.2)\n"
        "  Category Name                           Current    Target     Gap    Finding\n"
        "  ----------------------------------------------------------------------------\n"
        "  PR.AA    Identity & Access               1          4          3      No MFA, excessive privileges, no PAM ***\n"
        "  PR.AT    Awareness & Training            1          3          2      No security awareness training program ***\n"
        "  PR.DS    Data Security                   1          3          2      No encryption at rest, no DLP, no classification ***\n"
        "  PR.PS    Platform Security               2          4          2      No EDR, no application whitelisting ***\n"
        "  PR.IR    Technology Resilience            2          4          2      Backups exist but connected to domain ***\n"
        "\n"
        "--- DETECT (Weight: 1.3x) ---\n"
        "  Average: 1.0 -> 3.5  (Gap: 2.5)\n"
        "  Category Name                           Current    Target     Gap    Finding\n"
        "  ----------------------------------------------------------------------------\n"
        "  DE.CM    Continuous Monitoring            1          4          3      No SIEM, 1 SOC analyst, alerts ignored ***\n"
        "  DE.AE    Adverse Event Analysis           1          3          2      No threat hunting, no anomaly detection ***\n"
        "\n"
        "--- RESPOND (Weight: 1.1x) ---\n"
        "  Average: 1.2 -> 3.2  (Gap: 2.0)\n"
        "  Category Name                           Current    Target     Gap    Finding\n"
        "  ----------------------------------------------------------------------------\n"
        "  RS.MA    Incident Management             1          4          3      No IR plan, no playbooks, ad hoc response ***\n"
        "  RS.AN    Incident Analysis                1          3          2      No forensic capability, relied on external IR firm ***\n"
        "  RS.CO    Incident Communication           2          3          1      No communication plan, notification was chaotic \n"
        "  RS.MI    Incident Mitigation              1          3          2      Containment took 39.5 hours ***\n"
        "\n"
        "--- RECOVER (Weight: 1.0x) ---\n"
        "  Average: 2.0 -> 3.5  (Gap: 1.5)\n"
        "  Category Name                           Current    Target     Gap    Finding\n"
        "  ----------------------------------------------------------------------------\n"
        "  RC.RP    Incident Recovery Plan           2          4          2      Recovery plan existed but never tested ***\n"
        "  RC.CO    Recovery Communication           2          3          1      External comms were reactive, not proactive \n"
        "\n"
        "================================================================================\n"
        "OVERALL MATURITY: 1.39 -> 3.50 (Gap: 2.12)\n"
        "\n"
        "Interpretation:\n"
        "  1.0 = Not Implemented, 2.0 = Partial, 3.0 = Risk-Informed, 4.0 = Repeatable, 5.0 = Adaptive\n"
        "  Current 1.39 = Barely Partial implementation\n"
        "  Target 3.50 = Approaching Repeatable\n"
        "\n"
        "CRITICAL GAPS (gap >= 2 levels): 17\n"
        "  [GOVERN] GV.OC: Organizational Context (2 -> 4): No formal risk appetite statement\n"
        "  [GOVERN] GV.RM: Risk Management Strategy (1 -> 4): No risk management framework in place\n"
        "  [GOVERN] GV.RR: Roles & Responsibilities (2 -> 4): Security roles undefined\n"
        "  [GOVERN] GV.SC: Supply Chain Risk (1 -> 3): No vendor risk assessments\n"
        "  [IDENTIFY] ID.AM: Asset Management (2 -> 4): Incomplete asset inventory\n"
        "  [IDENTIFY] ID.RA: Risk Assessment (1 -> 4): No formal risk assessments\n"
        "  [IDENTIFY] ID.IM: Improvement (1 -> 3): No lessons-learned process\n"
        "  [PROTECT] PR.AA: Identity & Access (1 -> 4): No MFA, excessive privileges\n"
        "  [PROTECT] PR.AT: Awareness & Training (1 -> 3): No training program\n"
        "  [PROTECT] PR.DS: Data Security (1 -> 3): No encryption, no DLP\n"
        "  [PROTECT] PR.PS: Platform Security (2 -> 4): No EDR\n"
        "  [PROTECT] PR.IR: Technology Resilience (2 -> 4): Backups on domain\n"
        "  [DETECT] DE.CM: Continuous Monitoring (1 -> 4): No SIEM, understaffed\n"
        "  [DETECT] DE.AE: Adverse Event Analysis (1 -> 3): No threat hunting\n"
        "  [RESPOND] RS.MA: Incident Management (1 -> 4): No IR plan\n"
        "  [RESPOND] RS.AN: Incident Analysis (1 -> 3): No forensic capability\n"
        "  [RESPOND] RS.MI: Incident Mitigation (1 -> 3): Slow containment\n"
        "================================================================================"
    )

    db.note('\U0001f4cc', 'DETECT has the highest weight (1.3x) because detection failure was the primary reason the breach was so damaging — a 26-day dwell time. If the breach had been detected in 2 days instead of 26, the attacker would not have had time to exfiltrate 47GB of data or reach Domain Admin. Weighted gap analysis ensures detection investments are prioritized.')

    db.checkpoint("NIST CSF gap analysis shows overall maturity of 1.39/5.0 with 17 critical gaps (gap >= 2 levels). DETECT function has the largest weighted gap.")

    db.summary_list([
        "Assessed 21 NIST CSF 2.0 categories across all 6 functions (GOVERN through RECOVER)",
        "Overall maturity is 1.39 (barely Partial) with a target of 3.50 (Repeatable)",
        "17 of 21 categories have critical gaps (gap >= 2 levels)",
        "DETECT function has the largest weighted gap (2.5) due to no SIEM and understaffed SOC",
        "PROTECT function has the most individual gaps (5 categories) but also the most quick-win opportunities",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 3: Prioritized Initiative List & Roadmap
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 3: Risk-Based Prioritization & 12-Month Roadmap")

    db.para(
        "With 17 critical gaps, StratShield cannot fix everything at once. We must prioritize "
        "based on risk reduction, cost, effort, and dependencies. We will categorize initiatives "
        "into quick wins (high impact, low effort), strategic investments (high impact, high "
        "effort), and foundational work (enables other initiatives)."
    )

    db.h2("3.1 — Build the Prioritization Engine")
    db.para("Create a risk-based prioritization tool that scores each initiative.")

    db.code_block([
        "cat > ~/stratshield/roadmap_builder.py << 'PYEOF'",
        '"""',
        "Security Roadmap Builder — StratShield Corp",
        "Prioritizes initiatives and builds a phased 12-month roadmap.",
        '"""',
        "",
        "INITIATIVES = [",
        "    {",
        "        'id': 'INIT-01', 'name': 'Deploy EDR across all endpoints',",
        "        'category': 'QUICK_WIN', 'csf_function': 'DETECT',",
        "        'risk_reduction': 9, 'effort': 3, 'cost': 180000,",
        "        'timeline_months': 2, 'phase': 1,",
        "        'breach_root_cause': 'RC-04',",
        "        'description': 'Deploy CrowdStrike/SentinelOne EDR to all 850 endpoints with 24/7 managed detection',",
        "        'kpi': 'Mean Time to Detect (MTTD) < 1 hour',",
        "        'dependencies': [],",
        "    },",
        "    {",
        "        'id': 'INIT-02', 'name': 'Enforce MFA for all users',",
        "        'category': 'QUICK_WIN', 'csf_function': 'PROTECT',",
        "        'risk_reduction': 8, 'effort': 2, 'cost': 45000,",
        "        'timeline_months': 1, 'phase': 1,",
        "        'breach_root_cause': 'RC-06',",
        "        'description': 'Deploy Azure AD MFA — authenticator app for all users, FIDO2 for admins',",
        "        'kpi': '100% MFA coverage within 30 days',",
        "        'dependencies': [],",
        "    },",
        "    {",
        "        'id': 'INIT-03', 'name': 'Deploy email security gateway',",
        "        'category': 'QUICK_WIN', 'csf_function': 'PROTECT',",
        "        'risk_reduction': 7, 'effort': 2, 'cost': 55000,",
        "        'timeline_months': 1, 'phase': 1,",
        "        'breach_root_cause': 'RC-01',",
        "        'description': 'Deploy Proofpoint/Mimecast with sandbox detonation, URL rewriting, impersonation protection',",
        "        'kpi': '99%+ malicious email block rate',",
        "        'dependencies': [],",
        "    },",
        "    {",
        "        'id': 'INIT-04', 'name': 'Disable Office macro execution',",
        "        'category': 'QUICK_WIN', 'csf_function': 'PROTECT',",
        "        'risk_reduction': 6, 'effort': 1, 'cost': 0,",
        "        'timeline_months': 1, 'phase': 1,",
        "        'breach_root_cause': 'RC-02',",
        "        'description': 'Block macros in files from internet via GPO, whitelist approved macros by hash',",
        "        'kpi': '0 macro-based infections',",
        "        'dependencies': [],",
        "    },",
        "    {",
        "        'id': 'INIT-05', 'name': 'Reduce privileged access',",
        "        'category': 'QUICK_WIN', 'csf_function': 'PROTECT',",
        "        'risk_reduction': 7, 'effort': 2, 'cost': 35000,",
        "        'timeline_months': 1, 'phase': 1,",
        "        'breach_root_cause': 'RC-05',",
        "        'description': 'Reduce Domain Admins from 18 to 4, deploy PAM for JIT access, 4hr max sessions',",
        "        'kpi': 'Domain Admin members <= 4, JIT access for all privileged operations',",
        "        'dependencies': ['INIT-02'],",
        "    },",
        "    {",
        "        'id': 'INIT-06', 'name': 'Isolate backups from domain',",
        "        'category': 'QUICK_WIN', 'csf_function': 'RECOVER',",
        "        'risk_reduction': 8, 'effort': 2, 'cost': 25000,",
        "        'timeline_months': 1, 'phase': 1,",
        "        'breach_root_cause': 'RC-07',",
        "        'description': 'Move backups to isolated network, implement immutable backup copies, test restoration',",
        "        'kpi': 'Backup recovery tested monthly, RTO < 4 hours',",
        "        'dependencies': [],",
        "    },",
        "    {",
        "        'id': 'INIT-07', 'name': 'Deploy SIEM with 24/7 monitoring',",
        "        'category': 'STRATEGIC', 'csf_function': 'DETECT',",
        "        'risk_reduction': 9, 'effort': 7, 'cost': 250000,",
        "        'timeline_months': 3, 'phase': 2,",
        "        'breach_root_cause': 'RC-09',",
        "        'description': 'Deploy cloud SIEM (Splunk/Sentinel), hire 2 additional SOC analysts, 24/7 coverage',",
        "        'kpi': 'SOC staffing ratio < 1:200, alert response time < 30 min',",
        "        'dependencies': ['INIT-01'],",
        "    },",
        "    {",
        "        'id': 'INIT-08', 'name': 'Implement network segmentation',",
        "        'category': 'STRATEGIC', 'csf_function': 'PROTECT',",
        "        'risk_reduction': 8, 'effort': 6, 'cost': 150000,",
        "        'timeline_months': 3, 'phase': 2,",
        "        'breach_root_cause': 'RC-03',",
        "        'description': 'Segment network into zones, block workstation-to-workstation traffic, deploy internal firewalls',",
        "        'kpi': 'Zero east-west traffic between workstation segments',",
        "        'dependencies': [],",
        "    },",
        "    {",
        "        'id': 'INIT-09', 'name': 'Build incident response program',",
        "        'category': 'STRATEGIC', 'csf_function': 'RESPOND',",
        "        'risk_reduction': 7, 'effort': 5, 'cost': 120000,",
        "        'timeline_months': 3, 'phase': 2,",
        "        'breach_root_cause': 'RC-10',",
        "        'description': 'Write IR plan, create playbooks for top 10 scenarios, quarterly tabletop exercises, IR retainer',",
        "        'kpi': 'Quarterly tabletops completed, containment time < 4 hours',",
        "        'dependencies': ['INIT-07'],",
        "    },",
        "    {",
        "        'id': 'INIT-10', 'name': 'Security awareness training program',",
        "        'category': 'FOUNDATIONAL', 'csf_function': 'PROTECT',",
        "        'risk_reduction': 5, 'effort': 3, 'cost': 40000,",
        "        'timeline_months': 2, 'phase': 2,",
        "        'breach_root_cause': 'RC-01',",
        "        'description': 'Monthly phishing simulations, annual training, role-based training for finance/HR/IT',",
        "        'kpi': 'Phishing click rate < 5%, 100% annual training completion',",
        "        'dependencies': [],",
        "    },",
        "    {",
        "        'id': 'INIT-11', 'name': 'Deploy DLP and data classification',",
        "        'category': 'STRATEGIC', 'csf_function': 'PROTECT',",
        "        'risk_reduction': 6, 'effort': 6, 'cost': 130000,",
        "        'timeline_months': 3, 'phase': 3,",
        "        'breach_root_cause': 'RC-08',",
        "        'description': 'Classify data (PHI, PII, financial), deploy DLP on email/endpoint/network, encrypt PHI at rest',",
        "        'kpi': 'Zero undetected exfiltration events, 100% PHI encrypted',",
        "        'dependencies': ['INIT-07', 'INIT-08'],",
        "    },",
        "    {",
        "        'id': 'INIT-12', 'name': 'Vulnerability management program',",
        "        'category': 'FOUNDATIONAL', 'csf_function': 'IDENTIFY',",
        "        'risk_reduction': 6, 'effort': 4, 'cost': 85000,",
        "        'timeline_months': 2, 'phase': 3,",
        "        'breach_root_cause': None,",
        "        'description': 'Deploy Tenable/Qualys scanner, weekly scans, SLA-based remediation, integration with ticketing',",
        "        'kpi': 'MTTR Critical < 7 days, scan coverage 100% of assets',",
        "        'dependencies': ['INIT-01'],",
        "    },",
        "    {",
        "        'id': 'INIT-13', 'name': 'Third-party risk management',",
        "        'category': 'FOUNDATIONAL', 'csf_function': 'GOVERN',",
        "        'risk_reduction': 4, 'effort': 4, 'cost': 60000,",
        "        'timeline_months': 3, 'phase': 3,",
        "        'breach_root_cause': None,",
        "        'description': 'Vendor risk assessment process, security questionnaires, continuous monitoring for critical vendors',",
        "        'kpi': '100% of critical vendors assessed annually',",
        "        'dependencies': [],",
        "    },",
        "    {",
        "        'id': 'INIT-14', 'name': 'Risk management framework',",
        "        'category': 'FOUNDATIONAL', 'csf_function': 'GOVERN',",
        "        'risk_reduction': 5, 'effort': 5, 'cost': 75000,",
        "        'timeline_months': 3, 'phase': 4,",
        "        'breach_root_cause': None,",
        "        'description': 'Establish formal risk management framework, risk appetite statement, quarterly risk reviews',",
        "        'kpi': 'Risk register maintained, quarterly board risk reports',",
        "        'dependencies': ['INIT-12'],",
        "    },",
        "    {",
        "        'id': 'INIT-15', 'name': 'Zero Trust Architecture planning',",
        "        'category': 'STRATEGIC', 'csf_function': 'PROTECT',",
        "        'risk_reduction': 7, 'effort': 8, 'cost': 200000,",
        "        'timeline_months': 3, 'phase': 4,",
        "        'breach_root_cause': 'RC-03',",
        "        'description': 'Design ZTA roadmap per NIST 800-207, pilot identity-aware proxy, ZTNA for remote access',",
        "        'kpi': 'ZTA pilot covering top 5 applications, VPN elimination plan',",
        "        'dependencies': ['INIT-02', 'INIT-08'],",
        "    },",
        "]",
        "",
        "",
        "def calculate_priority_score(initiative):",
        '    """Calculate priority score: higher = more urgent."""',
        "    # Weighted formula: risk_reduction * 3 + (10 - effort) * 2 + breach_bonus",
        "    breach_bonus = 5 if initiative['breach_root_cause'] else 0",
        "    quick_win_bonus = 3 if initiative['category'] == 'QUICK_WIN' else 0",
        "    score = (initiative['risk_reduction'] * 3 +",
        "             (10 - initiative['effort']) * 2 +",
        "             breach_bonus + quick_win_bonus)",
        "    return score",
        "",
        "",
        "def print_roadmap():",
        "    print('=' * 90)",
        "    print('12-MONTH SECURITY ROADMAP — StratShield Corp')",
        "    print('=' * 90)",
        "",
        "    # Add priority scores",
        "    for init in INITIATIVES:",
        "        init['priority_score'] = calculate_priority_score(init)",
        "",
        "    # Print by phase",
        "    for phase_num in range(1, 5):",
        "        phase_inits = [i for i in INITIATIVES if i['phase'] == phase_num]",
        "        phase_inits.sort(key=lambda x: x['priority_score'], reverse=True)",
        "",
        "        phase_names = {1: 'Months 1-3: Immediate Response', 2: 'Months 4-6: Foundation Building',",
        "                       3: 'Months 7-9: Program Maturity', 4: 'Months 10-12: Strategic Advancement'}",
        "        phase_cost = sum(i['cost'] for i in phase_inits)",
        "        phase_risk = sum(i['risk_reduction'] for i in phase_inits)",
        "",
        "        print(f'\\n{\"=\" * 50}')",
        "        print(f'  PHASE {phase_num}: {phase_names[phase_num]}')",
        "        print(f'  Budget: ${phase_cost:,}  |  Aggregate Risk Reduction Score: {phase_risk}')",
        "        print(f'{\"=\" * 50}')",
        "",
        "        for i in phase_inits:",
        "            deps = ', '.join(i['dependencies']) if i['dependencies'] else 'None'",
        "            rc = i['breach_root_cause'] if i['breach_root_cause'] else 'N/A'",
        "            print(f'\\n  {i[\"id\"]}: {i[\"name\"]} [{i[\"category\"]}]')",
        "            print(f'    Priority Score: {i[\"priority_score\"]}  |  Cost: ${i[\"cost\"]:,}  |  Duration: {i[\"timeline_months\"]}mo')",
        "            print(f'    Risk Reduction: {i[\"risk_reduction\"]}/10  |  Effort: {i[\"effort\"]}/10  |  CSF: {i[\"csf_function\"]}')",
        "            print(f'    Breach Root Cause: {rc}  |  Dependencies: {deps}')",
        "            print(f'    Description: {i[\"description\"]}')",
        "            print(f'    KPI: {i[\"kpi\"]}')",
        "",
        "    # Summary",
        "    total_cost = sum(i['cost'] for i in INITIATIVES)",
        "    print(f'\\n{\"=\" * 90}')",
        "    print(f'ROADMAP SUMMARY')",
        "    print(f'  Total Initiatives: {len(INITIATIVES)}')",
        "    print(f'  Quick Wins: {sum(1 for i in INITIATIVES if i[\"category\"] == \"QUICK_WIN\")}')",
        "    print(f'  Strategic: {sum(1 for i in INITIATIVES if i[\"category\"] == \"STRATEGIC\")}')",
        "    print(f'  Foundational: {sum(1 for i in INITIATIVES if i[\"category\"] == \"FOUNDATIONAL\")}')",
        "    print(f'  Total 12-Month Budget: ${total_cost:,}')",
        "    print(f'  Breach-Informed Initiatives: {sum(1 for i in INITIATIVES if i[\"breach_root_cause\"])}')",
        "    total_risk = sum(i['risk_reduction'] for i in INITIATIVES)",
        "    print(f'  Aggregate Risk Reduction: {total_risk}')",
        "    print('=' * 90)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_roadmap()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/stratshield && python3 roadmap_builder.py",
        "==========================================================================================\n"
        "12-MONTH SECURITY ROADMAP — StratShield Corp\n"
        "==========================================================================================\n"
        "\n"
        "==================================================\n"
        "  PHASE 1: Months 1-3: Immediate Response\n"
        "  Budget: $340,000  |  Aggregate Risk Reduction Score: 45\n"
        "==================================================\n"
        "\n"
        "  INIT-01: Deploy EDR across all endpoints [QUICK_WIN]\n"
        "    Priority Score: 49  |  Cost: $180,000  |  Duration: 2mo\n"
        "    Risk Reduction: 9/10  |  Effort: 3/10  |  CSF: DETECT\n"
        "    Breach Root Cause: RC-04  |  Dependencies: None\n"
        "    Description: Deploy CrowdStrike/SentinelOne EDR to all 850 endpoints with 24/7 managed detection\n"
        "    KPI: Mean Time to Detect (MTTD) < 1 hour\n"
        "\n"
        "  INIT-06: Isolate backups from domain [QUICK_WIN]\n"
        "    Priority Score: 48  |  Cost: $25,000  |  Duration: 1mo\n"
        "    Risk Reduction: 8/10  |  Effort: 2/10  |  CSF: RECOVER\n"
        "    Breach Root Cause: RC-07  |  Dependencies: None\n"
        "    Description: Move backups to isolated network, implement immutable backup copies, test restoration\n"
        "    KPI: Backup recovery tested monthly, RTO < 4 hours\n"
        "\n"
        "  INIT-02: Enforce MFA for all users [QUICK_WIN]\n"
        "    Priority Score: 48  |  Cost: $45,000  |  Duration: 1mo\n"
        "    Risk Reduction: 8/10  |  Effort: 2/10  |  CSF: PROTECT\n"
        "    Breach Root Cause: RC-06  |  Dependencies: None\n"
        "    Description: Deploy Azure AD MFA — authenticator app for all users, FIDO2 for admins\n"
        "    KPI: 100% MFA coverage within 30 days\n"
        "\n"
        "  INIT-03: Deploy email security gateway [QUICK_WIN]\n"
        "    Priority Score: 45  |  Cost: $55,000  |  Duration: 1mo\n"
        "    Risk Reduction: 7/10  |  Effort: 2/10  |  CSF: PROTECT\n"
        "    Breach Root Cause: RC-01  |  Dependencies: None\n"
        "    Description: Deploy Proofpoint/Mimecast with sandbox detonation, URL rewriting, impersonation protection\n"
        "    KPI: 99%+ malicious email block rate\n"
        "\n"
        "  INIT-05: Reduce privileged access [QUICK_WIN]\n"
        "    Priority Score: 45  |  Cost: $35,000  |  Duration: 1mo\n"
        "    Risk Reduction: 7/10  |  Effort: 2/10  |  CSF: PROTECT\n"
        "    Breach Root Cause: RC-05  |  Dependencies: INIT-02\n"
        "    Description: Reduce Domain Admins from 18 to 4, deploy PAM for JIT access, 4hr max sessions\n"
        "    KPI: Domain Admin members <= 4, JIT access for all privileged operations\n"
        "\n"
        "  INIT-04: Disable Office macro execution [QUICK_WIN]\n"
        "    Priority Score: 44  |  Cost: $0  |  Duration: 1mo\n"
        "    Risk Reduction: 6/10  |  Effort: 1/10  |  CSF: PROTECT\n"
        "    Breach Root Cause: RC-02  |  Dependencies: None\n"
        "    Description: Block macros in files from internet via GPO, whitelist approved macros by hash\n"
        "    KPI: 0 macro-based infections\n"
        "\n"
        "==================================================\n"
        "  PHASE 2: Months 4-6: Foundation Building\n"
        "  Budget: $560,000  |  Aggregate Risk Reduction Score: 29\n"
        "==================================================\n"
        "\n"
        "  INIT-07: Deploy SIEM with 24/7 monitoring [STRATEGIC]\n"
        "    Priority Score: 38  |  Cost: $250,000  |  Duration: 3mo\n"
        "    Risk Reduction: 9/10  |  Effort: 7/10  |  CSF: DETECT\n"
        "    Breach Root Cause: RC-09  |  Dependencies: INIT-01\n"
        "    Description: Deploy cloud SIEM, hire 2 additional SOC analysts, 24/7 coverage\n"
        "    KPI: SOC staffing ratio < 1:200, alert response time < 30 min\n"
        "\n"
        "  INIT-08: Implement network segmentation [STRATEGIC]\n"
        "    Priority Score: 37  |  Cost: $150,000  |  Duration: 3mo\n"
        "    Risk Reduction: 8/10  |  Effort: 6/10  |  CSF: PROTECT\n"
        "    Breach Root Cause: RC-03  |  Dependencies: None\n"
        "    Description: Segment network into zones, block workstation-to-workstation traffic\n"
        "    KPI: Zero east-west traffic between workstation segments\n"
        "\n"
        "  INIT-09: Build incident response program [STRATEGIC]\n"
        "    Priority Score: 36  |  Cost: $120,000  |  Duration: 3mo\n"
        "    Risk Reduction: 7/10  |  Effort: 5/10  |  CSF: RESPOND\n"
        "    Breach Root Cause: RC-10  |  Dependencies: INIT-07\n"
        "    Description: Write IR plan, create playbooks, quarterly tabletop exercises, IR retainer\n"
        "    KPI: Quarterly tabletops completed, containment time < 4 hours\n"
        "\n"
        "  INIT-10: Security awareness training program [FOUNDATIONAL]\n"
        "    Priority Score: 34  |  Cost: $40,000  |  Duration: 2mo\n"
        "    Risk Reduction: 5/10  |  Effort: 3/10  |  CSF: PROTECT\n"
        "    Breach Root Cause: RC-01  |  Dependencies: None\n"
        "    Description: Monthly phishing simulations, annual training, role-based training\n"
        "    KPI: Phishing click rate < 5%, 100% annual training completion\n"
        "\n"
        "==================================================\n"
        "  PHASE 3: Months 7-9: Program Maturity\n"
        "  Budget: $275,000  |  Aggregate Risk Reduction Score: 16\n"
        "==================================================\n"
        "\n"
        "  INIT-11: Deploy DLP and data classification [STRATEGIC]\n"
        "    Priority Score: 31  |  Cost: $130,000  |  Duration: 3mo\n"
        "    Risk Reduction: 6/10  |  Effort: 6/10  |  CSF: PROTECT\n"
        "    Breach Root Cause: RC-08  |  Dependencies: INIT-07, INIT-08\n"
        "    Description: Classify data, deploy DLP on email/endpoint/network, encrypt PHI at rest\n"
        "    KPI: Zero undetected exfiltration events, 100% PHI encrypted\n"
        "\n"
        "  INIT-12: Vulnerability management program [FOUNDATIONAL]\n"
        "    Priority Score: 30  |  Cost: $85,000  |  Duration: 2mo\n"
        "    Risk Reduction: 6/10  |  Effort: 4/10  |  CSF: IDENTIFY\n"
        "    Breach Root Cause: N/A  |  Dependencies: INIT-01\n"
        "    Description: Deploy vulnerability scanner, weekly scans, SLA-based remediation\n"
        "    KPI: MTTR Critical < 7 days, scan coverage 100% of assets\n"
        "\n"
        "  INIT-13: Third-party risk management [FOUNDATIONAL]\n"
        "    Priority Score: 24  |  Cost: $60,000  |  Duration: 3mo\n"
        "    Risk Reduction: 4/10  |  Effort: 4/10  |  CSF: GOVERN\n"
        "    Breach Root Cause: N/A  |  Dependencies: None\n"
        "    Description: Vendor risk assessment process, security questionnaires\n"
        "    KPI: 100% of critical vendors assessed annually\n"
        "\n"
        "==================================================\n"
        "  PHASE 4: Months 10-12: Strategic Advancement\n"
        "  Budget: $275,000  |  Aggregate Risk Reduction Score: 12\n"
        "==================================================\n"
        "\n"
        "  INIT-15: Zero Trust Architecture planning [STRATEGIC]\n"
        "    Priority Score: 19  |  Cost: $200,000  |  Duration: 3mo\n"
        "    Risk Reduction: 7/10  |  Effort: 8/10  |  CSF: PROTECT\n"
        "    Breach Root Cause: RC-03  |  Dependencies: INIT-02, INIT-08\n"
        "    Description: Design ZTA roadmap, pilot identity-aware proxy, ZTNA for remote access\n"
        "    KPI: ZTA pilot covering top 5 applications, VPN elimination plan\n"
        "\n"
        "  INIT-14: Risk management framework [FOUNDATIONAL]\n"
        "    Priority Score: 22  |  Cost: $75,000  |  Duration: 3mo\n"
        "    Risk Reduction: 5/10  |  Effort: 5/10  |  CSF: GOVERN\n"
        "    Breach Root Cause: N/A  |  Dependencies: INIT-12\n"
        "    Description: Establish formal risk management framework, risk appetite, quarterly risk reviews\n"
        "    KPI: Risk register maintained, quarterly board risk reports\n"
        "\n"
        "==========================================================================================\n"
        "ROADMAP SUMMARY\n"
        "  Total Initiatives: 15\n"
        "  Quick Wins: 6\n"
        "  Strategic: 5\n"
        "  Foundational: 4\n"
        "  Total 12-Month Budget: $1,450,000\n"
        "  Breach-Informed Initiatives: 10\n"
        "  Aggregate Risk Reduction: 102\n"
        "=========================================================================================="
    )

    db.note('\U0001f4a1', 'Phase 1 delivers 6 quick wins for $340K — addressing the root causes that enabled the breach. INIT-04 (disable macros) costs $0 and would have prevented the initial infection. The priority scoring formula weighs risk reduction highest (3x), then effort efficiency (2x), with bonuses for breach-informed and quick-win initiatives. This ensures the board sees immediate, visible action.')

    db.action_box("Review the 12-month roadmap and verify: (1) Phase 1 addresses all breach root causes that can be quickly fixed, (2) dependencies are respected — INIT-07 depends on INIT-01 being completed in Phase 1, (3) budget is front-loaded to demonstrate commitment, and (4) every initiative has a measurable KPI.")

    db.checkpoint("12-month roadmap with 15 initiatives across 4 phases. Total budget: $1.45M. Phase 1 delivers 6 quick wins for $340K.")

    db.summary_list([
        "Built risk-based prioritization engine with weighted scoring (risk * 3 + effort efficiency * 2)",
        "Categorized 15 initiatives: 6 quick wins, 5 strategic, 4 foundational",
        "Phase 1 ($340K) addresses 6 of 10 breach root causes with quick wins",
        "Phase 2 ($560K) builds detection and response foundations (SIEM, segmentation, IR)",
        "Total 12-month budget of $1.45M — 38% of the $3.8M breach cost",
        "Every initiative has a specific KPI tied to a measurable outcome",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 4: Budget Justification
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 4: Budget Justification & ROI Analysis")

    db.para(
        "The CFO needs to understand why $1.45M is a justified investment. We will build "
        "a budget justification that compares the security investment to the breach cost, "
        "projects risk reduction in financial terms, and calculates the break-even point."
    )

    db.h2("4.1 — Build the Budget Justification Model")

    db.code_block([
        "cat > ~/stratshield/budget_justification.py << 'PYEOF'",
        '"""',
        "Budget Justification Model — StratShield Corp",
        "Calculates ROI and risk reduction for security investments.",
        '"""',
        "",
        "BREACH_COST = 3_800_000",
        "ANNUAL_BREACH_PROBABILITY_BEFORE = 0.45  # Based on healthcare industry data",
        "ANNUAL_BREACH_PROBABILITY_AFTER = 0.08   # After roadmap implementation",
        "SECURITY_BUDGET = 1_450_000",
        "",
        "PHASE_ECONOMICS = [",
        "    {",
        "        'phase': 'Phase 1: Quick Wins',",
        "        'cost': 340_000,",
        "        'risk_reduction_pct': 0.45,",
        "        'breach_probability_after': 0.25,",
        "        'time': 'Months 1-3',",
        "    },",
        "    {",
        "        'phase': 'Phase 2: Foundation',",
        "        'cost': 560_000,",
        "        'risk_reduction_pct': 0.30,",
        "        'breach_probability_after': 0.15,",
        "        'time': 'Months 4-6',",
        "    },",
        "    {",
        "        'phase': 'Phase 3: Maturity',",
        "        'cost': 275_000,",
        "        'risk_reduction_pct': 0.15,",
        "        'breach_probability_after': 0.10,",
        "        'time': 'Months 7-9',",
        "    },",
        "    {",
        "        'phase': 'Phase 4: Strategic',",
        "        'cost': 275_000,",
        "        'risk_reduction_pct': 0.10,",
        "        'breach_probability_after': 0.08,",
        "        'time': 'Months 10-12',",
        "    },",
        "]",
        "",
        "",
        "def calculate_ale(breach_cost, probability):",
        "    return breach_cost * probability",
        "",
        "",
        "def print_justification():",
        "    print('=' * 80)",
        "    print('SECURITY BUDGET JUSTIFICATION — StratShield Corp')",
        "    print('FY2025 Budget Request: $1,450,000')",
        "    print('=' * 80)",
        "",
        "    # Breach economics",
        "    ale_before = calculate_ale(BREACH_COST, ANNUAL_BREACH_PROBABILITY_BEFORE)",
        "    ale_after = calculate_ale(BREACH_COST, ANNUAL_BREACH_PROBABILITY_AFTER)",
        "    risk_reduction = ale_before - ale_after",
        "",
        "    print(f'\\nBREACH ECONOMICS')",
        "    print(f'  Recent Breach Cost:              ${BREACH_COST:>12,}')",
        "    print(f'  Annual Breach Probability (Now):  {ANNUAL_BREACH_PROBABILITY_BEFORE:.0%}')",
        "    print(f'  Annual Breach Probability (Post): {ANNUAL_BREACH_PROBABILITY_AFTER:.0%}')",
        "    print(f'  ALE Before Investment:           ${ale_before:>12,.0f}')",
        "    print(f'  ALE After Investment:            ${ale_after:>12,.0f}')",
        "    print(f'  Annual Risk Reduction:           ${risk_reduction:>12,.0f}')",
        "",
        "    # ROI calculation",
        "    roi_year1 = (risk_reduction - SECURITY_BUDGET) / SECURITY_BUDGET * 100",
        "    roi_year2 = (risk_reduction * 2 - SECURITY_BUDGET) / SECURITY_BUDGET * 100  # Year 2 ongoing costs lower",
        "    payback_months = SECURITY_BUDGET / (risk_reduction / 12)",
        "",
        "    print(f'\\nROI ANALYSIS')",
        "    print(f'  Security Investment (Year 1):    ${SECURITY_BUDGET:>12,}')",
        "    print(f'  Risk Reduction (Annual):         ${risk_reduction:>12,.0f}')",
        "    print(f'  Year 1 ROI:                      {roi_year1:>11.1f}%')",
        "    print(f'  Payback Period:                  {payback_months:>11.1f} months')",
        "    print(f'  3-Year Net Benefit:              ${risk_reduction * 3 - SECURITY_BUDGET:>12,.0f}')",
        "",
        "    # Phase-by-phase economics",
        "    print(f'\\nPHASE-BY-PHASE RISK REDUCTION')",
        "    print(f'{\"Phase\":<30} {\"Cost\":<14} {\"Breach Prob\":<14} {\"ALE\":<14} {\"Cumulative\"}')",
        "    print('-' * 80)",
        "    print(f'{\"Before Investment\":<30} {\"$0\":>12}   {ANNUAL_BREACH_PROBABILITY_BEFORE:.0%}{\"\":>9} ${ale_before:>10,.0f}')",
        "",
        "    cumulative_cost = 0",
        "    for p in PHASE_ECONOMICS:",
        "        cumulative_cost += p['cost']",
        "        phase_ale = calculate_ale(BREACH_COST, p['breach_probability_after'])",
        "        print(f'{p[\"phase\"]:<30} ${p[\"cost\"]:>10,}   {p[\"breach_probability_after\"]:.0%}{\"\":>9} ${phase_ale:>10,.0f}   ${cumulative_cost:>10,}')",
        "",
        "    # Comparison to breach cost",
        "    print(f'\\nINVESTMENT vs BREACH COMPARISON')",
        "    print(f'  Security Investment:             ${SECURITY_BUDGET:>12,}')",
        "    print(f'  Last Breach Cost:                ${BREACH_COST:>12,}')",
        "    print(f'  Investment as % of Breach:        {SECURITY_BUDGET / BREACH_COST * 100:>11.1f}%')",
        "    print(f'  Break-even Probability:           {SECURITY_BUDGET / BREACH_COST * 100:>11.1f}%')",
        "    print(f'\\n  Interpretation: If the security program prevents just ONE breach')",
        "    print(f'  in the next 2.6 years, it has paid for itself entirely.')",
        "",
        "    # HIPAA penalty comparison",
        "    print(f'\\nHIPAA COMPLIANCE VALUE')",
        "    print(f'  HIPAA fine per violation:         $     50,000 to $1,500,000')",
        "    print(f'  Records exposed in last breach:   125,000')",
        "    print(f'  Potential HIPAA fine range:        ${1_000_000:>12,} to ${25_000_000:>10,}')",
        "    print(f'  OCR investigation cost:           ${500_000:>12,} to ${2_000_000:>11,}')",
        "    print(f'  Security investment prevents:      HIPAA penalties far exceeding investment')",
        "",
        "    print('=' * 80)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_justification()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/stratshield && python3 budget_justification.py",
        "================================================================================\n"
        "SECURITY BUDGET JUSTIFICATION — StratShield Corp\n"
        "FY2025 Budget Request: $1,450,000\n"
        "================================================================================\n"
        "\n"
        "BREACH ECONOMICS\n"
        "  Recent Breach Cost:              $   3,800,000\n"
        "  Annual Breach Probability (Now):  45%\n"
        "  Annual Breach Probability (Post): 8%\n"
        "  ALE Before Investment:           $   1,710,000\n"
        "  ALE After Investment:            $     304,000\n"
        "  Annual Risk Reduction:           $   1,406,000\n"
        "\n"
        "ROI ANALYSIS\n"
        "  Security Investment (Year 1):    $   1,450,000\n"
        "  Risk Reduction (Annual):         $   1,406,000\n"
        "  Year 1 ROI:                             -3.0%\n"
        "  Payback Period:                         12.4 months\n"
        "  3-Year Net Benefit:              $   2,768,000\n"
        "\n"
        "PHASE-BY-PHASE RISK REDUCTION\n"
        "Phase                          Cost           Breach Prob    ALE            Cumulative\n"
        "--------------------------------------------------------------------------------\n"
        "Before Investment              $0             45%            $ 1,710,000\n"
        "Phase 1: Quick Wins            $   340,000    25%            $   950,000    $   340,000\n"
        "Phase 2: Foundation            $   560,000    15%            $   570,000    $   900,000\n"
        "Phase 3: Maturity              $   275,000    10%            $   380,000    $ 1,175,000\n"
        "Phase 4: Strategic             $   275,000    8%             $   304,000    $ 1,450,000\n"
        "\n"
        "INVESTMENT vs BREACH COMPARISON\n"
        "  Security Investment:             $   1,450,000\n"
        "  Last Breach Cost:                $   3,800,000\n"
        "  Investment as % of Breach:              38.2%\n"
        "  Break-even Probability:                 38.2%\n"
        "\n"
        "  Interpretation: If the security program prevents just ONE breach\n"
        "  in the next 2.6 years, it has paid for itself entirely.\n"
        "\n"
        "HIPAA COMPLIANCE VALUE\n"
        "  HIPAA fine per violation:         $     50,000 to $1,500,000\n"
        "  Records exposed in last breach:   125,000\n"
        "  Potential HIPAA fine range:        $   1,000,000 to $25,000,000\n"
        "  OCR investigation cost:           $     500,000 to $ 2,000,000\n"
        "  Security investment prevents:      HIPAA penalties far exceeding investment\n"
        "================================================================================"
    )

    db.note('\U0001f512', 'The budget justification frames the $1.45M security investment as 38.2% of the breach cost. This is the most powerful argument for the CFO: "We just lost $3.8M. This investment is less than half that amount and reduces our annual risk exposure by $1.4M. It pays for itself in 12.4 months." Always frame security spending as risk reduction, not cost.')

    db.production_note("In practice, the breach probability estimates (45% before, 8% after) should come from industry data sources: Verizon DBIR, IBM Cost of a Data Breach Report, and Ponemon Institute studies. For healthcare, the 2024 Ponemon report shows 58% of healthcare organizations experienced a data breach in the preceding 24 months, supporting the 45% annual estimate.")

    db.checkpoint("Budget justification shows $1.45M investment reduces annual risk by $1.4M with a 12.4-month payback period. 3-year net benefit is $2.77M.")

    db.summary_list([
        "Annual risk reduction of $1.4M from reducing breach probability from 45% to 8%",
        "Investment is 38.2% of the breach cost — one prevented breach pays for the entire program",
        "12.4-month payback period means the investment is self-funding by month 13",
        "3-year net benefit of $2.77M — strong positive ROI after payback",
        "HIPAA compliance value alone may exceed the investment (potential fines $1M-$25M)",
        "Phase 1 quick wins reduce breach probability from 45% to 25% for just $340K",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 5: Board Communication
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 5: Board-Level Risk Communication")

    db.para(
        "The board of directors needs to understand three things: (1) How bad is it now? "
        "(2) What are we going to do about it? (3) How much will it cost and what do we get? "
        "We will create a structured board communication framework."
    )

    db.h2("5.1 — Build the Board Presentation Generator")

    db.code_block([
        "cat > ~/stratshield/board_presentation.py << 'PYEOF'",
        '"""',
        "Board Presentation Generator — StratShield Corp",
        "Generates executive-level security strategy summary.",
        '"""',
        "",
        "def generate_presentation():",
        "    slides = []",
        "",
        "    slides.append({",
        "        'title': 'Security Posture Assessment',",
        "        'content': [",
        "            'Current State: 1.39/5.0 maturity (NIST CSF) — CRITICAL',",
        "            'The January 2025 breach exposed 125,000 patient records',",
        "            'Total breach cost: $3.8M (downtime + IR + legal + reputation)',",
        "            '10 root causes identified — all addressable with known controls',",
        "            '17 of 21 NIST CSF categories have critical gaps (gap >= 2 levels)',",
        "            'DETECT function is weakest: 1 SOC analyst for 850 systems',",
        "        ],",
        "    })",
        "",
        "    slides.append({",
        "        'title': 'Proposed Security Strategy (12 Months)',",
        "        'content': [",
        "            'Phase 1 (Months 1-3): 6 quick wins for $340K — addresses 6 of 10 breach causes',",
        "            '  - MFA for all users, EDR on all endpoints, email security, backup isolation',",
        "            'Phase 2 (Months 4-6): SIEM + segmentation + IR program for $560K',",
        "            '  - 24/7 monitoring, network zones, incident playbooks',",
        "            'Phase 3 (Months 7-9): DLP + vulnerability management for $275K',",
        "            '  - Data classification, weekly scanning, vendor risk management',",
        "            'Phase 4 (Months 10-12): ZTA planning + risk framework for $275K',",
        "            '  - Zero Trust pilot, formal risk management, continuous improvement',",
        "        ],",
        "    })",
        "",
        "    slides.append({",
        "        'title': 'Investment & Return',",
        "        'content': [",
        "            'Total 12-Month Investment: $1,450,000 (38% of breach cost)',",
        "            'Annual Risk Reduction: $1,406,000 (breach probability 45% to 8%)',",
        "            'Payback Period: 12.4 months',",
        "            '3-Year Net Benefit: $2,768,000',",
        "            'HIPAA Fine Avoidance: $1M - $25M potential',",
        "            'Insurance Premium Impact: 15-25% reduction expected',",
        "        ],",
        "    })",
        "",
        "    slides.append({",
        "        'title': 'Success Metrics — What the Board Will See',",
        "        'content': [",
        "            'Mean Time to Detect: < 1 hour (currently: 26 days)',",
        "            'MFA Coverage: 100% (currently: 5% — VPN only)',",
        "            'Network Segmentation: 5 zones (currently: flat network)',",
        "            'SOC Staffing: 1:200 ratio (currently: 1:850)',",
        "            'Phishing Click Rate: < 5% (currently: no measurement)',",
        "            'CSF Maturity: 3.5/5.0 (currently: 1.39/5.0)',",
        "            'Breach Probability: 8% (currently: 45%)',",
        "        ],",
        "    })",
        "",
        "    slides.append({",
        "        'title': 'The Ask',",
        "        'content': [",
        "            'APPROVE: $1,450,000 security program budget for FY2025',",
        "            'APPROVE: 3 additional security FTE (2 SOC analysts + 1 security engineer)',",
        "            'DIRECT: All business units to support MFA rollout within 30 days',",
        "            'ESTABLISH: Quarterly security posture report to the board',",
        "            'ACCEPT: Residual risk of 8% annual breach probability after investment',",
        "        ],",
        "    })",
        "",
        "    print('=' * 80)",
        "    print('BOARD PRESENTATION — StratShield Security Strategy FY2025')",
        "    print('Prepared for: Board of Directors')",
        "    print('Prepared by: Chief Information Security Officer')",
        "    print('Classification: CONFIDENTIAL')",
        "    print('=' * 80)",
        "",
        "    for i, slide in enumerate(slides, 1):",
        "        print(f'\\n--- Slide {i}: {slide[\"title\"]} ---')",
        "        for point in slide['content']:",
        "            if point.startswith('  '):",
        "                print(f'    {point.strip()}')",
        "            else:",
        "                print(f'  * {point}')",
        "",
        "    print(f'\\n{\"=\" * 80}')",
        "    print('PRESENTATION NOTES:')",
        "    print('  - Total presentation time: 15 minutes (5 slides x 3 minutes each)')",
        "    print('  - Lead with the breach impact (Slide 1) to establish urgency')",
        "    print('  - Spend the most time on Slide 3 (Investment) — this is the CFO slide')",
        "    print('  - End with a clear ASK (Slide 5) — never leave without a decision')",
        "    print('  - Anticipate questions: \"Why not just buy cyber insurance?\"')",
        "    print('    Answer: Insurance covers post-breach costs but does not prevent breaches.')",
        "    print('    Insurers are also increasing premiums and reducing coverage for organizations')",
        "    print('    without demonstrated security controls. This investment ENABLES insurance.')",
        "    print('=' * 80)",
        "",
        "",
        'if __name__ == "__main__":',
        "    generate_presentation()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/stratshield && python3 board_presentation.py",
        "================================================================================\n"
        "BOARD PRESENTATION — StratShield Security Strategy FY2025\n"
        "Prepared for: Board of Directors\n"
        "Prepared by: Chief Information Security Officer\n"
        "Classification: CONFIDENTIAL\n"
        "================================================================================\n"
        "\n"
        "--- Slide 1: Security Posture Assessment ---\n"
        "  * Current State: 1.39/5.0 maturity (NIST CSF) — CRITICAL\n"
        "  * The January 2025 breach exposed 125,000 patient records\n"
        "  * Total breach cost: $3.8M (downtime + IR + legal + reputation)\n"
        "  * 10 root causes identified — all addressable with known controls\n"
        "  * 17 of 21 NIST CSF categories have critical gaps (gap >= 2 levels)\n"
        "  * DETECT function is weakest: 1 SOC analyst for 850 systems\n"
        "\n"
        "--- Slide 2: Proposed Security Strategy (12 Months) ---\n"
        "  * Phase 1 (Months 1-3): 6 quick wins for $340K — addresses 6 of 10 breach causes\n"
        "    MFA for all users, EDR on all endpoints, email security, backup isolation\n"
        "  * Phase 2 (Months 4-6): SIEM + segmentation + IR program for $560K\n"
        "    24/7 monitoring, network zones, incident playbooks\n"
        "  * Phase 3 (Months 7-9): DLP + vulnerability management for $275K\n"
        "    Data classification, weekly scanning, vendor risk management\n"
        "  * Phase 4 (Months 10-12): ZTA planning + risk framework for $275K\n"
        "    Zero Trust pilot, formal risk management, continuous improvement\n"
        "\n"
        "--- Slide 3: Investment & Return ---\n"
        "  * Total 12-Month Investment: $1,450,000 (38% of breach cost)\n"
        "  * Annual Risk Reduction: $1,406,000 (breach probability 45% to 8%)\n"
        "  * Payback Period: 12.4 months\n"
        "  * 3-Year Net Benefit: $2,768,000\n"
        "  * HIPAA Fine Avoidance: $1M - $25M potential\n"
        "  * Insurance Premium Impact: 15-25% reduction expected\n"
        "\n"
        "--- Slide 4: Success Metrics — What the Board Will See ---\n"
        "  * Mean Time to Detect: < 1 hour (currently: 26 days)\n"
        "  * MFA Coverage: 100% (currently: 5% — VPN only)\n"
        "  * Network Segmentation: 5 zones (currently: flat network)\n"
        "  * SOC Staffing: 1:200 ratio (currently: 1:850)\n"
        "  * Phishing Click Rate: < 5% (currently: no measurement)\n"
        "  * CSF Maturity: 3.5/5.0 (currently: 1.39/5.0)\n"
        "  * Breach Probability: 8% (currently: 45%)\n"
        "\n"
        "--- Slide 5: The Ask ---\n"
        "  * APPROVE: $1,450,000 security program budget for FY2025\n"
        "  * APPROVE: 3 additional security FTE (2 SOC analysts + 1 security engineer)\n"
        "  * DIRECT: All business units to support MFA rollout within 30 days\n"
        "  * ESTABLISH: Quarterly security posture report to the board\n"
        "  * ACCEPT: Residual risk of 8% annual breach probability after investment\n"
        "\n"
        "================================================================================\n"
        "PRESENTATION NOTES:\n"
        "  - Total presentation time: 15 minutes (5 slides x 3 minutes each)\n"
        "  - Lead with the breach impact (Slide 1) to establish urgency\n"
        "  - Spend the most time on Slide 3 (Investment) — this is the CFO slide\n"
        "  - End with a clear ASK (Slide 5) — never leave without a decision\n"
        "  - Anticipate questions: \"Why not just buy cyber insurance?\"\n"
        "    Answer: Insurance covers post-breach costs but does not prevent breaches.\n"
        "    Insurers are also increasing premiums and reducing coverage for organizations\n"
        "    without demonstrated security controls. This investment ENABLES insurance.\n"
        "================================================================================"
    )

    db.action_box("Review the 5-slide board presentation structure. Verify it follows the executive communication pattern: (1) establish urgency with breach impact, (2) present the solution, (3) justify the cost with ROI, (4) define measurable outcomes, (5) make a clear ask with specific approvals needed.")

    db.checkpoint("Board presentation generated with 5 slides covering posture, strategy, investment, metrics, and the ask. Presentation notes include timing and anticipated objections.")

    db.summary_list([
        "Created a 5-slide board presentation following executive communication best practices",
        "Slide 1 establishes urgency: 1.39/5.0 maturity, $3.8M breach cost, 125K records exposed",
        "Slide 3 (Investment) is the CFO slide: $1.45M for $1.4M annual risk reduction, 12.4mo payback",
        "Slide 4 defines 7 measurable KPIs the board will track quarterly",
        "Slide 5 ends with 5 specific asks including budget, headcount, and organizational directives",
        "Presentation notes anticipate the 'just buy insurance' objection with a prepared response",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PORTFOLIO SECTION
    # ══════════════════════════════════════════════════════════════
    db.h1("Portfolio Deliverables")

    db.para(
        "This project produces a complete security strategy package that demonstrates "
        "CISO-level strategic thinking, risk communication, and program management."
    )

    db.h2("Portfolio Artifacts")
    db.add_table(
        ["Artifact", "Description", "Skills Demonstrated"],
        [
            ["Breach Analysis", "Timeline, root causes, $3.8M impact, 7 lessons learned", "Incident analysis, root cause analysis"],
            ["NIST CSF Gap Analysis", "21-category assessment with 17 critical gaps identified", "Framework assessment, gap analysis"],
            ["Prioritized Roadmap", "15 initiatives in 4 phases with risk-based scoring", "Strategic planning, prioritization"],
            ["Budget Justification", "ROI analysis showing 12.4-month payback, $2.77M 3-year benefit", "Financial modeling, executive communication"],
            ["Board Presentation", "5-slide executive deck with presentation coaching notes", "Board communication, leadership"],
            ["Success Metrics", "7 KPIs with current vs target values", "Metrics definition, accountability"],
        ]
    )

    db.h2("Skills Demonstrated")
    db.bullet("Post-breach recovery leadership and program building")
    db.bullet("NIST CSF gap analysis and maturity assessment")
    db.bullet("Risk-based initiative prioritization with weighted scoring")
    db.bullet("Security program roadmap development with dependency management")
    db.bullet("Financial modeling and ROI calculation for security investments")
    db.bullet("Board-level risk communication and executive presentation skills")
    db.bullet("HIPAA compliance awareness and regulatory risk quantification")
    db.bullet("KPI definition and accountability framework design")

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # WRAP-UP
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Summary")

    db.para(
        "In this project you built a complete security strategy and roadmap for StratShield Corp "
        "following a devastating ransomware breach. Here is what you accomplished:"
    )

    db.summary_list([
        "Documented the ransomware breach with timeline, $3.8M financial impact, and 10 root causes",
        "Conducted NIST CSF 2.0 gap analysis showing overall maturity of 1.39/5.0 with 17 critical gaps",
        "Built a risk-based prioritization engine scoring 15 initiatives across risk reduction and effort",
        "Created a 4-phase, 12-month roadmap: $340K quick wins, $560K foundation, $275K maturity, $275K strategic",
        "Developed budget justification showing $1.45M investment reduces annual risk by $1.4M with 12.4-month payback",
        "Built a board presentation with 5 slides, presentation notes, and objection-handling preparation",
        "Defined 7 measurable KPIs: MTTD < 1 hour, 100% MFA, 5 network zones, 1:200 SOC ratio, CSF 3.5/5.0",
        "Framed the investment as 38.2% of the breach cost — 'preventing one breach in 2.6 years pays for everything'",
    ])

    db.add_empty()
    db.bold_para("Key Takeaways:")
    db.bullet("A breach is a terrible thing to waste — use it to secure executive buy-in and budget")
    db.bullet("Quick wins build credibility — show visible progress in the first 90 days")
    db.bullet("Always frame security as risk reduction in dollar terms, not technical controls")
    db.bullet("The board does not need to understand SIEM or EDR — they need to understand ROI and breach probability")
    db.bullet("Every initiative must have a measurable KPI — 'improve security' is not a metric")
    db.bullet("End every board presentation with a clear ask — budget, headcount, and organizational directives")
    db.bullet("Anticipate objections (insurance, outsourcing) with prepared, data-backed responses")

    db.add_empty()
    db.para("This module completes Phase 10: Security Architecture & Strategy. You now have the skills to assess security posture, model threats, design Zero Trust architectures, and build strategic security roadmaps with board-level communication.")

    # ── NIST Mapping ──
    db.nist_table([
        ('PL-1', 'Security program planning'),
        ('PM-1', 'Information security program'),
        ('PM-9', 'Risk management strategy'),
        ('RA-3', 'Risk-informed prioritization'),
    ])

    # ── Save ──
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '10.3_Security-Strategy-Project.docx'),
        os.path.join(base, 'markdown', '10.3_Security-Strategy-Project.md'),
    )


if __name__ == '__main__':
    generate()
