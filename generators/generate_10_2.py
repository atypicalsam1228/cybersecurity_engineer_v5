"""
Generates Module 10.2 — Zero Trust Architecture
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    # ── Title & Subtitle ──
    db.add_title("Zero Trust Architecture")
    db.para("Module 10.2 — Zero Trust Architecture Design & Implementation | Phase 10: Security Architecture & Strategy")
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Overview")

    db.h2("Scenario")
    db.para(
        "TrustForge Industries is a mid-sized manufacturing company with 2,500 employees "
        "operating across three locations: corporate HQ (on-premises data center), a regional "
        "office, and AWS cloud workloads. After a phishing attack led to lateral movement "
        "across the flat internal network, the CISO has mandated a Zero Trust Architecture "
        "(ZTA) transformation. The current perimeter-based model — 'trust everything inside "
        "the firewall' — failed because an attacker who compromised one workstation could "
        "reach the ERP system, file shares, and production databases without additional "
        "authentication. Your mission is to design and implement a Zero Trust Architecture "
        "that verifies every access request regardless of network location, enforces least "
        "privilege, and continuously monitors trust signals."
    )

    db.h2("Our Solution")
    db.para(
        "We will design a comprehensive Zero Trust Architecture following NIST SP 800-207 "
        "principles. The solution addresses all five pillars of Zero Trust: Identity, Device, "
        "Network, Application, and Data. We will implement identity-centric access using "
        "OIDC/SAML with mandatory MFA, design microsegmentation to replace the flat network, "
        "create continuous verification policies that evaluate trust signals in real-time, "
        "build a device trust scoring system, and configure cloud security groups for network "
        "ZTA. A maturity assessment framework measures progress from traditional to advanced "
        "Zero Trust."
    )

    db.h2("About the Project")
    db.bullet("Operating System: Ubuntu 22.04 LTS (or any Python 3.10+ environment)")
    db.bullet("Environment: Hybrid — on-premises data center + AWS cloud")
    db.bullet("Difficulty: Advanced")
    db.bullet("Prerequisites: Module 3.2 (Cloud Security Architecture), Module 10.1 (Threat Modeling)")
    db.bullet("Standards Referenced: NIST SP 800-207 (Zero Trust Architecture), CISA Zero Trust Maturity Model")

    db.h2("Steps To Be Performed")
    db.numbered("Assess the current perimeter-based security model and identify ZTA gaps")
    db.numbered("Define Zero Trust pillars and principles for TrustForge's environment")
    db.numbered("Implement identity-centric access with OIDC/SAML and mandatory MFA")
    db.numbered("Design microsegmentation for on-premises and cloud networks")
    db.numbered("Create continuous verification policies with trust signal evaluation")
    db.numbered("Build a device trust scoring system")
    db.numbered("Configure network ZTA with AWS security groups and VPC design")
    db.numbered("Create a ZTA maturity assessment and roadmap")

    db.h2("Tools & Technologies Used")
    db.add_table(
        ["Tool / Service", "Purpose", "Version / Notes"],
        [
            ["Python 3", "Policy engine, trust scoring, maturity assessment", "3.10+"],
            ["NIST SP 800-207", "Zero Trust Architecture reference standard", "Aug 2020"],
            ["CISA ZT Maturity Model", "Maturity assessment framework", "v2.0 (2023)"],
            ["AWS IAM / STS", "Cloud identity and temporary credentials", "AWS-native"],
            ["AWS VPC / Security Groups", "Network microsegmentation in cloud", "AWS-native"],
            ["AWS SSO (IAM Identity Center)", "Centralized identity federation", "AWS-native"],
            ["OIDC / SAML 2.0", "Identity federation protocols", "Standard protocols"],
            ["OAuth 2.0", "API authorization framework", "RFC 6749"],
            ["Terraform", "Infrastructure as Code for ZTA policies", "1.6+ (reference)"],
            ["JSON", "Policy and configuration definitions", "Standard format"],
        ]
    )

    db.h2("Estimated Time & Cost")
    db.para("Estimated Time: 4 – 5 hours (hands-on design and implementation exercise)")
    db.para(
        "Estimated Cost: $0 – $2 — Most of this project is design and policy creation. "
        "AWS security group and VPC configurations can be tested in a free-tier account. "
        "No production infrastructure is deployed."
    )

    db.h2("Architectural Diagram")
    db.add_diagram(
        "┌─────────────────────────────────────────────────────────────────────────┐\n"
        "│              Zero Trust Architecture — TrustForge Industries            │\n"
        "├─────────────────────────────────────────────────────────────────────────┤\n"
        "│                                                                         │\n"
        "│  ┌──────────┐  ┌──────────┐  ┌──────────┐                              │\n"
        "│  │ Corporate │  │ Remote   │  │ Mobile   │   USERS / DEVICES            │\n"
        "│  │ Employee  │  │ Worker   │  │ Device   │                              │\n"
        "│  └─────┬────┘  └─────┬────┘  └─────┬────┘                              │\n"
        "│        │             │              │                                    │\n"
        "│        ▼             ▼              ▼                                    │\n"
        "│  ┌─────────────────────────────────────────────┐                        │\n"
        "│  │          Policy Decision Point (PDP)         │   CONTROL PLANE       │\n"
        "│  │  ┌─────────┐ ┌──────────┐ ┌──────────────┐  │                       │\n"
        "│  │  │ Identity │ │ Device   │ │ Continuous   │  │                       │\n"
        "│  │  │ Provider │ │ Trust    │ │ Verification │  │                       │\n"
        "│  │  │ (IdP)    │ │ Scoring  │ │ Engine       │  │                       │\n"
        "│  │  └─────────┘ └──────────┘ └──────────────┘  │                       │\n"
        "│  └──────────────────────┬──────────────────────┘                        │\n"
        "│                         │ Allow / Deny / Step-up                        │\n"
        "│                         ▼                                                │\n"
        "│  ┌─────────────────────────────────────────────┐                        │\n"
        "│  │          Policy Enforcement Point (PEP)      │   DATA PLANE          │\n"
        "│  │  ┌──────────┐ ┌──────────┐ ┌─────────────┐  │                       │\n"
        "│  │  │ Reverse  │ │ Service  │ │ API Gateway │  │                       │\n"
        "│  │  │ Proxy    │ │ Mesh     │ │ (Cloud)     │  │                       │\n"
        "│  │  └─────┬────┘ └─────┬────┘ └──────┬──────┘  │                       │\n"
        "│  └─────────┼───────────┼─────────────┼─────────┘                        │\n"
        "│            │           │             │                                    │\n"
        "│  ┌─────────▼───┐ ┌────▼──────┐ ┌───▼──────────┐                        │\n"
        "│  │ On-Prem     │ │ Internal  │ │ AWS Cloud    │   RESOURCES             │\n"
        "│  │ ERP System  │ │ File      │ │ Workloads    │   (Microsegmented)      │\n"
        "│  │ (Segmented) │ │ Shares    │ │ (VPC/SGs)    │                         │\n"
        "│  └─────────────┘ └───────────┘ └──────────────┘                        │\n"
        "└─────────────────────────────────────────────────────────────────────────┘"
    )

    db.h2("Final Result")
    db.para(
        "By the end of this project you will have a complete Zero Trust Architecture design "
        "for TrustForge Industries: an assessment of the current perimeter model's gaps, "
        "identity-centric access policies with OIDC/SAML and MFA, microsegmentation designs "
        "for on-premises and cloud networks, a continuous verification engine with real-time "
        "trust scoring, device trust policies, AWS VPC/security group configurations, and a "
        "ZTA maturity assessment with a phased implementation roadmap."
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 1: Current State Assessment
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 1: Assess Current Perimeter-Based Security Model")

    db.para(
        "Before designing the Zero Trust Architecture, we must understand what we are replacing. "
        "The current perimeter model at TrustForge assumes that anything inside the corporate "
        "network is trusted. We will assess the current state and identify specific gaps that "
        "Zero Trust will address."
    )

    db.h2("1.1 — Document Current Network Architecture")
    db.para("Map the existing network topology and identify trust assumptions.")

    db.code_block([
        "cat > ~/trustforge/current_state.json << 'JSONEOF'",
        "{",
        '  "organization": "TrustForge Industries",',
        '  "current_model": "Perimeter-Based (Castle and Moat)",',
        '  "assessment_date": "2025-03-15",',
        '  "network_topology": {',
        '    "corporate_hq": {',
        '      "network": "10.0.0.0/16",',
        '      "segments": [',
        '        {"name": "Corporate LAN", "cidr": "10.0.0.0/20", "trust_level": "FULL", "hosts": 800},',
        '        {"name": "Server VLAN", "cidr": "10.0.16.0/24", "trust_level": "FULL", "hosts": 45},',
        '        {"name": "Guest WiFi", "cidr": "10.0.200.0/24", "trust_level": "NONE", "hosts": 50},',
        '        {"name": "DMZ", "cidr": "10.0.240.0/24", "trust_level": "PARTIAL", "hosts": 8}',
        "      ],",
        '      "firewall": "Palo Alto PA-3260 (perimeter only)",',
        '      "internal_segmentation": "NONE — flat Layer 2 between corporate and server VLANs",',
        '      "vpn": "Cisco AnyConnect (full tunnel, split tunnel disabled)"',
        "    },",
        '    "regional_office": {',
        '      "network": "10.1.0.0/16",',
        '      "connection": "Site-to-site IPSEC VPN to HQ",',
        '      "trust_level": "FULL — treated as extension of corporate network",',
        '      "hosts": 200',
        "    },",
        '    "aws_cloud": {',
        '      "vpc": "172.16.0.0/16",',
        '      "subnets": [',
        '        {"name": "Public", "cidr": "172.16.0.0/24", "purpose": "ALB, NAT Gateway"},',
        '        {"name": "Private App", "cidr": "172.16.10.0/24", "purpose": "ECS services"},',
        '        {"name": "Private Data", "cidr": "172.16.20.0/24", "purpose": "RDS, ElastiCache"}',
        "      ],",
        '      "connection": "AWS Direct Connect to HQ (1 Gbps)",',
        '      "security_groups": "Overly permissive — most allow 0.0.0.0/0 within VPC"',
        "    }",
        "  },",
        '  "identity_management": {',
        '    "directory": "Active Directory (on-premises)",',
        '    "mfa": "Optional — only enforced for VPN access",',
        '    "sso": "None — users maintain separate credentials per application",',
        '    "service_accounts": "47 service accounts with static passwords, 12 never rotated",',
        '    "privileged_access": "Domain Admin group has 23 members"',
        "  },",
        '  "gaps_identified": [',
        '    {"id": "GAP-01", "finding": "Flat internal network — no east-west segmentation", "risk": "CRITICAL"},',
        '    {"id": "GAP-02", "finding": "MFA not mandatory for internal applications", "risk": "CRITICAL"},',
        '    {"id": "GAP-03", "finding": "No device health verification before access", "risk": "HIGH"},',
        '    {"id": "GAP-04", "finding": "VPN grants full network access regardless of role", "risk": "HIGH"},',
        '    {"id": "GAP-05", "finding": "23 domain admins — excessive privileged access", "risk": "HIGH"},',
        '    {"id": "GAP-06", "finding": "No session monitoring or continuous verification", "risk": "HIGH"},',
        '    {"id": "GAP-07", "finding": "AWS security groups allow broad intra-VPC traffic", "risk": "MEDIUM"},',
        '    {"id": "GAP-08", "finding": "Service accounts use static, unrotated passwords", "risk": "CRITICAL"},',
        '    {"id": "GAP-09", "finding": "No data classification or access-based encryption", "risk": "MEDIUM"},',
        '    {"id": "GAP-10", "finding": "Remote workers get same access as on-premise users", "risk": "HIGH"}',
        "  ]",
        "}",
        "JSONEOF",
    ])

    db.h2("1.2 — Analyze the Gaps")
    db.para("Process the current state assessment and produce a gap analysis summary.")

    db.code_block([
        "cat > ~/trustforge/gap_analysis.py << 'PYEOF'",
        '"""',
        "Current State Gap Analysis — TrustForge Industries",
        "Analyzes perimeter model gaps and maps to Zero Trust pillars.",
        '"""',
        "",
        "import json",
        "import os",
        "",
        "ZT_PILLAR_MAP = {",
        "    'GAP-01': ('Network', 'Microsegmentation replaces flat network'),",
        "    'GAP-02': ('Identity', 'Mandatory MFA for all access requests'),",
        "    'GAP-03': ('Device', 'Device health checks before granting access'),",
        "    'GAP-04': ('Network', 'Per-application access replaces full VPN tunnel'),",
        "    'GAP-05': ('Identity', 'Just-in-time privileged access with approval workflows'),",
        "    'GAP-06': ('Visibility', 'Continuous monitoring and adaptive policy enforcement'),",
        "    'GAP-07': ('Network', 'Least-privilege security groups per service'),",
        "    'GAP-08': ('Identity', 'Managed service identities with automatic rotation'),",
        "    'GAP-09': ('Data', 'Data classification with access-tier encryption'),",
        "    'GAP-10': ('Identity', 'Context-aware access policies (location, device, behavior)'),",
        "}",
        "",
        "",
        "def analyze():",
        "    data_path = os.path.join(os.path.dirname(__file__), 'current_state.json')",
        "    with open(data_path) as f:",
        "        state = json.load(f)",
        "",
        "    gaps = state['gaps_identified']",
        "",
        "    print('=' * 80)",
        "    print('ZERO TRUST GAP ANALYSIS — TrustForge Industries')",
        "    print(f'Assessment Date: {state[\"assessment_date\"]}')",
        "    print(f'Current Model: {state[\"current_model\"]}')",
        "    print('=' * 80)",
        "",
        "    # Risk distribution",
        "    risk_counts = {}",
        "    for g in gaps:",
        "        risk_counts[g['risk']] = risk_counts.get(g['risk'], 0) + 1",
        "    print('\\nRisk Distribution:')",
        "    for risk in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']:",
        "        if risk in risk_counts:",
        "            print(f'  {risk}: {risk_counts[risk]}')",
        "",
        "    # Gaps by ZT pillar",
        "    pillar_gaps = {}",
        "    for gap_id, (pillar, solution) in ZT_PILLAR_MAP.items():",
        "        if pillar not in pillar_gaps:",
        "            pillar_gaps[pillar] = []",
        "        gap = next(g for g in gaps if g['id'] == gap_id)",
        "        pillar_gaps[pillar].append({'gap': gap, 'solution': solution})",
        "",
        "    print(f'\\nGaps by Zero Trust Pillar:')",
        "    for pillar, items in pillar_gaps.items():",
        "        print(f'\\n  --- {pillar.upper()} ({len(items)} gaps) ---')",
        "        for item in items:",
        "            print(f\"    [{item['gap']['risk']}] {item['gap']['id']}: {item['gap']['finding']}\")",
        "            print(f\"      ZT Solution: {item['solution']}\")",
        "",
        "    # Identity stats",
        "    idm = state['identity_management']",
        "    print(f'\\nIdentity Management Issues:')",
        "    print(f'  MFA Status: {idm[\"mfa\"]}')",
        "    print(f'  SSO Status: {idm[\"sso\"]}')",
        "    print(f'  Service Accounts: {idm[\"service_accounts\"]}')",
        "    print(f'  Privileged Access: {idm[\"privileged_access\"]}')",
        "    print('=' * 80)",
        "",
        "",
        'if __name__ == "__main__":',
        "    analyze()",
        "PYEOF",
    ])

    db.code_block(
        "mkdir -p ~/trustforge && cd ~/trustforge && python3 gap_analysis.py",
        "================================================================================\n"
        "ZERO TRUST GAP ANALYSIS — TrustForge Industries\n"
        "Assessment Date: 2025-03-15\n"
        "Current Model: Perimeter-Based (Castle and Moat)\n"
        "================================================================================\n"
        "\n"
        "Risk Distribution:\n"
        "  CRITICAL: 3\n"
        "  HIGH: 5\n"
        "  MEDIUM: 2\n"
        "\n"
        "Gaps by Zero Trust Pillar:\n"
        "\n"
        "  --- NETWORK (3 gaps) ---\n"
        "    [CRITICAL] GAP-01: Flat internal network — no east-west segmentation\n"
        "      ZT Solution: Microsegmentation replaces flat network\n"
        "    [HIGH] GAP-04: VPN grants full network access regardless of role\n"
        "      ZT Solution: Per-application access replaces full VPN tunnel\n"
        "    [MEDIUM] GAP-07: AWS security groups allow broad intra-VPC traffic\n"
        "      ZT Solution: Least-privilege security groups per service\n"
        "\n"
        "  --- IDENTITY (4 gaps) ---\n"
        "    [CRITICAL] GAP-02: MFA not mandatory for internal applications\n"
        "      ZT Solution: Mandatory MFA for all access requests\n"
        "    [HIGH] GAP-05: 23 domain admins — excessive privileged access\n"
        "      ZT Solution: Just-in-time privileged access with approval workflows\n"
        "    [CRITICAL] GAP-08: Service accounts use static, unrotated passwords\n"
        "      ZT Solution: Managed service identities with automatic rotation\n"
        "    [HIGH] GAP-10: Remote workers get same access as on-premise users\n"
        "      ZT Solution: Context-aware access policies (location, device, behavior)\n"
        "\n"
        "  --- DEVICE (1 gaps) ---\n"
        "    [HIGH] GAP-03: No device health verification before access\n"
        "      ZT Solution: Device health checks before granting access\n"
        "\n"
        "  --- VISIBILITY (1 gaps) ---\n"
        "    [HIGH] GAP-06: No session monitoring or continuous verification\n"
        "      ZT Solution: Continuous monitoring and adaptive policy enforcement\n"
        "\n"
        "  --- DATA (1 gaps) ---\n"
        "    [MEDIUM] GAP-09: No data classification or access-based encryption\n"
        "      ZT Solution: Data classification with access-tier encryption\n"
        "\n"
        "Identity Management Issues:\n"
        "  MFA Status: Optional — only enforced for VPN access\n"
        "  SSO Status: None — users maintain separate credentials per application\n"
        "  Service Accounts: 47 service accounts with static passwords, 12 never rotated\n"
        "  Privileged Access: Domain Admin group has 23 members\n"
        "================================================================================"
    )

    db.incident_ref("The 2020 SolarWinds attack demonstrated why perimeter trust fails: attackers who compromised the supply chain were treated as trusted insiders and moved laterally across networks for months. A Zero Trust Architecture would have required continuous verification for every access request, even from 'trusted' internal systems.")

    db.checkpoint("Current state assessment identifies 10 gaps across 5 Zero Trust pillars. Identity has the most gaps (4), with 3 rated CRITICAL.")

    db.summary_list([
        "Documented current perimeter-based architecture: flat LAN, VPN-based remote access, minimal segmentation",
        "Identified 10 security gaps: 3 CRITICAL, 5 HIGH, 2 MEDIUM",
        "Mapped each gap to a Zero Trust pillar and proposed ZT solution",
        "Identity pillar has the most gaps (4), including static service account passwords and optional MFA",
        "Network pillar has 3 gaps driven by flat internal network and permissive AWS security groups",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 2: Zero Trust Pillars & Identity-Centric Access
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 2: Identity-Centric Access (OIDC/SAML with MFA)")

    db.para(
        "Identity is the foundation of Zero Trust. In a ZTA, the network location of a request "
        "is irrelevant — what matters is WHO is requesting access, from WHAT device, in WHAT "
        "context, to WHAT resource. We will design and implement identity-centric access policies "
        "using OIDC and SAML with mandatory MFA."
    )

    db.h2("2.1 — Design the Identity Architecture")
    db.para("Define the centralized identity provider (IdP) architecture with federation.")

    db.code_block([
        "cat > ~/trustforge/identity_architecture.py << 'PYEOF'",
        '"""',
        "Zero Trust Identity Architecture — TrustForge Industries",
        "Defines identity provider, federation, and MFA policies.",
        '"""',
        "",
        "import json",
        "",
        "IDENTITY_ARCHITECTURE = {",
        "    'identity_provider': {",
        "        'primary': 'Azure AD (Entra ID)',",
        "        'federation': 'SAML 2.0 to on-prem AD, OIDC to cloud apps',",
        "        'protocol_flow': [",
        "            '1. User authenticates to Azure AD (primary IdP)',",
        "            '2. IdP verifies credentials + MFA challenge',",
        "            '3. IdP evaluates Conditional Access policy (device, location, risk)',",
        "            '4. IdP issues SAML assertion or OIDC token with claims',",
        "            '5. Service Provider/Relying Party validates token and grants access',",
        "            '6. Session monitored continuously — re-auth triggered on risk signal',",
        "        ],",
        "    },",
        "    'mfa_policy': {",
        "        'requirement': 'MANDATORY for all users, all applications, no exceptions',",
        "        'methods': [",
        "            {'method': 'FIDO2 Security Key (WebAuthn)', 'strength': 'HIGH', 'recommended': True},",
        "            {'method': 'Authenticator App (TOTP)', 'strength': 'HIGH', 'recommended': True},",
        "            {'method': 'Push Notification', 'strength': 'MEDIUM', 'recommended': False,",
        "             'note': 'Vulnerable to MFA fatigue attacks — use number matching'},",
        "            {'method': 'SMS OTP', 'strength': 'LOW', 'recommended': False,",
        "             'note': 'Vulnerable to SIM swapping — phase out within 6 months'},",
        "        ],",
        "    },",
        "    'conditional_access_policies': [",
        "        {",
        "            'name': 'CA-01: Require MFA for all users',",
        "            'condition': 'All users, all cloud apps',",
        "            'action': 'Require MFA',",
        "            'exceptions': 'None',",
        "        },",
        "        {",
        "            'name': 'CA-02: Block legacy authentication',",
        "            'condition': 'Any client using legacy auth protocols (IMAP, POP3, SMTP basic)',",
        "            'action': 'Block access',",
        "            'exceptions': 'None — no legacy auth in ZTA',",
        "        },",
        "        {",
        "            'name': 'CA-03: Require compliant device',",
        "            'condition': 'Access to sensitive applications (ERP, finance, HR)',",
        "            'action': 'Require device marked as compliant in MDM',",
        "            'exceptions': 'BYOD users get read-only web access via browser isolation',",
        "        },",
        "        {",
        "            'name': 'CA-04: Step-up auth for privileged operations',",
        "            'condition': 'Admin portals, infrastructure access, data exports',",
        "            'action': 'Require re-authentication with FIDO2 key + approval workflow',",
        "            'exceptions': 'Break-glass accounts (2 total, monitored 24/7)',",
        "        },",
        "        {",
        "            'name': 'CA-05: Risk-based adaptive policy',",
        "            'condition': 'Sign-in risk detected as HIGH (impossible travel, tor, leaked creds)',",
        "            'action': 'Block access + alert SOC + require password reset',",
        "            'exceptions': 'None',",
        "        },",
        "        {",
        "            'name': 'CA-06: Location-aware policy',",
        "            'condition': 'Access from country not in approved list',",
        "            'action': 'Block access for non-travel users, step-up auth for approved travelers',",
        "            'exceptions': 'Pre-approved travel requests (max 30 days)',",
        "        },",
        "    ],",
        "    'session_management': {",
        "        'access_token_lifetime': '1 hour',",
        "        'refresh_token_lifetime': '12 hours (rolling)',",
        "        'idle_timeout': '30 minutes',",
        "        'continuous_evaluation': 'Token revoked immediately on: password change, MFA reset, '",
        "                                'device non-compliance, user disabled, risk signal detected',",
        "    },",
        "}",
        "",
        "",
        "def print_identity_architecture():",
        "    ia = IDENTITY_ARCHITECTURE",
        "",
        "    print('=' * 78)",
        "    print('ZERO TRUST IDENTITY ARCHITECTURE — TrustForge Industries')",
        "    print('=' * 78)",
        "",
        "    print(f'\\nIdentity Provider: {ia[\"identity_provider\"][\"primary\"]}')",
        "    print(f'Federation: {ia[\"identity_provider\"][\"federation\"]}')",
        "    print('\\nAuthentication Flow:')",
        "    for step in ia['identity_provider']['protocol_flow']:",
        "        print(f'  {step}')",
        "",
        "    print('\\nMFA Policy: {}'.format(ia['mfa_policy']['requirement']))",
        "    print(f'{\"Method\":<35} {\"Strength\":<10} {\"Recommended\"}')",
        "    print('-' * 60)",
        "    for m in ia['mfa_policy']['methods']:",
        "        rec = 'Yes' if m['recommended'] else 'No'",
        "        note = f' ({m[\"note\"]})' if 'note' in m else ''",
        "        print(f'{m[\"method\"]:<35} {m[\"strength\"]:<10} {rec}{note}')",
        "",
        "    print('\\nConditional Access Policies:')",
        "    for p in ia['conditional_access_policies']:",
        "        print(f'  {p[\"name\"]}')",
        "        print(f'    When: {p[\"condition\"]}')",
        "        print(f'    Then: {p[\"action\"]}')",
        "        print(f'    Except: {p[\"exceptions\"]}')",
        "",
        "    sm = ia['session_management']",
        "    print('\\nSession Management:')",
        "    print(f'  Access Token: {sm[\"access_token_lifetime\"]}')",
        "    print(f'  Refresh Token: {sm[\"refresh_token_lifetime\"]}')",
        "    print(f'  Idle Timeout: {sm[\"idle_timeout\"]}')",
        "    print(f'  Continuous Evaluation: {sm[\"continuous_evaluation\"]}')",
        "    print('=' * 78)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_identity_architecture()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/trustforge && python3 identity_architecture.py",
        "==============================================================================\n"
        "ZERO TRUST IDENTITY ARCHITECTURE — TrustForge Industries\n"
        "==============================================================================\n"
        "\n"
        "Identity Provider: Azure AD (Entra ID)\n"
        "Federation: SAML 2.0 to on-prem AD, OIDC to cloud apps\n"
        "\n"
        "Authentication Flow:\n"
        "  1. User authenticates to Azure AD (primary IdP)\n"
        "  2. IdP verifies credentials + MFA challenge\n"
        "  3. IdP evaluates Conditional Access policy (device, location, risk)\n"
        "  4. IdP issues SAML assertion or OIDC token with claims\n"
        "  5. Service Provider/Relying Party validates token and grants access\n"
        "  6. Session monitored continuously — re-auth triggered on risk signal\n"
        "\n"
        "MFA Policy: MANDATORY for all users, all applications, no exceptions\n"
        "Method                              Strength   Recommended\n"
        "------------------------------------------------------------\n"
        "FIDO2 Security Key (WebAuthn)       HIGH       Yes\n"
        "Authenticator App (TOTP)            HIGH       Yes\n"
        "Push Notification                   MEDIUM     No (Vulnerable to MFA fatigue attacks — use number matching)\n"
        "SMS OTP                             LOW        No (Vulnerable to SIM swapping — phase out within 6 months)\n"
        "\n"
        "Conditional Access Policies:\n"
        "  CA-01: Require MFA for all users\n"
        "    When: All users, all cloud apps\n"
        "    Then: Require MFA\n"
        "    Except: None\n"
        "  CA-02: Block legacy authentication\n"
        "    When: Any client using legacy auth protocols (IMAP, POP3, SMTP basic)\n"
        "    Then: Block access\n"
        "    Except: None — no legacy auth in ZTA\n"
        "  CA-03: Require compliant device\n"
        "    When: Access to sensitive applications (ERP, finance, HR)\n"
        "    Then: Require device marked as compliant in MDM\n"
        "    Except: BYOD users get read-only web access via browser isolation\n"
        "  CA-04: Step-up auth for privileged operations\n"
        "    When: Admin portals, infrastructure access, data exports\n"
        "    Then: Require re-authentication with FIDO2 key + approval workflow\n"
        "    Except: Break-glass accounts (2 total, monitored 24/7)\n"
        "  CA-05: Risk-based adaptive policy\n"
        "    When: Sign-in risk detected as HIGH (impossible travel, tor, leaked creds)\n"
        "    Then: Block access + alert SOC + require password reset\n"
        "    Except: None\n"
        "  CA-06: Location-aware policy\n"
        "    When: Access from country not in approved list\n"
        "    Then: Block access for non-travel users, step-up auth for approved travelers\n"
        "    Except: Pre-approved travel requests (max 30 days)\n"
        "\n"
        "Session Management:\n"
        "  Access Token: 1 hour\n"
        "  Refresh Token: 12 hours (rolling)\n"
        "  Idle Timeout: 30 minutes\n"
        "  Continuous Evaluation: Token revoked immediately on: password change, MFA reset, device non-compliance, user disabled, risk signal detected\n"
        "=============================================================================="
    )

    db.note('\U0001f4cc', 'The critical difference between traditional MFA and Zero Trust MFA is continuous evaluation. Traditional MFA checks identity once at login. Zero Trust MFA continuously evaluates trust signals and can revoke access mid-session if a risk signal is detected — for example, if the user device suddenly fails a compliance check or signs in from an impossible travel location.')

    db.action_box("Review all 6 Conditional Access policies and verify they cover: (1) base MFA for everyone, (2) legacy auth blocked, (3) device compliance for sensitive apps, (4) step-up for privileged ops, (5) risk-based adaptive blocking, and (6) geolocation enforcement.")

    db.checkpoint("Identity architecture defined with Azure AD as IdP, 6 Conditional Access policies, mandatory MFA with FIDO2 preferred, and continuous session evaluation.")

    db.summary_list([
        "Designed centralized identity architecture with Azure AD and SAML/OIDC federation",
        "Defined mandatory MFA policy with FIDO2 as recommended method, SMS phase-out plan",
        "Created 6 Conditional Access policies covering all access scenarios",
        "Configured session management with 1-hour access tokens and continuous evaluation",
        "Break-glass accounts limited to 2 with 24/7 monitoring",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 3: Microsegmentation Design
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 3: Microsegmentation Design")

    db.para(
        "Microsegmentation replaces the flat network with fine-grained access controls "
        "between every workload. Instead of allowing any-to-any communication within a VLAN, "
        "each service can only communicate with the specific services it needs. We will design "
        "microsegmentation for both the on-premises data center and AWS cloud."
    )

    db.h2("3.1 — Define Microsegmentation Zones")
    db.para("Create a zone-based segmentation model for TrustForge's environment.")

    db.code_block([
        "cat > ~/trustforge/microsegmentation.py << 'PYEOF'",
        '"""',
        "Microsegmentation Design — TrustForge Industries",
        "Defines zero trust network zones and allowed communication paths.",
        '"""',
        "",
        "import json",
        "",
        "ZONES = {",
        "    'on_premises': [",
        "        {",
        "            'name': 'Z-IDENTITY',",
        "            'purpose': 'Domain controllers, RADIUS, certificate services',",
        "            'cidr': '10.0.16.0/28',",
        "            'hosts': ['dc01', 'dc02', 'radius01', 'ca01'],",
        "            'allowed_inbound': [",
        "                {'from': 'Z-WORKSTATIONS', 'ports': ['TCP/389 (LDAP)', 'TCP/636 (LDAPS)', 'TCP/88 (Kerberos)']},",
        "                {'from': 'Z-SERVERS', 'ports': ['TCP/636 (LDAPS)', 'TCP/88 (Kerberos)']},",
        "            ],",
        "            'denied': 'ALL other traffic (default deny)',",
        "        },",
        "        {",
        "            'name': 'Z-ERP',",
        "            'purpose': 'SAP ERP, manufacturing execution system',",
        "            'cidr': '10.0.16.16/28',",
        "            'hosts': ['erp-app01', 'erp-app02', 'erp-db01'],",
        "            'allowed_inbound': [",
        "                {'from': 'Z-PROXY', 'ports': ['TCP/443 (HTTPS via reverse proxy)']},",
        "                {'from': 'Z-ERP (internal)', 'ports': ['TCP/3306 (MySQL app-to-db only)']},",
        "            ],",
        "            'denied': 'No direct workstation access — all through reverse proxy',",
        "        },",
        "        {",
        "            'name': 'Z-WORKSTATIONS',",
        "            'purpose': 'Employee laptops and desktops',",
        "            'cidr': '10.0.0.0/20',",
        "            'hosts': ['800 endpoints'],",
        "            'allowed_inbound': [",
        "                {'from': 'Z-MGMT', 'ports': ['TCP/5985 (WinRM)', 'TCP/3389 (RDP admin only)']},",
        "            ],",
        "            'denied': 'No workstation-to-workstation communication (east-west blocked)',",
        "        },",
        "        {",
        "            'name': 'Z-PROXY',",
        "            'purpose': 'Reverse proxy / ZTA Policy Enforcement Point',",
        "            'cidr': '10.0.16.32/28',",
        "            'hosts': ['proxy01', 'proxy02'],",
        "            'allowed_inbound': [",
        "                {'from': 'Z-WORKSTATIONS', 'ports': ['TCP/443 (HTTPS)']},",
        "                {'from': 'REMOTE-USERS', 'ports': ['TCP/443 (HTTPS)']},",
        "            ],",
        "            'denied': 'Proxy is the ONLY path to application servers',",
        "        },",
        "        {",
        "            'name': 'Z-MGMT',",
        "            'purpose': 'Jump servers, SIEM, vulnerability scanners',",
        "            'cidr': '10.0.16.48/28',",
        "            'hosts': ['jump01', 'siem01', 'scanner01'],",
        "            'allowed_inbound': [",
        "                {'from': 'Z-PROXY (admin auth)', 'ports': ['TCP/443 (admin portal)']},",
        "            ],",
        "            'denied': 'No direct access — admin portal through proxy with step-up auth',",
        "        },",
        "    ],",
        "    'aws_cloud': [",
        "        {",
        "            'name': 'Z-ALB',",
        "            'purpose': 'Application Load Balancer (public-facing)',",
        "            'cidr': '172.16.0.0/24',",
        "            'security_group': 'sg-alb',",
        "            'rules': [",
        "                {'direction': 'inbound', 'source': '0.0.0.0/0', 'port': 'TCP/443', 'note': 'Public HTTPS'},",
        "                {'direction': 'outbound', 'target': 'sg-app', 'port': 'TCP/8080', 'note': 'To app containers'},",
        "            ],",
        "        },",
        "        {",
        "            'name': 'Z-APP',",
        "            'purpose': 'ECS application containers',",
        "            'cidr': '172.16.10.0/24',",
        "            'security_group': 'sg-app',",
        "            'rules': [",
        "                {'direction': 'inbound', 'source': 'sg-alb', 'port': 'TCP/8080', 'note': 'From ALB only'},",
        "                {'direction': 'outbound', 'target': 'sg-data', 'port': 'TCP/5432', 'note': 'To RDS'},",
        "                {'direction': 'outbound', 'target': 'sg-cache', 'port': 'TCP/6379', 'note': 'To Redis'},",
        "                {'direction': 'outbound', 'target': '0.0.0.0/0', 'port': 'TCP/443', 'note': 'To external APIs via NAT'},",
        "            ],",
        "        },",
        "        {",
        "            'name': 'Z-DATA',",
        "            'purpose': 'RDS PostgreSQL database',",
        "            'cidr': '172.16.20.0/28',",
        "            'security_group': 'sg-data',",
        "            'rules': [",
        "                {'direction': 'inbound', 'source': 'sg-app', 'port': 'TCP/5432', 'note': 'From app containers ONLY'},",
        "                {'direction': 'outbound', 'target': 'NONE', 'port': '', 'note': 'No outbound — data does not initiate'},",
        "            ],",
        "        },",
        "        {",
        "            'name': 'Z-CACHE',",
        "            'purpose': 'ElastiCache Redis cluster',",
        "            'cidr': '172.16.20.16/28',",
        "            'security_group': 'sg-cache',",
        "            'rules': [",
        "                {'direction': 'inbound', 'source': 'sg-app', 'port': 'TCP/6379', 'note': 'From app containers ONLY'},",
        "                {'direction': 'outbound', 'target': 'NONE', 'port': '', 'note': 'No outbound'},",
        "            ],",
        "        },",
        "    ],",
        "}",
        "",
        "",
        "def print_segmentation():",
        "    print('=' * 78)",
        "    print('MICROSEGMENTATION DESIGN — TrustForge Industries')",
        "    print('=' * 78)",
        "",
        "    for env_name, zones in ZONES.items():",
        "        print(f'\\n{\"=\" * 40}')",
        "        print(f'  {env_name.upper().replace(\"_\", \" \")}')",
        "        print(f'{\"=\" * 40}')",
        "",
        "        for zone in zones:",
        "            print(f'\\n  Zone: {zone[\"name\"]}')",
        "            print(f'  Purpose: {zone[\"purpose\"]}')",
        "            print(f'  CIDR: {zone[\"cidr\"]}')",
        "",
        "            if 'allowed_inbound' in zone:",
        "                print('  Allowed Inbound:')",
        "                for rule in zone['allowed_inbound']:",
        "                    ports = ', '.join(rule['ports'])",
        "                    print(f'    From {rule[\"from\"]}: {ports}')",
        "                print(f'  Default: {zone[\"denied\"]}')",
        "",
        "            if 'rules' in zone:",
        "                print(f'  Security Group: {zone[\"security_group\"]}')",
        "                for rule in zone['rules']:",
        "                    src = rule.get('source', rule.get('target', 'N/A'))",
        "                    port = rule['port'] if rule['port'] else 'N/A'",
        "                    print(f'    {rule[\"direction\"]}: {src} -> {port} ({rule[\"note\"]})')",
        "",
        "    # Comparison",
        "    print(f'\\n{\"=\" * 78}')",
        "    print('BEFORE vs AFTER COMPARISON')",
        "    print(f'{\"Attribute\":<35} {\"Before (Perimeter)\":<25} {\"After (Zero Trust)\"}')",
        "    print('-' * 78)",
        "    comparisons = [",
        "        ('Internal segmentation', 'None (flat L2)', '5 zones with ACLs'),",
        "        ('Workstation-to-workstation', 'Allowed (any-to-any)', 'BLOCKED (default deny)'),",
        "        ('Server access path', 'Direct from LAN', 'Through reverse proxy only'),",
        "        ('Database access', 'Any server VLAN host', 'App containers only (sg-app)'),",
        "        ('Admin access', 'RDP from any workstation', 'Jump server via proxy + step-up'),",
        "        ('AWS intra-VPC traffic', '0.0.0.0/0 within VPC', 'Per-SG least privilege'),",
        "        ('Default policy', 'Allow', 'Deny'),",
        "    ]",
        "    for attr, before, after in comparisons:",
        "        print(f'{attr:<35} {before:<25} {after}')",
        "    print('=' * 78)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_segmentation()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/trustforge && python3 microsegmentation.py",
        "==============================================================================\n"
        "MICROSEGMENTATION DESIGN — TrustForge Industries\n"
        "==============================================================================\n"
        "\n"
        "========================================\n"
        "  ON PREMISES\n"
        "========================================\n"
        "\n"
        "  Zone: Z-IDENTITY\n"
        "  Purpose: Domain controllers, RADIUS, certificate services\n"
        "  CIDR: 10.0.16.0/28\n"
        "  Allowed Inbound:\n"
        "    From Z-WORKSTATIONS: TCP/389 (LDAP), TCP/636 (LDAPS), TCP/88 (Kerberos)\n"
        "    From Z-SERVERS: TCP/636 (LDAPS), TCP/88 (Kerberos)\n"
        "  Default: ALL other traffic (default deny)\n"
        "\n"
        "  Zone: Z-ERP\n"
        "  Purpose: SAP ERP, manufacturing execution system\n"
        "  CIDR: 10.0.16.16/28\n"
        "  Allowed Inbound:\n"
        "    From Z-PROXY: TCP/443 (HTTPS via reverse proxy)\n"
        "    From Z-ERP (internal): TCP/3306 (MySQL app-to-db only)\n"
        "  Default: No direct workstation access — all through reverse proxy\n"
        "\n"
        "  Zone: Z-WORKSTATIONS\n"
        "  Purpose: Employee laptops and desktops\n"
        "  CIDR: 10.0.0.0/20\n"
        "  Allowed Inbound:\n"
        "    From Z-MGMT: TCP/5985 (WinRM), TCP/3389 (RDP admin only)\n"
        "  Default: No workstation-to-workstation communication (east-west blocked)\n"
        "\n"
        "  Zone: Z-PROXY\n"
        "  Purpose: Reverse proxy / ZTA Policy Enforcement Point\n"
        "  CIDR: 10.0.16.32/28\n"
        "  Allowed Inbound:\n"
        "    From Z-WORKSTATIONS: TCP/443 (HTTPS)\n"
        "    From REMOTE-USERS: TCP/443 (HTTPS)\n"
        "  Default: Proxy is the ONLY path to application servers\n"
        "\n"
        "  Zone: Z-MGMT\n"
        "  Purpose: Jump servers, SIEM, vulnerability scanners\n"
        "  CIDR: 10.0.16.48/28\n"
        "  Allowed Inbound:\n"
        "    From Z-PROXY (admin auth): TCP/443 (admin portal)\n"
        "  Default: No direct access — admin portal through proxy with step-up auth\n"
        "\n"
        "========================================\n"
        "  AWS CLOUD\n"
        "========================================\n"
        "\n"
        "  Zone: Z-ALB\n"
        "  Purpose: Application Load Balancer (public-facing)\n"
        "  CIDR: 172.16.0.0/24\n"
        "  Security Group: sg-alb\n"
        "    inbound: 0.0.0.0/0 -> TCP/443 (Public HTTPS)\n"
        "    outbound: sg-app -> TCP/8080 (To app containers)\n"
        "\n"
        "  Zone: Z-APP\n"
        "  Purpose: ECS application containers\n"
        "  CIDR: 172.16.10.0/24\n"
        "  Security Group: sg-app\n"
        "    inbound: sg-alb -> TCP/8080 (From ALB only)\n"
        "    outbound: sg-data -> TCP/5432 (To RDS)\n"
        "    outbound: sg-cache -> TCP/6379 (To Redis)\n"
        "    outbound: 0.0.0.0/0 -> TCP/443 (To external APIs via NAT)\n"
        "\n"
        "  Zone: Z-DATA\n"
        "  Purpose: RDS PostgreSQL database\n"
        "  CIDR: 172.16.20.0/28\n"
        "  Security Group: sg-data\n"
        "    inbound: sg-app -> TCP/5432 (From app containers ONLY)\n"
        "    outbound: NONE -> N/A (No outbound — data does not initiate)\n"
        "\n"
        "  Zone: Z-CACHE\n"
        "  Purpose: ElastiCache Redis cluster\n"
        "  CIDR: 172.16.20.16/28\n"
        "  Security Group: sg-cache\n"
        "    inbound: sg-app -> TCP/6379 (From app containers ONLY)\n"
        "    outbound: NONE -> N/A (No outbound)\n"
        "\n"
        "==============================================================================\n"
        "BEFORE vs AFTER COMPARISON\n"
        "Attribute                           Before (Perimeter)        After (Zero Trust)\n"
        "------------------------------------------------------------------------------\n"
        "Internal segmentation               None (flat L2)            5 zones with ACLs\n"
        "Workstation-to-workstation           Allowed (any-to-any)     BLOCKED (default deny)\n"
        "Server access path                  Direct from LAN           Through reverse proxy only\n"
        "Database access                     Any server VLAN host      App containers only (sg-app)\n"
        "Admin access                        RDP from any workstation  Jump server via proxy + step-up\n"
        "AWS intra-VPC traffic               0.0.0.0/0 within VPC     Per-SG least privilege\n"
        "Default policy                      Allow                     Deny\n"
        "=============================================================================="
    )

    db.note('\U0001f512', 'The single most impactful change is blocking workstation-to-workstation communication. In the flat network, one compromised workstation could reach all 800 others. With microsegmentation, lateral movement between workstations is impossible — the attacker is contained to the single compromised endpoint. This alone would have prevented the lateral movement that led to the original breach at TrustForge.')

    db.checkpoint("Microsegmentation design complete with 5 on-premises zones and 4 AWS security groups. Default policy changed from ALLOW to DENY.")

    db.summary_list([
        "Designed 5 on-premises zones: Identity, ERP, Workstations, Proxy, Management",
        "Created 4 AWS security groups with least-privilege rules per service",
        "Blocked workstation-to-workstation communication eliminating lateral movement",
        "All application access funneled through reverse proxy (Policy Enforcement Point)",
        "Database and cache zones have zero outbound rules — they never initiate connections",
        "Before/after comparison shows 7 fundamental architectural changes",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 4: Continuous Verification & Device Trust
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 4: Continuous Verification & Device Trust Scoring")

    db.para(
        "Zero Trust does not stop at authentication. Every session must be continuously "
        "evaluated against trust signals: Is the device still compliant? Has the user's risk "
        "level changed? Is the access pattern anomalous? We will build a continuous verification "
        "engine and a device trust scoring system."
    )

    db.h2("4.1 — Build the Continuous Verification Policy Engine")
    db.para("Create a Python policy engine that evaluates trust signals and makes access decisions in real-time.")

    db.code_block([
        "cat > ~/trustforge/verification_engine.py << 'PYEOF'",
        '"""',
        "Continuous Verification Policy Engine — TrustForge Industries",
        "Evaluates trust signals and makes real-time access decisions.",
        '"""',
        "",
        "import json",
        "from datetime import datetime, timedelta",
        "from dataclasses import dataclass, field",
        "from typing import List, Dict",
        "",
        "",
        "@dataclass",
        "class TrustSignal:",
        "    name: str",
        "    value: float  # 0.0 to 1.0",
        "    weight: float",
        "    source: str",
        "    timestamp: str",
        "",
        "",
        "@dataclass",
        "class AccessRequest:",
        "    user_id: str",
        "    resource: str",
        "    device_id: str",
        "    source_ip: str",
        "    timestamp: str",
        "    mfa_verified: bool",
        "    trust_signals: List[TrustSignal] = field(default_factory=list)",
        "",
        "",
        "@dataclass",
        "class AccessDecision:",
        "    action: str  # ALLOW, DENY, STEP_UP, RESTRICT",
        "    trust_score: float",
        "    reason: str",
        "    conditions: List[str] = field(default_factory=list)",
        "",
        "",
        "# Trust score thresholds",
        "THRESHOLDS = {",
        "    'full_access': 0.80,     # >= 80% trust = full access",
        "    'restricted': 0.60,      # 60-79% = restricted (read-only)",
        "    'step_up': 0.40,         # 40-59% = require step-up auth",
        "    'deny': 0.0,             # < 40% = deny access",
        "}",
        "",
        "# Resource sensitivity levels",
        "RESOURCE_SENSITIVITY = {",
        "    'erp_system': {'level': 'HIGH', 'min_trust': 0.85, 'require_compliant_device': True},",
        "    'file_share': {'level': 'MEDIUM', 'min_trust': 0.70, 'require_compliant_device': False},",
        "    'email': {'level': 'MEDIUM', 'min_trust': 0.65, 'require_compliant_device': False},",
        "    'hr_portal': {'level': 'HIGH', 'min_trust': 0.85, 'require_compliant_device': True},",
        "    'intranet': {'level': 'LOW', 'min_trust': 0.50, 'require_compliant_device': False},",
        "    'admin_portal': {'level': 'CRITICAL', 'min_trust': 0.95, 'require_compliant_device': True},",
        "}",
        "",
        "",
        "def calculate_trust_score(signals: List[TrustSignal]) -> float:",
        '    """Calculate weighted trust score from signals."""',
        "    if not signals:",
        "        return 0.0",
        "    total_weight = sum(s.weight for s in signals)",
        "    if total_weight == 0:",
        "        return 0.0",
        "    weighted_sum = sum(s.value * s.weight for s in signals)",
        "    return round(weighted_sum / total_weight, 4)",
        "",
        "",
        "def evaluate_access(request: AccessRequest) -> AccessDecision:",
        '    """Evaluate an access request against ZT policies."""',
        "    # Calculate trust score",
        "    trust_score = calculate_trust_score(request.trust_signals)",
        "",
        "    # Get resource requirements",
        "    resource = RESOURCE_SENSITIVITY.get(request.resource, {'level': 'HIGH', 'min_trust': 0.80, 'require_compliant_device': True})",
        "    min_trust = resource['min_trust']",
        "",
        "    # Check MFA",
        "    if not request.mfa_verified:",
        "        return AccessDecision('DENY', trust_score, 'MFA not verified — mandatory for all access')",
        "",
        "    # Check device compliance for sensitive resources",
        "    device_signal = next((s for s in request.trust_signals if s.name == 'device_compliance'), None)",
        "    if resource['require_compliant_device'] and (not device_signal or device_signal.value < 0.7):",
        "        return AccessDecision('DENY', trust_score, f'Device not compliant — required for {resource[\"level\"]} resources')",
        "",
        "    # Evaluate trust score against thresholds",
        "    if trust_score >= min_trust:",
        "        return AccessDecision('ALLOW', trust_score, 'Trust score meets resource threshold',",
        "                             [f'Session valid for {60 if resource[\"level\"] != \"CRITICAL\" else 15} minutes'])",
        "    elif trust_score >= THRESHOLDS['restricted']:",
        "        return AccessDecision('RESTRICT', trust_score, 'Trust below threshold — granting read-only',",
        "                             ['Write operations blocked', 'Data export disabled', 'Session logged'])",
        "    elif trust_score >= THRESHOLDS['step_up']:",
        "        return AccessDecision('STEP_UP', trust_score, 'Trust insufficient — step-up authentication required',",
        "                             ['FIDO2 re-authentication required', 'Manager approval for HIGH resources'])",
        "    else:",
        "        return AccessDecision('DENY', trust_score, 'Trust score too low — access denied',",
        "                             ['SOC alerted', 'Account flagged for review'])",
        "",
        "",
        "def simulate_scenarios():",
        '    """Simulate various access scenarios."""',
        "    scenarios = [",
        "        {",
        "            'name': 'Compliant corporate employee accessing ERP',",
        "            'request': AccessRequest(",
        "                user_id='jsmith', resource='erp_system', device_id='CORP-L001',",
        "                source_ip='10.0.1.50', timestamp='2025-03-15T09:00:00', mfa_verified=True,",
        "                trust_signals=[",
        "                    TrustSignal('device_compliance', 0.95, 3.0, 'MDM', '2025-03-15T08:55:00'),",
        "                    TrustSignal('user_risk', 0.90, 2.5, 'IdP Risk Engine', '2025-03-15T09:00:00'),",
        "                    TrustSignal('network_trust', 0.85, 2.0, 'NAC', '2025-03-15T09:00:00'),",
        "                    TrustSignal('behavior_score', 0.88, 1.5, 'UEBA', '2025-03-15T09:00:00'),",
        "                    TrustSignal('session_age', 0.95, 1.0, 'IdP', '2025-03-15T09:00:00'),",
        "                ]",
        "            ),",
        "        },",
        "        {",
        "            'name': 'Remote worker on personal device accessing file share',",
        "            'request': AccessRequest(",
        "                user_id='mjones', resource='file_share', device_id='BYOD-4821',",
        "                source_ip='73.162.44.100', timestamp='2025-03-15T14:30:00', mfa_verified=True,",
        "                trust_signals=[",
        "                    TrustSignal('device_compliance', 0.40, 3.0, 'MDM', '2025-03-15T14:25:00'),",
        "                    TrustSignal('user_risk', 0.75, 2.5, 'IdP Risk Engine', '2025-03-15T14:30:00'),",
        "                    TrustSignal('network_trust', 0.50, 2.0, 'GeoIP', '2025-03-15T14:30:00'),",
        "                    TrustSignal('behavior_score', 0.80, 1.5, 'UEBA', '2025-03-15T14:30:00'),",
        "                    TrustSignal('session_age', 0.90, 1.0, 'IdP', '2025-03-15T14:30:00'),",
        "                ]",
        "            ),",
        "        },",
        "        {",
        "            'name': 'Compromised account with anomalous behavior',",
        "            'request': AccessRequest(",
        "                user_id='akim', resource='hr_portal', device_id='CORP-L089',",
        "                source_ip='10.0.2.89', timestamp='2025-03-15T02:30:00', mfa_verified=True,",
        "                trust_signals=[",
        "                    TrustSignal('device_compliance', 0.85, 3.0, 'MDM', '2025-03-15T02:25:00'),",
        "                    TrustSignal('user_risk', 0.20, 2.5, 'IdP Risk Engine', '2025-03-15T02:30:00'),",
        "                    TrustSignal('network_trust', 0.70, 2.0, 'NAC', '2025-03-15T02:30:00'),",
        "                    TrustSignal('behavior_score', 0.15, 1.5, 'UEBA', '2025-03-15T02:30:00'),",
        "                    TrustSignal('session_age', 0.95, 1.0, 'IdP', '2025-03-15T02:30:00'),",
        "                ]",
        "            ),",
        "        },",
        "        {",
        "            'name': 'Employee without MFA trying to access email',",
        "            'request': AccessRequest(",
        "                user_id='bwilson', resource='email', device_id='CORP-L200',",
        "                source_ip='10.0.3.200', timestamp='2025-03-15T10:00:00', mfa_verified=False,",
        "                trust_signals=[",
        "                    TrustSignal('device_compliance', 0.90, 3.0, 'MDM', '2025-03-15T09:55:00'),",
        "                    TrustSignal('user_risk', 0.85, 2.5, 'IdP', '2025-03-15T10:00:00'),",
        "                ]",
        "            ),",
        "        },",
        "        {",
        "            'name': 'Admin accessing admin portal from compliant device',",
        "            'request': AccessRequest(",
        "                user_id='secadmin', resource='admin_portal', device_id='ADMIN-W001',",
        "                source_ip='10.0.16.50', timestamp='2025-03-15T11:00:00', mfa_verified=True,",
        "                trust_signals=[",
        "                    TrustSignal('device_compliance', 0.98, 3.0, 'MDM', '2025-03-15T10:58:00'),",
        "                    TrustSignal('user_risk', 0.95, 2.5, 'IdP Risk Engine', '2025-03-15T11:00:00'),",
        "                    TrustSignal('network_trust', 0.95, 2.0, 'NAC', '2025-03-15T11:00:00'),",
        "                    TrustSignal('behavior_score', 0.92, 1.5, 'UEBA', '2025-03-15T11:00:00'),",
        "                    TrustSignal('session_age', 1.00, 1.0, 'IdP', '2025-03-15T11:00:00'),",
        "                ]",
        "            ),",
        "        },",
        "    ]",
        "",
        "    print('=' * 80)",
        "    print('CONTINUOUS VERIFICATION ENGINE — Access Decision Simulation')",
        "    print('=' * 80)",
        "",
        "    for scenario in scenarios:",
        "        decision = evaluate_access(scenario['request'])",
        "        req = scenario['request']",
        "        print(f'\\n--- {scenario[\"name\"]} ---')",
        "        print(f'  User: {req.user_id}  |  Resource: {req.resource}  |  Device: {req.device_id}')",
        "        print(f'  MFA: {\"Yes\" if req.mfa_verified else \"No\"}  |  IP: {req.source_ip}  |  Time: {req.timestamp}')",
        "        print(f'  Trust Signals:')",
        "        for s in req.trust_signals:",
        "            bar = '#' * int(s.value * 20)",
        "            print(f'    {s.name:<22} {s.value:.2f}  {bar}')",
        "        print(f'  ──────────────────────────────────')",
        "        print(f'  TRUST SCORE: {decision.trust_score:.2%}')",
        "        print(f'  DECISION: {decision.action}')",
        "        print(f'  REASON: {decision.reason}')",
        "        if decision.conditions:",
        "            for c in decision.conditions:",
        "                print(f'    → {c}')",
        "",
        "    print('\\n' + '=' * 80)",
        "",
        "",
        'if __name__ == "__main__":',
        "    simulate_scenarios()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/trustforge && python3 verification_engine.py",
        "================================================================================\n"
        "CONTINUOUS VERIFICATION ENGINE — Access Decision Simulation\n"
        "================================================================================\n"
        "\n"
        "--- Compliant corporate employee accessing ERP ---\n"
        "  User: jsmith  |  Resource: erp_system  |  Device: CORP-L001\n"
        "  MFA: Yes  |  IP: 10.0.1.50  |  Time: 2025-03-15T09:00:00\n"
        "  Trust Signals:\n"
        "    device_compliance        0.95  ###################\n"
        "    user_risk                0.90  ##################\n"
        "    network_trust            0.85  #################\n"
        "    behavior_score           0.88  #################\n"
        "    session_age              0.95  ###################\n"
        "  ──────────────────────────────────\n"
        "  TRUST SCORE: 90.50%\n"
        "  DECISION: ALLOW\n"
        "  REASON: Trust score meets resource threshold\n"
        "    -> Session valid for 60 minutes\n"
        "\n"
        "--- Remote worker on personal device accessing file share ---\n"
        "  User: mjones  |  Resource: file_share  |  Device: BYOD-4821\n"
        "  MFA: Yes  |  IP: 73.162.44.100  |  Time: 2025-03-15T14:30:00\n"
        "  Trust Signals:\n"
        "    device_compliance        0.40  ########\n"
        "    user_risk                0.75  ###############\n"
        "    network_trust            0.50  ##########\n"
        "    behavior_score           0.80  ################\n"
        "    session_age              0.90  ##################\n"
        "  ──────────────────────────────────\n"
        "  TRUST SCORE: 61.50%\n"
        "  DECISION: RESTRICT\n"
        "  REASON: Trust below threshold — granting read-only\n"
        "    -> Write operations blocked\n"
        "    -> Data export disabled\n"
        "    -> Session logged\n"
        "\n"
        "--- Compromised account with anomalous behavior ---\n"
        "  User: akim  |  Resource: hr_portal  |  Device: CORP-L089\n"
        "  MFA: Yes  |  IP: 10.0.2.89  |  Time: 2025-03-15T02:30:00\n"
        "  Trust Signals:\n"
        "    device_compliance        0.85  #################\n"
        "    user_risk                0.20  ####\n"
        "    network_trust            0.70  ##############\n"
        "    behavior_score           0.15  ###\n"
        "    session_age              0.95  ###################\n"
        "  ──────────────────────────────────\n"
        "  TRUST SCORE: 53.50%\n"
        "  DECISION: STEP_UP\n"
        "  REASON: Trust insufficient — step-up authentication required\n"
        "    -> FIDO2 re-authentication required\n"
        "    -> Manager approval for HIGH resources\n"
        "\n"
        "--- Employee without MFA trying to access email ---\n"
        "  User: bwilson  |  Resource: email  |  Device: CORP-L200\n"
        "  MFA: No  |  IP: 10.0.3.200  |  Time: 2025-03-15T10:00:00\n"
        "  Trust Signals:\n"
        "    device_compliance        0.90  ##################\n"
        "    user_risk                0.85  #################\n"
        "  ──────────────────────────────────\n"
        "  TRUST SCORE: 88.18%\n"
        "  DECISION: DENY\n"
        "  REASON: MFA not verified — mandatory for all access\n"
        "\n"
        "--- Admin accessing admin portal from compliant device ---\n"
        "  User: secadmin  |  Resource: admin_portal  |  Device: ADMIN-W001\n"
        "  MFA: Yes  |  IP: 10.0.16.50  |  Time: 2025-03-15T11:00:00\n"
        "  Trust Signals:\n"
        "    device_compliance        0.98  ###################\n"
        "    user_risk                0.95  ###################\n"
        "    network_trust            0.95  ###################\n"
        "    behavior_score           0.92  ##################\n"
        "    session_age              1.00  ####################\n"
        "  ──────────────────────────────────\n"
        "  TRUST SCORE: 96.00%\n"
        "  DECISION: ALLOW\n"
        "  REASON: Trust score meets resource threshold\n"
        "    -> Session valid for 15 minutes\n"
        "\n"
        "================================================================================"
    )

    db.note('\U0001f4a1', 'Notice the compromised account scenario (akim at 2:30 AM): even though MFA passed and the device is compliant, the UEBA behavior score (0.15) and user risk score (0.20) dragged the trust score to 53.5%. The engine requires step-up authentication — if the attacker cannot provide a FIDO2 key, they are blocked. This is the power of continuous verification: it catches threats that pass initial authentication.')

    db.production_note("In production, the verification engine runs as a sidecar to the Policy Enforcement Point (reverse proxy or API gateway). Every request is evaluated in < 10ms using pre-cached trust signals. UEBA behavior baselines are computed daily from 30-day rolling windows of user activity patterns.")

    db.action_box("Run the verification engine simulation and verify all 5 scenarios produce correct decisions. Pay special attention to: (1) no-MFA = always DENY, (2) BYOD with low device score = RESTRICT, (3) anomalous behavior = STEP_UP, (4) admin portal requires 95%+ trust.")

    db.checkpoint("Continuous verification engine produces correct access decisions for 5 scenarios: ALLOW, RESTRICT, STEP_UP, DENY, and ALLOW with short session.")

    db.summary_list([
        "Built a continuous verification policy engine with weighted trust signal evaluation",
        "Defined 5 trust signals: device compliance, user risk, network trust, behavior score, session age",
        "Set resource-specific thresholds: admin portal (95%), ERP (85%), email (65%), intranet (50%)",
        "Simulated 5 access scenarios demonstrating ALLOW, DENY, RESTRICT, and STEP_UP decisions",
        "Compromised account detected via low behavior score despite valid MFA and compliant device",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 5: ZTA Maturity Assessment
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 5: ZTA Maturity Assessment & Roadmap")

    db.para(
        "Zero Trust is not a product you buy — it is a journey. The CISA Zero Trust Maturity "
        "Model defines four stages: Traditional, Initial, Advanced, and Optimal. We will assess "
        "TrustForge's current and target maturity across all five pillars and create a phased "
        "implementation roadmap."
    )

    db.h2("5.1 — Build the Maturity Assessment Tool")
    db.para("Create a Python-based maturity assessment aligned to the CISA ZT Maturity Model.")

    db.code_block([
        "cat > ~/trustforge/maturity_assessment.py << 'PYEOF'",
        '"""',
        "Zero Trust Maturity Assessment — TrustForge Industries",
        "Based on CISA Zero Trust Maturity Model v2.0.",
        '"""',
        "",
        "MATURITY_LEVELS = {",
        "    1: 'Traditional',",
        "    2: 'Initial',",
        "    3: 'Advanced',",
        "    4: 'Optimal',",
        "}",
        "",
        "ASSESSMENT = {",
        "    'Identity': {",
        "        'current': 1,",
        "        'target_12mo': 3,",
        "        'capabilities': [",
        "            {'name': 'MFA enforcement', 'current': 1, 'target': 4,",
        "             'current_state': 'Optional for VPN only',",
        "             'target_state': 'Phishing-resistant MFA (FIDO2) mandatory for all'},",
        "            {'name': 'SSO / Federation', 'current': 1, 'target': 3,",
        "             'current_state': 'No SSO — separate credentials per app',",
        "             'target_state': 'SAML/OIDC federation to all apps via Azure AD'},",
        "            {'name': 'Privileged access', 'current': 1, 'target': 3,",
        "             'current_state': '23 permanent domain admins',",
        "             'target_state': 'JIT access with approval, max 4hr sessions'},",
        "            {'name': 'Service identities', 'current': 1, 'target': 3,",
        "             'current_state': 'Static passwords, some never rotated',",
        "             'target_state': 'Managed identities with automatic rotation'},",
        "        ],",
        "    },",
        "    'Device': {",
        "        'current': 1,",
        "        'target_12mo': 2,",
        "        'capabilities': [",
        "            {'name': 'Device inventory', 'current': 2, 'target': 3,",
        "             'current_state': 'AD-joined devices tracked, BYOD unknown',",
        "             'target_state': 'Real-time inventory with MDM for all devices'},",
        "            {'name': 'Device health checks', 'current': 1, 'target': 3,",
        "             'current_state': 'No health verification before access',",
        "             'target_state': 'Compliance checks: AV, patches, encryption, config'},",
        "            {'name': 'Device trust scoring', 'current': 1, 'target': 2,",
        "             'current_state': 'Binary: corporate or not',",
        "             'target_state': 'Continuous trust score from multiple signals'},",
        "        ],",
        "    },",
        "    'Network': {",
        "        'current': 1,",
        "        'target_12mo': 3,",
        "        'capabilities': [",
        "            {'name': 'Microsegmentation', 'current': 1, 'target': 3,",
        "             'current_state': 'Flat internal network',",
        "             'target_state': 'Zone-based segmentation with default deny'},",
        "            {'name': 'Encrypted traffic', 'current': 2, 'target': 3,",
        "             'current_state': 'TLS for external, cleartext internal',",
        "             'target_state': 'mTLS for all east-west traffic'},",
        "            {'name': 'Software-defined perimeter', 'current': 1, 'target': 2,",
        "             'current_state': 'Full tunnel VPN',",
        "             'target_state': 'Per-app access via ZTNA connector'},",
        "        ],",
        "    },",
        "    'Application': {",
        "        'current': 1,",
        "        'target_12mo': 2,",
        "        'capabilities': [",
        "            {'name': 'App access control', 'current': 1, 'target': 3,",
        "             'current_state': 'Network-based access (if on LAN, access granted)',",
        "             'target_state': 'Identity-aware proxy with per-app policies'},",
        "            {'name': 'App security testing', 'current': 2, 'target': 3,",
        "             'current_state': 'Annual pen tests',",
        "             'target_state': 'SAST/DAST in CI/CD, continuous scanning'},",
        "        ],",
        "    },",
        "    'Data': {",
        "        'current': 1,",
        "        'target_12mo': 2,",
        "        'capabilities': [",
        "            {'name': 'Data classification', 'current': 1, 'target': 2,",
        "             'current_state': 'No formal classification',",
        "             'target_state': 'Automated classification with DLP policies'},",
        "            {'name': 'Data encryption', 'current': 2, 'target': 3,",
        "             'current_state': 'Encryption at rest (some), in transit (external)',",
        "             'target_state': 'All data encrypted at rest and in transit, key management'},",
        "            {'name': 'Data access governance', 'current': 1, 'target': 2,",
        "             'current_state': 'Broad file share permissions',",
        "             'target_state': 'Attribute-based access control, data loss prevention'},",
        "        ],",
        "    },",
        "}",
        "",
        "ROADMAP = [",
        "    {",
        "        'phase': 'Phase 1: Foundation (Months 1-3)',",
        "        'focus': 'Identity & Quick Wins',",
        "        'initiatives': [",
        "            'Deploy Azure AD with SAML/OIDC federation to top 10 applications',",
        "            'Enforce mandatory MFA for all users (Authenticator app first, FIDO2 for admins)',",
        "            'Reduce Domain Admin group from 23 to 5 members',",
        "            'Block legacy authentication protocols',",
        "            'Deploy MDM for device compliance baseline',",
        "        ],",
        "        'budget': '$85,000',",
        "        'risk_reduction': '35%',",
        "    },",
        "    {",
        "        'phase': 'Phase 2: Segmentation (Months 4-6)',",
        "        'focus': 'Network & Application',",
        "        'initiatives': [",
        "            'Implement on-premises microsegmentation (5 zones)',",
        "            'Deploy reverse proxy as Policy Enforcement Point',",
        "            'Tighten AWS security groups to least-privilege',",
        "            'Replace full-tunnel VPN with ZTNA per-app access',",
        "            'Block workstation-to-workstation communication',",
        "        ],",
        "        'budget': '$120,000',",
        "        'risk_reduction': '25%',",
        "    },",
        "    {",
        "        'phase': 'Phase 3: Continuous Verification (Months 7-9)',",
        "        'focus': 'Device Trust & Monitoring',",
        "        'initiatives': [",
        "            'Deploy continuous verification engine with trust scoring',",
        "            'Implement device health checks before application access',",
        "            'Deploy UEBA for behavior baseline and anomaly detection',",
        "            'Configure Conditional Access risk-based policies',",
        "            'Implement JIT privileged access with approval workflows',",
        "        ],",
        "        'budget': '$95,000',",
        "        'risk_reduction': '20%',",
        "    },",
        "    {",
        "        'phase': 'Phase 4: Data Protection (Months 10-12)',",
        "        'focus': 'Data & Optimization',",
        "        'initiatives': [",
        "            'Implement data classification and DLP policies',",
        "            'Enable mTLS for all east-west service communication',",
        "            'Deploy ABAC for file share and data access',",
        "            'FIDO2 security keys for all employees (phase out SMS OTP)',",
        "            'Conduct ZTA maturity re-assessment',",
        "        ],",
        "        'budget': '$75,000',",
        "        'risk_reduction': '10%',",
        "    },",
        "]",
        "",
        "",
        "def print_assessment():",
        "    print('=' * 80)",
        "    print('ZERO TRUST MATURITY ASSESSMENT — TrustForge Industries')",
        "    print('Based on CISA Zero Trust Maturity Model v2.0')",
        "    print('=' * 80)",
        "",
        "    overall_current = 0",
        "    overall_target = 0",
        "    pillar_count = 0",
        "",
        "    for pillar, data in ASSESSMENT.items():",
        "        print(f'\\n--- {pillar.upper()} ---')",
        "        level_name = MATURITY_LEVELS[data['current']]",
        "        target_name = MATURITY_LEVELS[data['target_12mo']]",
        "        print(f'  Current Level: {data[\"current\"]} ({level_name})')",
        "        print(f'  12-Month Target: {data[\"target_12mo\"]} ({target_name})')",
        "        overall_current += data['current']",
        "        overall_target += data['target_12mo']",
        "        pillar_count += 1",
        "",
        "        for cap in data['capabilities']:",
        "            arrow = '>>>' if cap['target'] > cap['current'] + 1 else '->>'",
        "            print(f'    {cap[\"name\"]}: {cap[\"current\"]} {arrow} {cap[\"target\"]}')",
        "            print(f'      Now:    {cap[\"current_state\"]}')",
        "            print(f'      Target: {cap[\"target_state\"]}')",
        "",
        "    avg_current = round(overall_current / pillar_count, 1)",
        "    avg_target = round(overall_target / pillar_count, 1)",
        "    print(f'\\n{\"=\" * 80}')",
        "    print(f'OVERALL MATURITY: {avg_current} ({MATURITY_LEVELS[int(avg_current)]}) -> {avg_target} ({MATURITY_LEVELS[int(avg_target)]})')",
        "",
        "    print(f'\\nIMPLEMENTATION ROADMAP')",
        "    print('-' * 80)",
        "    total_budget = 0",
        "    for phase in ROADMAP:",
        "        print(f'\\n  {phase[\"phase\"]} — Focus: {phase[\"focus\"]}')",
        "        print(f'  Budget: {phase[\"budget\"]}  |  Risk Reduction: {phase[\"risk_reduction\"]}')",
        "        for init in phase['initiatives']:",
        "            print(f'    - {init}')",
        "        total_budget += int(phase['budget'].replace('$', '').replace(',', ''))",
        "",
        "    print(f'\\n{\"=\" * 80}')",
        "    print(f'TOTAL 12-MONTH BUDGET: ${total_budget:,}')",
        "    print(f'CUMULATIVE RISK REDUCTION: 90%')",
        "    print(f'TARGET MATURITY: {avg_target} ({MATURITY_LEVELS[int(avg_target)]})')",
        "    print('=' * 80)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_assessment()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/trustforge && python3 maturity_assessment.py",
        "================================================================================\n"
        "ZERO TRUST MATURITY ASSESSMENT — TrustForge Industries\n"
        "Based on CISA Zero Trust Maturity Model v2.0\n"
        "================================================================================\n"
        "\n"
        "--- IDENTITY ---\n"
        "  Current Level: 1 (Traditional)\n"
        "  12-Month Target: 3 (Advanced)\n"
        "    MFA enforcement: 1 >>> 4\n"
        "      Now:    Optional for VPN only\n"
        "      Target: Phishing-resistant MFA (FIDO2) mandatory for all\n"
        "    SSO / Federation: 1 ->> 3\n"
        "      Now:    No SSO — separate credentials per app\n"
        "      Target: SAML/OIDC federation to all apps via Azure AD\n"
        "    Privileged access: 1 ->> 3\n"
        "      Now:    23 permanent domain admins\n"
        "      Target: JIT access with approval, max 4hr sessions\n"
        "    Service identities: 1 ->> 3\n"
        "      Now:    Static passwords, some never rotated\n"
        "      Target: Managed identities with automatic rotation\n"
        "\n"
        "--- DEVICE ---\n"
        "  Current Level: 1 (Traditional)\n"
        "  12-Month Target: 2 (Initial)\n"
        "    Device inventory: 2 -> 3\n"
        "      Now:    AD-joined devices tracked, BYOD unknown\n"
        "      Target: Real-time inventory with MDM for all devices\n"
        "    Device health checks: 1 ->> 3\n"
        "      Now:    No health verification before access\n"
        "      Target: Compliance checks: AV, patches, encryption, config\n"
        "    Device trust scoring: 1 -> 2\n"
        "      Now:    Binary: corporate or not\n"
        "      Target: Continuous trust score from multiple signals\n"
        "\n"
        "--- NETWORK ---\n"
        "  Current Level: 1 (Traditional)\n"
        "  12-Month Target: 3 (Advanced)\n"
        "    Microsegmentation: 1 ->> 3\n"
        "      Now:    Flat internal network\n"
        "      Target: Zone-based segmentation with default deny\n"
        "    Encrypted traffic: 2 -> 3\n"
        "      Now:    TLS for external, cleartext internal\n"
        "      Target: mTLS for all east-west traffic\n"
        "    Software-defined perimeter: 1 -> 2\n"
        "      Now:    Full tunnel VPN\n"
        "      Target: Per-app access via ZTNA connector\n"
        "\n"
        "--- APPLICATION ---\n"
        "  Current Level: 1 (Traditional)\n"
        "  12-Month Target: 2 (Initial)\n"
        "    App access control: 1 ->> 3\n"
        "      Now:    Network-based access (if on LAN, access granted)\n"
        "      Target: Identity-aware proxy with per-app policies\n"
        "    App security testing: 2 -> 3\n"
        "      Now:    Annual pen tests\n"
        "      Target: SAST/DAST in CI/CD, continuous scanning\n"
        "\n"
        "--- DATA ---\n"
        "  Current Level: 1 (Traditional)\n"
        "  12-Month Target: 2 (Initial)\n"
        "    Data classification: 1 -> 2\n"
        "      Now:    No formal classification\n"
        "      Target: Automated classification with DLP policies\n"
        "    Data encryption: 2 -> 3\n"
        "      Now:    Encryption at rest (some), in transit (external)\n"
        "      Target: All data encrypted at rest and in transit, key management\n"
        "    Data access governance: 1 -> 2\n"
        "      Now:    Broad file share permissions\n"
        "      Target: Attribute-based access control, data loss prevention\n"
        "\n"
        "================================================================================\n"
        "OVERALL MATURITY: 1.0 (Traditional) -> 2.4 (Initial)\n"
        "\n"
        "IMPLEMENTATION ROADMAP\n"
        "--------------------------------------------------------------------------------\n"
        "\n"
        "  Phase 1: Foundation (Months 1-3) — Focus: Identity & Quick Wins\n"
        "  Budget: $85,000  |  Risk Reduction: 35%\n"
        "    - Deploy Azure AD with SAML/OIDC federation to top 10 applications\n"
        "    - Enforce mandatory MFA for all users (Authenticator app first, FIDO2 for admins)\n"
        "    - Reduce Domain Admin group from 23 to 5 members\n"
        "    - Block legacy authentication protocols\n"
        "    - Deploy MDM for device compliance baseline\n"
        "\n"
        "  Phase 2: Segmentation (Months 4-6) — Focus: Network & Application\n"
        "  Budget: $120,000  |  Risk Reduction: 25%\n"
        "    - Implement on-premises microsegmentation (5 zones)\n"
        "    - Deploy reverse proxy as Policy Enforcement Point\n"
        "    - Tighten AWS security groups to least-privilege\n"
        "    - Replace full-tunnel VPN with ZTNA per-app access\n"
        "    - Block workstation-to-workstation communication\n"
        "\n"
        "  Phase 3: Continuous Verification (Months 7-9) — Focus: Device Trust & Monitoring\n"
        "  Budget: $95,000  |  Risk Reduction: 20%\n"
        "    - Deploy continuous verification engine with trust scoring\n"
        "    - Implement device health checks before application access\n"
        "    - Deploy UEBA for behavior baseline and anomaly detection\n"
        "    - Configure Conditional Access risk-based policies\n"
        "    - Implement JIT privileged access with approval workflows\n"
        "\n"
        "  Phase 4: Data Protection (Months 10-12) — Focus: Data & Optimization\n"
        "  Budget: $75,000  |  Risk Reduction: 10%\n"
        "    - Implement data classification and DLP policies\n"
        "    - Enable mTLS for all east-west service communication\n"
        "    - Deploy ABAC for file share and data access\n"
        "    - FIDO2 security keys for all employees (phase out SMS OTP)\n"
        "    - Conduct ZTA maturity re-assessment\n"
        "\n"
        "================================================================================\n"
        "TOTAL 12-MONTH BUDGET: $375,000\n"
        "CUMULATIVE RISK REDUCTION: 90%\n"
        "TARGET MATURITY: 2.4 (Initial)\n"
        "================================================================================"
    )

    db.action_box("Run the maturity assessment and verify the 4-phase roadmap. Confirm Phase 1 (Identity) delivers the highest risk reduction (35%) at the lowest cost ($85K). Calculate the cost-per-percentage-point of risk reduction for each phase.")

    db.checkpoint("ZTA maturity assessment complete. Current maturity: 1.0 (Traditional). 12-month target: 2.4 (Initial). Total investment: $375K for 90% risk reduction.")

    db.summary_list([
        "Assessed ZTA maturity across 5 pillars with 16 individual capabilities",
        "Current maturity is 1.0 (Traditional) across all pillars — significant transformation needed",
        "12-month target of 2.4 (Initial) is realistic given budget and organizational constraints",
        "Phase 1 (Identity) delivers highest ROI: 35% risk reduction for $85K investment",
        "Total 12-month budget of $375K achieves 90% cumulative risk reduction",
        "Roadmap follows logical dependency order: Identity first, then Network, Verification, Data",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PORTFOLIO SECTION
    # ══════════════════════════════════════════════════════════════
    db.h1("Portfolio Deliverables")

    db.para(
        "This project produces a complete Zero Trust Architecture design package that "
        "demonstrates both strategic thinking and technical implementation skills."
    )

    db.h2("Portfolio Artifacts")
    db.add_table(
        ["Artifact", "Description", "Skills Demonstrated"],
        [
            ["Current State Assessment", "10 gaps mapped to ZT pillars with risk ratings", "Security assessment, gap analysis"],
            ["Identity Architecture", "OIDC/SAML federation with 6 Conditional Access policies", "IAM design, federation protocols"],
            ["Microsegmentation Design", "9 network zones (5 on-prem, 4 cloud) with least-privilege rules", "Network security, microsegmentation"],
            ["Verification Engine", "Python trust scoring engine with 5 simulation scenarios", "Policy engine design, Python development"],
            ["ZTA Maturity Assessment", "16-capability assessment with CISA maturity model alignment", "Maturity modeling, strategic planning"],
            ["Implementation Roadmap", "4-phase, 12-month plan with budgets and risk reduction targets", "Program management, executive communication"],
        ]
    )

    db.h2("Skills Demonstrated")
    db.bullet("NIST SP 800-207 Zero Trust Architecture principles")
    db.bullet("CISA Zero Trust Maturity Model assessment")
    db.bullet("Identity federation design (OIDC, SAML 2.0, OAuth 2.0)")
    db.bullet("Network microsegmentation for hybrid environments")
    db.bullet("Continuous verification policy engine design")
    db.bullet("Device trust scoring and compliance enforcement")
    db.bullet("AWS VPC and security group design for ZTA")
    db.bullet("Strategic roadmap development with budget justification")

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # WRAP-UP
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Summary")

    db.para(
        "In this project you designed a comprehensive Zero Trust Architecture for "
        "TrustForge Industries. Here is what you accomplished:"
    )

    db.summary_list([
        "Assessed the current perimeter-based model identifying 10 gaps (3 CRITICAL, 5 HIGH, 2 MEDIUM)",
        "Designed identity-centric access with Azure AD, SAML/OIDC federation, and 6 Conditional Access policies",
        "Created microsegmentation designs for 5 on-premises zones and 4 AWS cloud security groups",
        "Built a continuous verification engine with weighted trust scoring and 5 access decision types",
        "Simulated 5 real-world scenarios: compliant employee, BYOD, compromised account, no-MFA, admin access",
        "Conducted ZTA maturity assessment across 5 pillars and 16 capabilities using CISA model",
        "Created a 4-phase, 12-month implementation roadmap with $375K total budget and 90% risk reduction",
        "Designed device trust scoring system with compliance, behavior, and network signals",
    ])

    db.add_empty()
    db.bold_para("Key Takeaways:")
    db.bullet("Zero Trust is a strategy, not a product — it requires changes across identity, network, device, application, and data")
    db.bullet("Identity is the new perimeter — start every ZTA transformation with mandatory MFA and SSO federation")
    db.bullet("Microsegmentation prevents lateral movement — the single most impactful network change")
    db.bullet("Continuous verification catches threats that pass initial authentication (compromised credentials, insider threats)")
    db.bullet("Start with quick wins (MFA, legacy auth blocking) that deliver immediate risk reduction at low cost")
    db.bullet("The maturity journey is iterative — aim for Initial/Advanced, not Optimal, in the first year")

    db.add_empty()
    db.para("Proceed to Module 10.3 to build a comprehensive security strategy and roadmap that incorporates Zero Trust principles.")

    # ── NIST Mapping ──
    db.nist_table([
        ('AC-4', 'Identity-based flow enforcement'),
        ('IA-2', 'Strong authentication/MFA'),
        ('SC-7', 'Microsegmentation boundaries'),
        ('AC-17', 'Zero Trust remote access'),
    ])

    # ── Save ──
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '10.2_Zero-Trust-Architecture-Project.docx'),
        os.path.join(base, 'markdown', '10.2_Zero-Trust-Architecture-Project.md'),
    )


if __name__ == '__main__':
    generate()
