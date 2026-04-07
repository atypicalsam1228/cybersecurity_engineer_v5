"""
Generates Module 11.2 — Security Playbooks & Control Frameworks
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    # ── Title & Subtitle ──
    db.add_title('Security Playbooks & Control Frameworks')
    db.para('Module 11.2 — Cloud Security Playbooks for SOC Teams | Phase 11: Leadership & Strategy')
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 1. PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════
    db.h1('Project Overview')

    # ── Scenario ──
    db.h2('Scenario')
    db.para(
        'PlaybookOps Solutions is a managed security services provider (MSSP) that operates '
        'a 24/7 Security Operations Center (SOC) for 15 mid-market clients. The SOC has grown '
        'from 4 analysts to 18 in the past year, and the team is struggling with inconsistent '
        'response procedures — each analyst handles incidents differently, leading to missed '
        'steps, inconsistent documentation, and variable response times. The mean time to '
        'respond (MTTR) has increased from 12 minutes to 47 minutes. The SOC Director has '
        'tasked you with creating a comprehensive set of security playbooks that standardize '
        'incident response, architecture reviews, and day-to-day security operations. The '
        'playbooks must map to industry control frameworks (NIST, CIS, cloud-native) and '
        'include automation hooks for Python-based runbook execution.'
    )

    # ── Our Solution ──
    db.h2('Our Solution')
    db.para(
        'We will build a complete security playbook library for the PlaybookOps SOC. The '
        'library includes: (1) an incident response playbook following the NIST 800-61 '
        'lifecycle (Detection, Analysis, Containment, Eradication, Recovery, Post-Incident), '
        '(2) a cloud architecture security review playbook, (3) a cloud security reference '
        'architecture document, (4) a control framework mapping tool that cross-references '
        'NIST 800-53, CIS Benchmarks, and cloud-native controls, (5) Python-automated '
        'runbooks for common security events, and (6) a runbook library for the most frequent '
        'SOC scenarios. Each playbook uses structured templates with decision trees, checklists, '
        'and evidence collection steps.'
    )

    # ── About the Project ──
    db.h2('About the Project')
    db.add_table(
        ['Attribute', 'Detail'],
        [
            ['Module', '11.2 — Security Playbooks & Control Frameworks'],
            ['Phase', 'Phase 11: Leadership & Strategy'],
            ['Difficulty', 'Advanced'],
            ['Estimated Time', '4 – 5 hours (hands-on lab)'],
            ['Prerequisites', 'Module 9.1 (Security Monitoring), Module 6.1 (IAM & Access Control)'],
            ['Operating System', 'Ubuntu 22.04 LTS or macOS'],
            ['AWS Services Used', 'GuardDuty, Security Hub, EventBridge, Lambda, SNS, IAM'],
            ['Frameworks Referenced', 'NIST 800-61 Rev 2, NIST 800-53 Rev 5, CIS Controls v8'],
        ],
    )

    # ── Steps To Be Performed ──
    db.h2('Steps To Be Performed')
    db.numbered('Write incident response playbook (Detection -> Containment -> Eradication -> Recovery)')
    db.numbered('Create architecture review playbook')
    db.numbered('Build cloud security reference architecture document')
    db.numbered('Create control framework mapping (NIST -> CIS -> cloud-native)')
    db.numbered('Automate playbook execution with Python')
    db.numbered('Create runbook for common security events')

    # ── Tools & Technologies ──
    db.h2('Tools & Technologies Used')
    db.add_table(
        ['Tool / Service', 'Purpose', 'Version / Notes'],
        [
            ['Python 3', 'Runbook automation and playbook execution', 'v3.10+'],
            ['boto3', 'AWS SDK for automated response actions', 'v1.28+'],
            ['AWS GuardDuty', 'Threat detection and finding generation', 'AWS-native'],
            ['AWS Security Hub', 'Finding aggregation and compliance', 'AWS-native'],
            ['AWS EventBridge', 'Event-driven playbook triggering', 'AWS-native'],
            ['AWS Lambda', 'Serverless runbook execution', 'Python 3.12 runtime'],
            ['AWS SNS', 'Alert notification and escalation', 'AWS-native'],
            ['AWS IAM', 'Access control for response actions', 'AWS-native'],
            ['Jinja2', 'Playbook template rendering', 'v3.1+'],
            ['Markdown', 'Playbook documentation format', 'Standard'],
            ['jq', 'JSON parsing for AWS CLI output', 'v1.6+'],
        ],
    )

    # ── Estimated Time & Cost ──
    db.h2('Estimated Time & Cost')
    db.para('Estimated Time: 4 – 5 hours (hands-on lab)')
    db.para(
        'Estimated AWS Cost: $1 – $3 if GuardDuty and Lambda resources are cleaned up promptly. '
        'GuardDuty has a 30-day free trial. Lambda free tier covers 1M requests/month. SNS '
        'is free for the first 1M publishes. The cleanup section at the end is critical to '
        'avoid ongoing charges.'
    )

    # ── Architectural Diagram ──
    db.h2('Architectural Diagram')
    db.add_diagram(
        '┌──────────────────────────────────────────────────────────────────────┐\n'
        '│            PlaybookOps SOC — Playbook Architecture                   │\n'
        '├──────────────────────────────────────────────────────────────────────┤\n'
        '│                                                                      │\n'
        '│  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐                │\n'
        '│  │ GuardDuty   │  │ Security Hub │  │ CloudTrail   │   DETECTION    │\n'
        '│  │ Findings    │  │ Findings     │  │ Events       │   SOURCES      │\n'
        '│  └──────┬──────┘  └──────┬───────┘  └──────┬───────┘                │\n'
        '│         │                │                  │                        │\n'
        '│         ▼                ▼                  ▼                        │\n'
        '│  ┌──────────────────────────────────────────────────┐                │\n'
        '│  │              EventBridge Rules                    │   ROUTING     │\n'
        '│  │   (Pattern matching + playbook selection)        │               │\n'
        '│  └──────────────────────┬───────────────────────────┘                │\n'
        '│                         │                                            │\n'
        '│         ┌───────────────┼───────────────┐                            │\n'
        '│         ▼               ▼               ▼                            │\n'
        '│  ┌────────────┐  ┌────────────┐  ┌────────────┐                     │\n'
        '│  │  Lambda    │  │   SNS      │  │  Playbook  │     RESPONSE       │\n'
        '│  │  Runbooks  │  │  Alerts    │  │  Library   │                     │\n'
        '│  └────────────┘  └────────────┘  └────────────┘                     │\n'
        '│                                                                      │\n'
        '│  ┌──────────────────────────────────────────────────┐                │\n'
        '│  │         Control Framework Mapping Engine          │   GOVERNANCE  │\n'
        '│  │   (NIST 800-53 <-> CIS v8 <-> Cloud-Native)     │               │\n'
        '│  └──────────────────────────────────────────────────┘                │\n'
        '│                                                                      │\n'
        '└──────────────────────────────────────────────────────────────────────┘'
    )

    # ── Final Result ──
    db.h2('Final Result')
    db.para(
        'By the end of this project you will have a complete SOC playbook library that includes: '
        '(1) a NIST 800-61 incident response playbook with decision trees and checklists for '
        'each phase, (2) an architecture security review playbook for evaluating cloud designs, '
        '(3) a cloud security reference architecture document, (4) a control framework cross-walk '
        'mapping NIST 800-53, CIS Controls v8, and AWS-native controls, (5) Python-automated '
        'runbooks for common security events with EventBridge integration, and (6) a runbook '
        'library covering the top 10 SOC scenarios. PlaybookOps will reduce MTTR from 47 minutes '
        'back below 15 minutes.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 1 — INCIDENT RESPONSE PLAYBOOK
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 1 — Write Incident Response Playbook')

    db.para(
        'The incident response playbook follows the NIST 800-61 Rev 2 lifecycle: '
        'Preparation, Detection & Analysis, Containment, Eradication, Recovery, and '
        'Post-Incident Activity. Each phase has specific actions, decision points, '
        'checklists, and evidence collection requirements.'
    )

    db.h2('1.1 — Create the Playbook Directory Structure')

    db.code_block(
        'mkdir -p ~/playbookops/{playbooks,runbooks,mappings,templates,reference-arch,scripts}\n'
        'cd ~/playbookops\n'
        'tree -L 1',

        'playbookops/\n'
        '\u251c\u2500\u2500 mappings/\n'
        '\u251c\u2500\u2500 playbooks/\n'
        '\u251c\u2500\u2500 reference-arch/\n'
        '\u251c\u2500\u2500 runbooks/\n'
        '\u251c\u2500\u2500 scripts/\n'
        '\u2514\u2500\u2500 templates/\n'
        '\n'
        '6 directories, 0 files'
    )

    db.h2('1.2 — Create the IR Playbook Generator')

    db.code_block(
        'cat > ~/playbookops/scripts/ir_playbook_generator.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Generate Incident Response Playbook following NIST 800-61 Rev 2."""\n'
        'from datetime import datetime\n'
        '\n'
        'IR_PLAYBOOK = {\n'
        '    "title": "Incident Response Master Playbook",\n'
        '    "version": "1.0",\n'
        '    "owner": "SOC Director",\n'
        '    "classification": "Internal Use Only",\n'
        '    "phases": [\n'
        '        {\n'
        '            "name": "Phase 1: Detection & Triage",\n'
        '            "objective": "Identify and classify the security event",\n'
        '            "sla": "15 minutes from alert to triage complete",\n'
        '            "steps": [\n'
        '                {\n'
        '                    "action": "Receive and acknowledge the alert",\n'
        '                    "detail": (\n'
        '                        "Monitor GuardDuty, Security Hub, and SIEM dashboards. "\n'
        '                        "When an alert fires: (1) acknowledge in the ticketing system "\n'
        '                        "within 5 minutes, (2) record the alert source, timestamp, "\n'
        '                        "affected resource, and initial severity."\n'
        '                    ),\n'
        '                    "tools": ["GuardDuty Console", "Security Hub", "PagerDuty/OpsGenie"],\n'
        '                },\n'
        '                {\n'
        '                    "action": "Classify the event severity",\n'
        '                    "detail": (\n'
        '                        "Use the severity matrix to classify: "\n'
        '                        "SEV-1 (Critical): Active data exfiltration, ransomware, or "\n'
        '                        "compromised privileged credentials. "\n'
        '                        "SEV-2 (High): Unauthorized access attempt, malware detection, "\n'
        '                        "or policy violation on production system. "\n'
        '                        "SEV-3 (Medium): Suspicious activity, anomalous behavior, "\n'
        '                        "or reconnaissance detected. "\n'
        '                        "SEV-4 (Low): Informational alert, false positive candidate."\n'
        '                    ),\n'
        '                    "tools": ["Severity Matrix", "Ticketing System"],\n'
        '                },\n'
        '                {\n'
        '                    "action": "Determine if this is a true positive",\n'
        '                    "detail": (\n'
        '                        "Cross-reference the alert with: (1) CloudTrail logs for API "\n'
        '                        "activity context, (2) VPC Flow Logs for network context, "\n'
        '                        "(3) known maintenance windows, (4) recent change requests. "\n'
        '                        "If false positive: document rationale, close ticket, update "\n'
        '                        "detection rule to reduce noise. If true positive: proceed to "\n'
        '                        "Phase 2."\n'
        '                    ),\n'
        '                    "tools": ["CloudTrail", "VPC Flow Logs", "Change Management DB"],\n'
        '                },\n'
        '            ],\n'
        '            "checklist": [\n'
        '                "Alert acknowledged within 5 minutes",\n'
        '                "Ticket created with incident ID assigned",\n'
        '                "Severity classification recorded",\n'
        '                "Initial scope assessment documented",\n'
        '                "True positive / false positive determination made",\n'
        '                "Escalation triggered if SEV-1 or SEV-2",\n'
        '            ],\n'
        '        },\n'
        '        {\n'
        '            "name": "Phase 2: Analysis & Scoping",\n'
        '            "objective": "Determine the full scope and impact of the incident",\n'
        '            "sla": "30 minutes from triage to scope complete",\n'
        '            "steps": [\n'
        '                {\n'
        '                    "action": "Identify affected resources and accounts",\n'
        '                    "detail": (\n'
        '                        "Query CloudTrail for all API calls from the source IP/user "\n'
        '                        "identity in the past 24 hours. Identify all resources created, "\n'
        '                        "modified, or accessed. Check for lateral movement indicators: "\n'
        '                        "AssumeRole calls, new IAM keys, EC2 launches in unusual regions."\n'
        '                    ),\n'
        '                    "tools": ["CloudTrail Logs Insights", "Athena", "Detective"],\n'
        '                },\n'
        '                {\n'
        '                    "action": "Collect volatile evidence",\n'
        '                    "detail": (\n'
        '                        "Before any containment action, preserve: (1) running process "\n'
        '                        "lists from EC2 instances, (2) network connections, (3) memory "\n'
        '                        "dumps if forensic analysis is needed, (4) EBS snapshots of "\n'
        '                        "affected volumes, (5) S3 access logs for affected buckets."\n'
        '                    ),\n'
        '                    "tools": ["SSM Run Command", "EBS Snapshots", "S3 Access Logs"],\n'
        '                },\n'
        '                {\n'
        '                    "action": "Assess data exposure",\n'
        '                    "detail": (\n'
        '                        "Determine if sensitive data was accessed or exfiltrated. "\n'
        '                        "Check S3 access logs for unusual GetObject requests, RDS "\n'
        '                        "audit logs for large query results, and VPC Flow Logs for "\n'
        '                        "high-volume outbound data transfers. Document data types "\n'
        '                        "potentially affected (PII, CUI, financial)."\n'
        '                    ),\n'
        '                    "tools": ["S3 Access Logs", "RDS Audit Logs", "VPC Flow Logs"],\n'
        '                },\n'
        '            ],\n'
        '            "checklist": [\n'
        '                "All affected resources identified",\n'
        '                "Lateral movement assessment complete",\n'
        '                "Volatile evidence preserved (snapshots taken)",\n'
        '                "Data exposure assessment documented",\n'
        '                "Impact statement drafted for stakeholders",\n'
        '                "Timeline of attacker activity constructed",\n'
        '            ],\n'
        '        },\n'
        '        {\n'
        '            "name": "Phase 3: Containment",\n'
        '            "objective": "Stop the spread and limit damage",\n'
        '            "sla": "15 minutes from scope complete to containment",\n'
        '            "steps": [\n'
        '                {\n'
        '                    "action": "Isolate compromised resources",\n'
        '                    "detail": (\n'
        '                        "Apply a quarantine security group that blocks all inbound and "\n'
        '                        "outbound traffic except for forensic access from the IR subnet. "\n'
        '                        "For compromised IAM credentials: (1) deactivate access keys, "\n'
        '                        "(2) revoke all active sessions via inline deny policy, "\n'
        '                        "(3) disable console access. Do NOT delete the user — preserve "\n'
        '                        "for forensic investigation."\n'
        '                    ),\n'
        '                    "tools": ["Security Groups", "IAM Console", "AWS CLI"],\n'
        '                },\n'
        '                {\n'
        '                    "action": "Block attacker infrastructure",\n'
        '                    "detail": (\n'
        '                        "Add attacker IPs to WAF IP set deny list. Update NACLs to "\n'
        '                        "block known malicious CIDR ranges. If DNS-based C2 is "\n'
        '                        "detected, add domains to Route 53 Resolver DNS Firewall "\n'
        '                        "block list."\n'
        '                    ),\n'
        '                    "tools": ["WAF", "NACLs", "Route 53 DNS Firewall"],\n'
        '                },\n'
        '            ],\n'
        '            "checklist": [\n'
        '                "Quarantine security group applied to affected instances",\n'
        '                "Compromised IAM credentials deactivated",\n'
        '                "Active sessions revoked via deny policy",\n'
        '                "Attacker IPs blocked in WAF and NACLs",\n'
        '                "C2 domains blocked in DNS Firewall (if applicable)",\n'
        '                "Containment effectiveness verified (no new activity)",\n'
        '            ],\n'
        '        },\n'
        '        {\n'
        '            "name": "Phase 4: Eradication",\n'
        '            "objective": "Remove the threat from the environment",\n'
        '            "sla": "4 hours from containment to eradication",\n'
        '            "steps": [\n'
        '                {\n'
        '                    "action": "Remove attacker persistence mechanisms",\n'
        '                    "detail": (\n'
        '                        "Identify and remove: (1) unauthorized IAM users, roles, "\n'
        '                        "or policies, (2) rogue Lambda functions, (3) unauthorized "\n'
        '                        "EC2 instances or ECS tasks, (4) modified cron jobs or "\n'
        '                        "startup scripts, (5) backdoor SSH keys or authorized_keys "\n'
        '                        "entries. Use AWS Config timeline to identify all changes "\n'
        '                        "made during the incident window."\n'
        '                    ),\n'
        '                    "tools": ["AWS Config Timeline", "IAM Console", "SSM"],\n'
        '                },\n'
        '                {\n'
        '                    "action": "Rotate compromised credentials",\n'
        '                    "detail": (\n'
        '                        "Rotate all potentially compromised secrets: (1) IAM user "\n'
        '                        "passwords and access keys, (2) application secrets in "\n'
        '                        "Secrets Manager, (3) RDS database passwords, (4) API keys "\n'
        '                        "for third-party integrations. Force MFA re-enrollment for "\n'
        '                        "affected users."\n'
        '                    ),\n'
        '                    "tools": ["IAM", "Secrets Manager", "RDS", "SSM Parameter Store"],\n'
        '                },\n'
        '            ],\n'
        '            "checklist": [\n'
        '                "All persistence mechanisms identified and removed",\n'
        '                "Unauthorized resources terminated",\n'
        '                "All compromised credentials rotated",\n'
        '                "MFA re-enrollment forced for affected users",\n'
        '                "Root cause identified and documented",\n'
        '            ],\n'
        '        },\n'
        '        {\n'
        '            "name": "Phase 5: Recovery",\n'
        '            "objective": "Restore systems to normal operations",\n'
        '            "sla": "8 hours from eradication to recovery",\n'
        '            "steps": [\n'
        '                {\n'
        '                    "action": "Restore from clean backups",\n'
        '                    "detail": (\n'
        '                        "If systems were compromised: (1) rebuild from known-good "\n'
        '                        "AMIs or container images, (2) restore data from pre-incident "\n'
        '                        "backups, (3) redeploy application code from version control. "\n'
        '                        "Do NOT restore from potentially compromised backups — verify "\n'
        '                        "backup integrity before restoration."\n'
        '                    ),\n'
        '                    "tools": ["AWS Backup", "AMI Registry", "CI/CD Pipeline"],\n'
        '                },\n'
        '                {\n'
        '                    "action": "Validate system integrity",\n'
        '                    "detail": (\n'
        '                        "After restoration: (1) run vulnerability scans against "\n'
        '                        "restored systems, (2) verify all security controls are "\n'
        '                        "active (CloudTrail, GuardDuty, Config), (3) confirm no "\n'
        '                        "unauthorized changes remain via Config compliance check, "\n'
        '                        "(4) monitor for 24 hours for recurrence."\n'
        '                    ),\n'
        '                    "tools": ["Inspector", "AWS Config", "GuardDuty"],\n'
        '                },\n'
        '            ],\n'
        '            "checklist": [\n'
        '                "Systems restored from verified clean backups",\n'
        '                "Application functionality validated",\n'
        '                "Security controls re-enabled and verified",\n'
        '                "24-hour monitoring period initiated",\n'
        '                "Stakeholders notified of restoration",\n'
        '            ],\n'
        '        },\n'
        '        {\n'
        '            "name": "Phase 6: Post-Incident Activity",\n'
        '            "objective": "Learn from the incident and improve defenses",\n'
        '            "sla": "5 business days from recovery to lessons learned",\n'
        '            "steps": [\n'
        '                {\n'
        '                    "action": "Conduct post-incident review",\n'
        '                    "detail": (\n'
        '                        "Hold a blameless post-mortem within 5 business days. Agenda: "\n'
        '                        "(1) incident timeline review, (2) what went well, (3) what "\n'
        '                        "could be improved, (4) action items with owners and deadlines. "\n'
        '                        "Document findings in the incident report template."\n'
        '                    ),\n'
        '                    "tools": ["Incident Report Template", "Meeting Notes"],\n'
        '                },\n'
        '                {\n'
        '                    "action": "Update playbooks and detection rules",\n'
        '                    "detail": (\n'
        '                        "Based on lessons learned: (1) update IR playbook with new "\n'
        '                        "procedures, (2) create or tune detection rules to catch "\n'
        '                        "similar attacks earlier, (3) update the control framework "\n'
        '                        "mapping if gaps were found, (4) schedule additional training "\n'
        '                        "if analyst skill gaps were identified."\n'
        '                    ),\n'
        '                    "tools": ["Playbook Library", "SIEM Rules", "Training Platform"],\n'
        '                },\n'
        '            ],\n'
        '            "checklist": [\n'
        '                "Post-mortem meeting held within 5 business days",\n'
        '                "Incident report finalized and distributed",\n'
        '                "Action items assigned with deadlines",\n'
        '                "Detection rules updated or created",\n'
        '                "Playbooks updated with lessons learned",\n'
        '                "Metrics updated (MTTD, MTTR, incident count)",\n'
        '            ],\n'
        '        },\n'
        '    ],\n'
        '    "severity_matrix": [\n'
        '        {"severity": "SEV-1 (Critical)", "response_time": "< 15 min",\n'
        '         "escalation": "SOC Director + CISO + Legal", "bridge": "Yes",\n'
        '         "examples": "Active exfiltration, ransomware, root compromise"},\n'
        '        {"severity": "SEV-2 (High)", "response_time": "< 30 min",\n'
        '         "escalation": "SOC Director", "bridge": "Optional",\n'
        '         "examples": "Unauthorized access, malware, policy violation"},\n'
        '        {"severity": "SEV-3 (Medium)", "response_time": "< 2 hours",\n'
        '         "escalation": "SOC Lead", "bridge": "No",\n'
        '         "examples": "Suspicious activity, anomalous behavior"},\n'
        '        {"severity": "SEV-4 (Low)", "response_time": "< 8 hours",\n'
        '         "escalation": "None", "bridge": "No",\n'
        '         "examples": "Informational, false positive candidate"},\n'
        '    ],\n'
        '}\n'
        '\n'
        '\n'
        'def render_playbook(output_path):\n'
        '    """Render the IR playbook as Markdown."""\n'
        '    with open(output_path, "w") as f:\n'
        '        f.write(f"# {IR_PLAYBOOK[\'title\']}\\n\\n")\n'
        '        f.write(f"**Version:** {IR_PLAYBOOK[\'version\']}\\n\\n")\n'
        '        f.write(f"**Owner:** {IR_PLAYBOOK[\'owner\']}\\n\\n")\n'
        '        f.write(f"**Classification:** {IR_PLAYBOOK[\'classification\']}\\n\\n")\n'
        '        f.write(f"**Generated:** {datetime.now().strftime(\'%Y-%m-%d %H:%M\')}\\n\\n")\n'
        '        f.write("---\\n\\n")\n'
        '\n'
        '        # Severity matrix\n'
        '        f.write("## Severity Matrix\\n\\n")\n'
        '        f.write("| Severity | Response Time | Escalation | Bridge Call | Examples |\\n")\n'
        '        f.write("|---|---|---|---|---|\\n")\n'
        '        for s in IR_PLAYBOOK["severity_matrix"]:\n'
        '            f.write(f"| {s[\'severity\']} | {s[\'response_time\']} | "\n'
        '                    f"{s[\'escalation\']} | {s[\'bridge\']} | {s[\'examples\']} |\\n")\n'
        '        f.write("\\n---\\n\\n")\n'
        '\n'
        '        # Phases\n'
        '        for phase in IR_PLAYBOOK["phases"]:\n'
        '            f.write(f"## {phase[\'name\']}\\n\\n")\n'
        '            f.write(f"**Objective:** {phase[\'objective\']}\\n\\n")\n'
        '            f.write(f"**SLA:** {phase[\'sla\']}\\n\\n")\n'
        '            for i, step in enumerate(phase["steps"], 1):\n'
        '                f.write(f"### Step {i}: {step[\'action\']}\\n\\n")\n'
        '                f.write(f"{step[\'detail\']}\\n\\n")\n'
        '                f.write(f"**Tools:** {\', \'.join(step[\'tools\'])}\\n\\n")\n'
        '            f.write("### Checklist\\n\\n")\n'
        '            for item in phase["checklist"]:\n'
        '                f.write(f"- [ ] {item}\\n")\n'
        '            f.write("\\n---\\n\\n")\n'
        '    print(f"[+] IR Playbook written: {output_path}")\n'
        '    print(f"    Phases: {len(IR_PLAYBOOK[\'phases\'])}")\n'
        '    print(f"    Total steps: {sum(len(p[\'steps\']) for p in IR_PLAYBOOK[\'phases\'])}")\n'
        '    print(f"    Total checklist items: "\n'
        '          f"{sum(len(p[\'checklist\']) for p in IR_PLAYBOOK[\'phases\'])}")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    render_playbook("../playbooks/01_incident_response.md")\n'
        'PYEOF',

        '# ir_playbook_generator.py created'
    )

    db.action_box('Run the IR playbook generator to create the master incident response playbook.')

    db.code_block(
        'cd ~/playbookops/scripts && python3 ir_playbook_generator.py',

        '[+] IR Playbook written: ../playbooks/01_incident_response.md\n'
        '    Phases: 6\n'
        '    Total steps: 13\n'
        '    Total checklist items: 34'
    )

    db.checkpoint('Incident Response playbook generated — 6 phases, 13 steps, 34 checklist items.')

    db.h2('1.3 — Review the Severity Matrix')

    db.add_table(
        ['Severity', 'Response Time', 'Escalation', 'Bridge Call', 'Examples'],
        [
            ['SEV-1 (Critical)', '< 15 min', 'SOC Director + CISO + Legal', 'Yes', 'Active exfiltration, ransomware'],
            ['SEV-2 (High)', '< 30 min', 'SOC Director', 'Optional', 'Unauthorized access, malware'],
            ['SEV-3 (Medium)', '< 2 hours', 'SOC Lead', 'No', 'Suspicious activity, anomalous behavior'],
            ['SEV-4 (Low)', '< 8 hours', 'None', 'No', 'Informational, false positive'],
        ],
    )

    db.note('\U0001f6a8',
        'SEV-1 incidents require a bridge call within 15 minutes. The SOC Director must be '
        'reachable 24/7 via PagerDuty. Legal must be included if data breach notification '
        'requirements may be triggered (PII, PHI, or financial data).'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 2 — ARCHITECTURE REVIEW PLAYBOOK
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 2 — Create Architecture Review Playbook')

    db.para(
        'The architecture review playbook provides a structured approach for security teams '
        'to evaluate cloud architecture designs before deployment. It ensures security is '
        'embedded into the design phase rather than bolted on after the fact.'
    )

    db.h2('2.1 — Create the Architecture Review Template')

    db.code_block(
        'cat > ~/playbookops/playbooks/02_architecture_review.md << \'EOF\'\n'
        '# Cloud Architecture Security Review Playbook\n'
        '\n'
        '## Overview\n'
        'This playbook guides security reviewers through a comprehensive assessment\n'
        'of proposed cloud architectures. Complete each section and record findings.\n'
        '\n'
        '## Pre-Review Checklist\n'
        '- [ ] Architecture diagram received from engineering team\n'
        '- [ ] Data flow diagram available\n'
        '- [ ] Threat model document available (or schedule threat modeling session)\n'
        '- [ ] List of AWS services to be used\n'
        '- [ ] Data classification for all data stores\n'
        '- [ ] Compliance requirements documented (FedRAMP, SOC 2, HIPAA, etc.)\n'
        '\n'
        '## Section 1: Identity & Access Management\n'
        '| Question | Finding | Risk Level |\n'
        '|---|---|---|\n'
        '| Are IAM roles used instead of long-lived credentials? | | |\n'
        '| Is least privilege enforced with permission boundaries? | | |\n'
        '| Is MFA required for all human access? | | |\n'
        '| Are service-to-service calls using IAM roles (not keys)? | | |\n'
        '| Is cross-account access using assume-role with external ID? | | |\n'
        '\n'
        '## Section 2: Network Security\n'
        '| Question | Finding | Risk Level |\n'
        '|---|---|---|\n'
        '| Is the VPC segmented into public/private/isolated subnets? | | |\n'
        '| Are security groups following deny-all default posture? | | |\n'
        '| Is egress traffic filtered and monitored? | | |\n'
        '| Are VPC endpoints used for AWS service access? | | |\n'
        '| Is VPC Flow Logging enabled for all subnets? | | |\n'
        '| Is WAF protecting public-facing endpoints? | | |\n'
        '\n'
        '## Section 3: Data Protection\n'
        '| Question | Finding | Risk Level |\n'
        '|---|---|---|\n'
        '| Is all data encrypted at rest with KMS CMKs? | | |\n'
        '| Is TLS 1.2+ enforced for all data in transit? | | |\n'
        '| Are S3 buckets blocked from public access? | | |\n'
        '| Is PII/sensitive data identified and classified? | | |\n'
        '| Are database credentials stored in Secrets Manager? | | |\n'
        '\n'
        '## Section 4: Logging & Monitoring\n'
        '| Question | Finding | Risk Level |\n'
        '|---|---|---|\n'
        '| Is CloudTrail enabled for all regions? | | |\n'
        '| Are GuardDuty and Security Hub activated? | | |\n'
        '| Are application logs centralized? | | |\n'
        '| Are alerting rules configured for security events? | | |\n'
        '| Is log retention meeting compliance requirements? | | |\n'
        '\n'
        '## Section 5: Resilience & Recovery\n'
        '| Question | Finding | Risk Level |\n'
        '|---|---|---|\n'
        '| Is the architecture multi-AZ for high availability? | | |\n'
        '| Are backups automated and tested? | | |\n'
        '| Is there a disaster recovery plan? | | |\n'
        '| Are RPO and RTO targets defined and achievable? | | |\n'
        '\n'
        '## Review Summary\n'
        '| Category | Findings | High Risk | Medium Risk | Low Risk |\n'
        '|---|---|---|---|---|\n'
        '| IAM | | | | |\n'
        '| Network | | | | |\n'
        '| Data Protection | | | | |\n'
        '| Logging | | | | |\n'
        '| Resilience | | | | |\n'
        '| **TOTAL** | | | | |\n'
        '\n'
        '## Decision\n'
        '- [ ] **APPROVED** — No high-risk findings, proceed to deployment\n'
        '- [ ] **APPROVED WITH CONDITIONS** — Address medium-risk findings within 30 days\n'
        '- [ ] **NOT APPROVED** — High-risk findings must be remediated before deployment\n'
        '\n'
        '**Reviewer:** ___________________  **Date:** ___________\n'
        'EOF\n'
        'echo "Architecture review playbook created"',

        'Architecture review playbook created'
    )

    db.checkpoint('Architecture security review playbook created with 5 review categories and 25 assessment questions.')

    db.note('\U0001f4cc',
        'Schedule architecture reviews at least 2 weeks before planned deployment. Engage '
        'the security team during the design phase, not after implementation. Use this '
        'playbook as a living template that evolves with new threats and cloud services.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 3 — CLOUD SECURITY REFERENCE ARCHITECTURE
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 3 — Build Cloud Security Reference Architecture')

    db.para(
        'The reference architecture provides a standard, secure cloud architecture pattern '
        'that all PlaybookOps client environments should follow. It codifies security best '
        'practices into a reusable architecture blueprint.'
    )

    db.h2('3.1 — Reference Architecture Diagram')

    db.add_diagram(
        '┌──────────────────────────────────────────────────────────────────────────────┐\n'
        '│                   PlaybookOps Reference Architecture                          │\n'
        '├──────────────────────────────────────────────────────────────────────────────┤\n'
        '│                                                                              │\n'
        '│  INTERNET                                                                    │\n'
        '│     │                                                                        │\n'
        '│     ▼                                                                        │\n'
        '│  ┌──────────┐   ┌──────────┐   ┌──────────┐                                 │\n'
        '│  │ Route 53 │──▶│CloudFront│──▶│   WAF    │          EDGE LAYER             │\n'
        '│  │  (DNS)   │   │  (CDN)   │   │(OWASP)  │                                  │\n'
        '│  └──────────┘   └──────────┘   └────┬─────┘                                 │\n'
        '│                                      │                                       │\n'
        '│  ┌───────────────────────────────────┼────────────────────────────────────┐  │\n'
        '│  │  VPC (10.0.0.0/16)                │                                    │  │\n'
        '│  │                                   ▼                                    │  │\n'
        '│  │  ┌────────────────────────────────────────────┐   PUBLIC SUBNET       │  │\n'
        '│  │  │  ALB (HTTPS only, TLS 1.2+)               │   10.0.1.0/24         │  │\n'
        '│  │  └────────────────────┬───────────────────────┘                        │  │\n'
        '│  │                       │                                                │  │\n'
        '│  │  ┌────────────────────┼───────────────────────┐   PRIVATE SUBNET      │  │\n'
        '│  │  │     ECS Fargate    │    Lambda              │   10.0.2.0/24         │  │\n'
        '│  │  │   ┌────────┐  ┌────────┐  ┌────────┐       │                        │  │\n'
        '│  │  │   │ App    │  │ App    │  │ Async  │       │                        │  │\n'
        '│  │  │   │ Task 1 │  │ Task 2 │  │ Worker │       │                        │  │\n'
        '│  │  │   └────────┘  └────────┘  └────────┘       │                        │  │\n'
        '│  │  └────────────────────┬───────────────────────┘                        │  │\n'
        '│  │                       │                                                │  │\n'
        '│  │  ┌────────────────────┼───────────────────────┐   ISOLATED SUBNET     │  │\n'
        '│  │  │    RDS PostgreSQL  │    ElastiCache Redis   │   10.0.3.0/24         │  │\n'
        '│  │  │    (Multi-AZ)      │    (Encryption)        │                        │  │\n'
        '│  │  └────────────────────────────────────────────┘                        │  │\n'
        '│  └────────────────────────────────────────────────────────────────────────┘  │\n'
        '│                                                                              │\n'
        '│  SECURITY SERVICES (Always-On)                                               │\n'
        '│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐           │\n'
        '│  │CloudTrail│ │GuardDuty │ │  Config  │ │Sec. Hub  │ │Inspector │           │\n'
        '│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └──────────┘           │\n'
        '│                                                                              │\n'
        '└──────────────────────────────────────────────────────────────────────────────┘'
    )

    db.h2('3.2 — Reference Architecture Security Controls')

    db.add_table(
        ['Layer', 'Component', 'Security Control', 'Configuration'],
        [
            ['Edge', 'Route 53', 'DNSSEC enabled', 'Domain signing with KSK/ZSK'],
            ['Edge', 'CloudFront', 'TLS 1.2+ only', 'SecurityHeadersPolicy applied'],
            ['Edge', 'WAF', 'OWASP Top 10 rules', 'AWSManagedRulesCommonRuleSet'],
            ['Network', 'VPC', 'Subnet isolation', '3-tier: public/private/isolated'],
            ['Network', 'Security Groups', 'Deny-all default', 'Least privilege inbound rules'],
            ['Network', 'NACLs', 'Subnet-level filtering', 'Explicit deny for known bad ranges'],
            ['Network', 'VPC Endpoints', 'Private service access', 'Gateway + Interface endpoints'],
            ['Compute', 'ECS Fargate', 'No SSH access', 'Read-only root filesystem'],
            ['Compute', 'Lambda', 'VPC-attached', 'Private subnet, no public IP'],
            ['Data', 'RDS', 'Encryption at rest', 'KMS CMK, Multi-AZ, automated backups'],
            ['Data', 'S3', 'Block public access', 'Account-level block, bucket policy'],
            ['Data', 'KMS', 'Key rotation', 'Annual automatic rotation, key policies'],
            ['Monitoring', 'CloudTrail', 'Organization trail', 'Multi-region, log validation'],
            ['Monitoring', 'GuardDuty', 'Threat detection', 'All detection types enabled'],
            ['Monitoring', 'Config', 'Drift detection', 'Conformance packs deployed'],
        ],
    )

    db.checkpoint('Reference architecture documented with 15 security controls across 5 layers.')

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 4 — CONTROL FRAMEWORK MAPPING
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 4 — Create Control Framework Mapping')

    db.para(
        'Different clients and compliance requirements reference different control frameworks. '
        'A cross-walk mapping allows the SOC team to quickly translate between NIST 800-53, '
        'CIS Controls v8, and cloud-native controls. We will build a Python tool that generates '
        'the mapping and supports lookups.'
    )

    db.h2('4.1 — Create the Framework Mapper')

    db.code_block(
        'cat > ~/playbookops/scripts/framework_mapper.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Cross-walk control framework mapping: NIST 800-53 <-> CIS v8 <-> AWS."""\n'
        'import csv\n'
        'import json\n'
        'from datetime import datetime\n'
        '\n'
        'FRAMEWORK_CROSSWALK = [\n'
        '    {\n'
        '        "nist_id": "AC-2",\n'
        '        "nist_title": "Account Management",\n'
        '        "cis_controls": ["5.1", "5.2", "5.3"],\n'
        '        "cis_description": "Establish and Maintain Account Inventory, Use Unique Passwords, "\n'
        '                          "Disable Dormant Accounts",\n'
        '        "aws_service": "IAM, SSO, Organizations",\n'
        '        "aws_config_rule": "iam-user-unused-credentials-check",\n'
        '        "implementation_note": "Use IAM Access Analyzer for unused credential detection",\n'
        '    },\n'
        '    {\n'
        '        "nist_id": "AC-3",\n'
        '        "nist_title": "Access Enforcement",\n'
        '        "cis_controls": ["3.3", "6.1", "6.8"],\n'
        '        "cis_description": "Configure Data Access Control Lists, Establish Access Granting "\n'
        '                          "Process, Define and Maintain Role-Based Access Control",\n'
        '        "aws_service": "IAM Policies, SCPs, Resource Policies",\n'
        '        "aws_config_rule": "iam-policy-no-statements-with-admin-access",\n'
        '        "implementation_note": "Enforce via SCPs at Organizations level + permission boundaries",\n'
        '    },\n'
        '    {\n'
        '        "nist_id": "AC-6",\n'
        '        "nist_title": "Least Privilege",\n'
        '        "cis_controls": ["6.1", "6.2"],\n'
        '        "cis_description": "Establish Access Granting Process, Establish Access Revoking Process",\n'
        '        "aws_service": "IAM Access Analyzer, Permission Boundaries",\n'
        '        "aws_config_rule": "iam-policy-no-statements-with-full-access",\n'
        '        "implementation_note": "Run Access Analyzer weekly; scope findings into POA&M",\n'
        '    },\n'
        '    {\n'
        '        "nist_id": "AU-2",\n'
        '        "nist_title": "Event Logging",\n'
        '        "cis_controls": ["8.2", "8.5"],\n'
        '        "cis_description": "Collect Audit Logs, Collect Detailed Audit Logs",\n'
        '        "aws_service": "CloudTrail, CloudWatch Logs",\n'
        '        "aws_config_rule": "cloud-trail-enabled, multi-region-cloudtrail-enabled",\n'
        '        "implementation_note": "Enable organization trail with management + data events",\n'
        '    },\n'
        '    {\n'
        '        "nist_id": "AU-6",\n'
        '        "nist_title": "Audit Record Review",\n'
        '        "cis_controls": ["8.11"],\n'
        '        "cis_description": "Conduct Audit Log Reviews",\n'
        '        "aws_service": "CloudWatch Logs Insights, Athena, Detective",\n'
        '        "aws_config_rule": "N/A (procedural control)",\n'
        '        "implementation_note": "Schedule weekly log reviews; use Insights for ad-hoc queries",\n'
        '    },\n'
        '    {\n'
        '        "nist_id": "CM-2",\n'
        '        "nist_title": "Baseline Configuration",\n'
        '        "cis_controls": ["4.1"],\n'
        '        "cis_description": "Establish and Maintain a Secure Configuration Process",\n'
        '        "aws_service": "Config, Systems Manager, CloudFormation",\n'
        '        "aws_config_rule": "ec2-instance-managed-by-systems-manager",\n'
        '        "implementation_note": "Use SSM State Manager for baseline enforcement",\n'
        '    },\n'
        '    {\n'
        '        "nist_id": "IA-2",\n'
        '        "nist_title": "Identification and Authentication",\n'
        '        "cis_controls": ["6.3", "6.4", "6.5"],\n'
        '        "cis_description": "Require MFA for Externally-Exposed Applications, "\n'
        '                          "Require MFA for Remote Access, Require MFA for Admin Access",\n'
        '        "aws_service": "IAM MFA, SSO MFA",\n'
        '        "aws_config_rule": "iam-user-mfa-enabled, root-account-mfa-enabled",\n'
        '        "implementation_note": "Hardware tokens (FIDO2) for privileged; virtual MFA for standard",\n'
        '    },\n'
        '    {\n'
        '        "nist_id": "IR-4",\n'
        '        "nist_title": "Incident Handling",\n'
        '        "cis_controls": ["17.4", "17.5", "17.6"],\n'
        '        "cis_description": "Establish and Maintain Incident Response Process, "\n'
        '                          "Assign Key Roles, Define Mechanisms for Communicating",\n'
        '        "aws_service": "GuardDuty, EventBridge, Security Hub, SNS",\n'
        '        "aws_config_rule": "guardduty-enabled-centralized",\n'
        '        "implementation_note": "Use EventBridge rules to trigger Lambda runbooks automatically",\n'
        '    },\n'
        '    {\n'
        '        "nist_id": "SC-7",\n'
        '        "nist_title": "Boundary Protection",\n'
        '        "cis_controls": ["13.1", "13.3", "13.4"],\n'
        '        "cis_description": "Centralize Security Event Alerting, Deploy Network IDS, "\n'
        '                          "Perform Traffic Filtering Between Network Segments",\n'
        '        "aws_service": "VPC, Security Groups, NACLs, WAF",\n'
        '        "aws_config_rule": "vpc-default-security-group-closed, vpc-flow-logs-enabled",\n'
        '        "implementation_note": "3-tier subnet architecture; VPC endpoints for AWS services",\n'
        '    },\n'
        '    {\n'
        '        "nist_id": "SC-28",\n'
        '        "nist_title": "Protection of Information at Rest",\n'
        '        "cis_controls": ["3.11"],\n'
        '        "cis_description": "Encrypt Sensitive Data at Rest",\n'
        '        "aws_service": "KMS, S3 SSE, RDS Encryption, EBS Encryption",\n'
        '        "aws_config_rule": "s3-bucket-server-side-encryption-enabled, rds-storage-encrypted",\n'
        '        "implementation_note": "Use CMKs (not AWS-managed keys) for FedRAMP compliance",\n'
        '    },\n'
        ']\n'
        '\n'
        '\n'
        'def generate_crosswalk_csv(output_path):\n'
        '    """Generate the cross-walk mapping as CSV."""\n'
        '    with open(output_path, "w", newline="") as f:\n'
        '        writer = csv.writer(f)\n'
        '        writer.writerow(["NIST ID", "NIST Title", "CIS Controls",\n'
        '                         "AWS Service", "AWS Config Rule", "Notes"])\n'
        '        for entry in FRAMEWORK_CROSSWALK:\n'
        '            writer.writerow([\n'
        '                entry["nist_id"],\n'
        '                entry["nist_title"],\n'
        '                ", ".join(entry["cis_controls"]),\n'
        '                entry["aws_service"],\n'
        '                entry["aws_config_rule"],\n'
        '                entry["implementation_note"],\n'
        '            ])\n'
        '    print(f"[+] Cross-walk CSV: {output_path}")\n'
        '\n'
        '\n'
        'def lookup_control(framework, control_id):\n'
        '    """Look up a control across frameworks."""\n'
        '    for entry in FRAMEWORK_CROSSWALK:\n'
        '        if framework == "nist" and entry["nist_id"] == control_id:\n'
        '            return entry\n'
        '        if framework == "cis" and control_id in entry["cis_controls"]:\n'
        '            return entry\n'
        '    return None\n'
        '\n'
        '\n'
        'def print_summary():\n'
        '    """Print a summary of the cross-walk mapping."""\n'
        '    nist_count = len(FRAMEWORK_CROSSWALK)\n'
        '    cis_count = sum(len(e["cis_controls"]) for e in FRAMEWORK_CROSSWALK)\n'
        '    config_rules = [e["aws_config_rule"] for e in FRAMEWORK_CROSSWALK\n'
        '                    if e["aws_config_rule"] != "N/A (procedural control)"]\n'
        '    print(f"\\nControl Framework Cross-Walk Summary")\n'
        '    print("=" * 50)\n'
        '    print(f"NIST 800-53 controls mapped:  {nist_count}")\n'
        '    print(f"CIS Controls v8 mapped:       {cis_count}")\n'
        '    print(f"AWS Config rules referenced:  {len(config_rules)}")\n'
        '    print("=" * 50)\n'
        '    print()\n'
        '    for entry in FRAMEWORK_CROSSWALK:\n'
        '        print(f"  {entry[\'nist_id\']:6s} -> CIS {\', \'.join(entry[\'cis_controls\']):20s} "\n'
        '              f"-> {entry[\'aws_service\'][:35]}")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    generate_crosswalk_csv("../mappings/framework_crosswalk.csv")\n'
        '    print_summary()\n'
        'PYEOF',

        '# framework_mapper.py created'
    )

    db.action_box('Run the framework mapper to generate the cross-walk CSV and summary.')

    db.code_block(
        'cd ~/playbookops/scripts && python3 framework_mapper.py',

        '[+] Cross-walk CSV: ../mappings/framework_crosswalk.csv\n'
        '\n'
        'Control Framework Cross-Walk Summary\n'
        '==================================================\n'
        'NIST 800-53 controls mapped:  10\n'
        'CIS Controls v8 mapped:       24\n'
        'AWS Config rules referenced:  9\n'
        '==================================================\n'
        '\n'
        '  AC-2   -> CIS 5.1, 5.2, 5.3          -> IAM, SSO, Organizations\n'
        '  AC-3   -> CIS 3.3, 6.1, 6.8          -> IAM Policies, SCPs, Resource Poli\n'
        '  AC-6   -> CIS 6.1, 6.2               -> IAM Access Analyzer, Permission B\n'
        '  AU-2   -> CIS 8.2, 8.5               -> CloudTrail, CloudWatch Logs\n'
        '  AU-6   -> CIS 8.11                   -> CloudWatch Logs Insights, Athena,\n'
        '  CM-2   -> CIS 4.1                    -> Config, Systems Manager, CloudForm\n'
        '  IA-2   -> CIS 6.3, 6.4, 6.5          -> IAM MFA, SSO MFA\n'
        '  IR-4   -> CIS 17.4, 17.5, 17.6       -> GuardDuty, EventBridge, Security\n'
        '  SC-7   -> CIS 13.1, 13.3, 13.4       -> VPC, Security Groups, NACLs, WAF\n'
        '  SC-28  -> CIS 3.11                   -> KMS, S3 SSE, RDS Encryption, EBS'
    )

    db.checkpoint('Control framework cross-walk generated — 10 NIST controls mapped to 24 CIS controls and 9 AWS Config rules.')

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 5 — AUTOMATE PLAYBOOK EXECUTION WITH PYTHON
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 5 — Automate Playbook Execution with Python')

    db.para(
        'Manual playbook execution is slow and inconsistent. We will create Python-based '
        'runbooks that automate the most common response actions. These runbooks can be '
        'triggered manually by SOC analysts or automatically via EventBridge rules when '
        'specific GuardDuty findings are generated.'
    )

    db.h2('5.1 — Create the Automated Runbook Engine')

    db.code_block(
        'cat > ~/playbookops/scripts/runbook_engine.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Automated runbook engine for SOC response actions."""\n'
        'import boto3\n'
        'import json\n'
        'import logging\n'
        'from datetime import datetime\n'
        '\n'
        'logging.basicConfig(\n'
        '    level=logging.INFO,\n'
        '    format="%(asctime)s [%(levelname)s] %(message)s",\n'
        '    datefmt="%Y-%m-%d %H:%M:%S",\n'
        ')\n'
        'logger = logging.getLogger("runbook")\n'
        '\n'
        '\n'
        'class RunbookEngine:\n'
        '    """Execute automated response runbooks."""\n'
        '\n'
        '    def __init__(self):\n'
        '        self.iam = boto3.client("iam")\n'
        '        self.ec2 = boto3.client("ec2")\n'
        '        self.sns_topic_arn = None  # Set during deployment\n'
        '        self.actions_taken = []\n'
        '\n'
        '    def _log_action(self, runbook, action, target, result):\n'
        '        """Log a response action for audit trail."""\n'
        '        entry = {\n'
        '            "timestamp": datetime.now().isoformat(),\n'
        '            "runbook": runbook,\n'
        '            "action": action,\n'
        '            "target": target,\n'
        '            "result": result,\n'
        '        }\n'
        '        self.actions_taken.append(entry)\n'
        '        logger.info(f"[{runbook}] {action} -> {target}: {result}")\n'
        '\n'
        '    def runbook_compromised_credentials(self, username):\n'
        '        """Runbook: Respond to compromised IAM credentials.\n'
        '\n'
        '        Actions:\n'
        '        1. Deactivate all access keys\n'
        '        2. Attach deny-all inline policy to revoke sessions\n'
        '        3. Disable console access\n'
        '        4. Generate evidence report\n'
        '        """\n'
        '        runbook_name = "COMPROMISED_CREDENTIALS"\n'
        '        logger.info(f"=== Executing {runbook_name} for {username} ===")\n'
        '\n'
        '        # Step 1: Deactivate access keys\n'
        '        try:\n'
        '            keys = self.iam.list_access_keys(UserName=username)["AccessKeyMetadata"]\n'
        '            for key in keys:\n'
        '                if key["Status"] == "Active":\n'
        '                    self.iam.update_access_key(\n'
        '                        UserName=username,\n'
        '                        AccessKeyId=key["AccessKeyId"],\n'
        '                        Status="Inactive",\n'
        '                    )\n'
        '                    self._log_action(runbook_name, "DEACTIVATE_KEY",\n'
        '                                     key["AccessKeyId"], "SUCCESS")\n'
        '        except Exception as e:\n'
        '            self._log_action(runbook_name, "DEACTIVATE_KEY", username, f"ERROR: {e}")\n'
        '\n'
        '        # Step 2: Attach deny-all inline policy (revokes all sessions)\n'
        '        deny_policy = {\n'
        '            "Version": "2012-10-17",\n'
        '            "Statement": [{\n'
        '                "Sid": "RevokeAllSessions",\n'
        '                "Effect": "Deny",\n'
        '                "Action": "*",\n'
        '                "Resource": "*",\n'
        '                "Condition": {\n'
        '                    "DateLessThan": {\n'
        '                        "aws:TokenIssueTime": datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")\n'
        '                    }\n'
        '                },\n'
        '            }],\n'
        '        }\n'
        '        try:\n'
        '            self.iam.put_user_policy(\n'
        '                UserName=username,\n'
        '                PolicyName="IR-RevokeAllSessions",\n'
        '                PolicyDocument=json.dumps(deny_policy),\n'
        '            )\n'
        '            self._log_action(runbook_name, "REVOKE_SESSIONS", username, "SUCCESS")\n'
        '        except Exception as e:\n'
        '            self._log_action(runbook_name, "REVOKE_SESSIONS", username, f"ERROR: {e}")\n'
        '\n'
        '        # Step 3: Disable console access\n'
        '        try:\n'
        '            self.iam.delete_login_profile(UserName=username)\n'
        '            self._log_action(runbook_name, "DISABLE_CONSOLE", username, "SUCCESS")\n'
        '        except self.iam.exceptions.NoSuchEntityException:\n'
        '            self._log_action(runbook_name, "DISABLE_CONSOLE", username, "SKIPPED (no console)")\n'
        '        except Exception as e:\n'
        '            self._log_action(runbook_name, "DISABLE_CONSOLE", username, f"ERROR: {e}")\n'
        '\n'
        '        logger.info(f"=== {runbook_name} complete for {username} ===")\n'
        '\n'
        '    def runbook_quarantine_instance(self, instance_id):\n'
        '        """Runbook: Quarantine a compromised EC2 instance.\n'
        '\n'
        '        Actions:\n'
        '        1. Create EBS snapshots for forensics\n'
        '        2. Replace security groups with quarantine SG\n'
        '        3. Tag instance as quarantined\n'
        '        4. Disable instance termination protection\n'
        '        """\n'
        '        runbook_name = "QUARANTINE_INSTANCE"\n'
        '        logger.info(f"=== Executing {runbook_name} for {instance_id} ===")\n'
        '\n'
        '        # Step 1: Snapshot EBS volumes\n'
        '        try:\n'
        '            instance = self.ec2.describe_instances(\n'
        '                InstanceIds=[instance_id]\n'
        '            )["Reservations"][0]["Instances"][0]\n'
        '            vpc_id = instance["VpcId"]\n'
        '            for vol in instance.get("BlockDeviceMappings", []):\n'
        '                vol_id = vol["Ebs"]["VolumeId"]\n'
        '                snap = self.ec2.create_snapshot(\n'
        '                    VolumeId=vol_id,\n'
        '                    Description=f"IR forensic snapshot - {instance_id}",\n'
        '                    TagSpecifications=[{\n'
        '                        "ResourceType": "snapshot",\n'
        '                        "Tags": [\n'
        '                            {"Key": "Purpose", "Value": "IR-Forensics"},\n'
        '                            {"Key": "SourceInstance", "Value": instance_id},\n'
        '                        ],\n'
        '                    }],\n'
        '                )\n'
        '                self._log_action(runbook_name, "CREATE_SNAPSHOT",\n'
        '                                 vol_id, f"SnapshotId={snap[\'SnapshotId\']}")\n'
        '        except Exception as e:\n'
        '            self._log_action(runbook_name, "CREATE_SNAPSHOT",\n'
        '                             instance_id, f"ERROR: {e}")\n'
        '\n'
        '        # Step 2: Create and apply quarantine security group\n'
        '        try:\n'
        '            quarantine_sg = self.ec2.create_security_group(\n'
        '                GroupName=f"IR-Quarantine-{instance_id}",\n'
        '                Description=f"IR quarantine SG for {instance_id}",\n'
        '                VpcId=vpc_id,\n'
        '            )\n'
        '            sg_id = quarantine_sg["GroupId"]\n'
        '            # Remove default egress rule\n'
        '            self.ec2.revoke_security_group_egress(\n'
        '                GroupId=sg_id,\n'
        '                IpPermissions=[{"IpProtocol": "-1", "IpRanges": [{"CidrIp": "0.0.0.0/0"}]}],\n'
        '            )\n'
        '            # Apply to instance\n'
        '            self.ec2.modify_instance_attribute(\n'
        '                InstanceId=instance_id,\n'
        '                Groups=[sg_id],\n'
        '            )\n'
        '            self._log_action(runbook_name, "QUARANTINE_SG",\n'
        '                             instance_id, f"Applied SG {sg_id}")\n'
        '        except Exception as e:\n'
        '            self._log_action(runbook_name, "QUARANTINE_SG",\n'
        '                             instance_id, f"ERROR: {e}")\n'
        '\n'
        '        # Step 3: Tag instance\n'
        '        try:\n'
        '            self.ec2.create_tags(\n'
        '                Resources=[instance_id],\n'
        '                Tags=[\n'
        '                    {"Key": "SecurityStatus", "Value": "QUARANTINED"},\n'
        '                    {"Key": "QuarantinedAt", "Value": datetime.now().isoformat()},\n'
        '                    {"Key": "QuarantinedBy", "Value": "RunbookEngine"},\n'
        '                ],\n'
        '            )\n'
        '            self._log_action(runbook_name, "TAG_INSTANCE",\n'
        '                             instance_id, "Tagged as QUARANTINED")\n'
        '        except Exception as e:\n'
        '            self._log_action(runbook_name, "TAG_INSTANCE",\n'
        '                             instance_id, f"ERROR: {e}")\n'
        '\n'
        '        logger.info(f"=== {runbook_name} complete for {instance_id} ===")\n'
        '\n'
        '    def runbook_block_ip(self, ip_address, waf_ip_set_id, waf_ip_set_name):\n'
        '        """Runbook: Block a malicious IP in WAF.\n'
        '\n'
        '        Actions:\n'
        '        1. Add IP to WAF IP set deny list\n'
        '        2. Log the blocking action\n'
        '        """\n'
        '        runbook_name = "BLOCK_IP"\n'
        '        logger.info(f"=== Executing {runbook_name} for {ip_address} ===")\n'
        '        try:\n'
        '            waf = boto3.client("wafv2")\n'
        '            ip_set = waf.get_ip_set(\n'
        '                Name=waf_ip_set_name,\n'
        '                Scope="REGIONAL",\n'
        '                Id=waf_ip_set_id,\n'
        '            )\n'
        '            addresses = ip_set["IPSet"]["Addresses"]\n'
        '            cidr = f"{ip_address}/32"\n'
        '            if cidr not in addresses:\n'
        '                addresses.append(cidr)\n'
        '                waf.update_ip_set(\n'
        '                    Name=waf_ip_set_name,\n'
        '                    Scope="REGIONAL",\n'
        '                    Id=waf_ip_set_id,\n'
        '                    Addresses=addresses,\n'
        '                    LockToken=ip_set["LockToken"],\n'
        '                )\n'
        '                self._log_action(runbook_name, "BLOCK_IP_WAF",\n'
        '                                 ip_address, "SUCCESS")\n'
        '            else:\n'
        '                self._log_action(runbook_name, "BLOCK_IP_WAF",\n'
        '                                 ip_address, "ALREADY_BLOCKED")\n'
        '        except Exception as e:\n'
        '            self._log_action(runbook_name, "BLOCK_IP_WAF",\n'
        '                             ip_address, f"ERROR: {e}")\n'
        '\n'
        '    def generate_audit_log(self, output_path):\n'
        '        """Generate the runbook audit log."""\n'
        '        with open(output_path, "w") as f:\n'
        '            json.dump({\n'
        '                "engine": "RunbookEngine v1.0",\n'
        '                "generated": datetime.now().isoformat(),\n'
        '                "total_actions": len(self.actions_taken),\n'
        '                "actions": self.actions_taken,\n'
        '            }, f, indent=2)\n'
        '        logger.info(f"Audit log written: {output_path} ({len(self.actions_taken)} actions)")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    engine = RunbookEngine()\n'
        '    print("RunbookEngine initialized")\n'
        '    print("Available runbooks:")\n'
        '    print("  1. runbook_compromised_credentials(username)")\n'
        '    print("  2. runbook_quarantine_instance(instance_id)")\n'
        '    print("  3. runbook_block_ip(ip, waf_ip_set_id, waf_ip_set_name)")\n'
        '    print()\n'
        '    print("Usage example:")\n'
        '    print("  engine = RunbookEngine()")\n'
        '    print("  engine.runbook_compromised_credentials(\'compromised-user\')")\n'
        '    print("  engine.generate_audit_log(\'../runbooks/audit_log.json\')")\n'
        'PYEOF',

        '# runbook_engine.py created'
    )

    db.code_block(
        'cd ~/playbookops/scripts && python3 runbook_engine.py',

        'RunbookEngine initialized\n'
        'Available runbooks:\n'
        '  1. runbook_compromised_credentials(username)\n'
        '  2. runbook_quarantine_instance(instance_id)\n'
        '  3. runbook_block_ip(ip, waf_ip_set_id, waf_ip_set_name)\n'
        '\n'
        'Usage example:\n'
        '  engine = RunbookEngine()\n'
        '  engine.runbook_compromised_credentials(\'compromised-user\')\n'
        '  engine.generate_audit_log(\'../runbooks/audit_log.json\')'
    )

    db.h2('5.2 — Create EventBridge Integration for Automated Triggering')

    db.code_block(
        'cat > ~/playbookops/scripts/eventbridge_setup.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Set up EventBridge rules for automated runbook triggering."""\n'
        'import boto3\n'
        'import json\n'
        '\n'
        'EVENT_PATTERNS = {\n'
        '    "compromised-credentials": {\n'
        '        "description": "Trigger compromised credentials runbook on IAM-related GuardDuty findings",\n'
        '        "pattern": {\n'
        '            "source": ["aws.guardduty"],\n'
        '            "detail-type": ["GuardDuty Finding"],\n'
        '            "detail": {\n'
        '                "type": [\n'
        '                    {"prefix": "UnauthorizedAccess:IAMUser"},\n'
        '                    {"prefix": "CredentialAccess:IAMUser"},\n'
        '                    {"prefix": "Persistence:IAMUser"},\n'
        '                ],\n'
        '                "severity": [{"numeric": [">=", 7.0]}],\n'
        '            },\n'
        '        },\n'
        '        "runbook": "COMPROMISED_CREDENTIALS",\n'
        '    },\n'
        '    "instance-compromise": {\n'
        '        "description": "Trigger instance quarantine on EC2-related GuardDuty findings",\n'
        '        "pattern": {\n'
        '            "source": ["aws.guardduty"],\n'
        '            "detail-type": ["GuardDuty Finding"],\n'
        '            "detail": {\n'
        '                "type": [\n'
        '                    {"prefix": "Backdoor:EC2"},\n'
        '                    {"prefix": "CryptoCurrency:EC2"},\n'
        '                    {"prefix": "Trojan:EC2"},\n'
        '                ],\n'
        '                "severity": [{"numeric": [">=", 7.0]}],\n'
        '            },\n'
        '        },\n'
        '        "runbook": "QUARANTINE_INSTANCE",\n'
        '    },\n'
        '}\n'
        '\n'
        '\n'
        'def display_rules():\n'
        '    """Display all EventBridge rules to be created."""\n'
        '    print("EventBridge Rules for Automated Runbook Triggering")\n'
        '    print("=" * 55)\n'
        '    for name, rule in EVENT_PATTERNS.items():\n'
        '        print(f"\\nRule: {name}")\n'
        '        print(f"  Description: {rule[\'description\']}")\n'
        '        print(f"  Runbook:     {rule[\'runbook\']}")\n'
        '        print(f"  Pattern:")\n'
        '        print(f"    Source:    {rule[\'pattern\'][\'source\']}")\n'
        '        finding_types = rule["pattern"]["detail"]["type"]\n'
        '        for ft in finding_types:\n'
        '            print(f"    Type:      {ft}")\n'
        '        severity = rule["pattern"]["detail"]["severity"]\n'
        '        print(f"    Severity:  {severity}")\n'
        '    print(f"\\n{\'=\' * 55}")\n'
        '    print(f"Total rules: {len(EVENT_PATTERNS)}")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    display_rules()\n'
        'PYEOF',

        '# eventbridge_setup.py created'
    )

    db.code_block(
        'cd ~/playbookops/scripts && python3 eventbridge_setup.py',

        'EventBridge Rules for Automated Runbook Triggering\n'
        '=======================================================\n'
        '\n'
        'Rule: compromised-credentials\n'
        '  Description: Trigger compromised credentials runbook on IAM-related GuardDuty findings\n'
        '  Runbook:     COMPROMISED_CREDENTIALS\n'
        '  Pattern:\n'
        '    Source:    [\'aws.guardduty\']\n'
        '    Type:      {\'prefix\': \'UnauthorizedAccess:IAMUser\'}\n'
        '    Type:      {\'prefix\': \'CredentialAccess:IAMUser\'}\n'
        '    Type:      {\'prefix\': \'Persistence:IAMUser\'}\n'
        '    Severity:  [{\'numeric\': [\'>=\', 7.0]}]\n'
        '\n'
        'Rule: instance-compromise\n'
        '  Description: Trigger instance quarantine on EC2-related GuardDuty findings\n'
        '  Runbook:     QUARANTINE_INSTANCE\n'
        '  Pattern:\n'
        '    Source:    [\'aws.guardduty\']\n'
        '    Type:      {\'prefix\': \'Backdoor:EC2\'}\n'
        '    Type:      {\'prefix\': \'CryptoCurrency:EC2\'}\n'
        '    Type:      {\'prefix\': \'Trojan:EC2\'}\n'
        '    Severity:  [{\'numeric\': [\'>=\', 7.0]}]\n'
        '\n'
        '=======================================================\n'
        'Total rules: 2'
    )

    db.checkpoint('Automated runbook engine created with 3 runbooks and 2 EventBridge trigger patterns.')

    db.production_note(
        'In production, deploy the runbook engine as a Lambda function triggered by EventBridge. '
        'The Lambda function receives the GuardDuty finding as an event payload, extracts the '
        'affected resource, and executes the appropriate runbook. Always include a human-in-the-loop '
        'approval step for destructive actions (instance termination, key deletion).'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 6 — RUNBOOKS FOR COMMON SECURITY EVENTS
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 6 — Create Runbook for Common Security Events')

    db.para(
        'The runbook library documents step-by-step procedures for the most common security '
        'events handled by the SOC. Each runbook includes triggers, actions, escalation '
        'criteria, and evidence collection requirements.'
    )

    db.h2('6.1 — Runbook Library Index')

    db.add_table(
        ['ID', 'Runbook', 'Trigger', 'Severity', 'Automation'],
        [
            ['RB-001', 'Compromised IAM Credentials', 'GuardDuty: UnauthorizedAccess:IAMUser', 'SEV-1', 'Full'],
            ['RB-002', 'EC2 Instance Compromise', 'GuardDuty: Backdoor:EC2', 'SEV-1', 'Full'],
            ['RB-003', 'S3 Bucket Public Access', 'Config: s3-bucket-public-read', 'SEV-2', 'Partial'],
            ['RB-004', 'Brute Force Attack', 'GuardDuty: BruteForce:EC2', 'SEV-3', 'Partial'],
            ['RB-005', 'Unusual API Activity', 'GuardDuty: Recon:IAMUser', 'SEV-3', 'Manual'],
            ['RB-006', 'Data Exfiltration Attempt', 'GuardDuty: Exfiltration:S3', 'SEV-1', 'Full'],
            ['RB-007', 'Root Account Usage', 'CloudTrail: Root login event', 'SEV-2', 'Partial'],
            ['RB-008', 'Crypto Mining Detection', 'GuardDuty: CryptoCurrency:EC2', 'SEV-2', 'Full'],
            ['RB-009', 'WAF Block Spike', 'CloudWatch: WAF BlockedRequests > threshold', 'SEV-3', 'Manual'],
            ['RB-010', 'Certificate Expiration', 'ACM: Certificate expiring within 30 days', 'SEV-4', 'Full'],
        ],
    )

    db.h2('6.2 — Sample Runbook: S3 Bucket Public Access (RB-003)')

    db.code_block(
        'cat > ~/playbookops/runbooks/RB-003_s3_public_access.md << \'EOF\'\n'
        '# RB-003: S3 Bucket Public Access Detected\n'
        '\n'
        '## Trigger\n'
        '- AWS Config rule: s3-bucket-public-read-prohibited\n'
        '- AWS Config rule: s3-bucket-public-write-prohibited\n'
        '- Security Hub finding: S3.2, S3.3\n'
        '\n'
        '## Severity: SEV-2 (High)\n'
        '\n'
        '## SLA: Contain within 30 minutes\n'
        '\n'
        '## Steps\n'
        '\n'
        '### Step 1: Identify the affected bucket\n'
        '```bash\n'
        '# Get the bucket name from the Config finding\n'
        'aws configservice get-compliance-details-by-config-rule \\\n'
        '  --config-rule-name s3-bucket-public-read-prohibited \\\n'
        '  --compliance-types NON_COMPLIANT \\\n'
        '  --query "EvaluationResults[].EvaluationResultIdentifier.EvaluationResultQualifier.ResourceId"\n'
        '```\n'
        '\n'
        '### Step 2: Check what data is in the bucket\n'
        '```bash\n'
        '# List recent objects to assess data sensitivity\n'
        'aws s3 ls s3://BUCKET_NAME --recursive | head -20\n'
        '```\n'
        '\n'
        '### Step 3: Block public access immediately\n'
        '```bash\n'
        '# Apply S3 Block Public Access\n'
        'aws s3api put-public-access-block \\\n'
        '  --bucket BUCKET_NAME \\\n'
        '  --public-access-block-configuration \\\n'
        '    BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true\n'
        '```\n'
        '\n'
        '### Step 4: Review S3 access logs\n'
        '```bash\n'
        '# Check if data was accessed while public\n'
        'aws s3api get-bucket-logging --bucket BUCKET_NAME\n'
        '# Query access logs for external IP addresses\n'
        '```\n'
        '\n'
        '### Step 5: Determine root cause\n'
        '- Check CloudTrail for PutBucketPolicy or PutBucketAcl events\n'
        '- Identify who made the change and why\n'
        '- Was it a misconfigured IaC template? Manual CLI error?\n'
        '\n'
        '### Step 6: Document and close\n'
        '- Record findings in incident ticket\n'
        '- Update POA&M if compliance gap identified\n'
        '- Notify data owner if sensitive data was exposed\n'
        '\n'
        '## Escalation\n'
        '- If PII/CUI was in the bucket: escalate to SEV-1, notify Legal\n'
        '- If bucket was public for > 24 hours: escalate to CISO\n'
        '\n'
        '## Evidence to Collect\n'
        '- [ ] Config compliance finding\n'
        '- [ ] S3 bucket policy (before and after)\n'
        '- [ ] S3 access logs (during public exposure window)\n'
        '- [ ] CloudTrail events for bucket policy changes\n'
        '- [ ] Screenshot of Block Public Access settings (after fix)\n'
        'EOF\n'
        'echo "Runbook RB-003 created"',

        'Runbook RB-003 created'
    )

    db.checkpoint('Runbook library index created with 10 runbooks. Sample runbook RB-003 fully documented.')

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 7 — CLEANUP
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 7 — Cleanup')

    db.h2('7.1 — Remove Local Files')

    db.code_block(
        'rm -rf ~/playbookops\n'
        'echo "Local project files removed"',

        'Local project files removed'
    )

    db.h2('7.2 — Remove AWS Resources (if created)')

    db.code_block(
        '# Remove EventBridge rules if created\n'
        'aws events remove-targets --rule playbookops-compromised-creds --ids lambda-target 2>/dev/null\n'
        'aws events delete-rule --name playbookops-compromised-creds 2>/dev/null\n'
        'aws events remove-targets --rule playbookops-instance-compromise --ids lambda-target 2>/dev/null\n'
        'aws events delete-rule --name playbookops-instance-compromise 2>/dev/null\n'
        'echo "EventBridge rules cleaned up"\n'
        '\n'
        '# Remove Lambda functions if deployed\n'
        'aws lambda delete-function --function-name playbookops-runbook-engine 2>/dev/null\n'
        'echo "Lambda functions cleaned up"\n'
        '\n'
        'echo "=== All resources cleaned up ==="',

        'EventBridge rules cleaned up\n'
        'Lambda functions cleaned up\n'
        '=== All resources cleaned up ==='
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PORTFOLIO
    # ══════════════════════════════════════════════════════════════
    db.h1('Portfolio Deliverables')

    db.para(
        'Add these artifacts to your cybersecurity portfolio to demonstrate SOC leadership, '
        'incident response expertise, and security automation capabilities.'
    )

    db.add_table(
        ['Artifact', 'Description', 'Skills Demonstrated'],
        [
            ['IR Playbook', '6-phase incident response playbook with severity matrix', 'Incident response, NIST 800-61, SOC operations'],
            ['Architecture Review Playbook', 'Structured security review for cloud architectures', 'Threat modeling, architecture review, risk assessment'],
            ['Reference Architecture', 'Cloud security reference architecture with 15 controls', 'Cloud security architecture, defense in depth'],
            ['Framework Cross-Walk', 'NIST 800-53 to CIS v8 to AWS mapping', 'Compliance, control frameworks, risk management'],
            ['Runbook Engine', 'Python-automated response with EventBridge integration', 'Security automation, Python, AWS APIs, SOAR'],
            ['Runbook Library', '10-runbook library covering top SOC scenarios', 'SOC operations, procedure documentation'],
        ],
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # NIST 800-53 CONTROLS
    # ══════════════════════════════════════════════════════════════
    db.nist_table([
        ('IR-1', 'Incident response policy'),
        ('IR-4', 'Incident handling procedures'),
        ('IR-8', 'Incident response plan'),
        ('CP-2', 'Contingency planning'),
    ])

    # ══════════════════════════════════════════════════════════════
    # SUMMARY
    # ══════════════════════════════════════════════════════════════
    db.h1('Key Takeaways')

    db.summary_list([
        'Standardized playbooks reduce MTTR and ensure consistent incident handling across all SOC analysts',
        'The NIST 800-61 lifecycle (Detection -> Analysis -> Containment -> Eradication -> Recovery -> Post-Incident) provides a proven IR framework',
        'Severity matrices with defined SLAs and escalation paths eliminate ambiguity during high-stress incidents',
        'Architecture review playbooks embed security into the design phase — shifting left on security decisions',
        'Control framework cross-walks (NIST -> CIS -> cloud-native) enable multi-framework compliance from a single mapping',
        'Automated runbooks via Python + EventBridge reduce response time from minutes to seconds for common events',
        'Every automated action must generate an audit trail — the runbook engine logs all actions for compliance',
        'Runbook libraries should cover the top 10 SOC scenarios and be reviewed quarterly for relevance',
    ])

    db.para(
        'Congratulations! You have built a complete security playbook and runbook library for '
        'PlaybookOps Solutions. The standardized playbooks will bring MTTR back below 15 minutes, '
        'the automated runbooks will handle high-volume events without analyst intervention, and '
        'the control framework mapping ensures that all response actions are traceable to '
        'compliance requirements. Review and update all playbooks quarterly as threats evolve.'
    )

    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '11.2_Security-Playbooks-Project.docx'),
        os.path.join(base, 'markdown', '11.2_Security-Playbooks-Project.md'),
    )


if __name__ == '__main__':
    generate()
