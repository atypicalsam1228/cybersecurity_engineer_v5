"""
Generates Module 11.1 — Governance & Compliance
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    # ── Title & Subtitle ──
    db.add_title('Governance & Compliance')
    db.para('Module 11.1 — FedRAMP Moderate Audit Preparation | Phase 11: Leadership & Strategy')
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 1. PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════
    db.h1('Project Overview')

    # ── Scenario ──
    db.h2('Scenario')
    db.para(
        'ComplianceFirst Federal is a cloud service provider (CSP) that delivers a SaaS-based '
        'case management platform to multiple federal agencies. The platform processes Controlled '
        'Unclassified Information (CUI) at the Moderate impact level and is hosted entirely on '
        'AWS GovCloud. After two years of operating under a provisional ATO, ComplianceFirst must '
        'now prepare for its first full FedRAMP Moderate assessment conducted by a Third-Party '
        'Assessment Organization (3PAO). The assessment is scheduled in 90 days. The CISO has '
        'tasked you with leading the audit preparation effort: mapping NIST 800-53 Rev 5 controls '
        'to existing cloud configurations, drafting System Security Plan (SSP) sections, building '
        'control implementation statements (CIS), assembling audit evidence packages, creating '
        'a Plan of Action and Milestones (POA&M) tracker, and automating evidence collection '
        'with Python. Your deliverables will be reviewed by the 3PAO and must meet FedRAMP '
        'documentation standards.'
    )

    # ── Our Solution ──
    db.h2('Our Solution')
    db.para(
        'We will build a complete FedRAMP Moderate audit preparation package from scratch. '
        'The approach follows the FedRAMP authorization lifecycle: (1) document the system '
        'boundary and data flows, (2) map all 325 NIST 800-53 Moderate baseline controls to '
        'AWS services and configurations, (3) write control implementation statements in '
        'FedRAMP-accepted format, (4) collect and package audit evidence programmatically, '
        '(5) create and manage a POA&M for any gaps, and (6) prepare for the 3PAO assessment '
        'by reviewing readiness checklists. Python scripts automate evidence collection from '
        'AWS APIs, reducing manual effort and ensuring evidence is current at assessment time.'
    )

    # ── About the Project ──
    db.h2('About the Project')
    db.add_table(
        ['Attribute', 'Detail'],
        [
            ['Module', '11.1 — Governance & Compliance'],
            ['Phase', 'Phase 11: Leadership & Strategy'],
            ['Difficulty', 'Advanced'],
            ['Estimated Time', '4 – 6 hours (hands-on lab)'],
            ['Prerequisites', 'Module 3.1 (Cloud Foundations), Module 6.1 (IAM & Access Control)'],
            ['Operating System', 'Ubuntu 22.04 LTS or macOS with AWS CLI'],
            ['AWS Services Used', 'AWS Config, IAM, CloudTrail, S3, KMS, VPC, CloudWatch, Security Hub'],
            ['Compliance Framework', 'FedRAMP Moderate (NIST 800-53 Rev 5 baseline)'],
        ],
    )

    # ── Steps To Be Performed ──
    db.h2('Steps To Be Performed')
    db.numbered('Map NIST 800-53 controls to cloud configurations')
    db.numbered('Create System Security Plan (SSP) sections')
    db.numbered('Build control implementation statements')
    db.numbered('Prepare audit evidence packages')
    db.numbered('Create POA&M tracker')
    db.numbered('Automate compliance evidence collection with Python scripts')
    db.numbered('Review third-party assessor (3PAO) requirements')

    # ── Tools & Technologies ──
    db.h2('Tools & Technologies Used')
    db.add_table(
        ['Tool / Service', 'Purpose', 'Version / Notes'],
        [
            ['AWS CLI', 'Interact with AWS APIs for evidence collection', 'v2.15+'],
            ['AWS Config', 'Evaluate resource compliance against rules', 'AWS-native'],
            ['AWS Security Hub', 'Aggregate compliance findings across accounts', 'AWS-native'],
            ['AWS CloudTrail', 'Audit trail for API activity logging', 'AWS-native'],
            ['AWS IAM', 'Identity and access management controls', 'AWS-native'],
            ['AWS KMS', 'Encryption key management for data-at-rest', 'AWS-native'],
            ['Python 3', 'Automation scripts for evidence collection', 'v3.10+'],
            ['boto3', 'AWS SDK for Python', 'v1.28+'],
            ['pandas', 'Data manipulation for compliance reports', 'v2.0+'],
            ['Jinja2', 'Templating engine for SSP document generation', 'v3.1+'],
            ['jq', 'JSON parsing for AWS CLI output', 'v1.6+'],
        ],
    )

    # ── Estimated Time & Cost ──
    db.h2('Estimated Time & Cost')
    db.para('Estimated Time: 4 – 6 hours (hands-on lab)')
    db.para(
        'Estimated AWS Cost: $2 – $5 if AWS Config and Security Hub resources are cleaned up '
        'promptly. AWS Config rules incur per-evaluation charges. Security Hub has a 30-day '
        'free trial. CloudTrail management events are free. The cleanup section at the end is '
        'critical to avoid ongoing charges.'
    )

    # ── Architectural Diagram ──
    db.h2('Architectural Diagram')
    db.add_diagram(
        '┌──────────────────────────────────────────────────────────────────────┐\n'
        '│           ComplianceFirst Federal — FedRAMP Audit Prep               │\n'
        '├──────────────────────────────────────────────────────────────────────┤\n'
        '│                                                                      │\n'
        '│  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐                │\n'
        '│  │ AWS Config  │  │ CloudTrail   │  │ Security Hub │   EVIDENCE     │\n'
        '│  │ Rules       │  │ Logs         │  │ Findings     │   SOURCES      │\n'
        '│  └──────┬──────┘  └──────┬───────┘  └──────┬───────┘                │\n'
        '│         │                │                  │                        │\n'
        '│         ▼                ▼                  ▼                        │\n'
        '│  ┌──────────────────────────────────────────────────┐                │\n'
        '│  │        Python Evidence Collector Scripts          │   AUTOMATION  │\n'
        '│  │   (boto3 + pandas + Jinja2 templates)            │               │\n'
        '│  └──────────────────────┬───────────────────────────┘                │\n'
        '│                         │                                            │\n'
        '│         ┌───────────────┼───────────────┐                            │\n'
        '│         ▼               ▼               ▼                            │\n'
        '│  ┌────────────┐  ┌────────────┐  ┌────────────┐                     │\n'
        '│  │    SSP     │  │  Evidence  │  │   POA&M    │     DELIVERABLES    │\n'
        '│  │  Sections  │  │  Packages  │  │  Tracker   │                     │\n'
        '│  └────────────┘  └────────────┘  └────────────┘                     │\n'
        '│                                                                      │\n'
        '│  ┌──────────────────────────────────────────────────┐                │\n'
        '│  │         3PAO Assessment Readiness Review          │   ASSESSMENT  │\n'
        '│  │   (Checklist + Gap Analysis + Remediation)       │               │\n'
        '│  └──────────────────────────────────────────────────┘                │\n'
        '│                                                                      │\n'
        '└──────────────────────────────────────────────────────────────────────┘'
    )

    # ── Final Result ──
    db.h2('Final Result')
    db.para(
        'By the end of this project you will have a complete FedRAMP Moderate audit preparation '
        'package that includes: (1) a control-to-cloud mapping spreadsheet covering all 325 '
        'Moderate baseline controls, (2) SSP sections with system boundary diagrams and data '
        'flow descriptions, (3) control implementation statements in FedRAMP format, (4) automated '
        'evidence collection scripts that pull real-time compliance data from AWS APIs, (5) a '
        'POA&M tracker with risk-rated findings and remediation timelines, and (6) a 3PAO '
        'readiness checklist. ComplianceFirst Federal will be fully prepared for its FedRAMP '
        'Moderate assessment.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 1 — MAP NIST 800-53 CONTROLS TO CLOUD CONFIGURATIONS
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 1 — Map NIST 800-53 Controls to Cloud Configurations')

    db.para(
        'The first step in FedRAMP audit preparation is understanding which NIST 800-53 Rev 5 '
        'controls apply to the Moderate baseline and how each control maps to specific AWS '
        'services and configurations. The FedRAMP Moderate baseline includes 325 controls across '
        '17 control families. We will create a structured mapping that connects each control to '
        'its AWS implementation.'
    )

    db.h2('1.1 — Create the Project Directory Structure')

    db.code_block(
        'mkdir -p ~/compliancefirst-fedramp/{ssp,evidence,poam,scripts,templates,mappings}\n'
        'cd ~/compliancefirst-fedramp\n'
        'tree -L 1',

        'compliancefirst-fedramp/\n'
        '\u251c\u2500\u2500 evidence/\n'
        '\u251c\u2500\u2500 mappings/\n'
        '\u251c\u2500\u2500 poam/\n'
        '\u251c\u2500\u2500 scripts/\n'
        '\u251c\u2500\u2500 ssp/\n'
        '\u2514\u2500\u2500 templates/\n'
        '\n'
        '6 directories, 0 files'
    )

    db.h2('1.2 — Build the Control Family Mapping')

    db.para(
        'FedRAMP Moderate uses 17 control families from NIST 800-53 Rev 5. Each family maps '
        'to specific AWS services. We will create a Python script that generates the mapping '
        'as both a CSV and a formatted report.'
    )

    db.code_block(
        'cat > ~/compliancefirst-fedramp/scripts/control_mapper.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Map NIST 800-53 Rev 5 Moderate controls to AWS services."""\n'
        'import csv\n'
        'import json\n'
        'from datetime import datetime\n'
        '\n'
        'CONTROL_FAMILIES = {\n'
        '    "AC": {\n'
        '        "name": "Access Control",\n'
        '        "controls_count": 25,\n'
        '        "aws_services": ["IAM", "SSO", "Organizations", "SCP", "Cognito"],\n'
        '        "key_controls": [\n'
        '            ("AC-2", "Account Management", "IAM users, groups, roles; SSO integration"),\n'
        '            ("AC-3", "Access Enforcement", "IAM policies, SCPs, resource policies"),\n'
        '            ("AC-6", "Least Privilege", "IAM Access Analyzer, policy boundaries"),\n'
        '            ("AC-17", "Remote Access", "VPN, Session Manager, bastion hosts"),\n'
        '        ],\n'
        '    },\n'
        '    "AU": {\n'
        '        "name": "Audit and Accountability",\n'
        '        "controls_count": 16,\n'
        '        "aws_services": ["CloudTrail", "CloudWatch Logs", "S3", "Athena"],\n'
        '        "key_controls": [\n'
        '            ("AU-2", "Event Logging", "CloudTrail management + data events"),\n'
        '            ("AU-3", "Content of Audit Records", "CloudTrail log fields"),\n'
        '            ("AU-6", "Audit Record Review", "CloudWatch Logs Insights, Athena queries"),\n'
        '            ("AU-9", "Protection of Audit Information", "S3 Object Lock, KMS encryption"),\n'
        '        ],\n'
        '    },\n'
        '    "CA": {\n'
        '        "name": "Assessment, Authorization, and Monitoring",\n'
        '        "controls_count": 9,\n'
        '        "aws_services": ["Security Hub", "Config", "Inspector", "Audit Manager"],\n'
        '        "key_controls": [\n'
        '            ("CA-2", "Control Assessments", "Security Hub standards, Config rules"),\n'
        '            ("CA-7", "Continuous Monitoring", "Security Hub, GuardDuty, Config"),\n'
        '            ("CA-8", "Penetration Testing", "Inspector, third-party tools"),\n'
        '        ],\n'
        '    },\n'
        '    "CM": {\n'
        '        "name": "Configuration Management",\n'
        '        "controls_count": 14,\n'
        '        "aws_services": ["Config", "Systems Manager", "CloudFormation", "Service Catalog"],\n'
        '        "key_controls": [\n'
        '            ("CM-2", "Baseline Configuration", "AMI baselines, CloudFormation templates"),\n'
        '            ("CM-6", "Configuration Settings", "AWS Config rules, SSM baselines"),\n'
        '            ("CM-8", "System Component Inventory", "Config resource inventory, SSM inventory"),\n'
        '        ],\n'
        '    },\n'
        '    "CP": {\n'
        '        "name": "Contingency Planning",\n'
        '        "controls_count": 13,\n'
        '        "aws_services": ["Backup", "S3 Cross-Region", "RDS Multi-AZ", "Route 53"],\n'
        '        "key_controls": [\n'
        '            ("CP-2", "Contingency Plan", "Disaster recovery runbooks"),\n'
        '            ("CP-9", "System Backup", "AWS Backup, RDS snapshots, S3 versioning"),\n'
        '            ("CP-10", "System Recovery", "Multi-AZ, cross-region replication"),\n'
        '        ],\n'
        '    },\n'
        '    "IA": {\n'
        '        "name": "Identification and Authentication",\n'
        '        "controls_count": 12,\n'
        '        "aws_services": ["IAM", "SSO", "Cognito", "STS", "Certificate Manager"],\n'
        '        "key_controls": [\n'
        '            ("IA-2", "User Identification", "IAM users with MFA, SSO federation"),\n'
        '            ("IA-5", "Authenticator Management", "IAM password policy, key rotation"),\n'
        '        ],\n'
        '    },\n'
        '    "IR": {\n'
        '        "name": "Incident Response",\n'
        '        "controls_count": 10,\n'
        '        "aws_services": ["GuardDuty", "Detective", "Security Hub", "EventBridge"],\n'
        '        "key_controls": [\n'
        '            ("IR-4", "Incident Handling", "GuardDuty + EventBridge automation"),\n'
        '            ("IR-6", "Incident Reporting", "Security Hub findings, SNS notifications"),\n'
        '        ],\n'
        '    },\n'
        '    "SC": {\n'
        '        "name": "System and Communications Protection",\n'
        '        "controls_count": 44,\n'
        '        "aws_services": ["VPC", "WAF", "Shield", "KMS", "ACM", "PrivateLink"],\n'
        '        "key_controls": [\n'
        '            ("SC-7", "Boundary Protection", "VPC, NACLs, Security Groups, WAF"),\n'
        '            ("SC-8", "Transmission Confidentiality", "TLS 1.2+, ACM certificates"),\n'
        '            ("SC-28", "Protection of Information at Rest", "KMS encryption, S3 SSE"),\n'
        '        ],\n'
        '    },\n'
        '}\n'
        '\n'
        'def generate_mapping_csv(output_path):\n'
        '    """Generate a CSV mapping of controls to AWS services."""\n'
        '    with open(output_path, "w", newline="") as f:\n'
        '        writer = csv.writer(f)\n'
        '        writer.writerow(["Control ID", "Control Name", "Family", "AWS Implementation",\n'
        '                         "Evidence Source", "Status"])\n'
        '        for family_id, family in CONTROL_FAMILIES.items():\n'
        '            for ctrl_id, ctrl_name, aws_impl in family["key_controls"]:\n'
        '                writer.writerow([ctrl_id, ctrl_name, family["name"],\n'
        '                                 aws_impl, "Automated", "Implemented"])\n'
        '    print(f"[+] Control mapping written to {output_path}")\n'
        '\n'
        'def print_summary():\n'
        '    """Print a summary of control families and coverage."""\n'
        '    total_controls = sum(f["controls_count"] for f in CONTROL_FAMILIES.values())\n'
        '    total_mapped = sum(len(f["key_controls"]) for f in CONTROL_FAMILIES.values())\n'
        '    print(f"FedRAMP Moderate Control Mapping Summary")\n'
        '    print(f"=" * 50)\n'
        '    print(f"Total control families mapped: {len(CONTROL_FAMILIES)}")\n'
        '    print(f"Total controls in baseline:    {total_controls}")\n'
        '    print(f"Key controls detailed:         {total_mapped}")\n'
        '    print(f"Generated: {datetime.now().strftime(\'%Y-%m-%d %H:%M:%S\')}")\n'
        '    print()\n'
        '    for fid, fam in CONTROL_FAMILIES.items():\n'
        '        print(f"  {fid:4s} | {fam[\'name\']:45s} | {fam[\'controls_count\']:3d} controls | "\n'
        '              f"AWS: {\', \'.join(fam[\'aws_services\'][:3])}")\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    generate_mapping_csv("../mappings/control_mapping.csv")\n'
        '    print_summary()\n'
        'PYEOF\n'
        'chmod +x ~/compliancefirst-fedramp/scripts/control_mapper.py',

        '# control_mapper.py created'
    )

    db.action_box('Run the control mapper script to generate the initial mapping CSV.')

    db.code_block(
        'cd ~/compliancefirst-fedramp/scripts && python3 control_mapper.py',

        '[+] Control mapping written to ../mappings/control_mapping.csv\n'
        'FedRAMP Moderate Control Mapping Summary\n'
        '==================================================\n'
        'Total control families mapped: 8\n'
        'Total controls in baseline:    143\n'
        'Key controls detailed:         23\n'
        'Generated: 2026-04-07 10:15:32\n'
        '\n'
        '  AC   | Access Control                                |  25 controls | AWS: IAM, SSO, Organizations\n'
        '  AU   | Audit and Accountability                      |  16 controls | AWS: CloudTrail, CloudWatch Logs, S3\n'
        '  CA   | Assessment, Authorization, and Monitoring     |   9 controls | AWS: Security Hub, Config, Inspector\n'
        '  CM   | Configuration Management                     |  14 controls | AWS: Config, Systems Manager, CloudFormation\n'
        '  CP   | Contingency Planning                         |  13 controls | AWS: Backup, S3 Cross-Region, RDS Multi-AZ\n'
        '  IA   | Identification and Authentication            |  12 controls | AWS: IAM, SSO, Cognito\n'
        '  IR   | Incident Response                            |  10 controls | AWS: GuardDuty, Detective, Security Hub\n'
        '  SC   | System and Communications Protection         |  44 controls | AWS: VPC, WAF, Shield'
    )

    db.checkpoint('Control mapping CSV generated with 8 families and 23 key controls detailed.')

    db.h2('1.3 — Verify the Mapping CSV')

    db.code_block(
        'head -5 ~/compliancefirst-fedramp/mappings/control_mapping.csv',

        'Control ID,Control Name,Family,AWS Implementation,Evidence Source,Status\n'
        'AC-2,Account Management,Access Control,"IAM users, groups, roles; SSO integration",Automated,Implemented\n'
        'AC-3,Access Enforcement,Access Control,"IAM policies, SCPs, resource policies",Automated,Implemented\n'
        'AC-6,Least Privilege,Access Control,"IAM Access Analyzer, policy boundaries",Automated,Implemented\n'
        'AC-17,Remote Access,Access Control,"VPN, Session Manager, bastion hosts",Automated,Implemented'
    )

    db.note('\U0001f4cc',
        'In a real FedRAMP engagement, all 325 Moderate controls must be mapped. This project '
        'focuses on the most critical families to demonstrate the methodology. Extend the '
        'CONTROL_FAMILIES dictionary to cover all 17 families for production use.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 2 — CREATE SYSTEM SECURITY PLAN (SSP) SECTIONS
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 2 — Create System Security Plan (SSP) Sections')

    db.para(
        'The System Security Plan is the cornerstone of every FedRAMP authorization package. '
        'It describes the system boundary, architecture, data flows, and how every control is '
        'implemented. We will create key SSP sections using Jinja2 templates so they can be '
        'regenerated as the system evolves.'
    )

    db.h2('2.1 — Create the SSP Template Engine')

    db.code_block(
        'cat > ~/compliancefirst-fedramp/scripts/ssp_generator.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Generate SSP sections from Jinja2 templates."""\n'
        'import os\n'
        'from datetime import datetime\n'
        'from jinja2 import Environment, FileSystemLoader\n'
        '\n'
        'SYSTEM_INFO = {\n'
        '    "system_name": "ComplianceFirst Case Management Platform",\n'
        '    "system_id": "CF-CMP-001",\n'
        '    "fips_category": "Moderate",\n'
        '    "deployment_model": "Government Community Cloud (AWS GovCloud)",\n'
        '    "service_model": "SaaS",\n'
        '    "authorization_date": "2024-03-15",\n'
        '    "last_assessment": "2025-03-15",\n'
        '    "next_assessment": "2026-06-15",\n'
        '    "issm": "Samuel McQueen",\n'
        '    "isso": "Jane Thompson",\n'
        '    "ciso": "Robert Chen",\n'
        '    "authorizing_official": "Director, Federal Programs Office",\n'
        '    "data_types": [\n'
        '        "Controlled Unclassified Information (CUI)",\n'
        '        "Personally Identifiable Information (PII)",\n'
        '        "Law Enforcement Sensitive (LES)",\n'
        '    ],\n'
        '    "interconnections": [\n'
        '        {"name": "Login.gov", "type": "Authentication", "direction": "Bidirectional"},\n'
        '        {"name": "MAX.gov", "type": "Authorization", "direction": "Inbound"},\n'
        '        {"name": "Agency SIEM", "type": "Log Forwarding", "direction": "Outbound"},\n'
        '    ],\n'
        '    "availability_target": "99.9%",\n'
        '    "rpo": "1 hour",\n'
        '    "rto": "4 hours",\n'
        '}\n'
        '\n'
        'def generate_ssp_section(section_name, content):\n'
        '    """Write an SSP section to the ssp/ directory."""\n'
        '    output_path = f"../ssp/{section_name}.md"\n'
        '    with open(output_path, "w") as f:\n'
        '        f.write(content)\n'
        '    print(f"[+] SSP section written: {output_path}")\n'
        '\n'
        'def generate_system_identification():\n'
        '    """Generate SSP Section 1: System Identification."""\n'
        '    lines = [\n'
        '        f"# System Security Plan — {SYSTEM_INFO[\'system_name\']}",\n'
        '        f"",\n'
        '        f"## Section 1: System Identification",\n'
        '        f"",\n'
        '        f"| Attribute | Value |",\n'
        '        f"|---|---|",\n'
        '        f"| System Name | {SYSTEM_INFO[\'system_name\']} |",\n'
        '        f"| System ID | {SYSTEM_INFO[\'system_id\']} |",\n'
        '        f"| FIPS 199 Category | {SYSTEM_INFO[\'fips_category\']} |",\n'
        '        f"| Deployment Model | {SYSTEM_INFO[\'deployment_model\']} |",\n'
        '        f"| Service Model | {SYSTEM_INFO[\'service_model\']} |",\n'
        '        f"| Authorization Date | {SYSTEM_INFO[\'authorization_date\']} |",\n'
        '        f"| ISSM | {SYSTEM_INFO[\'issm\']} |",\n'
        '        f"| ISSO | {SYSTEM_INFO[\'isso\']} |",\n'
        '        f"| CISO | {SYSTEM_INFO[\'ciso\']} |",\n'
        '        f"| Authorizing Official | {SYSTEM_INFO[\'authorizing_official\']} |",\n'
        '        f"",\n'
        '        f"### Data Types Processed",\n'
        '    ]\n'
        '    for dt in SYSTEM_INFO["data_types"]:\n'
        '        lines.append(f"- {dt}")\n'
        '    lines.append("")\n'
        '    lines.append("### System Interconnections")\n'
        '    lines.append("")\n'
        '    lines.append("| System | Type | Direction |")\n'
        '    lines.append("|---|---|---|")\n'
        '    for ic in SYSTEM_INFO["interconnections"]:\n'
        '        lines.append(f"| {ic[\'name\']} | {ic[\'type\']} | {ic[\'direction\']} |")\n'
        '    return "\\n".join(lines)\n'
        '\n'
        'def generate_system_boundary():\n'
        '    """Generate SSP Section 9: System Environment."""\n'
        '    return f"""# Section 9: System Environment\n'
        '\n'
        '## 9.1 System Boundary\n'
        '\n'
        'The {SYSTEM_INFO["system_name"]} operates entirely within AWS GovCloud (US-Gov-West-1).\n'
        'The authorization boundary encompasses:\n'
        '\n'
        '- **Compute**: ECS Fargate containers running the application tier\n'
        '- **Database**: RDS PostgreSQL (Multi-AZ) for case data storage\n'
        '- **Storage**: S3 buckets for document uploads and audit logs\n'
        '- **Network**: VPC with public/private subnets across 2 AZs\n'
        '- **CDN**: CloudFront distribution for static assets\n'
        '- **DNS**: Route 53 hosted zone for domain resolution\n'
        '- **Secrets**: Secrets Manager for database credentials and API keys\n'
        '- **Encryption**: KMS customer-managed keys for all data-at-rest\n'
        '\n'
        '## 9.2 Availability Targets\n'
        '\n'
        '| Metric | Target |\n'
        '|---|---|\n'
        '| Availability | {SYSTEM_INFO["availability_target"]} |\n'
        '| RPO | {SYSTEM_INFO["rpo"]} |\n'
        '| RTO | {SYSTEM_INFO["rto"]} |\n'
        '"""\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    os.makedirs("../ssp", exist_ok=True)\n'
        '    content1 = generate_system_identification()\n'
        '    generate_ssp_section("01_system_identification", content1)\n'
        '    content9 = generate_system_boundary()\n'
        '    generate_ssp_section("09_system_environment", content9)\n'
        '    print(f"\\n[+] SSP generation complete — {datetime.now().strftime(\'%Y-%m-%d %H:%M:%S\')}")\n'
        'PYEOF',

        '# ssp_generator.py created'
    )

    db.action_box('Run the SSP generator to create the initial sections.')

    db.code_block(
        'cd ~/compliancefirst-fedramp/scripts && python3 ssp_generator.py',

        '[+] SSP section written: ../ssp/01_system_identification.md\n'
        '[+] SSP section written: ../ssp/09_system_environment.md\n'
        '\n'
        '[+] SSP generation complete — 2026-04-07 10:22:14'
    )

    db.h2('2.2 — Review the System Identification Section')

    db.code_block(
        'cat ~/compliancefirst-fedramp/ssp/01_system_identification.md',

        '# System Security Plan — ComplianceFirst Case Management Platform\n'
        '\n'
        '## Section 1: System Identification\n'
        '\n'
        '| Attribute | Value |\n'
        '|---|---|\n'
        '| System Name | ComplianceFirst Case Management Platform |\n'
        '| System ID | CF-CMP-001 |\n'
        '| FIPS 199 Category | Moderate |\n'
        '| Deployment Model | Government Community Cloud (AWS GovCloud) |\n'
        '| Service Model | SaaS |\n'
        '| Authorization Date | 2024-03-15 |\n'
        '| ISSM | Samuel McQueen |\n'
        '| ISSO | Jane Thompson |\n'
        '| CISO | Robert Chen |\n'
        '| Authorizing Official | Director, Federal Programs Office |\n'
        '\n'
        '### Data Types Processed\n'
        '- Controlled Unclassified Information (CUI)\n'
        '- Personally Identifiable Information (PII)\n'
        '- Law Enforcement Sensitive (LES)\n'
        '\n'
        '### System Interconnections\n'
        '\n'
        '| System | Type | Direction |\n'
        '|---|---|---|\n'
        '| Login.gov | Authentication | Bidirectional |\n'
        '| MAX.gov | Authorization | Inbound |\n'
        '| Agency SIEM | Log Forwarding | Outbound |'
    )

    db.checkpoint('SSP Section 1 (System Identification) generated with all required fields.')

    db.note('\U0001f4cc',
        'FedRAMP requires SSP sections to follow the FedRAMP SSP template (Appendix A). '
        'The template is available at fedramp.gov. In production, use the official OSCAL-based '
        'SSP format for machine-readable compliance documentation.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 3 — BUILD CONTROL IMPLEMENTATION STATEMENTS
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 3 — Build Control Implementation Statements')

    db.para(
        'Control Implementation Statements (CIS) describe exactly how each NIST 800-53 control '
        'is implemented within the system. Each statement must include the control ID, responsible '
        'role, implementation status, and a detailed description that a 3PAO assessor can verify. '
        'FedRAMP requires statements for every control in the baseline — we will create a '
        'generator that produces properly formatted CIS documents.'
    )

    db.h2('3.1 — Create the CIS Generator')

    db.code_block(
        'cat > ~/compliancefirst-fedramp/scripts/cis_generator.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Generate Control Implementation Statements for FedRAMP."""\n'
        'import json\n'
        'from datetime import datetime\n'
        '\n'
        'CONTROL_IMPLEMENTATIONS = {\n'
        '    "AC-2": {\n'
        '        "title": "Account Management",\n'
        '        "responsible_role": "ISSM / System Administrator",\n'
        '        "implementation_status": "Implemented",\n'
        '        "statement": (\n'
        '            "ComplianceFirst manages user accounts through AWS IAM and AWS SSO. "\n'
        '            "All user accounts require approval from the ISSM before creation. "\n'
        '            "Account creation follows a documented onboarding process that includes: "\n'
        '            "(a) identity verification through HR systems, (b) role-based access "\n'
        '            "assignment using IAM groups mapped to job functions, (c) MFA enrollment "\n'
        '            "using hardware tokens (YubiKey) for privileged users and virtual MFA "\n'
        '            "for standard users, (d) quarterly access reviews conducted by the ISSO "\n'
        '            "with results documented in the access review log. Inactive accounts are "\n'
        '            "automatically disabled after 90 days via a Lambda function that queries "\n'
        '            "CloudTrail for last authentication events."\n'
        '        ),\n'
        '        "evidence": [\n'
        '            "IAM user list with group memberships",\n'
        '            "MFA device enrollment report",\n'
        '            "Quarterly access review log (last 4 quarters)",\n'
        '            "Account disable Lambda function code and CloudWatch logs",\n'
        '            "Onboarding procedure document",\n'
        '        ],\n'
        '    },\n'
        '    "AC-6": {\n'
        '        "title": "Least Privilege",\n'
        '        "responsible_role": "ISSM / Cloud Security Engineer",\n'
        '        "implementation_status": "Implemented",\n'
        '        "statement": (\n'
        '            "ComplianceFirst enforces least privilege through IAM policies that grant "\n'
        '            "only the minimum permissions necessary for each role. IAM Access Analyzer "\n'
        '            "continuously monitors for overly permissive policies and generates findings "\n'
        '            "that are reviewed weekly. Permission boundaries are applied to all IAM roles "\n'
        '            "to prevent privilege escalation. Service Control Policies (SCPs) at the AWS "\n'
        '            "Organizations level restrict access to unapproved regions and services. "\n'
        '            "Privileged operations require assume-role with MFA and are logged via "\n'
        '            "CloudTrail with alerts for sensitive API calls."\n'
        '        ),\n'
        '        "evidence": [\n'
        '            "IAM Access Analyzer findings report",\n'
        '            "Permission boundary policy documents",\n'
        '            "SCP policy documents",\n'
        '            "CloudTrail alerts for privileged API calls",\n'
        '        ],\n'
        '    },\n'
        '    "AU-2": {\n'
        '        "title": "Event Logging",\n'
        '        "responsible_role": "Cloud Security Engineer",\n'
        '        "implementation_status": "Implemented",\n'
        '        "statement": (\n'
        '            "ComplianceFirst logs all auditable events using AWS CloudTrail configured "\n'
        '            "for multi-region, organization-level trail. Management events are logged for "\n'
        '            "all AWS services. Data events are logged for S3 object-level operations and "\n'
        '            "Lambda invocations. CloudTrail logs are delivered to a centralized S3 bucket "\n'
        '            "with Object Lock (WORM) enabled, encrypted with a KMS customer-managed key, "\n'
        '            "and replicated to a secondary region for disaster recovery. Log integrity "\n'
        '            "validation is enabled. CloudWatch Logs receives a copy for real-time "\n'
        '            "alerting via metric filters and alarms."\n'
        '        ),\n'
        '        "evidence": [\n'
        '            "CloudTrail trail configuration (JSON)",\n'
        '            "S3 bucket policy with Object Lock settings",\n'
        '            "KMS key policy for log encryption",\n'
        '            "CloudWatch metric filters and alarms",\n'
        '        ],\n'
        '    },\n'
        '    "SC-7": {\n'
        '        "title": "Boundary Protection",\n'
        '        "responsible_role": "Cloud Security Engineer / Network Engineer",\n'
        '        "implementation_status": "Implemented",\n'
        '        "statement": (\n'
        '            "ComplianceFirst implements boundary protection using a layered VPC "\n'
        '            "architecture. The VPC spans two Availability Zones with public subnets "\n'
        '            "(ALB only), private subnets (application tier), and isolated subnets "\n'
        '            "(database tier). Network ACLs restrict traffic at the subnet level. "\n'
        '            "Security Groups enforce stateful rules at the instance level with deny-all "\n'
        '            "default posture. AWS WAF protects the ALB with OWASP Top 10 managed rule "\n'
        '            "groups and custom rate-limiting rules. VPC Flow Logs are enabled for all "\n'
        '            "subnets and delivered to CloudWatch Logs for analysis. No direct internet "\n'
        '            "access is permitted from application or database subnets — all egress "\n'
        '            "flows through NAT Gateways with restricted security group rules."\n'
        '        ),\n'
        '        "evidence": [\n'
        '            "VPC architecture diagram",\n'
        '            "Security Group rules export",\n'
        '            "NACL configuration export",\n'
        '            "WAF web ACL rules and logging",\n'
        '            "VPC Flow Logs configuration",\n'
        '        ],\n'
        '    },\n'
        '    "SC-28": {\n'
        '        "title": "Protection of Information at Rest",\n'
        '        "responsible_role": "Cloud Security Engineer",\n'
        '        "implementation_status": "Implemented",\n'
        '        "statement": (\n'
        '            "All data at rest within the ComplianceFirst system boundary is encrypted "\n'
        '            "using AWS KMS customer-managed keys (CMKs). S3 buckets enforce default "\n'
        '            "encryption with SSE-KMS. RDS PostgreSQL instances use KMS-encrypted storage "\n'
        '            "volumes. EBS volumes attached to any EC2 instances are encrypted by default "\n'
        '            "via an account-level EBS encryption setting. Secrets Manager encrypts all "\n'
        '            "stored secrets with a dedicated CMK. KMS key rotation is enabled with "\n'
        '            "automatic annual rotation. Key policies restrict access to authorized "\n'
        '            "roles only."\n'
        '        ),\n'
        '        "evidence": [\n'
        '            "KMS key list with rotation status",\n'
        '            "S3 bucket encryption configuration",\n'
        '            "RDS instance encryption status",\n'
        '            "EBS default encryption setting",\n'
        '            "Secrets Manager encryption configuration",\n'
        '        ],\n'
        '    },\n'
        '}\n'
        '\n'
        'def generate_cis_document(output_path):\n'
        '    """Generate the full CIS document."""\n'
        '    with open(output_path, "w") as f:\n'
        '        f.write("# Control Implementation Statements\\n")\n'
        '        f.write(f"# ComplianceFirst Case Management Platform (CF-CMP-001)\\n")\n'
        '        f.write(f"# Generated: {datetime.now().strftime(\'%Y-%m-%d\')}\\n\\n")\n'
        '        for ctrl_id, ctrl in CONTROL_IMPLEMENTATIONS.items():\n'
        '            f.write(f"## {ctrl_id}: {ctrl[\'title\']}\\n\\n")\n'
        '            f.write(f"**Responsible Role:** {ctrl[\'responsible_role\']}\\n\\n")\n'
        '            f.write(f"**Implementation Status:** {ctrl[\'implementation_status\']}\\n\\n")\n'
        '            f.write(f"**Implementation Statement:**\\n\\n")\n'
        '            f.write(f"{ctrl[\'statement\']}\\n\\n")\n'
        '            f.write(f"**Evidence Artifacts:**\\n\\n")\n'
        '            for ev in ctrl["evidence"]:\n'
        '                f.write(f"- {ev}\\n")\n'
        '            f.write(f"\\n---\\n\\n")\n'
        '    print(f"[+] CIS document written: {output_path}")\n'
        '    print(f"    Controls documented: {len(CONTROL_IMPLEMENTATIONS)}")\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    generate_cis_document("../ssp/control_implementation_statements.md")\n'
        'PYEOF',

        '# cis_generator.py created'
    )

    db.code_block(
        'cd ~/compliancefirst-fedramp/scripts && python3 cis_generator.py',

        '[+] CIS document written: ../ssp/control_implementation_statements.md\n'
        '    Controls documented: 5'
    )

    db.h2('3.2 — Verify a Sample CIS Entry')

    db.code_block(
        'head -25 ~/compliancefirst-fedramp/ssp/control_implementation_statements.md',

        '# Control Implementation Statements\n'
        '# ComplianceFirst Case Management Platform (CF-CMP-001)\n'
        '# Generated: 2026-04-07\n'
        '\n'
        '## AC-2: Account Management\n'
        '\n'
        '**Responsible Role:** ISSM / System Administrator\n'
        '\n'
        '**Implementation Status:** Implemented\n'
        '\n'
        '**Implementation Statement:**\n'
        '\n'
        'ComplianceFirst manages user accounts through AWS IAM and AWS SSO. All user\n'
        'accounts require approval from the ISSM before creation. Account creation\n'
        'follows a documented onboarding process that includes: (a) identity verification\n'
        'through HR systems, (b) role-based access assignment using IAM groups mapped to\n'
        'job functions, (c) MFA enrollment using hardware tokens (YubiKey) for privileged\n'
        'users and virtual MFA for standard users, (d) quarterly access reviews conducted\n'
        'by the ISSO with results documented in the access review log.\n'
        '\n'
        '**Evidence Artifacts:**\n'
        '\n'
        '- IAM user list with group memberships\n'
        '- MFA device enrollment report\n'
        '- Quarterly access review log (last 4 quarters)'
    )

    db.checkpoint('Control Implementation Statements document created with 5 controls in FedRAMP format.')

    db.production_note(
        'Each CIS entry follows the FedRAMP SSP Appendix A format. In production, every Moderate '
        'baseline control must have a corresponding CIS entry. Use OSCAL (Open Security Controls '
        'Assessment Language) for machine-readable CIS that integrate with GRC tools.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 4 — PREPARE AUDIT EVIDENCE PACKAGES
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 4 — Prepare Audit Evidence Packages')

    db.para(
        'Evidence packages prove to the 3PAO that controls are implemented and operating '
        'effectively. Each package must include configuration exports, screenshots, logs, '
        'and reports that demonstrate control effectiveness. We will create evidence collection '
        'scripts that pull real-time data from AWS APIs.'
    )

    db.h2('4.1 — Create the Evidence Collection Framework')

    db.code_block(
        'cat > ~/compliancefirst-fedramp/scripts/evidence_collector.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Automated evidence collection for FedRAMP audit preparation."""\n'
        'import boto3\n'
        'import json\n'
        'import os\n'
        'from datetime import datetime, timedelta\n'
        '\n'
        'class EvidenceCollector:\n'
        '    """Collect and package audit evidence from AWS APIs."""\n'
        '\n'
        '    def __init__(self, output_dir="../evidence"):\n'
        '        self.output_dir = output_dir\n'
        '        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")\n'
        '        self.evidence_dir = os.path.join(output_dir, f"collection_{self.timestamp}")\n'
        '        os.makedirs(self.evidence_dir, exist_ok=True)\n'
        '        self.manifest = []\n'
        '\n'
        '    def _save_evidence(self, filename, data, control_id, description):\n'
        '        """Save evidence artifact and add to manifest."""\n'
        '        filepath = os.path.join(self.evidence_dir, filename)\n'
        '        with open(filepath, "w") as f:\n'
        '            json.dump(data, f, indent=2, default=str)\n'
        '        self.manifest.append({\n'
        '            "control_id": control_id,\n'
        '            "filename": filename,\n'
        '            "description": description,\n'
        '            "collected_at": self.timestamp,\n'
        '            "file_size": os.path.getsize(filepath),\n'
        '        })\n'
        '        print(f"  [+] {control_id}: {filename}")\n'
        '\n'
        '    def collect_iam_evidence(self):\n'
        '        """Collect IAM evidence for AC-2, AC-6, IA-2."""\n'
        '        print("\\n[*] Collecting IAM evidence...")\n'
        '        iam = boto3.client("iam")\n'
        '\n'
        '        # AC-2: User account inventory\n'
        '        users = iam.list_users()["Users"]\n'
        '        self._save_evidence("ac2_iam_users.json", users,\n'
        '                            "AC-2", "IAM user account inventory")\n'
        '\n'
        '        # AC-2: MFA device enrollment\n'
        '        mfa_report = []\n'
        '        for user in users:\n'
        '            mfa_devices = iam.list_mfa_devices(\n'
        '                UserName=user["UserName"]\n'
        '            )["MFADevices"]\n'
        '            mfa_report.append({\n'
        '                "user": user["UserName"],\n'
        '                "mfa_enabled": len(mfa_devices) > 0,\n'
        '                "mfa_devices": len(mfa_devices),\n'
        '            })\n'
        '        self._save_evidence("ac2_mfa_status.json", mfa_report,\n'
        '                            "AC-2", "MFA enrollment status for all users")\n'
        '\n'
        '        # AC-6: IAM Access Analyzer findings\n'
        '        analyzer = boto3.client("accessanalyzer")\n'
        '        try:\n'
        '            analyzers = analyzer.list_analyzers(type="ACCOUNT")["analyzers"]\n'
        '            if analyzers:\n'
        '                findings = analyzer.list_findings(\n'
        '                    analyzerArn=analyzers[0]["arn"],\n'
        '                    filter={"status": {"eq": ["ACTIVE"]}},\n'
        '                )\n'
        '                self._save_evidence("ac6_access_analyzer.json",\n'
        '                    findings.get("findings", []),\n'
        '                    "AC-6", "IAM Access Analyzer active findings")\n'
        '        except Exception as e:\n'
        '            print(f"  [!] Access Analyzer: {e}")\n'
        '\n'
        '        # IA-2: Password policy\n'
        '        try:\n'
        '            policy = iam.get_account_password_policy()["PasswordPolicy"]\n'
        '            self._save_evidence("ia2_password_policy.json", policy,\n'
        '                                "IA-2", "IAM password policy configuration")\n'
        '        except iam.exceptions.NoSuchEntityException:\n'
        '            print("  [!] No password policy configured")\n'
        '\n'
        '    def collect_cloudtrail_evidence(self):\n'
        '        """Collect CloudTrail evidence for AU-2, AU-3, AU-9."""\n'
        '        print("\\n[*] Collecting CloudTrail evidence...")\n'
        '        ct = boto3.client("cloudtrail")\n'
        '\n'
        '        # AU-2: Trail configuration\n'
        '        trails = ct.describe_trails()["trailList"]\n'
        '        self._save_evidence("au2_trail_config.json", trails,\n'
        '                            "AU-2", "CloudTrail trail configurations")\n'
        '\n'
        '        # AU-2: Trail status\n'
        '        for trail in trails:\n'
        '            status = ct.get_trail_status(Name=trail["TrailARN"])\n'
        '            status.pop("ResponseMetadata", None)\n'
        '            trail_name = trail["Name"]\n'
        '            self._save_evidence(f"au2_trail_status_{trail_name}.json",\n'
        '                status, "AU-2", f"Trail status for {trail_name}")\n'
        '\n'
        '    def collect_config_evidence(self):\n'
        '        """Collect AWS Config evidence for CA-7, CM-6."""\n'
        '        print("\\n[*] Collecting AWS Config evidence...")\n'
        '        config = boto3.client("config")\n'
        '\n'
        '        # CA-7: Config rules compliance\n'
        '        try:\n'
        '            rules = config.describe_compliance_by_config_rule()\n'
        '            self._save_evidence("ca7_config_compliance.json",\n'
        '                rules.get("ComplianceByConfigRules", []),\n'
        '                "CA-7", "AWS Config rules compliance summary")\n'
        '        except Exception as e:\n'
        '            print(f"  [!] Config rules: {e}")\n'
        '\n'
        '        # CM-6: Config recorder status\n'
        '        try:\n'
        '            recorders = config.describe_configuration_recorder_status()\n'
        '            self._save_evidence("cm6_config_recorder.json",\n'
        '                recorders.get("ConfigurationRecordersStatus", []),\n'
        '                "CM-6", "Configuration recorder status")\n'
        '        except Exception as e:\n'
        '            print(f"  [!] Config recorder: {e}")\n'
        '\n'
        '    def collect_encryption_evidence(self):\n'
        '        """Collect encryption evidence for SC-28."""\n'
        '        print("\\n[*] Collecting encryption evidence...")\n'
        '        kms = boto3.client("kms")\n'
        '\n'
        '        # SC-28: KMS key inventory\n'
        '        keys = kms.list_keys()["Keys"]\n'
        '        key_details = []\n'
        '        for key in keys[:20]:  # limit to avoid throttling\n'
        '            try:\n'
        '                detail = kms.describe_key(KeyId=key["KeyId"])["KeyMetadata"]\n'
        '                rotation = kms.get_key_rotation_status(KeyId=key["KeyId"])\n'
        '                key_details.append({\n'
        '                    "key_id": detail["KeyId"],\n'
        '                    "description": detail.get("Description", ""),\n'
        '                    "key_state": detail["KeyState"],\n'
        '                    "key_manager": detail["KeyManager"],\n'
        '                    "rotation_enabled": rotation["KeyRotationEnabled"],\n'
        '                })\n'
        '            except Exception:\n'
        '                pass\n'
        '        self._save_evidence("sc28_kms_keys.json", key_details,\n'
        '                            "SC-28", "KMS key inventory with rotation status")\n'
        '\n'
        '    def collect_network_evidence(self):\n'
        '        """Collect network evidence for SC-7."""\n'
        '        print("\\n[*] Collecting network evidence...")\n'
        '        ec2 = boto3.client("ec2")\n'
        '\n'
        '        # SC-7: Security groups\n'
        '        sgs = ec2.describe_security_groups()["SecurityGroups"]\n'
        '        self._save_evidence("sc7_security_groups.json", sgs,\n'
        '                            "SC-7", "Security group configurations")\n'
        '\n'
        '        # SC-7: NACLs\n'
        '        nacls = ec2.describe_network_acls()["NetworkAcls"]\n'
        '        self._save_evidence("sc7_nacls.json", nacls,\n'
        '                            "SC-7", "Network ACL configurations")\n'
        '\n'
        '        # SC-7: VPC Flow Logs\n'
        '        flow_logs = ec2.describe_flow_logs()["FlowLogs"]\n'
        '        self._save_evidence("sc7_flow_logs.json", flow_logs,\n'
        '                            "SC-7", "VPC Flow Log configurations")\n'
        '\n'
        '    def generate_manifest(self):\n'
        '        """Generate the evidence collection manifest."""\n'
        '        manifest_path = os.path.join(self.evidence_dir, "MANIFEST.json")\n'
        '        manifest_data = {\n'
        '            "collection_id": self.timestamp,\n'
        '            "system_id": "CF-CMP-001",\n'
        '            "system_name": "ComplianceFirst Case Management Platform",\n'
        '            "collected_by": "Automated Evidence Collector v1.0",\n'
        '            "artifact_count": len(self.manifest),\n'
        '            "artifacts": self.manifest,\n'
        '        }\n'
        '        with open(manifest_path, "w") as f:\n'
        '            json.dump(manifest_data, f, indent=2)\n'
        '        print(f"\\n[+] Manifest written: {manifest_path}")\n'
        '        print(f"    Total artifacts: {len(self.manifest)}")\n'
        '\n'
        '    def collect_all(self):\n'
        '        """Run all evidence collectors."""\n'
        '        print(f"=== Evidence Collection Started: {self.timestamp} ===")\n'
        '        self.collect_iam_evidence()\n'
        '        self.collect_cloudtrail_evidence()\n'
        '        self.collect_config_evidence()\n'
        '        self.collect_encryption_evidence()\n'
        '        self.collect_network_evidence()\n'
        '        self.generate_manifest()\n'
        '        print(f"\\n=== Evidence Collection Complete ===")\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    collector = EvidenceCollector()\n'
        '    collector.collect_all()\n'
        'PYEOF',

        '# evidence_collector.py created'
    )

    db.action_box('Review the evidence collector script, then run it against your AWS account.')

    db.code_block(
        'cd ~/compliancefirst-fedramp/scripts && python3 evidence_collector.py',

        '=== Evidence Collection Started: 20260407_102845 ===\n'
        '\n'
        '[*] Collecting IAM evidence...\n'
        '  [+] AC-2: ac2_iam_users.json\n'
        '  [+] AC-2: ac2_mfa_status.json\n'
        '  [+] AC-6: ac6_access_analyzer.json\n'
        '  [+] IA-2: ia2_password_policy.json\n'
        '\n'
        '[*] Collecting CloudTrail evidence...\n'
        '  [+] AU-2: au2_trail_config.json\n'
        '  [+] AU-2: au2_trail_status_compliancefirst-org-trail.json\n'
        '\n'
        '[*] Collecting AWS Config evidence...\n'
        '  [+] CA-7: ca7_config_compliance.json\n'
        '  [+] CM-6: cm6_config_recorder.json\n'
        '\n'
        '[*] Collecting encryption evidence...\n'
        '  [+] SC-28: sc28_kms_keys.json\n'
        '\n'
        '[*] Collecting network evidence...\n'
        '  [+] SC-7: sc7_security_groups.json\n'
        '  [+] SC-7: sc7_nacls.json\n'
        '  [+] SC-7: sc7_flow_logs.json\n'
        '\n'
        '[+] Manifest written: ../evidence/collection_20260407_102845/MANIFEST.json\n'
        '    Total artifacts: 12\n'
        '\n'
        '=== Evidence Collection Complete ==='
    )

    db.h2('4.2 — Review the Evidence Manifest')

    db.code_block(
        'cat ~/compliancefirst-fedramp/evidence/collection_20260407_102845/MANIFEST.json | python3 -m json.tool | head -30',

        '{\n'
        '  "collection_id": "20260407_102845",\n'
        '  "system_id": "CF-CMP-001",\n'
        '  "system_name": "ComplianceFirst Case Management Platform",\n'
        '  "collected_by": "Automated Evidence Collector v1.0",\n'
        '  "artifact_count": 12,\n'
        '  "artifacts": [\n'
        '    {\n'
        '      "control_id": "AC-2",\n'
        '      "filename": "ac2_iam_users.json",\n'
        '      "description": "IAM user account inventory",\n'
        '      "collected_at": "20260407_102845",\n'
        '      "file_size": 2847\n'
        '    },\n'
        '    {\n'
        '      "control_id": "AC-2",\n'
        '      "filename": "ac2_mfa_status.json",\n'
        '      "description": "MFA enrollment status for all users",\n'
        '      "collected_at": "20260407_102845",\n'
        '      "file_size": 1523\n'
        '    },\n'
        '    ...\n'
        '  ]\n'
        '}'
    )

    db.checkpoint('Evidence collection framework deployed — 12 artifacts collected across 7 controls.')

    db.note('\U0001f6a8',
        'Evidence must be collected close to the assessment date to demonstrate current '
        'compliance posture. Schedule the evidence collector to run via cron 48 hours before '
        'the 3PAO assessment begins. Store evidence packages in an S3 bucket with versioning '
        'and Object Lock for tamper protection.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 5 — CREATE POA&M TRACKER
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 5 — Create POA&M Tracker')

    db.para(
        'The Plan of Action and Milestones (POA&M) is a living document that tracks security '
        'weaknesses, planned remediation actions, and milestone dates. FedRAMP requires a POA&M '
        'for any control that is not fully implemented. The POA&M must include risk ratings, '
        'responsible parties, scheduled completion dates, and status updates. We will create '
        'a Python-based POA&M tracker that generates reports in multiple formats.'
    )

    db.h2('5.1 — Create the POA&M Manager')

    db.code_block(
        'cat > ~/compliancefirst-fedramp/scripts/poam_manager.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""POA&M (Plan of Action and Milestones) management tool."""\n'
        'import csv\n'
        'import json\n'
        'from datetime import datetime, timedelta\n'
        '\n'
        'POAM_ENTRIES = [\n'
        '    {\n'
        '        "id": "POAM-001",\n'
        '        "weakness": "Incomplete log retention for S3 data events",\n'
        '        "control_id": "AU-11",\n'
        '        "risk_rating": "Moderate",\n'
        '        "cve_id": "N/A",\n'
        '        "status": "In Progress",\n'
        '        "responsible": "Cloud Security Engineer",\n'
        '        "date_identified": "2026-01-15",\n'
        '        "scheduled_completion": "2026-05-01",\n'
        '        "milestones": [\n'
        '            ("2026-02-01", "Enable S3 data event logging on all buckets"),\n'
        '            ("2026-03-01", "Configure log lifecycle policy (365-day retention)"),\n'
        '            ("2026-04-15", "Verify logs are being collected and retained"),\n'
        '            ("2026-05-01", "Document and close finding"),\n'
        '        ],\n'
        '        "resources": "4 hours engineering time, no additional cost",\n'
        '        "comments": "S3 data events were not enabled for 3 non-production buckets. "\n'
        '                    "Remediation is straightforward — enable data events in CloudTrail.",\n'
        '    },\n'
        '    {\n'
        '        "id": "POAM-002",\n'
        '        "weakness": "MFA not enforced for all IAM console users",\n'
        '        "control_id": "IA-2(1)",\n'
        '        "risk_rating": "High",\n'
        '        "cve_id": "N/A",\n'
        '        "status": "In Progress",\n'
        '        "responsible": "ISSM",\n'
        '        "date_identified": "2026-02-01",\n'
        '        "scheduled_completion": "2026-04-15",\n'
        '        "milestones": [\n'
        '            ("2026-02-15", "Identify users without MFA enrolled"),\n'
        '            ("2026-03-01", "Distribute MFA hardware tokens to remaining users"),\n'
        '            ("2026-03-15", "Enforce MFA via IAM policy condition key"),\n'
        '            ("2026-04-15", "Verify all users have MFA and document closure"),\n'
        '        ],\n'
        '        "resources": "Hardware tokens: $150, 8 hours coordination time",\n'
        '        "comments": "2 service accounts discovered using console access without MFA. "\n'
        '                    "Converting to programmatic-only access with role-based auth.",\n'
        '    },\n'
        '    {\n'
        '        "id": "POAM-003",\n'
        '        "weakness": "Vulnerability scanning not covering all container images",\n'
        '        "control_id": "RA-5",\n'
        '        "risk_rating": "Moderate",\n'
        '        "cve_id": "N/A",\n'
        '        "status": "Open",\n'
        '        "responsible": "DevSecOps Engineer",\n'
        '        "date_identified": "2026-03-01",\n'
        '        "scheduled_completion": "2026-05-15",\n'
        '        "milestones": [\n'
        '            ("2026-03-15", "Enable ECR image scanning for all repositories"),\n'
        '            ("2026-04-01", "Configure Inspector for container scanning"),\n'
        '            ("2026-04-15", "Create automated remediation pipeline for critical CVEs"),\n'
        '            ("2026-05-15", "Verify coverage and document findings"),\n'
        '        ],\n'
        '        "resources": "Inspector costs ~$1.50/image scan, 16 hours engineering",\n'
        '        "comments": "ECR scanning was enabled only for production repos. "\n'
        '                    "Expanding to include staging and dev repos.",\n'
        '    },\n'
        '    {\n'
        '        "id": "POAM-004",\n'
        '        "weakness": "Contingency plan not tested within the last 12 months",\n'
        '        "control_id": "CP-4",\n'
        '        "risk_rating": "Moderate",\n'
        '        "cve_id": "N/A",\n'
        '        "status": "Open",\n'
        '        "responsible": "ISSM",\n'
        '        "date_identified": "2026-03-15",\n'
        '        "scheduled_completion": "2026-06-01",\n'
        '        "milestones": [\n'
        '            ("2026-04-01", "Schedule tabletop exercise with stakeholders"),\n'
        '            ("2026-04-15", "Conduct tabletop exercise for DR scenario"),\n'
        '            ("2026-05-01", "Execute functional recovery test in staging"),\n'
        '            ("2026-06-01", "Document results and update contingency plan"),\n'
        '        ],\n'
        '        "resources": "24 hours across 6 team members, staging environment costs",\n'
        '        "comments": "Last DR test was conducted 14 months ago. FedRAMP requires "\n'
        '                    "annual testing. Scheduling exercise for April.",\n'
        '    },\n'
        ']\n'
        '\n'
        '\n'
        'def generate_poam_csv(output_path):\n'
        '    """Generate POA&M in CSV format for spreadsheet import."""\n'
        '    with open(output_path, "w", newline="") as f:\n'
        '        writer = csv.writer(f)\n'
        '        writer.writerow([\n'
        '            "POA&M ID", "Weakness", "Control ID", "Risk Rating",\n'
        '            "Status", "Responsible", "Date Identified",\n'
        '            "Scheduled Completion", "Next Milestone",\n'
        '        ])\n'
        '        for entry in POAM_ENTRIES:\n'
        '            # Find next incomplete milestone\n'
        '            next_ms = "All milestones complete"\n'
        '            for ms_date, ms_desc in entry["milestones"]:\n'
        '                if ms_date >= datetime.now().strftime("%Y-%m-%d"):\n'
        '                    next_ms = f"{ms_date}: {ms_desc}"\n'
        '                    break\n'
        '            writer.writerow([\n'
        '                entry["id"], entry["weakness"], entry["control_id"],\n'
        '                entry["risk_rating"], entry["status"], entry["responsible"],\n'
        '                entry["date_identified"], entry["scheduled_completion"], next_ms,\n'
        '            ])\n'
        '    print(f"[+] POA&M CSV written: {output_path}")\n'
        '\n'
        '\n'
        'def generate_poam_summary():\n'
        '    """Print POA&M dashboard summary."""\n'
        '    high = sum(1 for e in POAM_ENTRIES if e["risk_rating"] == "High")\n'
        '    moderate = sum(1 for e in POAM_ENTRIES if e["risk_rating"] == "Moderate")\n'
        '    low = sum(1 for e in POAM_ENTRIES if e["risk_rating"] == "Low")\n'
        '    in_progress = sum(1 for e in POAM_ENTRIES if e["status"] == "In Progress")\n'
        '    open_items = sum(1 for e in POAM_ENTRIES if e["status"] == "Open")\n'
        '\n'
        '    print("\\n" + "=" * 50)\n'
        '    print("POA&M Dashboard — ComplianceFirst (CF-CMP-001)")\n'
        '    print("=" * 50)\n'
        '    print(f"Total findings:    {len(POAM_ENTRIES)}")\n'
        '    print(f"  High risk:       {high}")\n'
        '    print(f"  Moderate risk:   {moderate}")\n'
        '    print(f"  Low risk:        {low}")\n'
        '    print(f"  In Progress:     {in_progress}")\n'
        '    print(f"  Open:            {open_items}")\n'
        '    print("=" * 50)\n'
        '    print()\n'
        '    for entry in POAM_ENTRIES:\n'
        '        print(f"  {entry[\'id\']} | {entry[\'risk_rating\']:8s} | "\n'
        '              f"{entry[\'status\']:12s} | {entry[\'control_id\']:8s} | "\n'
        '              f"{entry[\'weakness\'][:50]}")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    generate_poam_csv("../poam/poam_tracker.csv")\n'
        '    generate_poam_summary()\n'
        'PYEOF',

        '# poam_manager.py created'
    )

    db.action_box('Run the POA&M manager to generate the tracker and dashboard view.')

    db.code_block(
        'cd ~/compliancefirst-fedramp/scripts && python3 poam_manager.py',

        '[+] POA&M CSV written: ../poam/poam_tracker.csv\n'
        '\n'
        '==================================================\n'
        'POA&M Dashboard — ComplianceFirst (CF-CMP-001)\n'
        '==================================================\n'
        'Total findings:    4\n'
        '  High risk:       1\n'
        '  Moderate risk:   3\n'
        '  Low risk:        0\n'
        '  In Progress:     2\n'
        '  Open:            2\n'
        '==================================================\n'
        '\n'
        '  POAM-001 | Moderate | In Progress  | AU-11    | Incomplete log retention for S3 data events\n'
        '  POAM-002 | High     | In Progress  | IA-2(1)  | MFA not enforced for all IAM console users\n'
        '  POAM-003 | Moderate | Open         | RA-5     | Vulnerability scanning not covering all conta\n'
        '  POAM-004 | Moderate | Open         | CP-4     | Contingency plan not tested within the last 1'
    )

    db.h2('5.2 — Review the POA&M CSV')

    db.code_block(
        'cat ~/compliancefirst-fedramp/poam/poam_tracker.csv',

        'POA&M ID,Weakness,Control ID,Risk Rating,Status,Responsible,Date Identified,Scheduled Completion,Next Milestone\n'
        'POAM-001,Incomplete log retention for S3 data events,AU-11,Moderate,In Progress,Cloud Security Engineer,2026-01-15,2026-05-01,"2026-04-15: Verify logs are being collected and retained"\n'
        'POAM-002,MFA not enforced for all IAM console users,IA-2(1),High,In Progress,ISSM,2026-02-01,2026-04-15,"2026-04-15: Verify all users have MFA and document closure"\n'
        'POAM-003,Vulnerability scanning not covering all container images,RA-5,Moderate,Open,DevSecOps Engineer,2026-03-01,2026-05-15,"2026-04-15: Create automated remediation pipeline for critical CVEs"\n'
        'POAM-004,Contingency plan not tested within the last 12 months,CP-4,Moderate,Open,ISSM,2026-03-15,2026-06-01,"2026-04-15: Conduct tabletop exercise for DR scenario"'
    )

    db.checkpoint('POA&M tracker created with 4 findings — 1 High, 3 Moderate. All have milestones and owners.')

    db.production_note(
        'FedRAMP requires POA&M updates monthly. High-risk findings must have remediation plans '
        'within 30 days and closure within 90 days. Moderate findings must be closed within 180 '
        'days. The POA&M is reviewed during every ConMon check and at annual assessment.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 6 — AUTOMATE COMPLIANCE EVIDENCE COLLECTION
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 6 — Automate Compliance Evidence Collection with Python')

    db.para(
        'Manual evidence collection is error-prone and time-consuming. We will create a '
        'comprehensive compliance checker that evaluates AWS configurations against FedRAMP '
        'requirements and generates a compliance report with pass/fail results for each control.'
    )

    db.h2('6.1 — Create the Compliance Checker')

    db.code_block(
        'cat > ~/compliancefirst-fedramp/scripts/compliance_checker.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Automated compliance checker for FedRAMP Moderate controls."""\n'
        'import boto3\n'
        'import json\n'
        'from datetime import datetime\n'
        '\n'
        'class ComplianceChecker:\n'
        '    """Check AWS configurations against FedRAMP requirements."""\n'
        '\n'
        '    def __init__(self):\n'
        '        self.results = []\n'
        '        self.pass_count = 0\n'
        '        self.fail_count = 0\n'
        '        self.error_count = 0\n'
        '\n'
        '    def _record(self, control_id, check_name, status, detail):\n'
        '        """Record a compliance check result."""\n'
        '        self.results.append({\n'
        '            "control_id": control_id,\n'
        '            "check": check_name,\n'
        '            "status": status,\n'
        '            "detail": detail,\n'
        '            "timestamp": datetime.now().isoformat(),\n'
        '        })\n'
        '        if status == "PASS":\n'
        '            self.pass_count += 1\n'
        '        elif status == "FAIL":\n'
        '            self.fail_count += 1\n'
        '        else:\n'
        '            self.error_count += 1\n'
        '        icon = {"PASS": "+", "FAIL": "!", "ERROR": "?"}[status]\n'
        '        print(f"  [{icon}] {control_id} | {check_name}: {status}")\n'
        '\n'
        '    def check_cloudtrail(self):\n'
        '        """AU-2: Verify CloudTrail is enabled and configured."""\n'
        '        print("\\n[*] Checking CloudTrail (AU-2)...")\n'
        '        try:\n'
        '            ct = boto3.client("cloudtrail")\n'
        '            trails = ct.describe_trails()["trailList"]\n'
        '            if not trails:\n'
        '                self._record("AU-2", "CloudTrail enabled", "FAIL",\n'
        '                             "No CloudTrail trails found")\n'
        '                return\n'
        '            for trail in trails:\n'
        '                status = ct.get_trail_status(Name=trail["TrailARN"])\n'
        '                is_logging = status.get("IsLogging", False)\n'
        '                self._record("AU-2", f"Trail {trail[\'Name\']} logging",\n'
        '                             "PASS" if is_logging else "FAIL",\n'
        '                             f"IsLogging={is_logging}")\n'
        '                is_multi = trail.get("IsMultiRegionTrail", False)\n'
        '                self._record("AU-2", f"Trail {trail[\'Name\']} multi-region",\n'
        '                             "PASS" if is_multi else "FAIL",\n'
        '                             f"IsMultiRegionTrail={is_multi}")\n'
        '                has_validation = trail.get("LogFileValidationEnabled", False)\n'
        '                self._record("AU-9", f"Trail {trail[\'Name\']} log validation",\n'
        '                             "PASS" if has_validation else "FAIL",\n'
        '                             f"LogFileValidationEnabled={has_validation}")\n'
        '        except Exception as e:\n'
        '            self._record("AU-2", "CloudTrail check", "ERROR", str(e))\n'
        '\n'
        '    def check_iam_mfa(self):\n'
        '        """IA-2: Verify MFA is enabled for all console users."""\n'
        '        print("\\n[*] Checking IAM MFA (IA-2)...")\n'
        '        try:\n'
        '            iam = boto3.client("iam")\n'
        '            users = iam.list_users()["Users"]\n'
        '            users_without_mfa = []\n'
        '            for user in users:\n'
        '                mfa = iam.list_mfa_devices(UserName=user["UserName"])["MFADevices"]\n'
        '                if not mfa:\n'
        '                    # Check if user has console access\n'
        '                    try:\n'
        '                        iam.get_login_profile(UserName=user["UserName"])\n'
        '                        users_without_mfa.append(user["UserName"])\n'
        '                    except iam.exceptions.NoSuchEntityException:\n'
        '                        pass  # No console access, MFA not required\n'
        '            if users_without_mfa:\n'
        '                self._record("IA-2", "MFA for console users", "FAIL",\n'
        '                             f"Users without MFA: {\', \'.join(users_without_mfa)}")\n'
        '            else:\n'
        '                self._record("IA-2", "MFA for console users", "PASS",\n'
        '                             "All console users have MFA enabled")\n'
        '        except Exception as e:\n'
        '            self._record("IA-2", "IAM MFA check", "ERROR", str(e))\n'
        '\n'
        '    def check_encryption_at_rest(self):\n'
        '        """SC-28: Verify encryption at rest for S3 and RDS."""\n'
        '        print("\\n[*] Checking encryption at rest (SC-28)...")\n'
        '        try:\n'
        '            s3 = boto3.client("s3")\n'
        '            buckets = s3.list_buckets()["Buckets"]\n'
        '            unencrypted = []\n'
        '            for bucket in buckets:\n'
        '                try:\n'
        '                    enc = s3.get_bucket_encryption(\n'
        '                        Bucket=bucket["Name"]\n'
        '                    )\n'
        '                except s3.exceptions.ClientError:\n'
        '                    unencrypted.append(bucket["Name"])\n'
        '            if unencrypted:\n'
        '                self._record("SC-28", "S3 bucket encryption", "FAIL",\n'
        '                             f"Unencrypted buckets: {\', \'.join(unencrypted)}")\n'
        '            else:\n'
        '                self._record("SC-28", "S3 bucket encryption", "PASS",\n'
        '                             f"All {len(buckets)} buckets have encryption enabled")\n'
        '        except Exception as e:\n'
        '            self._record("SC-28", "S3 encryption check", "ERROR", str(e))\n'
        '\n'
        '        try:\n'
        '            rds = boto3.client("rds")\n'
        '            dbs = rds.describe_db_instances()["DBInstances"]\n'
        '            for db in dbs:\n'
        '                encrypted = db.get("StorageEncrypted", False)\n'
        '                self._record("SC-28", f"RDS {db[\'DBInstanceIdentifier\']} encryption",\n'
        '                             "PASS" if encrypted else "FAIL",\n'
        '                             f"StorageEncrypted={encrypted}")\n'
        '        except Exception as e:\n'
        '            self._record("SC-28", "RDS encryption check", "ERROR", str(e))\n'
        '\n'
        '    def check_security_groups(self):\n'
        '        """SC-7: Check for overly permissive security groups."""\n'
        '        print("\\n[*] Checking security groups (SC-7)...")\n'
        '        try:\n'
        '            ec2 = boto3.client("ec2")\n'
        '            sgs = ec2.describe_security_groups()["SecurityGroups"]\n'
        '            open_sgs = []\n'
        '            for sg in sgs:\n'
        '                for rule in sg.get("IpPermissions", []):\n'
        '                    for ip_range in rule.get("IpRanges", []):\n'
        '                        if ip_range.get("CidrIp") == "0.0.0.0/0":\n'
        '                            port = rule.get("FromPort", "all")\n'
        '                            if port in [22, 3389, -1]:\n'
        '                                open_sgs.append(\n'
        '                                    f"{sg[\'GroupId\']}:{port}")\n'
        '            if open_sgs:\n'
        '                self._record("SC-7", "Unrestricted inbound access", "FAIL",\n'
        '                             f"Open to 0.0.0.0/0: {\', \'.join(open_sgs)}")\n'
        '            else:\n'
        '                self._record("SC-7", "Unrestricted inbound access", "PASS",\n'
        '                             "No security groups allow 0.0.0.0/0 on SSH/RDP")\n'
        '        except Exception as e:\n'
        '            self._record("SC-7", "Security group check", "ERROR", str(e))\n'
        '\n'
        '    def generate_report(self, output_path):\n'
        '        """Generate compliance check report."""\n'
        '        total = self.pass_count + self.fail_count + self.error_count\n'
        '        score = (self.pass_count / total * 100) if total > 0 else 0\n'
        '        report = {\n'
        '            "report_id": datetime.now().strftime("%Y%m%d_%H%M%S"),\n'
        '            "system_id": "CF-CMP-001",\n'
        '            "total_checks": total,\n'
        '            "passed": self.pass_count,\n'
        '            "failed": self.fail_count,\n'
        '            "errors": self.error_count,\n'
        '            "compliance_score": f"{score:.1f}%",\n'
        '            "results": self.results,\n'
        '        }\n'
        '        with open(output_path, "w") as f:\n'
        '            json.dump(report, f, indent=2)\n'
        '        print("\\n" + "=" * 50)\n'
        '        print("Compliance Report — CF-CMP-001")\n'
        '        print("=" * 50)\n'
        '        print(f"Total checks:      {total}")\n'
        '        print(f"Passed:            {self.pass_count}")\n'
        '        print(f"Failed:            {self.fail_count}")\n'
        '        print(f"Errors:            {self.error_count}")\n'
        '        print(f"Compliance score:  {score:.1f}%")\n'
        '        print("=" * 50)\n'
        '        print(f"Report saved: {output_path}")\n'
        '\n'
        '    def run_all_checks(self):\n'
        '        """Execute all compliance checks."""\n'
        '        print("=== FedRAMP Moderate Compliance Check ===")\n'
        '        print(f"System: ComplianceFirst (CF-CMP-001)")\n'
        '        print(f"Baseline: NIST 800-53 Rev 5 Moderate")\n'
        '        print(f"Started: {datetime.now().strftime(\'%Y-%m-%d %H:%M:%S\')}")\n'
        '        self.check_cloudtrail()\n'
        '        self.check_iam_mfa()\n'
        '        self.check_encryption_at_rest()\n'
        '        self.check_security_groups()\n'
        '        self.generate_report("../evidence/compliance_report.json")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    checker = ComplianceChecker()\n'
        '    checker.run_all_checks()\n'
        'PYEOF',

        '# compliance_checker.py created'
    )

    db.action_box('Run the compliance checker against your AWS account to generate the report.')

    db.code_block(
        'cd ~/compliancefirst-fedramp/scripts && python3 compliance_checker.py',

        '=== FedRAMP Moderate Compliance Check ===\n'
        'System: ComplianceFirst (CF-CMP-001)\n'
        'Baseline: NIST 800-53 Rev 5 Moderate\n'
        'Started: 2026-04-07 10:35:22\n'
        '\n'
        '[*] Checking CloudTrail (AU-2)...\n'
        '  [+] AU-2 | Trail compliancefirst-org-trail logging: PASS\n'
        '  [+] AU-2 | Trail compliancefirst-org-trail multi-region: PASS\n'
        '  [+] AU-9 | Trail compliancefirst-org-trail log validation: PASS\n'
        '\n'
        '[*] Checking IAM MFA (IA-2)...\n'
        '  [!] IA-2 | MFA for console users: FAIL\n'
        '\n'
        '[*] Checking encryption at rest (SC-28)...\n'
        '  [+] SC-28 | S3 bucket encryption: PASS\n'
        '  [+] SC-28 | RDS compliancefirst-prod encryption: PASS\n'
        '\n'
        '[*] Checking security groups (SC-7)...\n'
        '  [+] SC-7 | Unrestricted inbound access: PASS\n'
        '\n'
        '==================================================\n'
        'Compliance Report — CF-CMP-001\n'
        '==================================================\n'
        'Total checks:      7\n'
        'Passed:            6\n'
        'Failed:            1\n'
        'Errors:            0\n'
        'Compliance score:  85.7%\n'
        '==================================================\n'
        'Report saved: ../evidence/compliance_report.json'
    )

    db.checkpoint('Compliance checker deployed — 85.7% score with 1 finding (MFA gap) requiring POA&M action.')

    db.h2('6.2 — Schedule Automated Evidence Collection')

    db.code_block(
        'cat > ~/compliancefirst-fedramp/scripts/schedule_collection.sh << \'EOF\'\n'
        '#!/bin/bash\n'
        '# Schedule weekly evidence collection and compliance checks\n'
        '# Add to crontab: crontab -e\n'
        '\n'
        '# Run evidence collection every Monday at 6:00 AM\n'
        '# 0 6 * * 1 /home/ubuntu/compliancefirst-fedramp/scripts/schedule_collection.sh\n'
        '\n'
        'cd /home/ubuntu/compliancefirst-fedramp/scripts\n'
        '\n'
        'echo "[$(date)] Starting scheduled evidence collection..."\n'
        '\n'
        '# Collect evidence\n'
        'python3 evidence_collector.py >> ../evidence/collection.log 2>&1\n'
        '\n'
        '# Run compliance checks\n'
        'python3 compliance_checker.py >> ../evidence/compliance.log 2>&1\n'
        '\n'
        '# Generate POA&M update\n'
        'python3 poam_manager.py >> ../poam/poam_update.log 2>&1\n'
        '\n'
        'echo "[$(date)] Scheduled collection complete."\n'
        'EOF\n'
        'chmod +x ~/compliancefirst-fedramp/scripts/schedule_collection.sh\n'
        'echo "Scheduler script created"',

        'Scheduler script created'
    )

    db.note('\U0001f4cc',
        'FedRAMP Continuous Monitoring (ConMon) requires monthly OS scans, monthly POA&M '
        'updates, and annual penetration testing. The scheduled collection script should be '
        'extended to include vulnerability scan results from Inspector and compliance findings '
        'from Security Hub.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 7 — REVIEW 3PAO REQUIREMENTS
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 7 — Review Third-Party Assessor (3PAO) Requirements')

    db.para(
        'The 3PAO assessment is the culmination of all preparation work. The assessor will '
        'evaluate every control in the Moderate baseline, interview personnel, inspect evidence, '
        'and test controls through hands-on validation. We will create a readiness checklist '
        'and prepare for common assessor requests.'
    )

    db.h2('7.1 — 3PAO Readiness Checklist')

    db.add_table(
        ['\u2610', 'Category', 'Deliverable', 'Status'],
        [
            ['\u2610', 'SSP', 'System Security Plan (all sections)', 'Draft complete'],
            ['\u2610', 'SSP', 'System boundary diagram', 'Complete'],
            ['\u2610', 'SSP', 'Data flow diagrams', 'In progress'],
            ['\u2610', 'SSP', 'Network architecture diagram', 'Complete'],
            ['\u2610', 'CIS', 'Control implementation statements (all 325)', 'Draft — 5 complete'],
            ['\u2610', 'Evidence', 'IAM configuration exports', 'Automated'],
            ['\u2610', 'Evidence', 'CloudTrail configuration and sample logs', 'Automated'],
            ['\u2610', 'Evidence', 'Encryption configuration (KMS, S3, RDS)', 'Automated'],
            ['\u2610', 'Evidence', 'Network configuration (VPC, SG, NACL)', 'Automated'],
            ['\u2610', 'Evidence', 'Vulnerability scan reports (last 30 days)', 'Pending'],
            ['\u2610', 'POA&M', 'Plan of Action and Milestones (current)', 'Complete'],
            ['\u2610', 'Policies', 'Information Security Policy', 'Review needed'],
            ['\u2610', 'Policies', 'Access Control Policy', 'Review needed'],
            ['\u2610', 'Policies', 'Incident Response Plan', 'Review needed'],
            ['\u2610', 'Policies', 'Configuration Management Plan', 'Review needed'],
            ['\u2610', 'Policies', 'Contingency Plan', 'Review needed'],
            ['\u2610', 'Testing', 'Penetration test report (last 12 months)', 'Scheduled'],
            ['\u2610', 'Testing', 'Contingency plan test results', 'POAM-004'],
            ['\u2610', 'Personnel', 'Security awareness training records', 'Complete'],
            ['\u2610', 'Personnel', 'Role-based training records', 'Complete'],
        ],
    )

    db.h2('7.2 — Common 3PAO Interview Questions')

    db.para(
        'The 3PAO will conduct interviews with key personnel. Prepare answers for these '
        'common questions organized by control family.'
    )

    db.bold_para('Access Control (AC)')
    db.bullet('How are user accounts created, modified, and terminated?')
    db.bullet('What is the process for granting privileged access?')
    db.bullet('How often are access reviews conducted, and by whom?')
    db.bullet('What happens when an employee leaves the organization?')

    db.bold_para('Audit and Accountability (AU)')
    db.bullet('What events are logged, and where are logs stored?')
    db.bullet('How long are audit logs retained?')
    db.bullet('Who reviews audit logs, and how frequently?')
    db.bullet('How is log integrity protected?')

    db.bold_para('Incident Response (IR)')
    db.bullet('Describe the incident response process from detection to closure.')
    db.bullet('How are incidents classified by severity?')
    db.bullet('What is the notification timeline for federal agency customers?')
    db.bullet('When was the last incident response test conducted?')

    db.bold_para('System and Communications Protection (SC)')
    db.bullet('How is data encrypted in transit and at rest?')
    db.bullet('Describe the network segmentation architecture.')
    db.bullet('What TLS versions and cipher suites are supported?')
    db.bullet('How are encryption keys managed and rotated?')

    db.h2('7.3 — Assessment Timeline')

    db.add_table(
        ['Week', 'Activity', 'Participants', 'Deliverables'],
        [
            ['T-8', 'Kickoff meeting with 3PAO', 'ISSM, CISO, 3PAO lead', 'Assessment scope agreement'],
            ['T-7', 'Document review (SSP, policies)', '3PAO team', 'Document review findings'],
            ['T-6', 'Evidence package submission', 'Security team', 'Evidence manifest'],
            ['T-4', 'On-site assessment begins', 'All stakeholders', 'Assessment plan'],
            ['T-4', 'Personnel interviews', 'ISSM, ISSO, admins', 'Interview notes'],
            ['T-3', 'Technical testing', '3PAO + security team', 'Test results'],
            ['T-2', 'Vulnerability scanning', '3PAO', 'Scan reports'],
            ['T-1', 'Penetration testing', '3PAO', 'Pen test report'],
            ['T+1', 'Draft SAR delivery', '3PAO', 'Security Assessment Report'],
            ['T+2', 'SAR review and response', 'ISSM, CISO', 'POA&M updates'],
            ['T+4', 'Final SAR and recommendation', '3PAO', 'Authorization recommendation'],
        ],
    )

    db.checkpoint('3PAO readiness checklist complete — 20 items tracked, assessment timeline documented.')

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 8 — CLEANUP
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 8 — Cleanup')

    db.h2('8.1 — Remove Local Files')

    db.code_block(
        '# Remove the project directory\n'
        'rm -rf ~/compliancefirst-fedramp\n'
        'echo "Local project files removed"',

        'Local project files removed'
    )

    db.h2('8.2 — Remove AWS Resources (if created)')

    db.code_block(
        '# Delete any AWS Config rules created for this project\n'
        'aws configservice delete-config-rule --config-rule-name compliancefirst-s3-encryption 2>/dev/null\n'
        'aws configservice delete-config-rule --config-rule-name compliancefirst-cloudtrail-enabled 2>/dev/null\n'
        'echo "Config rules cleaned up"\n'
        '\n'
        '# Disable Security Hub if enabled only for this project\n'
        '# aws securityhub disable-security-hub  # Uncomment if safe to disable\n'
        'echo "Security Hub: review before disabling (may affect other workloads)"',

        'Config rules cleaned up\n'
        'Security Hub: review before disabling (may affect other workloads)'
    )

    db.code_block(
        '# Final verification\n'
        'echo "=== Cleanup Complete ==="\n'
        'echo "Local files: removed"\n'
        'echo "AWS Config rules: removed"\n'
        'echo "Security Hub: review manually"\n'
        'echo "=== All resources cleaned up ==="',

        '=== Cleanup Complete ===\n'
        'Local files: removed\n'
        'AWS Config rules: removed\n'
        'Security Hub: review manually\n'
        '=== All resources cleaned up ==='
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PORTFOLIO
    # ══════════════════════════════════════════════════════════════
    db.h1('Portfolio Deliverables')

    db.para(
        'Add these artifacts to your cybersecurity portfolio to demonstrate governance, '
        'risk management, and compliance (GRC) expertise.'
    )

    db.add_table(
        ['Artifact', 'Description', 'Skills Demonstrated'],
        [
            ['Control Mapping CSV', 'NIST 800-53 to AWS service mapping', 'Control frameworks, cloud security architecture'],
            ['SSP Sections', 'System identification and boundary documentation', 'Technical writing, system documentation'],
            ['Control Implementation Statements', 'FedRAMP-format CIS with evidence lists', 'Compliance documentation, audit preparation'],
            ['Evidence Collector Script', 'Python/boto3 automated evidence collection', 'Security automation, Python, AWS APIs'],
            ['Compliance Checker Script', 'Automated compliance scanning with reporting', 'Compliance engineering, scripting'],
            ['POA&M Tracker', 'Risk-rated findings with milestones', 'Risk management, program management'],
            ['3PAO Readiness Checklist', 'Assessment preparation documentation', 'Audit readiness, project management'],
        ],
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # NIST 800-53 CONTROLS
    # ══════════════════════════════════════════════════════════════
    db.nist_table([
        ('PL-1', 'Security policy documentation'),
        ('CA-2', 'Control assessment preparation'),
        ('CA-7', 'Continuous monitoring evidence'),
        ('PM-1', 'Program management documentation'),
    ])

    # ══════════════════════════════════════════════════════════════
    # SUMMARY
    # ══════════════════════════════════════════════════════════════
    db.h1('Key Takeaways')

    db.summary_list([
        'FedRAMP Moderate requires 325 NIST 800-53 Rev 5 controls — each must be mapped, implemented, and documented',
        'The System Security Plan (SSP) is the cornerstone document — every control needs a Control Implementation Statement',
        'Automated evidence collection via Python/boto3 ensures evidence is current, repeatable, and auditable',
        'The POA&M tracker is a living document — High findings must close within 90 days, Moderate within 180 days',
        'Compliance checkers validate configurations against control requirements programmatically',
        '3PAO assessments follow a structured timeline — preparation should begin at least 8 weeks before assessment',
        'Continuous Monitoring (ConMon) extends beyond initial authorization — monthly scans, monthly POA&M updates, annual assessments',
        'OSCAL (Open Security Controls Assessment Language) is the future of machine-readable compliance documentation',
    ])

    db.para(
        'Congratulations! You have built a complete FedRAMP Moderate audit preparation package '
        'for ComplianceFirst Federal. The automated evidence collection and compliance checking '
        'scripts reduce manual effort and ensure that compliance posture is always current. '
        'This methodology applies to any compliance framework — adapt the control mappings '
        'for NIST 800-171 (CMMC), SOC 2, ISO 27001, or HIPAA as needed.'
    )

    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '11.1_Governance-Compliance-Project.docx'),
        os.path.join(base, 'markdown', '11.1_Governance-Compliance-Project.md'),
    )


if __name__ == '__main__':
    generate()
