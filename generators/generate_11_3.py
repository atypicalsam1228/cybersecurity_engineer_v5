"""
Generates Module 11.3 — Cross-Functional Partnership
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    # ── Title & Subtitle ──
    db.add_title('Cross-Functional Partnership')
    db.para('Module 11.3 — Embedding Security Across Engineering Teams | Phase 11: Leadership & Strategy')
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # 1. PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════
    db.h1('Project Overview')

    # ── Scenario ──
    db.h2('Scenario')
    db.para(
        'BridgeSecure Technologies is a 500-person fintech company that processes $2B in annual '
        'transactions across mobile, web, and API channels. The security team of 8 is overwhelmed — '
        'they are the bottleneck for every deployment, architecture decision, and vendor review. '
        'Engineering teams perceive security as a gate rather than a partner, and 73% of developers '
        'surveyed said they "work around" security reviews to meet sprint deadlines. After a '
        'penetration test revealed 14 critical vulnerabilities in production — all in code that '
        'bypassed security review — the CTO and CISO have agreed to transform the security '
        'operating model. Your mission is to embed security across all engineering teams by '
        'designing a security champions program, creating tabletop exercises, building risk '
        'communication frameworks, and establishing security review processes that scale without '
        'becoming bottlenecks.'
    )

    # ── Our Solution ──
    db.h2('Our Solution')
    db.para(
        'We will build a cross-functional security partnership program from the ground up. '
        'The approach includes: (1) designing and running a tabletop exercise to build '
        'organizational awareness, (2) creating a Security Champions program that embeds '
        'security advocates in every engineering team, (3) building a risk communication '
        'framework that translates technical findings into executive-level business impact, '
        '(4) creating security review checklists that engineering teams can self-serve, '
        '(5) designing a developer security training curriculum, (6) running a mock tabletop '
        'exercise, and (7) creating stakeholder communication templates. The goal is to '
        'shift from a centralized security gate to a distributed security partnership model.'
    )

    # ── About the Project ──
    db.h2('About the Project')
    db.add_table(
        ['Attribute', 'Detail'],
        [
            ['Module', '11.3 — Cross-Functional Partnership'],
            ['Phase', 'Phase 11: Leadership & Strategy'],
            ['Difficulty', 'Advanced'],
            ['Estimated Time', '4 – 5 hours (hands-on lab)'],
            ['Prerequisites', 'Module 11.1 (Governance & Compliance), Module 11.2 (Security Playbooks)'],
            ['Operating System', 'Any (documentation-focused project)'],
            ['Tools Required', 'Python 3, Markdown editor, presentation tool'],
            ['Focus Areas', 'Security leadership, risk communication, program management'],
        ],
    )

    # ── Steps To Be Performed ──
    db.h2('Steps To Be Performed')
    db.numbered('Design tabletop exercise scenario')
    db.numbered('Create security champions program charter')
    db.numbered('Build risk communication framework (technical to executive)')
    db.numbered('Create security review checklist for architecture decisions')
    db.numbered('Design security training curriculum for developers')
    db.numbered('Run a mock tabletop exercise')
    db.numbered('Create stakeholder communication templates')

    # ── Tools & Technologies ──
    db.h2('Tools & Technologies Used')
    db.add_table(
        ['Tool / Service', 'Purpose', 'Version / Notes'],
        [
            ['Python 3', 'Program management automation and report generation', 'v3.10+'],
            ['Jinja2', 'Template rendering for communications and reports', 'v3.1+'],
            ['Markdown', 'Documentation format for playbooks and charters', 'Standard'],
            ['Mermaid.js', 'Diagramming for communication flows', 'v10+'],
            ['pandas', 'Risk register and metrics tracking', 'v2.0+'],
            ['NIST CSF', 'Framework for program structure alignment', 'v2.0'],
            ['MITRE ATT&CK', 'Threat framework for tabletop scenarios', 'v14'],
        ],
    )

    # ── Estimated Time & Cost ──
    db.h2('Estimated Time & Cost')
    db.para('Estimated Time: 4 – 5 hours (hands-on lab)')
    db.para(
        'Estimated AWS Cost: $0. This project is documentation and program-design focused. '
        'No cloud resources are deployed. All deliverables are created locally using Python '
        'scripts and Markdown templates.'
    )

    # ── Architectural Diagram ──
    db.h2('Architectural Diagram')
    db.add_diagram(
        '┌──────────────────────────────────────────────────────────────────────┐\n'
        '│         BridgeSecure — Cross-Functional Security Model               │\n'
        '├──────────────────────────────────────────────────────────────────────┤\n'
        '│                                                                      │\n'
        '│                    ┌──────────────┐                                  │\n'
        '│                    │  Executive   │                                  │\n'
        '│                    │  Leadership  │                                  │\n'
        '│                    │ (CTO, CISO)  │                                  │\n'
        '│                    └──────┬───────┘                                  │\n'
        '│                           │                                          │\n'
        '│              ┌────────────┼────────────┐                             │\n'
        '│              ▼            ▼            ▼                             │\n'
        '│  ┌──────────────┐ ┌────────────┐ ┌──────────────┐                   │\n'
        '│  │   Security   │ │   Risk     │ │  Tabletop    │    GOVERNANCE    │\n'
        '│  │   Champions  │ │   Comms    │ │  Exercises   │                   │\n'
        '│  │   Program    │ │  Framework │ │  Program     │                   │\n'
        '│  └──────┬───────┘ └────────────┘ └──────────────┘                   │\n'
        '│         │                                                            │\n'
        '│         ▼                                                            │\n'
        '│  ┌──────────────────────────────────────────────────┐                │\n'
        '│  │            Engineering Teams (8 teams)            │   EXECUTION   │\n'
        '│  │  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐            │                │\n'
        '│  │  │Team A│ │Team B│ │Team C│ │Team D│  ...        │                │\n'
        '│  │  │  \u2605   │ │  \u2605   │ │  \u2605   │ │  \u2605   │            │                │\n'
        '│  │  └──────┘ └──────┘ └──────┘ └──────┘            │                │\n'
        '│  │   \u2605 = Security Champion (embedded in each team)  │                │\n'
        '│  └──────────────────────────────────────────────────┘                │\n'
        '│                                                                      │\n'
        '│  ┌──────────────────────────────────────────────────┐                │\n'
        '│  │         Self-Service Security Tooling             │   ENABLEMENT  │\n'
        '│  │  Review Checklists | Training | Templates        │                │\n'
        '│  └──────────────────────────────────────────────────┘                │\n'
        '│                                                                      │\n'
        '└──────────────────────────────────────────────────────────────────────┘'
    )

    # ── Final Result ──
    db.h2('Final Result')
    db.para(
        'By the end of this project you will have a complete cross-functional security '
        'partnership program that includes: (1) a tabletop exercise scenario with facilitator '
        'guide and participant materials, (2) a Security Champions program charter with '
        'selection criteria, training plan, and metrics, (3) a risk communication framework '
        'with templates for translating technical findings to executive audiences, (4) a '
        'self-service security review checklist for architecture decisions, (5) a developer '
        'security training curriculum covering secure coding, threat modeling, and cloud '
        'security, (6) a completed mock tabletop exercise with after-action report, and '
        '(7) stakeholder communication templates for incidents, risk briefings, and program '
        'updates. BridgeSecure will transform from a security-as-gate model to a '
        'security-as-partner model.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 1 — DESIGN TABLETOP EXERCISE SCENARIO
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 1 — Design Tabletop Exercise Scenario')

    db.para(
        'Tabletop exercises (TTX) test an organization\'s incident response capabilities in a '
        'low-stress, discussion-based format. We will design a realistic scenario based on '
        'MITRE ATT&CK techniques that tests BridgeSecure\'s ability to detect, respond to, '
        'and recover from a sophisticated attack targeting their payment processing platform.'
    )

    db.h2('1.1 — Create the Project Directory Structure')

    db.code_block(
        'mkdir -p ~/bridgesecure/{tabletop,champions,risk-comms,checklists,training,templates,scripts}\n'
        'cd ~/bridgesecure\n'
        'tree -L 1',

        'bridgesecure/\n'
        '\u251c\u2500\u2500 champions/\n'
        '\u251c\u2500\u2500 checklists/\n'
        '\u251c\u2500\u2500 risk-comms/\n'
        '\u251c\u2500\u2500 scripts/\n'
        '\u251c\u2500\u2500 tabletop/\n'
        '\u251c\u2500\u2500 templates/\n'
        '\u2514\u2500\u2500 training/\n'
        '\n'
        '7 directories, 0 files'
    )

    db.h2('1.2 — Create the Tabletop Exercise Generator')

    db.code_block(
        'cat > ~/bridgesecure/scripts/tabletop_generator.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Generate tabletop exercise materials based on MITRE ATT&CK."""\n'
        'from datetime import datetime\n'
        '\n'
        'EXERCISE = {\n'
        '    "title": "Operation Shadow Ledger",\n'
        '    "classification": "EXERCISE — NOT A REAL INCIDENT",\n'
        '    "duration": "3 hours",\n'
        '    "audience": [\n'
        '        "Executive Leadership (CTO, CISO, VP Engineering)",\n'
        '        "Security Operations Center (SOC) team",\n'
        '        "Engineering team leads (8 teams)",\n'
        '        "Legal and Compliance representatives",\n'
        '        "Public Relations / Communications team",\n'
        '    ],\n'
        '    "objectives": [\n'
        '        "Test incident detection and escalation procedures",\n'
        '        "Evaluate cross-team communication during a crisis",\n'
        '        "Validate executive decision-making on containment vs. business continuity",\n'
        '        "Identify gaps in the incident response plan",\n'
        '        "Practice customer and regulator notification procedures",\n'
        '    ],\n'
        '    "scenario_overview": (\n'
        '        "A sophisticated threat actor (APT-style) targets BridgeSecure\'s payment "\n'
        '        "processing platform. The attack chain spans 72 hours and progresses through "\n'
        '        "initial access via a compromised developer laptop, lateral movement to the "\n'
        '        "CI/CD pipeline, code injection into a payment microservice, and eventual "\n'
        '        "exfiltration of transaction records containing cardholder data (PCI scope). "\n'
        '        "The exercise tests detection at each stage and the organization\'s response."\n'
        '    ),\n'
        '    "injects": [\n'
        '        {\n'
        '            "time": "T+0 (Monday 09:00)",\n'
        '            "inject": "Initial Access — Phishing Email",\n'
        '            "description": (\n'
        '                "A developer on Team C receives a targeted phishing email disguised as "\n'
        '                "a GitHub security alert. The email contains a link to a convincing "\n'
        '                "lookalike page (gitbub-security[.]com) that captures their GitHub "\n'
        '                "credentials and session token. The developer reports the email as "\n'
        '                "suspicious 4 hours later after noticing unusual GitHub notifications."\n'
        '            ),\n'
        '            "mitre_tactic": "Initial Access (T1566.002 — Spearphishing Link)",\n'
        '            "discussion_questions": [\n'
        '                "How quickly would our email security tools detect this phishing email?",\n'
        '                "What is the process for a developer to report a suspected phishing email?",\n'
        '                "Who is notified when a phishing report is submitted?",\n'
        '                "What is the expected response time for phishing triage?",\n'
        '            ],\n'
        '        },\n'
        '        {\n'
        '            "time": "T+4h (Monday 13:00)",\n'
        '            "inject": "Credential Theft — GitHub Token Compromise",\n'
        '            "description": (\n'
        '                "Using the stolen GitHub credentials, the attacker accesses the "\n'
        '                "company\'s private repositories. They discover a .env file in a "\n'
        '                "staging branch containing AWS access keys for a CI/CD service account. "\n'
        '                "The attacker clones 12 repositories including the payment-gateway "\n'
        '                "microservice. GitHub audit logs show access from an unusual IP."\n'
        '            ),\n'
        '            "mitre_tactic": "Credential Access (T1528 — Steal Application Access Token)",\n'
        '            "discussion_questions": [\n'
        '                "Do we scan repositories for secrets? Would the .env file have been caught?",\n'
        '                "Are GitHub audit logs monitored in real-time?",\n'
        '                "How do we detect access from unusual geographic locations?",\n'
        '                "What is the blast radius of a compromised CI/CD service account?",\n'
        '            ],\n'
        '        },\n'
        '        {\n'
        '            "time": "T+24h (Tuesday 09:00)",\n'
        '            "inject": "Lateral Movement — CI/CD Pipeline Compromise",\n'
        '            "description": (\n'
        '                "The attacker uses the stolen AWS keys to access the CI/CD environment. "\n'
        '                "They modify the build pipeline to inject a backdoor into the "\n'
        '                "payment-gateway microservice during the next build. The backdoor "\n'
        '                "exfiltrates transaction data to an external endpoint. The modified "\n'
        '                "pipeline passes all existing tests because the backdoor is dormant "\n'
        '                "until activated by a specific HTTP header."\n'
        '            ),\n'
        '            "mitre_tactic": "Persistence (T1195.002 — Compromise Software Supply Chain)",\n'
        '            "discussion_questions": [\n'
        '                "Do we have integrity checks on our CI/CD pipeline configuration?",\n'
        '                "Would code review catch a sophisticated backdoor?",\n'
        '                "Are build artifacts signed and verified before deployment?",\n'
        '                "How would we detect unauthorized changes to pipeline definitions?",\n'
        '            ],\n'
        '        },\n'
        '        {\n'
        '            "time": "T+48h (Wednesday 09:00)",\n'
        '            "inject": "Data Exfiltration — Transaction Data Theft",\n'
        '            "description": (\n'
        '                "The compromised microservice is deployed to production during the "\n'
        '                "regular Wednesday deployment window. The backdoor activates and begins "\n'
        '                "exfiltrating transaction records at a rate of 100 records/minute to an "\n'
        '                "encrypted HTTPS endpoint. VPC Flow Logs show unusual outbound traffic "\n'
        '                "to a previously unseen IP address. GuardDuty generates a finding for "\n'
        '                "unusual network activity from the ECS task. After 6 hours, 36,000 "\n'
        '                "transaction records have been exfiltrated."\n'
        '            ),\n'
        '            "mitre_tactic": "Exfiltration (T1048 — Exfiltration Over Alternative Protocol)",\n'
        '            "discussion_questions": [\n'
        '                "Would our monitoring detect 100 records/minute exfiltration?",\n'
        '                "How do we distinguish legitimate API traffic from data exfiltration?",\n'
        '                "What is the decision process for shutting down a production service?",\n'
        '                "Who authorizes taking the payment gateway offline?",\n'
        '                "What are our PCI DSS breach notification obligations?",\n'
        '                "Do we have a pre-approved communication template for customers?",\n'
        '            ],\n'
        '        },\n'
        '        {\n'
        '            "time": "T+54h (Wednesday 15:00)",\n'
        '            "inject": "Discovery — The Breach is Confirmed",\n'
        '            "description": (\n'
        '                "The SOC confirms data exfiltration. 36,000 transaction records "\n'
        '                "containing cardholder names, masked card numbers (last 4 digits), "\n'
        '                "transaction amounts, and merchant IDs were exfiltrated. Full card "\n'
        '                "numbers were NOT stored (PCI DSS compliant). The CISO must now brief "\n'
        '                "the CEO, notify the card brands, engage forensics, and prepare "\n'
        '                "customer communications."\n'
        '            ),\n'
        '            "mitre_tactic": "Impact (T1537 — Transfer Data to Cloud Account)",\n'
        '            "discussion_questions": [\n'
        '                "What is our breach notification timeline (PCI DSS, state laws)?",\n'
        '                "Who drafts the customer notification? Legal? PR? CISO?",\n'
        '                "Do we engage external forensics firm or handle internally?",\n'
        '                "How do we communicate to regulators (FinCEN, state AGs)?",\n'
        '                "What is the business impact assessment process?",\n'
        '                "How do we prevent this from happening again?",\n'
        '            ],\n'
        '        },\n'
        '    ],\n'
        '}\n'
        '\n'
        '\n'
        'def render_facilitator_guide(output_path):\n'
        '    """Generate the facilitator guide document."""\n'
        '    with open(output_path, "w") as f:\n'
        '        f.write(f"# Tabletop Exercise: {EXERCISE[\'title\']}\\n\\n")\n'
        '        f.write(f"**Classification:** {EXERCISE[\'classification\']}\\n\\n")\n'
        '        f.write(f"**Duration:** {EXERCISE[\'duration\']}\\n\\n")\n'
        '        f.write(f"**Date:** {datetime.now().strftime(\'%Y-%m-%d\')}\\n\\n")\n'
        '        f.write("---\\n\\n")\n'
        '        f.write("## Audience\\n\\n")\n'
        '        for a in EXERCISE["audience"]:\n'
        '            f.write(f"- {a}\\n")\n'
        '        f.write("\\n## Exercise Objectives\\n\\n")\n'
        '        for i, obj in enumerate(EXERCISE["objectives"], 1):\n'
        '            f.write(f"{i}. {obj}\\n")\n'
        '        f.write(f"\\n## Scenario Overview\\n\\n{EXERCISE[\'scenario_overview\']}\\n\\n")\n'
        '        f.write("---\\n\\n")\n'
        '        for inject in EXERCISE["injects"]:\n'
        '            f.write(f"## Inject: {inject[\'inject\']}\\n\\n")\n'
        '            f.write(f"**Time:** {inject[\'time\']}\\n\\n")\n'
        '            f.write(f"**MITRE ATT&CK:** {inject[\'mitre_tactic\']}\\n\\n")\n'
        '            f.write(f"{inject[\'description\']}\\n\\n")\n'
        '            f.write("### Discussion Questions\\n\\n")\n'
        '            for q in inject["discussion_questions"]:\n'
        '                f.write(f"- {q}\\n")\n'
        '            f.write("\\n---\\n\\n")\n'
        '    total_questions = sum(len(i["discussion_questions"]) for i in EXERCISE["injects"])\n'
        '    print(f"[+] Facilitator guide: {output_path}")\n'
        '    print(f"    Injects: {len(EXERCISE[\'injects\'])}")\n'
        '    print(f"    Discussion questions: {total_questions}")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    render_facilitator_guide("../tabletop/facilitator_guide.md")\n'
        'PYEOF\n'
        'chmod +x ~/bridgesecure/scripts/tabletop_generator.py',

        '# tabletop_generator.py created'
    )

    db.action_box('Run the tabletop generator to create the facilitator guide.')

    db.code_block(
        'cd ~/bridgesecure/scripts && python3 tabletop_generator.py',

        '[+] Facilitator guide: ../tabletop/facilitator_guide.md\n'
        '    Injects: 5\n'
        '    Discussion questions: 24'
    )

    db.checkpoint('Tabletop exercise created — "Operation Shadow Ledger" with 5 injects and 24 discussion questions.')

    db.h2('1.3 — Review the Inject Timeline')

    db.add_table(
        ['Time', 'Inject', 'MITRE Tactic', 'Key Decision Point'],
        [
            ['T+0', 'Phishing email to developer', 'Initial Access', 'Speed of phishing report/triage'],
            ['T+4h', 'GitHub credential theft', 'Credential Access', 'Secret scanning, audit log monitoring'],
            ['T+24h', 'CI/CD pipeline compromise', 'Persistence', 'Pipeline integrity, code review'],
            ['T+48h', 'Data exfiltration (36K records)', 'Exfiltration', 'Production shutdown decision authority'],
            ['T+54h', 'Breach confirmed', 'Impact', 'Notification timeline, external comms'],
        ],
    )

    db.note('\U0001f6a8',
        'The facilitator should present each inject one at a time, allowing 30 minutes for '
        'group discussion before revealing the next inject. The exercise is discussion-based — '
        'there are no right or wrong answers. The goal is to identify gaps and build muscle '
        'memory for real incidents.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 2 — CREATE SECURITY CHAMPIONS PROGRAM CHARTER
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 2 — Create Security Champions Program Charter')

    db.para(
        'A Security Champions program embeds security-aware engineers in every development '
        'team. Champions are not full-time security staff — they are developers who volunteer '
        'to be their team\'s security advocate, receiving additional training and serving as the '
        'first point of contact for security questions. This model scales security coverage '
        'without growing the security team headcount.'
    )

    db.h2('2.1 — Generate the Program Charter')

    db.code_block(
        'cat > ~/bridgesecure/scripts/champions_charter.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Generate Security Champions Program charter and materials."""\n'
        'from datetime import datetime\n'
        '\n'
        'PROGRAM = {\n'
        '    "name": "BridgeSecure Security Champions Program",\n'
        '    "mission": (\n'
        '        "To embed security expertise in every engineering team, creating a distributed "\n'
        '        "security model that scales with the organization. Champions serve as force "\n'
        '        "multipliers for the security team, enabling faster security reviews, earlier "\n'
        '        "threat detection, and a security-aware engineering culture."\n'
        '    ),\n'
        '    "selection_criteria": [\n'
        '        "Minimum 1 year tenure at BridgeSecure",\n'
        '        "Active contributor to their engineering team",\n'
        '        "Interest in security (voluntary participation)",\n'
        '        "Manager approval for 10% time allocation to security activities",\n'
        '        "Willingness to complete the Champion training curriculum (40 hours)",\n'
        '        "Commitment to serve as Champion for minimum 12 months",\n'
        '    ],\n'
        '    "responsibilities": [\n'
        '        "Conduct first-pass security reviews for team PRs and architecture proposals",\n'
        '        "Triage security findings from SAST/DAST tools for their team",\n'
        '        "Attend monthly Security Champions meetup (2 hours)",\n'
        '        "Maintain team-specific threat model and risk register",\n'
        '        "Escalate security concerns to the central security team",\n'
        '        "Mentor other team members on secure coding practices",\n'
        '        "Represent security perspective in sprint planning and design reviews",\n'
        '        "Participate in incident response for incidents affecting their service",\n'
        '    ],\n'
        '    "training_curriculum": [\n'
        '        {"module": "Secure Coding Fundamentals", "hours": 8,\n'
        '         "topics": "OWASP Top 10, input validation, output encoding, auth patterns"},\n'
        '        {"module": "Threat Modeling", "hours": 8,\n'
        '         "topics": "STRIDE, attack trees, data flow diagrams, risk scoring"},\n'
        '        {"module": "Cloud Security Architecture", "hours": 8,\n'
        '         "topics": "IAM, network security, encryption, logging, shared responsibility"},\n'
        '        {"module": "Security Testing", "hours": 8,\n'
        '         "topics": "SAST, DAST, SCA, container scanning, dependency auditing"},\n'
        '        {"module": "Incident Response for Engineers", "hours": 8,\n'
        '         "topics": "Detection, containment, evidence preservation, post-mortem"},\n'
        '    ],\n'
        '    "metrics": [\n'
        '        {"metric": "Security review coverage", "target": "100% of PRs with security impact",\n'
        '         "measurement": "Champion-reviewed PRs / total security-relevant PRs"},\n'
        '        {"metric": "Mean time to security review", "target": "< 24 hours",\n'
        '         "measurement": "Time from PR submission to security review completion"},\n'
        '        {"metric": "Vulnerability reduction", "target": "50% reduction in production vulns",\n'
        '         "measurement": "Critical/High vulns per team per quarter"},\n'
        '        {"metric": "Training completion", "target": "100% of Champions certified",\n'
        '         "measurement": "Champions completing 40-hour curriculum"},\n'
        '        {"metric": "Champion satisfaction", "target": "> 4.0/5.0",\n'
        '         "measurement": "Quarterly Champion survey score"},\n'
        '        {"metric": "Developer perception", "target": "> 70% positive",\n'
        '         "measurement": "Annual developer survey: security team as partner vs. gate"},\n'
        '    ],\n'
        '    "recognition": [\n'
        '        "Security Champion of the Quarter award (company all-hands recognition)",\n'
        '        "Annual security conference attendance (paid by company)",\n'
        '        "Security certification sponsorship (CSSLP, AWS Security Specialty)",\n'
        '        "Champion contributions included in performance reviews",\n'
        '        "Dedicated Slack channel for Champions with CISO participation",\n'
        '    ],\n'
        '}\n'
        '\n'
        '\n'
        'def render_charter(output_path):\n'
        '    """Render the program charter as Markdown."""\n'
        '    with open(output_path, "w") as f:\n'
        '        f.write(f"# {PROGRAM[\'name\']}\\n\\n")\n'
        '        f.write(f"**Effective Date:** {datetime.now().strftime(\'%Y-%m-%d\')}\\n\\n")\n'
        '        f.write(f"**Program Sponsor:** CISO\\n\\n")\n'
        '        f.write(f"**Program Manager:** Security Engineering Lead\\n\\n")\n'
        '        f.write("---\\n\\n")\n'
        '        f.write(f"## Mission\\n\\n{PROGRAM[\'mission\']}\\n\\n")\n'
        '        f.write("## Selection Criteria\\n\\n")\n'
        '        for c in PROGRAM["selection_criteria"]:\n'
        '            f.write(f"- {c}\\n")\n'
        '        f.write("\\n## Champion Responsibilities\\n\\n")\n'
        '        for r in PROGRAM["responsibilities"]:\n'
        '            f.write(f"- {r}\\n")\n'
        '        f.write("\\n## Training Curriculum (40 hours total)\\n\\n")\n'
        '        f.write("| Module | Hours | Topics |\\n")\n'
        '        f.write("|---|---|---|\\n")\n'
        '        for t in PROGRAM["training_curriculum"]:\n'
        '            f.write(f"| {t[\'module\']} | {t[\'hours\']} | {t[\'topics\']} |\\n")\n'
        '        f.write("\\n## Program Metrics\\n\\n")\n'
        '        f.write("| Metric | Target | Measurement |\\n")\n'
        '        f.write("|---|---|---|\\n")\n'
        '        for m in PROGRAM["metrics"]:\n'
        '            f.write(f"| {m[\'metric\']} | {m[\'target\']} | {m[\'measurement\']} |\\n")\n'
        '        f.write("\\n## Recognition & Incentives\\n\\n")\n'
        '        for r in PROGRAM["recognition"]:\n'
        '            f.write(f"- {r}\\n")\n'
        '    print(f"[+] Charter: {output_path}")\n'
        '    print(f"    Responsibilities: {len(PROGRAM[\'responsibilities\'])}")\n'
        '    print(f"    Training hours: "\n'
        '          f"{sum(t[\'hours\'] for t in PROGRAM[\'training_curriculum\'])}")\n'
        '    print(f"    Program metrics: {len(PROGRAM[\'metrics\'])}")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    render_charter("../champions/program_charter.md")\n'
        'PYEOF',

        '# champions_charter.py created'
    )

    db.code_block(
        'cd ~/bridgesecure/scripts && python3 champions_charter.py',

        '[+] Charter: ../champions/program_charter.md\n'
        '    Responsibilities: 8\n'
        '    Training hours: 40\n'
        '    Program metrics: 6'
    )

    db.checkpoint('Security Champions program charter created — 8 responsibilities, 40-hour curriculum, 6 success metrics.')

    db.h2('2.2 — Program Metrics Dashboard')

    db.add_table(
        ['Metric', 'Baseline (Current)', 'Target (6 months)', 'Target (12 months)'],
        [
            ['Security review coverage', '35%', '75%', '100%'],
            ['Mean time to security review', '5 days', '48 hours', '24 hours'],
            ['Production vulns (Critical/High)', '14/quarter', '10/quarter', '7/quarter'],
            ['Training completion rate', '0%', '80%', '100%'],
            ['Champion satisfaction', 'N/A', '3.5/5.0', '4.0/5.0'],
            ['Developer perception (partner)', '27%', '50%', '70%'],
        ],
    )

    db.production_note(
        'The first 90 days of a Champions program are critical. Start with volunteers who are '
        'already security-interested. Quick wins build credibility — have Champions fix the '
        'easiest SAST findings first, then celebrate the reduction in the company all-hands. '
        'Never make Champions responsible for their team\'s security — they are advisors, '
        'not owners.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 3 — BUILD RISK COMMUNICATION FRAMEWORK
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 3 — Build Risk Communication Framework')

    db.para(
        'Security teams often struggle to communicate risk in business terms. A critical SQL '
        'injection vulnerability means nothing to a CFO — but "$2M potential fine for PCI '
        'non-compliance" gets immediate attention. We will build a framework that translates '
        'technical security findings into business impact statements for different audiences.'
    )

    db.h2('3.1 — Create the Risk Translation Engine')

    db.code_block(
        'cat > ~/bridgesecure/scripts/risk_translator.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Translate technical security findings into business impact statements."""\n'
        'import json\n'
        'from datetime import datetime\n'
        '\n'
        'AUDIENCE_PROFILES = {\n'
        '    "executive": {\n'
        '        "title": "Executive Leadership (CEO, CFO, Board)",\n'
        '        "cares_about": ["Revenue impact", "Regulatory fines", "Brand reputation",\n'
        '                        "Customer trust", "Shareholder value"],\n'
        '        "communication_style": "Business outcome focused, quantified in dollars and risk levels",\n'
        '        "format": "One-page brief with risk heatmap, 5-minute verbal briefing",\n'
        '        "frequency": "Monthly executive risk summary, immediate for SEV-1/SEV-2",\n'
        '    },\n'
        '    "engineering_vp": {\n'
        '        "title": "VP Engineering / CTO",\n'
        '        "cares_about": ["Engineering velocity impact", "Technical debt",\n'
        '                        "Team productivity", "Architecture decisions"],\n'
        '        "communication_style": "Technical context with business justification",\n'
        '        "format": "Architecture decision records, sprint impact estimates",\n'
        '        "frequency": "Bi-weekly sync, immediate for production impacting findings",\n'
        '    },\n'
        '    "engineering_team": {\n'
        '        "title": "Engineering Team Leads and Developers",\n'
        '        "cares_about": ["Specific code/config to fix", "Remediation steps",\n'
        '                        "Sprint impact", "Testing requirements"],\n'
        '        "communication_style": "Actionable technical detail with clear priority",\n'
        '        "format": "Jira tickets with reproduction steps, remediation guidance",\n'
        '        "frequency": "Real-time via Slack + Jira, weekly security digest",\n'
        '    },\n'
        '    "legal_compliance": {\n'
        '        "title": "Legal and Compliance Team",\n'
        '        "cares_about": ["Regulatory exposure", "Notification obligations",\n'
        '                        "Contract implications", "Audit findings"],\n'
        '        "communication_style": "Regulatory framework references, timeline-focused",\n'
        '        "format": "Compliance impact assessment with regulatory citations",\n'
        '        "frequency": "Quarterly compliance review, immediate for breach indicators",\n'
        '    },\n'
        '}\n'
        '\n'
        'RISK_TRANSLATIONS = [\n'
        '    {\n'
        '        "technical_finding": "SQL Injection vulnerability in payment API endpoint",\n'
        '        "cvss_score": 9.8,\n'
        '        "translations": {\n'
        '            "executive": (\n'
        '                "A critical vulnerability in our payment system could allow attackers "\n'
        '                "to steal customer payment data. Business impact: (1) PCI DSS "\n'
        '                "non-compliance fine of $100K-$500K per month, (2) card brand penalties "\n'
        '                "of $5K-$100K per incident, (3) estimated customer notification cost of "\n'
        '                "$150 per affected record, (4) potential loss of payment processing "\n'
        '                "capability during remediation. Estimated total exposure: $2.1M. "\n'
        '                "Remediation timeline: 48 hours with 2 engineers."\n'
        '            ),\n'
        '            "engineering_vp": (\n'
        '                "Critical SQL injection in the /api/v2/payments/process endpoint. "\n'
        '                "This bypasses our parameterized query pattern — likely introduced in "\n'
        '                "PR #4521 during the query optimization refactor. Impact: blocks our "\n'
        '                "PCI DSS audit scheduled for next month. Fix is straightforward "\n'
        '                "(parameterized queries) but needs regression testing across 12 API "\n'
        '                "endpoints. Estimated sprint impact: 2 story points, 2 engineers, "\n'
        '                "48 hours."\n'
        '            ),\n'
        '            "engineering_team": (\n'
        '                "SQLi in payment_service/api/views.py:line 247. The raw SQL query "\n'
        '                "concatenates user input into the WHERE clause. Fix: replace with "\n'
        '                "Django ORM query or use parameterized query with %s placeholders. "\n'
        '                "Regression tests needed for: process_payment, refund_payment, "\n'
        '                "batch_settlement. See remediation guide: docs/secure-coding/sqli.md"\n'
        '            ),\n'
        '            "legal_compliance": (\n'
        '                "PCI DSS Requirement 6.5.1 violation: injection flaws in payment "\n'
        '                "processing code. If exploited before remediation, triggers PCI DSS "\n'
        '                "Requirement 12.10 incident response and potential Requirement 12.8 "\n'
        '                "service provider notification. State breach notification laws may "\n'
        '                "apply if cardholder data is accessed (46 states + DC). Recommended "\n'
        '                "action: remediate within 48 hours and document as evidence for QSA."\n'
        '            ),\n'
        '        },\n'
        '    },\n'
        '    {\n'
        '        "technical_finding": "AWS IAM role with overly permissive policy (AdministratorAccess)",\n'
        '        "cvss_score": 7.5,\n'
        '        "translations": {\n'
        '            "executive": (\n'
        '                "A system account has unrestricted access to all cloud resources, "\n'
        '                "including the ability to delete production databases, modify billing, "\n'
        '                "and access customer data. If this account is compromised, an attacker "\n'
        '                "could take full control of our cloud environment. Business impact: "\n'
        '                "potential full production outage ($50K/hour), regulatory violations "\n'
        '                "across PCI DSS, SOC 2, and FedRAMP. Estimated exposure: $1.2M. "\n'
        '                "Fix: 4 hours to scope permissions, 1 week to test and deploy."\n'
        '            ),\n'
        '            "engineering_vp": (\n'
        '                "The CI/CD pipeline service role has AdministratorAccess attached. "\n'
        '                "This violates least privilege (NIST AC-6) and expands the blast radius "\n'
        '                "of any pipeline compromise. We need to: (1) enumerate actual permissions "\n'
        '                "needed using IAM Access Analyzer, (2) create a scoped policy, (3) test "\n'
        '                "in staging, (4) deploy. Sprint impact: 3 story points, 1 engineer."\n'
        '            ),\n'
        '            "engineering_team": (\n'
        '                "The arn:aws:iam::123456789012:role/cicd-deploy-role has the AWS-managed "\n'
        '                "AdministratorAccess policy attached. Steps: (1) run IAM Access Analyzer "\n'
        '                "to generate last-accessed report, (2) create custom policy with only "\n'
        '                "required permissions, (3) attach new policy and remove AdminAccess, "\n'
        '                "(4) monitor CloudTrail for AccessDenied errors for 7 days."\n'
        '            ),\n'
        '            "legal_compliance": (\n'
        '                "SOC 2 CC6.1 and CC6.3 (Logical Access Controls) finding: service "\n'
        '                "account with unrestricted access. FedRAMP AC-6 (Least Privilege) "\n'
        '                "non-compliance if in-scope. Document remediation in POA&M with "\n'
        '                "30-day closure target. Include in next SOC 2 Type II evidence package."\n'
        '            ),\n'
        '        },\n'
        '    },\n'
        ']\n'
        '\n'
        '\n'
        'def generate_risk_report(output_path):\n'
        '    """Generate the risk communication framework document."""\n'
        '    with open(output_path, "w") as f:\n'
        '        f.write("# Risk Communication Framework\\n\\n")\n'
        '        f.write(f"**Generated:** {datetime.now().strftime(\'%Y-%m-%d\')}\\n\\n")\n'
        '        f.write("## Audience Profiles\\n\\n")\n'
        '        for key, profile in AUDIENCE_PROFILES.items():\n'
        '            f.write(f"### {profile[\'title\']}\\n\\n")\n'
        '            f.write(f"**Cares About:** {\', \'.join(profile[\'cares_about\'])}\\n\\n")\n'
        '            f.write(f"**Style:** {profile[\'communication_style\']}\\n\\n")\n'
        '            f.write(f"**Format:** {profile[\'format\']}\\n\\n")\n'
        '            f.write(f"**Frequency:** {profile[\'frequency\']}\\n\\n")\n'
        '        f.write("---\\n\\n")\n'
        '        f.write("## Translation Examples\\n\\n")\n'
        '        for finding in RISK_TRANSLATIONS:\n'
        '            f.write(f"### Finding: {finding[\'technical_finding\']}\\n\\n")\n'
        '            f.write(f"**CVSS Score:** {finding[\'cvss_score\']}\\n\\n")\n'
        '            for audience, translation in finding["translations"].items():\n'
        '                f.write(f"#### For {AUDIENCE_PROFILES[audience][\'title\']}\\n\\n")\n'
        '                f.write(f"{translation}\\n\\n")\n'
        '            f.write("---\\n\\n")\n'
        '    print(f"[+] Risk framework: {output_path}")\n'
        '    print(f"    Audience profiles: {len(AUDIENCE_PROFILES)}")\n'
        '    print(f"    Translation examples: {len(RISK_TRANSLATIONS)}")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    generate_risk_report("../risk-comms/risk_communication_framework.md")\n'
        'PYEOF',

        '# risk_translator.py created'
    )

    db.code_block(
        'cd ~/bridgesecure/scripts && python3 risk_translator.py',

        '[+] Risk framework: ../risk-comms/risk_communication_framework.md\n'
        '    Audience profiles: 4\n'
        '    Translation examples: 2'
    )

    db.checkpoint('Risk communication framework created — 4 audience profiles with 2 translation examples.')

    db.h2('3.2 — Risk Communication Matrix')

    db.add_table(
        ['Audience', 'Language', 'Metrics That Matter', 'Cadence'],
        [
            ['CEO / Board', 'Business outcomes, dollars', 'Revenue at risk, regulatory exposure', 'Quarterly + SEV-1'],
            ['CFO', 'Financial impact, ROI', 'Cost of breach, security spend efficiency', 'Monthly'],
            ['CTO / VP Eng', 'Tech debt, velocity impact', 'Sprint impact, remediation effort', 'Bi-weekly'],
            ['Dev Teams', 'Code-level specifics', 'Vulns per release, fix time', 'Real-time + weekly'],
            ['Legal', 'Regulatory citations', 'Compliance gaps, notification timelines', 'Quarterly + incidents'],
        ],
    )

    db.note('\U0001f4cc',
        'The single most important skill for a security leader is translating technical risk '
        'into business impact. Practice this with every finding: "This vulnerability could '
        'result in [business outcome] costing approximately [dollar amount] with a probability '
        'of [likelihood]. Remediation requires [effort]."'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 4 — SECURITY REVIEW CHECKLIST
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 4 — Create Security Review Checklist for Architecture Decisions')

    db.para(
        'Self-service security checklists empower engineering teams to perform initial security '
        'reviews without waiting for the security team. The checklist covers the most common '
        'security concerns for cloud architecture decisions and flags items that require '
        'escalation to the security team.'
    )

    db.h2('4.1 — Architecture Decision Security Checklist')

    db.code_block(
        'cat > ~/bridgesecure/checklists/architecture_security_checklist.md << \'EOF\'\n'
        '# Architecture Decision Security Checklist\n'
        '\n'
        '## Instructions\n'
        'Complete this checklist for every architecture proposal, new service deployment,\n'
        'or significant infrastructure change. Items marked with \u26a0\ufe0f require escalation\n'
        'to the security team if the answer is "No" or "N/A".\n'
        '\n'
        '## 1. Authentication & Authorization\n'
        '- [ ] All API endpoints require authentication\n'
        '- [ ] \u26a0\ufe0f Service-to-service calls use IAM roles (not static credentials)\n'
        '- [ ] User authentication uses SSO / federated identity\n'
        '- [ ] \u26a0\ufe0f MFA is required for all admin/privileged access\n'
        '- [ ] Authorization follows least privilege principle\n'
        '- [ ] API rate limiting is implemented\n'
        '\n'
        '## 2. Data Protection\n'
        '- [ ] \u26a0\ufe0f All data at rest is encrypted with KMS CMK\n'
        '- [ ] \u26a0\ufe0f All data in transit uses TLS 1.2+\n'
        '- [ ] PII/sensitive data is identified and classified\n'
        '- [ ] \u26a0\ufe0f S3 buckets have Block Public Access enabled\n'
        '- [ ] Database credentials are in Secrets Manager (not env vars)\n'
        '- [ ] Data retention policies are defined\n'
        '\n'
        '## 3. Network Security\n'
        '- [ ] Application is deployed in private subnets\n'
        '- [ ] \u26a0\ufe0f No direct internet access from application tier\n'
        '- [ ] Security groups follow deny-all default\n'
        '- [ ] VPC endpoints used for AWS service access\n'
        '- [ ] WAF rules protect public-facing endpoints\n'
        '\n'
        '## 4. Logging & Monitoring\n'
        '- [ ] Application logs include security-relevant events\n'
        '- [ ] \u26a0\ufe0f CloudTrail data events are enabled for sensitive resources\n'
        '- [ ] Alerting is configured for error spikes and anomalies\n'
        '- [ ] Log retention meets compliance requirements (365 days)\n'
        '\n'
        '## 5. Resilience\n'
        '- [ ] Architecture is multi-AZ\n'
        '- [ ] Automated backups are configured and tested\n'
        '- [ ] Recovery procedures are documented\n'
        '- [ ] Dependencies are identified and monitored\n'
        '\n'
        '## 6. Supply Chain\n'
        '- [ ] \u26a0\ufe0f Third-party dependencies are pinned to specific versions\n'
        '- [ ] Container images are scanned for vulnerabilities\n'
        '- [ ] Base images are from approved registry only\n'
        '- [ ] SBOM is generated for the application\n'
        '\n'
        '## Escalation Required?\n'
        'If any \u26a0\ufe0f item is answered "No" or "N/A", submit a security review\n'
        'request to the security team before proceeding with deployment.\n'
        '\n'
        '**Reviewed by:** _______________  **Date:** ___________\n'
        '**Security Champion:** _______________\n'
        'EOF\n'
        'echo "Architecture security checklist created"',

        'Architecture security checklist created'
    )

    db.checkpoint('Self-service security review checklist created with 24 items across 6 categories.')

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 5 — DEVELOPER SECURITY TRAINING CURRICULUM
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 5 — Design Security Training Curriculum for Developers')

    db.para(
        'Security awareness training for developers must be practical, code-focused, and '
        'relevant to their daily work. Generic compliance training does not change behavior. '
        'We will design a curriculum that teaches secure coding through hands-on exercises '
        'using the same languages and frameworks the developers use every day.'
    )

    db.h2('5.1 — Training Curriculum Overview')

    db.add_table(
        ['Track', 'Module', 'Hours', 'Format', 'Target Audience'],
        [
            ['Foundations', 'Security Mindset & OWASP Top 10', '4', 'Workshop + lab', 'All developers'],
            ['Foundations', 'Secure Coding in Python/JavaScript', '4', 'Hands-on CTF', 'All developers'],
            ['Foundations', 'Authentication & Session Management', '2', 'Workshop', 'All developers'],
            ['Intermediate', 'Threat Modeling for Developers', '4', 'Workshop + exercise', 'Team leads + Champions'],
            ['Intermediate', 'Cloud Security Essentials (AWS)', '4', 'Hands-on lab', 'Team leads + Champions'],
            ['Intermediate', 'Supply Chain Security & SBOMs', '2', 'Workshop', 'Team leads + Champions'],
            ['Advanced', 'Security Architecture Review', '4', 'Case study + exercise', 'Champions only'],
            ['Advanced', 'Incident Response for Engineers', '4', 'Tabletop exercise', 'Champions only'],
            ['Advanced', 'Security Testing (SAST/DAST/SCA)', '4', 'Hands-on lab', 'Champions only'],
        ],
    )

    db.h2('5.2 — Create the Training Program Manager')

    db.code_block(
        'cat > ~/bridgesecure/scripts/training_manager.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Manage the developer security training curriculum."""\n'
        'import json\n'
        'from datetime import datetime\n'
        '\n'
        'TRAINING_TRACKS = {\n'
        '    "foundations": {\n'
        '        "name": "Security Foundations",\n'
        '        "audience": "All developers (mandatory)",\n'
        '        "total_hours": 10,\n'
        '        "modules": [\n'
        '            {\n'
        '                "id": "FND-01",\n'
        '                "title": "Security Mindset & OWASP Top 10",\n'
        '                "hours": 4,\n'
        '                "learning_objectives": [\n'
        '                    "Understand attacker motivation and common attack patterns",\n'
        '                    "Identify OWASP Top 10 vulnerabilities in code samples",\n'
        '                    "Apply secure coding patterns to prevent common vulnerabilities",\n'
        '                    "Use BridgeSecure\'s secure coding standards document",\n'
        '                ],\n'
        '                "exercises": [\n'
        '                    "Find and fix SQL injection in a Flask API endpoint",\n'
        '                    "Identify and remediate XSS in a React component",\n'
        '                    "Fix broken authentication in a session management module",\n'
        '                    "Resolve insecure deserialization in a Python pickle handler",\n'
        '                ],\n'
        '            },\n'
        '            {\n'
        '                "id": "FND-02",\n'
        '                "title": "Secure Coding in Python/JavaScript",\n'
        '                "hours": 4,\n'
        '                "learning_objectives": [\n'
        '                    "Apply input validation patterns for Python and JavaScript",\n'
        '                    "Implement proper output encoding to prevent injection attacks",\n'
        '                    "Use parameterized queries for all database interactions",\n'
        '                    "Implement proper error handling without information leakage",\n'
        '                ],\n'
        '                "exercises": [\n'
        '                    "Refactor a vulnerable REST API using secure patterns",\n'
        '                    "Implement CSRF protection in a web application",\n'
        '                    "Add Content Security Policy headers to a web app",\n'
        '                    "Capture-the-Flag: exploit and then fix 8 vulnerable endpoints",\n'
        '                ],\n'
        '            },\n'
        '            {\n'
        '                "id": "FND-03",\n'
        '                "title": "Authentication & Session Management",\n'
        '                "hours": 2,\n'
        '                "learning_objectives": [\n'
        '                    "Implement secure password hashing (bcrypt/argon2)",\n'
        '                    "Configure secure session management with proper timeout",\n'
        '                    "Implement OAuth 2.0 / OIDC flows correctly",\n'
        '                    "Understand JWT security best practices and pitfalls",\n'
        '                ],\n'
        '                "exercises": [\n'
        '                    "Implement password hashing migration from MD5 to bcrypt",\n'
        '                    "Configure secure cookie attributes for session tokens",\n'
        '                    "Identify and fix JWT algorithm confusion vulnerability",\n'
        '                ],\n'
        '            },\n'
        '        ],\n'
        '    },\n'
        '    "intermediate": {\n'
        '        "name": "Security for Team Leads",\n'
        '        "audience": "Team leads and Security Champions",\n'
        '        "total_hours": 10,\n'
        '        "modules": [\n'
        '            {\n'
        '                "id": "INT-01",\n'
        '                "title": "Threat Modeling for Developers",\n'
        '                "hours": 4,\n'
        '                "learning_objectives": [\n'
        '                    "Create data flow diagrams for cloud applications",\n'
        '                    "Apply STRIDE methodology to identify threats",\n'
        '                    "Score risks using DREAD or CVSS",\n'
        '                    "Integrate threat modeling into sprint planning",\n'
        '                ],\n'
        '                "exercises": [\n'
        '                    "Threat model the BridgeSecure payment API",\n'
        '                    "Create attack trees for a microservices architecture",\n'
        '                    "Present threat model findings to a mock architecture review",\n'
        '                ],\n'
        '            },\n'
        '            {\n'
        '                "id": "INT-02",\n'
        '                "title": "Cloud Security Essentials (AWS)",\n'
        '                "hours": 4,\n'
        '                "learning_objectives": [\n'
        '                    "Configure IAM roles with least privilege",\n'
        '                    "Design secure VPC architectures with proper segmentation",\n'
        '                    "Implement encryption at rest and in transit",\n'
        '                    "Set up security monitoring with CloudTrail and GuardDuty",\n'
        '                ],\n'
        '                "exercises": [\n'
        '                    "Audit and fix an IAM policy with overly broad permissions",\n'
        '                    "Design a 3-tier VPC with security groups and NACLs",\n'
        '                    "Enable and validate encryption for S3, RDS, and EBS",\n'
        '                    "Create CloudWatch alarms for security-relevant events",\n'
        '                ],\n'
        '            },\n'
        '            {\n'
        '                "id": "INT-03",\n'
        '                "title": "Supply Chain Security & SBOMs",\n'
        '                "hours": 2,\n'
        '                "learning_objectives": [\n'
        '                    "Understand software supply chain attack vectors",\n'
        '                    "Generate and interpret SBOMs (SPDX, CycloneDX)",\n'
        '                    "Implement dependency scanning in CI/CD pipelines",\n'
        '                    "Apply hash pinning for critical dependencies",\n'
        '                ],\n'
        '                "exercises": [\n'
        '                    "Generate an SBOM for a Python project using Syft",\n'
        '                    "Identify vulnerable dependencies using pip-audit",\n'
        '                    "Configure Dependabot/Renovate for automated dependency updates",\n'
        '                ],\n'
        '            },\n'
        '        ],\n'
        '    },\n'
        '    "advanced": {\n'
        '        "name": "Security Champion Specialization",\n'
        '        "audience": "Security Champions only",\n'
        '        "total_hours": 12,\n'
        '        "modules": [\n'
        '            {\n'
        '                "id": "ADV-01",\n'
        '                "title": "Security Architecture Review",\n'
        '                "hours": 4,\n'
        '                "learning_objectives": [\n'
        '                    "Evaluate cloud architectures against security best practices",\n'
        '                    "Identify common architecture anti-patterns",\n'
        '                    "Write security review findings with remediation guidance",\n'
        '                    "Present architecture review findings to engineering teams",\n'
        '                ],\n'
        '                "exercises": [\n'
        '                    "Review 3 sample architecture proposals and identify risks",\n'
        '                    "Write a security review document for a microservices migration",\n'
        '                    "Present findings to a mock architecture review board",\n'
        '                ],\n'
        '            },\n'
        '            {\n'
        '                "id": "ADV-02",\n'
        '                "title": "Incident Response for Engineers",\n'
        '                "hours": 4,\n'
        '                "learning_objectives": [\n'
        '                    "Triage security alerts and determine true vs. false positive",\n'
        '                    "Collect and preserve forensic evidence from cloud resources",\n'
        '                    "Contain compromised resources without destroying evidence",\n'
        '                    "Write incident post-mortem reports",\n'
        '                ],\n'
        '                "exercises": [\n'
        '                    "Investigate a simulated GuardDuty finding in a lab environment",\n'
        '                    "Perform credential rotation and session revocation",\n'
        '                    "Write a post-mortem report for a simulated incident",\n'
        '                ],\n'
        '            },\n'
        '            {\n'
        '                "id": "ADV-03",\n'
        '                "title": "Security Testing (SAST/DAST/SCA)",\n'
        '                "hours": 4,\n'
        '                "learning_objectives": [\n'
        '                    "Configure and interpret SAST tool results (Semgrep, CodeQL)",\n'
        '                    "Run DAST scans and triage findings (OWASP ZAP)",\n'
        '                    "Manage SCA findings and prioritize remediation",\n'
        '                    "Integrate security testing into CI/CD pipelines",\n'
        '                ],\n'
        '                "exercises": [\n'
        '                    "Configure Semgrep rules for BridgeSecure coding standards",\n'
        '                    "Run OWASP ZAP against a test application and triage findings",\n'
        '                    "Build a GitHub Actions pipeline with SAST, SCA, and image scanning",\n'
        '                ],\n'
        '            },\n'
        '        ],\n'
        '    },\n'
        '}\n'
        '\n'
        '\n'
        'def generate_curriculum(output_path):\n'
        '    """Generate the full training curriculum document."""\n'
        '    with open(output_path, "w") as f:\n'
        '        f.write("# BridgeSecure Developer Security Training Curriculum\\n\\n")\n'
        '        f.write(f"**Generated:** {datetime.now().strftime(\'%Y-%m-%d\')}\\n\\n")\n'
        '        total_hours = 0\n'
        '        total_modules = 0\n'
        '        total_exercises = 0\n'
        '        for track_id, track in TRAINING_TRACKS.items():\n'
        '            f.write(f"## {track[\'name\']}\\n\\n")\n'
        '            f.write(f"**Audience:** {track[\'audience\']}\\n\\n")\n'
        '            f.write(f"**Total Hours:** {track[\'total_hours\']}\\n\\n")\n'
        '            total_hours += track["total_hours"]\n'
        '            for mod in track["modules"]:\n'
        '                total_modules += 1\n'
        '                f.write(f"### {mod[\'id\']}: {mod[\'title\']} ({mod[\'hours\']}h)\\n\\n")\n'
        '                f.write("**Learning Objectives:**\\n\\n")\n'
        '                for obj in mod["learning_objectives"]:\n'
        '                    f.write(f"- {obj}\\n")\n'
        '                f.write("\\n**Hands-On Exercises:**\\n\\n")\n'
        '                for ex in mod["exercises"]:\n'
        '                    total_exercises += 1\n'
        '                    f.write(f"- {ex}\\n")\n'
        '                f.write("\\n")\n'
        '            f.write("---\\n\\n")\n'
        '    print(f"[+] Curriculum: {output_path}")\n'
        '    print(f"    Tracks: {len(TRAINING_TRACKS)}")\n'
        '    print(f"    Modules: {total_modules}")\n'
        '    print(f"    Total hours: {total_hours}")\n'
        '    print(f"    Hands-on exercises: {total_exercises}")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    generate_curriculum("../training/security_training_curriculum.md")\n'
        'PYEOF',

        '# training_manager.py created'
    )

    db.code_block(
        'cd ~/bridgesecure/scripts && python3 training_manager.py',

        '[+] Curriculum: ../training/security_training_curriculum.md\n'
        '    Tracks: 3\n'
        '    Modules: 9\n'
        '    Total hours: 32\n'
        '    Hands-on exercises: 28'
    )

    db.checkpoint('Developer security training curriculum created — 3 tracks, 9 modules, 32 hours, 28 exercises.')

    db.h2('5.3 — Training Delivery Schedule')

    db.add_table(
        ['Quarter', 'Track', 'Modules', 'Audience', 'Delivery Method'],
        [
            ['Q1', 'Foundations', 'FND-01, FND-02, FND-03', 'All developers (mandatory)', 'In-person workshops'],
            ['Q2', 'Intermediate', 'INT-01, INT-02', 'Team leads + Champions', 'Workshop + hands-on lab'],
            ['Q2', 'Intermediate', 'INT-03', 'Team leads + Champions', 'Self-paced + lab'],
            ['Q3', 'Advanced', 'ADV-01, ADV-02', 'Champions only', 'Workshop + tabletop'],
            ['Q3', 'Advanced', 'ADV-03', 'Champions only', 'Hands-on lab'],
            ['Q4', 'Refresh', 'Annual refresh (new threats)', 'All developers', 'CTF competition'],
        ],
    )

    db.note('\U0001f4cc',
        'Training effectiveness is measured by behavior change, not completion rates. Track '
        'metrics that matter: vulnerability counts per team before/after training, time to '
        'fix security findings, and reduction in vulnerabilities introduced per sprint.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 6 — RUN A MOCK TABLETOP EXERCISE
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 6 — Run a Mock Tabletop Exercise')

    db.para(
        'Now that we have designed the "Operation Shadow Ledger" scenario, we will walk '
        'through a condensed mock execution. This step simulates the facilitator experience '
        'and generates an after-action report (AAR) documenting findings and improvements.'
    )

    db.h2('6.1 — Create the After-Action Report Generator')

    db.code_block(
        'cat > ~/bridgesecure/scripts/aar_generator.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Generate After-Action Report from tabletop exercise."""\n'
        'from datetime import datetime\n'
        '\n'
        'AAR = {\n'
        '    "exercise_name": "Operation Shadow Ledger",\n'
        '    "exercise_date": "2026-04-07",\n'
        '    "facilitator": "Samuel McQueen, ISSM",\n'
        '    "participants": 14,\n'
        '    "duration": "2.5 hours",\n'
        '    "findings": [\n'
        '        {\n'
        '            "id": "TTX-001",\n'
        '            "category": "Detection",\n'
        '            "severity": "High",\n'
        '            "finding": "No automated monitoring of GitHub audit logs",\n'
        '            "detail": (\n'
        '                "During the credential theft inject, participants discovered "\n'
        '                "that GitHub Enterprise audit logs are not forwarded to the SIEM. "\n'
        '                "Unusual login events from foreign IPs would go undetected. "\n'
        '                "Current process requires manual weekly log review, which is "\n'
        '                "not consistently performed."\n'
        '            ),\n'
        '            "recommendation": "Integrate GitHub audit log streaming with SIEM; "\n'
        '                              "create alerts for logins from unusual geolocations",\n'
        '            "owner": "Security Engineering Lead",\n'
        '            "target_date": "2026-05-15",\n'
        '        },\n'
        '        {\n'
        '            "id": "TTX-002",\n'
        '            "category": "Process",\n'
        '            "severity": "Critical",\n'
        '            "finding": "No clear authority for production service shutdown decision",\n'
        '            "detail": (\n'
        '                "During the exfiltration inject, the group spent 20 minutes debating "\n'
        '                "who has authority to shut down the payment gateway. Engineering said "\n'
        '                "they need VP approval, the VP said they need CISO approval, and the "\n'
        '                "CISO said engineering should decide. This ambiguity would cost "\n'
        '                "critical response time during a real incident."\n'
        '            ),\n'
        '            "recommendation": "Define production shutdown authority matrix in IR plan; "\n'
        '                              "pre-authorize SOC to isolate systems for SEV-1 events",\n'
        '            "owner": "CISO",\n'
        '            "target_date": "2026-04-30",\n'
        '        },\n'
        '        {\n'
        '            "id": "TTX-003",\n'
        '            "category": "Communication",\n'
        '            "severity": "High",\n'
        '            "finding": "No pre-approved customer notification templates",\n'
        '            "detail": (\n'
        '                "When the breach was confirmed, participants could not agree on "\n'
        '                "what to say to customers. Legal wanted to wait for full forensics, "\n'
        '                "PR wanted to get ahead of the story, and the CISO wanted technical "\n'
        '                "accuracy. No pre-approved templates exist for breach notification."\n'
        '            ),\n'
        '            "recommendation": "Pre-draft 3 customer notification templates (suspected "\n'
        '                              "breach, confirmed breach, all-clear); get Legal pre-approval",\n'
        '            "owner": "Legal + PR + CISO",\n'
        '            "target_date": "2026-05-30",\n'
        '        },\n'
        '        {\n'
        '            "id": "TTX-004",\n'
        '            "category": "Technical",\n'
        '            "severity": "High",\n'
        '            "finding": "CI/CD pipeline lacks integrity verification",\n'
        '            "detail": (\n'
        '                "The supply chain compromise inject revealed that pipeline "\n'
        '                "configuration changes are not monitored or alerted. Build artifact "\n'
        '                "signing is not implemented. An attacker who compromises the pipeline "\n'
        '                "service account could inject code into any deployment."\n'
        '            ),\n'
        '            "recommendation": "Implement pipeline configuration monitoring; add build "\n'
        '                              "artifact signing with Cosign; require code review for "\n'
        '                              "pipeline definition changes",\n'
        '            "owner": "DevOps Lead + Security Engineering",\n'
        '            "target_date": "2026-06-30",\n'
        '        },\n'
        '        {\n'
        '            "id": "TTX-005",\n'
        '            "category": "Detection",\n'
        '            "severity": "Medium",\n'
        '            "finding": "No DLP controls for detecting unusual data egress",\n'
        '            "detail": (\n'
        '                "The exfiltration of 36,000 records at 100/minute was not detected "\n'
        '                "by any automated control. VPC Flow Logs are enabled but no anomaly "\n'
        '                "detection rules exist for unusual outbound data volume from ECS tasks."\n'
        '            ),\n'
        '            "recommendation": "Create CloudWatch anomaly detection for outbound data "\n'
        '                              "transfer from production VPC; implement VPC Flow Log "\n'
        '                              "analysis with Athena for large transfers",\n'
        '            "owner": "Security Engineering",\n'
        '            "target_date": "2026-06-15",\n'
        '        },\n'
        '    ],\n'
        '    "what_went_well": [\n'
        '        "SOC team quickly identified the phishing email as suspicious during triage",\n'
        '        "Cross-team communication improved during the exercise — teams that normally "\n'
        '        "don\'t interact collaborated effectively",\n'
        '        "Legal team had clear understanding of PCI DSS notification requirements",\n'
        '        "Engineering teams demonstrated strong understanding of their service architecture",\n'
        '        "Executive leadership was engaged and asked insightful questions",\n'
        '    ],\n'
        '    "areas_for_improvement": [\n'
        '        "Incident escalation path is unclear — no defined authority matrix",\n'
        '        "GitHub/source code security monitoring is a blind spot",\n'
        '        "CI/CD pipeline security needs significant investment",\n'
        '        "Customer communication templates do not exist for breach scenarios",\n'
        '        "Data exfiltration detection capabilities are immature",\n'
        '    ],\n'
        '}\n'
        '\n'
        '\n'
        'def render_aar(output_path):\n'
        '    """Render the After-Action Report."""\n'
        '    with open(output_path, "w") as f:\n'
        '        f.write(f"# After-Action Report: {AAR[\'exercise_name\']}\\n\\n")\n'
        '        f.write(f"**Date:** {AAR[\'exercise_date\']}\\n\\n")\n'
        '        f.write(f"**Facilitator:** {AAR[\'facilitator\']}\\n\\n")\n'
        '        f.write(f"**Participants:** {AAR[\'participants\']}\\n\\n")\n'
        '        f.write(f"**Duration:** {AAR[\'duration\']}\\n\\n")\n'
        '        f.write("---\\n\\n")\n'
        '        f.write("## What Went Well\\n\\n")\n'
        '        for item in AAR["what_went_well"]:\n'
        '            f.write(f"- {item}\\n")\n'
        '        f.write("\\n## Areas for Improvement\\n\\n")\n'
        '        for item in AAR["areas_for_improvement"]:\n'
        '            f.write(f"- {item}\\n")\n'
        '        f.write("\\n## Findings\\n\\n")\n'
        '        f.write("| ID | Category | Severity | Finding | Owner | Target Date |\\n")\n'
        '        f.write("|---|---|---|---|---|---|\\n")\n'
        '        for finding in AAR["findings"]:\n'
        '            f.write(f"| {finding[\'id\']} | {finding[\'category\']} | "\n'
        '                    f"{finding[\'severity\']} | {finding[\'finding\'][:50]} | "\n'
        '                    f"{finding[\'owner\']} | {finding[\'target_date\']} |\\n")\n'
        '        f.write("\\n")\n'
        '        for finding in AAR["findings"]:\n'
        '            f.write(f"### {finding[\'id\']}: {finding[\'finding\']}\\n\\n")\n'
        '            f.write(f"**Severity:** {finding[\'severity\']}\\n\\n")\n'
        '            f.write(f"**Detail:** {finding[\'detail\']}\\n\\n")\n'
        '            f.write(f"**Recommendation:** {finding[\'recommendation\']}\\n\\n")\n'
        '            f.write(f"**Owner:** {finding[\'owner\']}\\n\\n")\n'
        '            f.write(f"**Target Date:** {finding[\'target_date\']}\\n\\n")\n'
        '            f.write("---\\n\\n")\n'
        '    critical = sum(1 for f in AAR["findings"] if f["severity"] == "Critical")\n'
        '    high = sum(1 for f in AAR["findings"] if f["severity"] == "High")\n'
        '    medium = sum(1 for f in AAR["findings"] if f["severity"] == "Medium")\n'
        '    print(f"[+] After-Action Report: {output_path}")\n'
        '    print(f"    Total findings: {len(AAR[\'findings\'])}")\n'
        '    print(f"    Critical: {critical}, High: {high}, Medium: {medium}")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    render_aar("../tabletop/after_action_report.md")\n'
        'PYEOF',

        '# aar_generator.py created'
    )

    db.code_block(
        'cd ~/bridgesecure/scripts && python3 aar_generator.py',

        '[+] After-Action Report: ../tabletop/after_action_report.md\n'
        '    Total findings: 5\n'
        '    Critical: 1, High: 3, Medium: 1'
    )

    db.checkpoint('After-Action Report generated — 5 findings (1 Critical, 3 High, 1 Medium) with owners and target dates.')

    db.h2('6.2 — AAR Findings Summary')

    db.add_table(
        ['ID', 'Finding', 'Severity', 'Owner', 'Target'],
        [
            ['TTX-001', 'No automated GitHub audit log monitoring', 'High', 'Security Engineering', '2026-05-15'],
            ['TTX-002', 'No clear production shutdown authority', 'Critical', 'CISO', '2026-04-30'],
            ['TTX-003', 'No pre-approved breach notification templates', 'High', 'Legal + PR + CISO', '2026-05-30'],
            ['TTX-004', 'CI/CD pipeline lacks integrity verification', 'High', 'DevOps + Security', '2026-06-30'],
            ['TTX-005', 'No DLP controls for unusual data egress', 'Medium', 'Security Engineering', '2026-06-15'],
        ],
    )

    db.incident_ref(
        'TTX-002 (production shutdown authority) is the most critical finding. In a real '
        'SEV-1 incident, every minute of debate about who can authorize a shutdown costs the '
        'organization approximately $833 ($50K/hour). Pre-authorize the SOC to isolate any '
        'system showing active data exfiltration without waiting for executive approval.'
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 7 — STAKEHOLDER COMMUNICATION TEMPLATES
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 7 — Create Stakeholder Communication Templates')

    db.para(
        'Consistent, timely communication during security events is critical. Pre-approved '
        'templates eliminate the "what do we say?" debate during high-stress incidents and '
        'ensure messaging is accurate, appropriate, and legally reviewed.'
    )

    db.h2('7.1 — Create the Template Library')

    db.code_block(
        'cat > ~/bridgesecure/scripts/template_generator.py << \'PYEOF\'\n'
        '#!/usr/bin/env python3\n'
        '"""Generate stakeholder communication templates."""\n'
        'from datetime import datetime\n'
        '\n'
        'TEMPLATES = {\n'
        '    "incident_executive_brief": {\n'
        '        "title": "Executive Incident Brief",\n'
        '        "audience": "C-Suite, VP-level leadership",\n'
        '        "timing": "Within 1 hour of SEV-1/SEV-2 confirmation",\n'
        '        "template": (\n'
        '            "SECURITY INCIDENT BRIEF — [SEVERITY]\\n"\n'
        '            "Date/Time: [DATE] [TIME] UTC\\n"\n'
        '            "Incident ID: [INC-XXXX]\\n\\n"\n'
        '            "SITUATION:\\n"\n'
        '            "[1-2 sentence description of what happened]\\n\\n"\n'
        '            "IMPACT:\\n"\n'
        '            "- Systems affected: [list]\\n"\n'
        '            "- Data exposure: [none / potential / confirmed]\\n"\n'
        '            "- Customer impact: [none / degraded / outage]\\n"\n'
        '            "- Business impact: [estimated revenue impact]\\n\\n"\n'
        '            "ACTIONS TAKEN:\\n"\n'
        '            "- [Action 1 — completed]\\n"\n'
        '            "- [Action 2 — in progress]\\n"\n'
        '            "- [Action 3 — planned]\\n\\n"\n'
        '            "NEXT UPDATE: [time] or sooner if situation changes\\n"\n'
        '            "BRIDGE CALL: [link/number] (for SEV-1 only)\\n"\n'
        '            "INCIDENT COMMANDER: [name, phone]\\n"\n'
        '        ),\n'
        '    },\n'
        '    "customer_breach_notification": {\n'
        '        "title": "Customer Breach Notification",\n'
        '        "audience": "Affected customers",\n'
        '        "timing": "Within timeframe required by regulation (72 hours GDPR, varies by state)",\n'
        '        "template": (\n'
        '            "Subject: Important Security Notice from BridgeSecure\\n\\n"\n'
        '            "Dear [Customer Name],\\n\\n"\n'
        '            "We are writing to inform you of a security incident that may have "\n'
        '            "affected your information.\\n\\n"\n'
        '            "WHAT HAPPENED:\\n"\n'
        '            "On [date], we identified unauthorized access to [system/data type]. "\n'
        '            "Our investigation determined that [scope of access].\\n\\n"\n'
        '            "WHAT INFORMATION WAS INVOLVED:\\n"\n'
        '            "[Specific data elements — be precise: names, email addresses, etc. "\n'
        '            "Explicitly state what was NOT involved: full card numbers, SSNs, etc.]\\n\\n"\n'
        '            "WHAT WE ARE DOING:\\n"\n'
        '            "- We immediately [containment action taken]\\n"\n'
        '            "- We have engaged [external forensics firm] to investigate\\n"\n'
        '            "- We have notified [relevant regulators]\\n"\n'
        '            "- We are implementing [specific improvements]\\n\\n"\n'
        '            "WHAT YOU CAN DO:\\n"\n'
        '            "- [Specific protective action 1]\\n"\n'
        '            "- [Specific protective action 2]\\n"\n'
        '            "- Monitor your accounts for [timeframe]\\n\\n"\n'
        '            "We sincerely apologize for this incident. For questions, please "\n'
        '            "contact [dedicated support line/email].\\n\\n"\n'
        '            "Sincerely,\\n"\n'
        '            "[CISO Name]\\n"\n'
        '            "Chief Information Security Officer\\n"\n'
        '            "BridgeSecure Technologies\\n"\n'
        '        ),\n'
        '    },\n'
        '    "monthly_risk_report": {\n'
        '        "title": "Monthly Security Risk Report",\n'
        '        "audience": "Executive leadership, Board risk committee",\n'
        '        "timing": "First Monday of each month",\n'
        '        "template": (\n'
        '            "MONTHLY SECURITY RISK REPORT — [MONTH YEAR]\\n\\n"\n'
        '            "RISK POSTURE: [GREEN / YELLOW / RED]\\n\\n"\n'
        '            "KEY METRICS:\\n"\n'
        '            "- Incidents this month: [count] (vs. [last month])\\n"\n'
        '            "- Mean time to detect: [hours] (target: [target])\\n"\n'
        '            "- Mean time to respond: [hours] (target: [target])\\n"\n'
        '            "- Open critical vulnerabilities: [count] (vs. [last month])\\n"\n'
        '            "- Compliance score: [%] (vs. [last month])\\n\\n"\n'
        '            "TOP RISKS:\\n"\n'
        '            "1. [Risk 1]: [Business impact] — [Mitigation status]\\n"\n'
        '            "2. [Risk 2]: [Business impact] — [Mitigation status]\\n"\n'
        '            "3. [Risk 3]: [Business impact] — [Mitigation status]\\n\\n"\n'
        '            "PROGRAM UPDATES:\\n"\n'
        '            "- [Initiative 1 status]\\n"\n'
        '            "- [Initiative 2 status]\\n\\n"\n'
        '            "BUDGET:\\n"\n'
        '            "- YTD spend: $[amount] of $[budget] ([%] utilized)\\n"\n'
        '            "- Forecast: [on track / over / under]\\n\\n"\n'
        '            "UPCOMING:\\n"\n'
        '            "- [Key activity next month]\\n"\n'
        '        ),\n'
        '    },\n'
        '    "security_advisory": {\n'
        '        "title": "Internal Security Advisory",\n'
        '        "audience": "All engineering teams",\n'
        '        "timing": "As needed (new threat, critical vulnerability, policy change)",\n'
        '        "template": (\n'
        '            "SECURITY ADVISORY — [TITLE]\\n"\n'
        '            "Severity: [Critical / High / Medium / Low]\\n"\n'
        '            "Date: [DATE]\\n\\n"\n'
        '            "SUMMARY:\\n"\n'
        '            "[1-2 sentence description of the issue]\\n\\n"\n'
        '            "AFFECTED SYSTEMS:\\n"\n'
        '            "- [System/service 1]\\n"\n'
        '            "- [System/service 2]\\n\\n"\n'
        '            "REQUIRED ACTION:\\n"\n'
        '            "[ ] [Specific action 1] — Deadline: [date]\\n"\n'
        '            "[ ] [Specific action 2] — Deadline: [date]\\n\\n"\n'
        '            "RESOURCES:\\n"\n'
        '            "- Remediation guide: [link]\\n"\n'
        '            "- Slack channel: #security-advisory-[id]\\n"\n'
        '            "- Questions: Contact your Security Champion or #security-team\\n"\n'
        '        ),\n'
        '    },\n'
        '}\n'
        '\n'
        '\n'
        'def generate_template_library(output_dir):\n'
        '    """Generate all communication templates."""\n'
        '    import os\n'
        '    os.makedirs(output_dir, exist_ok=True)\n'
        '    for key, tmpl in TEMPLATES.items():\n'
        '        path = os.path.join(output_dir, f"{key}.md")\n'
        '        with open(path, "w") as f:\n'
        '            f.write(f"# {tmpl[\'title\']}\\n\\n")\n'
        '            f.write(f"**Audience:** {tmpl[\'audience\']}\\n\\n")\n'
        '            f.write(f"**Timing:** {tmpl[\'timing\']}\\n\\n")\n'
        '            f.write("---\\n\\n")\n'
        '            f.write("```\\n")\n'
        '            f.write(tmpl["template"])\n'
        '            f.write("```\\n")\n'
        '        print(f"  [+] {tmpl[\'title\']}: {path}")\n'
        '    print(f"\\n[+] Template library: {len(TEMPLATES)} templates generated")\n'
        '\n'
        '\n'
        'if __name__ == "__main__":\n'
        '    generate_template_library("../templates")\n'
        'PYEOF',

        '# template_generator.py created'
    )

    db.code_block(
        'cd ~/bridgesecure/scripts && python3 template_generator.py',

        '  [+] Executive Incident Brief: ../templates/incident_executive_brief.md\n'
        '  [+] Customer Breach Notification: ../templates/customer_breach_notification.md\n'
        '  [+] Monthly Security Risk Report: ../templates/monthly_risk_report.md\n'
        '  [+] Internal Security Advisory: ../templates/security_advisory.md\n'
        '\n'
        '[+] Template library: 4 templates generated'
    )

    db.checkpoint('Stakeholder communication template library created — 4 templates for incidents, breaches, risk reports, and advisories.')

    db.h2('7.2 — Communication Template Index')

    db.add_table(
        ['Template', 'Audience', 'When to Use', 'Pre-Approved By'],
        [
            ['Executive Incident Brief', 'C-Suite', 'Within 1 hour of SEV-1/2', 'CISO'],
            ['Customer Breach Notification', 'Affected customers', 'Per regulatory timeline', 'Legal + CISO'],
            ['Monthly Risk Report', 'Board / Executive', 'First Monday monthly', 'CISO'],
            ['Security Advisory', 'Engineering teams', 'New threat or critical vuln', 'Security Engineering Lead'],
        ],
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # STEP 8 — CLEANUP
    # ══════════════════════════════════════════════════════════════
    db.h1('Step 8 — Cleanup')

    db.code_block(
        'rm -rf ~/bridgesecure\n'
        'echo "Local project files removed"\n'
        'echo "=== No AWS resources to clean up (documentation project) ==="',

        'Local project files removed\n'
        '=== No AWS resources to clean up (documentation project) ==='
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PORTFOLIO
    # ══════════════════════════════════════════════════════════════
    db.h1('Portfolio Deliverables')

    db.para(
        'Add these artifacts to your cybersecurity portfolio to demonstrate security '
        'leadership, cross-functional collaboration, and program management capabilities.'
    )

    db.add_table(
        ['Artifact', 'Description', 'Skills Demonstrated'],
        [
            ['Tabletop Exercise Package', 'Facilitator guide with 5 MITRE ATT&CK-based injects', 'Incident preparedness, threat intelligence, facilitation'],
            ['After-Action Report', '5-finding AAR with owners, recommendations, and timelines', 'Post-incident analysis, risk assessment, leadership'],
            ['Security Champions Charter', 'Program design with curriculum, metrics, and recognition', 'Program management, training design, culture change'],
            ['Risk Communication Framework', '4 audience profiles with translation examples', 'Risk communication, executive influence, stakeholder mgmt'],
            ['Architecture Security Checklist', '24-item self-service security review tool', 'Security architecture, enabling engineering teams'],
            ['Training Curriculum', '3-track, 32-hour developer security curriculum', 'Training design, secure coding, knowledge transfer'],
            ['Communication Templates', '4 pre-approved templates for security events', 'Crisis communication, stakeholder management'],
        ],
    )

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # NIST 800-53 CONTROLS
    # ══════════════════════════════════════════════════════════════
    db.nist_table([
        ('PM-2', 'Security program leadership'),
        ('AT-2', 'Security awareness training'),
        ('PM-1', 'Cross-functional coordination'),
        ('SA-9', 'External service provider oversight'),
    ])

    # ══════════════════════════════════════════════════════════════
    # SUMMARY
    # ══════════════════════════════════════════════════════════════
    db.h1('Key Takeaways')

    db.summary_list([
        'Tabletop exercises build organizational muscle memory for incidents — run them quarterly with different scenarios',
        'Security Champions programs scale security coverage by embedding advocates in every engineering team',
        'Risk communication is a leadership skill — translate technical findings into business impact for every audience',
        'Self-service security checklists empower engineering teams and reduce the security team bottleneck',
        'Developer security training must be hands-on, code-focused, and relevant to the developers\' daily work',
        'After-action reports transform exercise findings into actionable improvements with owners and deadlines',
        'Pre-approved communication templates eliminate debate during high-stress incidents',
        'The shift from security-as-gate to security-as-partner requires investment in relationships, tooling, and culture',
    ])

    db.para(
        'Congratulations! You have built a complete cross-functional security partnership '
        'program for BridgeSecure Technologies. The program transforms security from a '
        'centralized bottleneck into a distributed capability embedded in every team. With '
        'Security Champions, self-service tooling, effective risk communication, and regular '
        'tabletop exercises, BridgeSecure will build a security-aware engineering culture '
        'where every developer is a security partner. The 73% who used to "work around" '
        'security reviews will become the organization\'s strongest security advocates.'
    )

    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '11.3_Cross-Functional-Partnership-Project.docx'),
        os.path.join(base, 'markdown', '11.3_Cross-Functional-Partnership-Project.md'),
    )


if __name__ == '__main__':
    generate()
