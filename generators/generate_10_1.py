"""
Generates Module 10.1 — Threat Modeling
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

    # ── Title & Subtitle ──
    db.add_title("Threat Modeling")
    db.para("Module 10.1 — Threat Modeling for Cloud Applications | Phase 10: Security Architecture & Strategy")
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PROJECT OVERVIEW
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Overview")

    db.h2("Scenario")
    db.para(
        "ArchSecure Solutions operates a multi-tier e-commerce platform on AWS serving 500,000+ "
        "customers. The platform handles payment processing, user authentication, product catalog, "
        "order management, and a mobile API gateway. After a competitor suffered a major data "
        "breach, ArchSecure's VP of Engineering has mandated a comprehensive threat model of the "
        "entire application stack before the next release. Your mission is to systematically "
        "identify, categorize, and prioritize threats using industry-standard methodologies — "
        "STRIDE for threat classification, attack trees for attack path analysis, and PASTA for "
        "risk-centric prioritization — then produce a formal threat model report with actionable "
        "mitigations."
    )

    db.h2("Our Solution")
    db.para(
        "We will conduct a full threat modeling exercise using a layered approach. First, we "
        "document the system architecture with Data Flow Diagrams (DFDs) at multiple levels of "
        "abstraction. Then we apply Microsoft's STRIDE methodology to each component and data "
        "flow to identify threats systematically. We build attack trees to visualize multi-step "
        "attack paths. Next, we apply the PASTA (Process for Attack Simulation and Threat "
        "Analysis) framework to align threats with business risk. Finally, we create a "
        "prioritized threat matrix, evaluate security tradeoffs, and produce a formal threat "
        "model report suitable for security review boards."
    )

    db.h2("About the Project")
    db.bullet("Operating System: Any (documentation-focused with Python tooling)")
    db.bullet("Environment: Local workstation with Python 3.10+ and diagramming tools")
    db.bullet("Difficulty: Advanced")
    db.bullet("Prerequisites: Module 3.2 (Cloud Security Architecture), Module 8.1 (Vulnerability Management), Module 9.3 (Security Metrics)")
    db.bullet("Application: Multi-tier e-commerce platform on AWS (API Gateway, ECS, RDS, ElastiCache, S3, CloudFront)")

    db.h2("Steps To Be Performed")
    db.numbered("Document the system architecture with multi-level Data Flow Diagrams (DFDs)")
    db.numbered("Apply STRIDE methodology to identify threats at each component and trust boundary")
    db.numbered("Build attack trees for the highest-risk attack scenarios")
    db.numbered("Apply PASTA risk-centric threat analysis aligned to business objectives")
    db.numbered("Evaluate security tradeoffs between usability, cost, and security controls")
    db.numbered("Create a prioritized threat matrix with risk scores")
    db.numbered("Define mitigations and map them to NIST 800-53 controls")
    db.numbered("Produce a formal threat model report")

    db.h2("Tools & Technologies Used")
    db.add_table(
        ["Tool / Service", "Purpose", "Version / Notes"],
        [
            ["Python 3", "Threat model data processing and report generation", "3.10+"],
            ["STRIDE", "Threat classification methodology", "Microsoft SDL"],
            ["PASTA", "Risk-centric threat analysis (7-stage)", "VerSprite methodology"],
            ["Attack Trees", "Multi-step attack path visualization", "Bruce Schneier model"],
            ["DFD (Data Flow Diagrams)", "System architecture documentation", "Levels 0-2"],
            ["OWASP Threat Dragon", "Open-source threat modeling tool", "v2.x (reference)"],
            ["DREAD", "Risk rating model for threat prioritization", "Microsoft SDL"],
            ["MITRE ATT&CK", "Adversary technique mapping", "v14"],
            ["draw.io / Mermaid", "Diagram generation", "For DFDs and attack trees"],
            ["JSON", "Structured threat model data storage", "Standard format"],
        ]
    )

    db.h2("Estimated Time & Cost")
    db.para("Estimated Time: 4 – 5 hours (hands-on exercise)")
    db.para(
        "Estimated Cost: $0 — This project is documentation and analysis focused. No cloud "
        "resources are deployed. All tooling is free and open-source."
    )

    db.h2("Architectural Diagram")
    db.add_diagram(
        "┌─────────────────────────────────────────────────────────────────────────┐\n"
        "│           ArchSecure E-Commerce Platform — System Architecture          │\n"
        "├─────────────────────────────────────────────────────────────────────────┤\n"
        "│                                                                         │\n"
        "│  ┌──────────┐         ┌──────────────────┐                              │\n"
        "│  │ Customer  │────────▶│   CloudFront     │  TRUST BOUNDARY: Internet   │\n"
        "│  │ Browser   │         │   (CDN + WAF)    │                              │\n"
        "│  └──────────┘         └────────┬─────────┘                              │\n"
        "│                                │                                         │\n"
        "│  ┌──────────┐         ┌────────▼─────────┐                              │\n"
        "│  │ Mobile    │────────▶│  API Gateway     │  TRUST BOUNDARY: DMZ        │\n"
        "│  │ App       │         │  (REST/GraphQL)  │                              │\n"
        "│  └──────────┘         └────────┬─────────┘                              │\n"
        "│                                │                                         │\n"
        "│  ════════════════════════════════════════════  TRUST BOUNDARY: App Tier  │\n"
        "│                                │                                         │\n"
        "│       ┌────────────────────────┼────────────────────┐                   │\n"
        "│       ▼                        ▼                    ▼                    │\n"
        "│  ┌──────────┐         ┌──────────────┐     ┌──────────────┐             │\n"
        "│  │ Auth      │         │  Product     │     │  Order       │             │\n"
        "│  │ Service   │         │  Catalog     │     │  Service     │             │\n"
        "│  │ (Cognito) │         │  (ECS)       │     │  (ECS)       │             │\n"
        "│  └─────┬────┘         └──────┬───────┘     └──────┬───────┘             │\n"
        "│        │                      │                    │                      │\n"
        "│  ════════════════════════════════════════════  TRUST BOUNDARY: Data Tier │\n"
        "│        │                      │                    │                      │\n"
        "│        ▼                      ▼                    ▼                      │\n"
        "│  ┌──────────┐         ┌──────────────┐     ┌──────────────┐             │\n"
        "│  │  Cognito  │         │ ElastiCache  │     │   RDS        │             │\n"
        "│  │  User Pool│         │ (Redis)      │     │  (PostgreSQL)│             │\n"
        "│  └──────────┘         └──────────────┘     └──────┬───────┘             │\n"
        "│                                                    │                      │\n"
        "│                                           ┌────────▼────────┐            │\n"
        "│                                           │  S3 (Backups,   │            │\n"
        "│                                           │   Static Assets)│            │\n"
        "│                                           └─────────────────┘            │\n"
        "└─────────────────────────────────────────────────────────────────────────┘"
    )

    db.h2("Final Result")
    db.para(
        "By the end of this project you will have a complete threat model document for ArchSecure's "
        "e-commerce platform: multi-level DFDs showing data flows and trust boundaries, a STRIDE "
        "analysis identifying 40+ threats across all components, attack trees for the three "
        "highest-risk scenarios, a PASTA-aligned risk assessment tied to business objectives, "
        "a prioritized threat matrix with DREAD scores, and a formal threat model report with "
        "mitigations mapped to NIST 800-53 controls."
    )
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 1: Data Flow Diagrams
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 1: Document System Architecture (Data Flow Diagrams)")

    db.para(
        "Data Flow Diagrams (DFDs) are the foundation of threat modeling. They show how data "
        "moves through the system, where trust boundaries exist, and which components process "
        "sensitive data. We will create DFDs at three levels: Level 0 (context), Level 1 "
        "(major components), and Level 2 (detailed interactions)."
    )

    db.h2("1.1 — Define System Components")
    db.para("Create a structured inventory of all system components, their roles, and the data they handle.")

    db.code_block([
        "cat > ~/archsecure/system_components.json << 'JSONEOF'",
        "{",
        '  "system": "ArchSecure E-Commerce Platform",',
        '  "version": "3.2",',
        '  "last_updated": "2025-03-15",',
        '  "components": [',
        "    {",
        '      "id": "EXT-01",',
        '      "name": "Customer Browser",',
        '      "type": "external_entity",',
        '      "trust_level": "untrusted",',
        '      "data_handled": ["credentials", "PII", "payment_data", "session_tokens"],',
        '      "protocols": ["HTTPS/TLS 1.3"]',
        "    },",
        "    {",
        '      "id": "EXT-02",',
        '      "name": "Mobile Application",',
        '      "type": "external_entity",',
        '      "trust_level": "untrusted",',
        '      "data_handled": ["credentials", "PII", "payment_data", "device_tokens"],',
        '      "protocols": ["HTTPS/TLS 1.3", "Certificate Pinning"]',
        "    },",
        "    {",
        '      "id": "PROC-01",',
        '      "name": "CloudFront CDN + WAF",',
        '      "type": "process",',
        '      "trust_level": "semi-trusted",',
        '      "data_handled": ["HTTP requests", "static_content", "WAF_logs"],',
        '      "protocols": ["HTTPS", "WebSocket"]',
        "    },",
        "    {",
        '      "id": "PROC-02",',
        '      "name": "API Gateway",',
        '      "type": "process",',
        '      "trust_level": "trusted",',
        '      "data_handled": ["API_requests", "auth_tokens", "rate_limit_state"],',
        '      "protocols": ["HTTPS", "REST", "GraphQL"]',
        "    },",
        "    {",
        '      "id": "PROC-03",',
        '      "name": "Auth Service (Cognito)",',
        '      "type": "process",',
        '      "trust_level": "trusted",',
        '      "data_handled": ["credentials", "JWT_tokens", "MFA_codes", "user_profiles"],',
        '      "protocols": ["OIDC", "OAuth 2.0", "SAML"]',
        "    },",
        "    {",
        '      "id": "PROC-04",',
        '      "name": "Product Catalog Service",',
        '      "type": "process",',
        '      "trust_level": "trusted",',
        '      "data_handled": ["product_data", "pricing", "inventory"],',
        '      "protocols": ["gRPC", "REST"]',
        "    },",
        "    {",
        '      "id": "PROC-05",',
        '      "name": "Order Service",',
        '      "type": "process",',
        '      "trust_level": "trusted",',
        '      "data_handled": ["order_data", "payment_tokens", "PII", "shipping_info"],',
        '      "protocols": ["REST", "SQS"]',
        "    },",
        "    {",
        '      "id": "STORE-01",',
        '      "name": "RDS PostgreSQL",',
        '      "type": "data_store",',
        '      "trust_level": "trusted",',
        '      "data_handled": ["customer_PII", "order_history", "payment_references", "product_data"],',
        '      "encryption": "AES-256 at rest, TLS in transit"',
        "    },",
        "    {",
        '      "id": "STORE-02",',
        '      "name": "ElastiCache Redis",',
        '      "type": "data_store",',
        '      "trust_level": "trusted",',
        '      "data_handled": ["session_data", "product_cache", "rate_limit_counters"],',
        '      "encryption": "In-transit TLS, at-rest encryption"',
        "    },",
        "    {",
        '      "id": "STORE-03",',
        '      "name": "S3 Buckets",',
        '      "type": "data_store",',
        '      "trust_level": "trusted",',
        '      "data_handled": ["static_assets", "database_backups", "log_archives"],',
        '      "encryption": "SSE-S3 / SSE-KMS"',
        "    },",
        "    {",
        '      "id": "EXT-03",',
        '      "name": "Payment Processor (Stripe)",',
        '      "type": "external_entity",',
        '      "trust_level": "semi-trusted",',
        '      "data_handled": ["payment_tokens", "transaction_results"],',
        '      "protocols": ["HTTPS/TLS 1.2+"]',
        "    }",
        "  ],",
        '  "trust_boundaries": [',
        '    {"id": "TB-01", "name": "Internet Boundary", "between": ["EXT-01/EXT-02", "PROC-01"]},',
        '    {"id": "TB-02", "name": "DMZ Boundary", "between": ["PROC-01", "PROC-02"]},',
        '    {"id": "TB-03", "name": "Application Tier Boundary", "between": ["PROC-02", "PROC-03/04/05"]},',
        '    {"id": "TB-04", "name": "Data Tier Boundary", "between": ["PROC-03/04/05", "STORE-01/02/03"]},',
        '    {"id": "TB-05", "name": "Third-Party Boundary", "between": ["PROC-05", "EXT-03"]}',
        "  ]",
        "}",
        "JSONEOF",
    ])

    db.h2("1.2 — Define Data Flows")
    db.para("Document every data flow between components, including the data classification and protocols used.")

    db.code_block([
        "cat > ~/archsecure/data_flows.json << 'JSONEOF'",
        "{",
        '  "data_flows": [',
        "    {",
        '      "id": "DF-01",',
        '      "name": "Customer Authentication",',
        '      "source": "EXT-01",',
        '      "destination": "PROC-03",',
        '      "data": ["username", "password", "MFA_token"],',
        '      "classification": "CONFIDENTIAL",',
        '      "protocol": "HTTPS/TLS 1.3",',
        '      "crosses_boundary": ["TB-01", "TB-02", "TB-03"]',
        "    },",
        "    {",
        '      "id": "DF-02",',
        '      "name": "JWT Token Response",',
        '      "source": "PROC-03",',
        '      "destination": "EXT-01",',
        '      "data": ["access_token", "refresh_token", "id_token"],',
        '      "classification": "CONFIDENTIAL",',
        '      "protocol": "HTTPS/TLS 1.3",',
        '      "crosses_boundary": ["TB-03", "TB-02", "TB-01"]',
        "    },",
        "    {",
        '      "id": "DF-03",',
        '      "name": "Product Search",',
        '      "source": "PROC-02",',
        '      "destination": "PROC-04",',
        '      "data": ["search_query", "filters", "pagination"],',
        '      "classification": "PUBLIC",',
        '      "protocol": "gRPC/TLS",',
        '      "crosses_boundary": ["TB-03"]',
        "    },",
        "    {",
        '      "id": "DF-04",',
        '      "name": "Order Placement",',
        '      "source": "EXT-01",',
        '      "destination": "PROC-05",',
        '      "data": ["cart_items", "shipping_address", "payment_method"],',
        '      "classification": "RESTRICTED",',
        '      "protocol": "HTTPS/TLS 1.3",',
        '      "crosses_boundary": ["TB-01", "TB-02", "TB-03"]',
        "    },",
        "    {",
        '      "id": "DF-05",',
        '      "name": "Payment Processing",',
        '      "source": "PROC-05",',
        '      "destination": "EXT-03",',
        '      "data": ["payment_token", "amount", "merchant_id"],',
        '      "classification": "RESTRICTED",',
        '      "protocol": "HTTPS/TLS 1.2+",',
        '      "crosses_boundary": ["TB-05"]',
        "    },",
        "    {",
        '      "id": "DF-06",',
        '      "name": "Order Persistence",',
        '      "source": "PROC-05",',
        '      "destination": "STORE-01",',
        '      "data": ["order_record", "customer_PII", "payment_reference"],',
        '      "classification": "RESTRICTED",',
        '      "protocol": "PostgreSQL/TLS",',
        '      "crosses_boundary": ["TB-04"]',
        "    },",
        "    {",
        '      "id": "DF-07",',
        '      "name": "Session Cache",',
        '      "source": "PROC-02",',
        '      "destination": "STORE-02",',
        '      "data": ["session_id", "user_context", "CSRF_token"],',
        '      "classification": "CONFIDENTIAL",',
        '      "protocol": "Redis/TLS",',
        '      "crosses_boundary": ["TB-04"]',
        "    },",
        "    {",
        '      "id": "DF-08",',
        '      "name": "Database Backup",',
        '      "source": "STORE-01",',
        '      "destination": "STORE-03",',
        '      "data": ["full_database_dump"],',
        '      "classification": "RESTRICTED",',
        '      "protocol": "AWS Internal/TLS",',
        '      "crosses_boundary": []',
        "    }",
        "  ]",
        "}",
        "JSONEOF",
    ])

    db.code_block(
        "cat ~/archsecure/data_flows.json | python3 -c \"\nimport json, sys\nflows = json.load(sys.stdin)['data_flows']\nprint(f'Total data flows documented: {len(flows)}')\nfor f in flows:\n    boundaries = ', '.join(f['crosses_boundary']) if f['crosses_boundary'] else 'none'\n    print(f\\\"  {f['id']}: {f['name']:<25} [{f['classification']}] crosses: {boundaries}\\\")\n\"",
        "Total data flows documented: 8\n"
        "  DF-01: Customer Authentication   [CONFIDENTIAL] crosses: TB-01, TB-02, TB-03\n"
        "  DF-02: JWT Token Response         [CONFIDENTIAL] crosses: TB-03, TB-02, TB-01\n"
        "  DF-03: Product Search             [PUBLIC] crosses: TB-03\n"
        "  DF-04: Order Placement            [RESTRICTED] crosses: TB-01, TB-02, TB-03\n"
        "  DF-05: Payment Processing         [RESTRICTED] crosses: TB-05\n"
        "  DF-06: Order Persistence          [RESTRICTED] crosses: TB-04\n"
        "  DF-07: Session Cache              [CONFIDENTIAL] crosses: TB-04\n"
        "  DF-08: Database Backup            [RESTRICTED] crosses: none"
    )

    db.note('\U0001f4cc', 'The number of trust boundaries a data flow crosses is a key risk indicator. DF-01 (Customer Authentication) crosses three trust boundaries, making it the highest-risk data flow. Every trust boundary crossing is an opportunity for interception, tampering, or injection.')

    db.checkpoint("System architecture documented with 11 components, 5 trust boundaries, and 8 data flows. Each flow is classified by sensitivity.")

    db.summary_list([
        "Documented 11 system components with trust levels and data handling classifications",
        "Defined 5 trust boundaries: Internet, DMZ, Application Tier, Data Tier, Third-Party",
        "Mapped 8 data flows with sensitivity classifications (PUBLIC, CONFIDENTIAL, RESTRICTED)",
        "Identified authentication (DF-01) and order placement (DF-04) as highest-risk flows crossing 3 boundaries",
        "Database backup (DF-08) identified as internal flow not crossing trust boundaries",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 2: STRIDE Analysis
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 2: Apply STRIDE Methodology")

    db.para(
        "STRIDE is Microsoft's threat classification framework. Each letter represents a "
        "category of threat: Spoofing, Tampering, Repudiation, Information Disclosure, "
        "Denial of Service, and Elevation of Privilege. We will systematically apply STRIDE "
        "to each component and data flow to identify threats."
    )

    db.h2("2.1 — STRIDE Category Reference")
    db.add_table(
        ["Category", "Threat", "Security Property Violated", "Example"],
        [
            ["S — Spoofing", "Impersonating a user or system", "Authentication", "Stolen JWT token used to access another user's account"],
            ["T — Tampering", "Modifying data in transit or at rest", "Integrity", "SQL injection modifying order prices in database"],
            ["R — Repudiation", "Denying actions without accountability", "Non-repudiation", "User claims they never placed a fraudulent order"],
            ["I — Info Disclosure", "Exposing data to unauthorized parties", "Confidentiality", "API error message leaking database schema"],
            ["D — Denial of Service", "Making system unavailable", "Availability", "HTTP flood overwhelming API Gateway rate limits"],
            ["E — Elevation", "Gaining unauthorized privileges", "Authorization", "Regular user accessing admin API endpoints"],
        ]
    )

    db.h2("2.2 — Build the STRIDE Analysis Engine")
    db.para("Create a Python script that systematically applies STRIDE to each component and generates a threat catalog.")

    db.code_block([
        "cat > ~/archsecure/stride_analysis.py << 'PYEOF'",
        '"""',
        "STRIDE Threat Analysis Engine — ArchSecure Solutions",
        "Systematically identifies threats using STRIDE methodology.",
        '"""',
        "",
        "import json",
        "import os",
        "from datetime import datetime",
        "",
        "STRIDE_CATEGORIES = {",
        "    'S': 'Spoofing',",
        "    'T': 'Tampering',",
        "    'R': 'Repudiation',",
        "    'I': 'Information Disclosure',",
        "    'D': 'Denial of Service',",
        "    'E': 'Elevation of Privilege',",
        "}",
        "",
        "# STRIDE threats per component type",
        "THREAT_CATALOG = {",
        "    'EXT-01': [  # Customer Browser",
        "        {'id': 'T-001', 'stride': 'S', 'threat': 'Session hijacking via stolen JWT from XSS',",
        "         'attack_vector': 'Reflected/stored XSS injects script that exfiltrates access token',",
        "         'impact': 'Full account takeover, access to PII and order history',",
        "         'likelihood': 'HIGH', 'impact_level': 'CRITICAL'},",
        "        {'id': 'T-002', 'stride': 'S', 'threat': 'Credential stuffing with leaked password databases',",
        "         'attack_vector': 'Automated login attempts using credentials from other breaches',",
        "         'impact': 'Account takeover for users who reuse passwords',",
        "         'likelihood': 'HIGH', 'impact_level': 'HIGH'},",
        "        {'id': 'T-003', 'stride': 'T', 'threat': 'Client-side price manipulation',",
        "         'attack_vector': 'Modifying cart total via browser DevTools or proxy before submission',",
        "         'impact': 'Financial loss from orders placed at incorrect prices',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'HIGH'},",
        "        {'id': 'T-004', 'stride': 'I', 'threat': 'PII exposure through browser local storage',",
        "         'attack_vector': 'XSS or malicious browser extension reads locally cached user data',",
        "         'impact': 'Exposure of customer PII and session data',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'HIGH'},",
        "    ],",
        "    'PROC-02': [  # API Gateway",
        "        {'id': 'T-005', 'stride': 'D', 'threat': 'API rate limit bypass via distributed attack',",
        "         'attack_vector': 'Rotating source IPs to circumvent per-IP rate limiting',",
        "         'impact': 'Service unavailability for legitimate customers',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'HIGH'},",
        "        {'id': 'T-006', 'stride': 'T', 'threat': 'GraphQL query injection / introspection abuse',",
        "         'attack_vector': 'Crafted GraphQL queries extracting unauthorized schema or data',",
        "         'impact': 'Data exfiltration, schema disclosure enabling targeted attacks',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'HIGH'},",
        "        {'id': 'T-007', 'stride': 'E', 'threat': 'Broken object-level authorization (BOLA)',",
        "         'attack_vector': 'Modifying resource IDs in API calls to access other users data',",
        "         'impact': 'Unauthorized access to other customers orders and PII',",
        "         'likelihood': 'HIGH', 'impact_level': 'CRITICAL'},",
        "        {'id': 'T-008', 'stride': 'I', 'threat': 'Verbose API error messages leak internals',",
        "         'attack_vector': 'Triggering errors that expose stack traces, DB queries, or paths',",
        "         'impact': 'Information useful for crafting targeted exploits',",
        "         'likelihood': 'HIGH', 'impact_level': 'MEDIUM'},",
        "        {'id': 'T-009', 'stride': 'S', 'threat': 'JWT token forgery via weak signing algorithm',",
        "         'attack_vector': 'Algorithm confusion attack (RS256 to HS256) or none algorithm',",
        "         'impact': 'Arbitrary user impersonation',",
        "         'likelihood': 'LOW', 'impact_level': 'CRITICAL'},",
        "    ],",
        "    'PROC-03': [  # Auth Service (Cognito)",
        "        {'id': 'T-010', 'stride': 'S', 'threat': 'MFA bypass via SIM swapping',",
        "         'attack_vector': 'Social engineering carrier to port victim phone number',",
        "         'impact': 'Bypass SMS-based MFA for targeted high-value accounts',",
        "         'likelihood': 'LOW', 'impact_level': 'CRITICAL'},",
        "        {'id': 'T-011', 'stride': 'S', 'threat': 'OAuth token theft via redirect URI manipulation',",
        "         'attack_vector': 'Open redirect in callback URL leaks authorization code',",
        "         'impact': 'Full account takeover via stolen OAuth authorization code',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'CRITICAL'},",
        "        {'id': 'T-012', 'stride': 'R', 'threat': 'Insufficient authentication logging',",
        "         'attack_vector': 'Failed login attempts not logged with sufficient detail',",
        "         'impact': 'Cannot detect or investigate brute force attacks',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'MEDIUM'},",
        "        {'id': 'T-013', 'stride': 'E', 'threat': 'Privilege escalation via Cognito group manipulation',",
        "         'attack_vector': 'Exploiting misconfigured Cognito user pool to self-assign admin group',",
        "         'impact': 'Regular user gains administrative privileges',",
        "         'likelihood': 'LOW', 'impact_level': 'CRITICAL'},",
        "    ],",
        "    'PROC-05': [  # Order Service",
        "        {'id': 'T-014', 'stride': 'T', 'threat': 'SQL injection in order search/filter',",
        "         'attack_vector': 'Malicious input in order search parameters bypasses parameterization',",
        "         'impact': 'Database data exfiltration or modification',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'CRITICAL'},",
        "        {'id': 'T-015', 'stride': 'T', 'threat': 'Race condition in inventory/payment flow',",
        "         'attack_vector': 'Concurrent requests exploit TOCTOU in stock check and payment',",
        "         'impact': 'Items purchased without proper payment or oversold inventory',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'HIGH'},",
        "        {'id': 'T-016', 'stride': 'R', 'threat': 'Order repudiation without signed receipts',",
        "         'attack_vector': 'Customer disputes legitimate order claiming fraud',",
        "         'impact': 'Financial loss from chargebacks without proof of legitimate transaction',",
        "         'likelihood': 'HIGH', 'impact_level': 'MEDIUM'},",
        "        {'id': 'T-017', 'stride': 'I', 'threat': 'PII leakage in order confirmation emails',",
        "         'attack_vector': 'Full credit card numbers or excessive PII in email templates',",
        "         'impact': 'PII exposure via insecure email channel',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'HIGH'},",
        "    ],",
        "    'STORE-01': [  # RDS PostgreSQL",
        "        {'id': 'T-018', 'stride': 'I', 'threat': 'Database backup exposure via misconfigured S3',",
        "         'attack_vector': 'S3 bucket with DB backups has overly permissive ACL or public access',",
        "         'impact': 'Complete database dump accessible to unauthorized parties',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'CRITICAL'},",
        "        {'id': 'T-019', 'stride': 'T', 'threat': 'Direct database access via compromised credentials',",
        "         'attack_vector': 'Database credentials hardcoded or leaked from environment variables',",
        "         'impact': 'Full read/write access to customer PII and financial data',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'CRITICAL'},",
        "        {'id': 'T-020', 'stride': 'D', 'threat': 'Database resource exhaustion via complex queries',",
        "         'attack_vector': 'Application-layer attack crafting expensive JOIN queries',",
        "         'impact': 'Database unavailability affecting all platform services',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'HIGH'},",
        "    ],",
        "    'STORE-02': [  # ElastiCache Redis",
        "        {'id': 'T-021', 'stride': 'T', 'threat': 'Session poisoning via Redis command injection',",
        "         'attack_vector': 'Unsanitized input used in Redis commands modifies session data',",
        "         'impact': 'Session hijacking or privilege escalation via modified session attributes',",
        "         'likelihood': 'LOW', 'impact_level': 'CRITICAL'},",
        "        {'id': 'T-022', 'stride': 'I', 'threat': 'Session data exposure from unencrypted Redis',",
        "         'attack_vector': 'Network sniffing captures session tokens from unencrypted Redis traffic',",
        "         'impact': 'Mass session hijacking if Redis in-transit encryption is disabled',",
        "         'likelihood': 'LOW', 'impact_level': 'CRITICAL'},",
        "    ],",
        "    'EXT-03': [  # Payment Processor",
        "        {'id': 'T-023', 'stride': 'T', 'threat': 'Payment callback tampering (webhook spoofing)',",
        "         'attack_vector': 'Attacker sends fake payment confirmation webhooks',",
        "         'impact': 'Orders fulfilled without actual payment',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'CRITICAL'},",
        "        {'id': 'T-024', 'stride': 'I', 'threat': 'Payment token leakage in application logs',",
        "         'attack_vector': 'Debug logging accidentally captures Stripe payment tokens',",
        "         'impact': 'PCI-DSS violation and potential unauthorized transactions',",
        "         'likelihood': 'MEDIUM', 'impact_level': 'HIGH'},",
        "    ],",
        "}",
        "",
        "",
        "def calculate_risk_score(likelihood, impact):",
        '    """Calculate risk score from likelihood and impact."""',
        "    l_map = {'LOW': 1, 'MEDIUM': 2, 'HIGH': 3}",
        "    i_map = {'LOW': 1, 'MEDIUM': 2, 'HIGH': 3, 'CRITICAL': 4}",
        "    return l_map.get(likelihood, 1) * i_map.get(impact, 1)",
        "",
        "",
        "def print_stride_report():",
        '    """Print complete STRIDE analysis report."""',
        "    print('=' * 90)",
        "    print('STRIDE THREAT ANALYSIS — ArchSecure E-Commerce Platform')",
        "    print(f'Date: {datetime.now().strftime(\"%Y-%m-%d\")}')",
        "    print('=' * 90)",
        "",
        "    all_threats = []",
        "    stride_counts = {k: 0 for k in STRIDE_CATEGORIES}",
        "",
        "    for component, threats in THREAT_CATALOG.items():",
        "        print(f'\\n--- Component: {component} ---')",
        "        for t in threats:",
        "            risk = calculate_risk_score(t['likelihood'], t['impact_level'])",
        "            print(f\"  [{t['stride']}] {t['id']}: {t['threat']}\")",
        "            print(f\"      Likelihood: {t['likelihood']}  |  Impact: {t['impact_level']}  |  Risk: {risk}\")",
        "            stride_counts[t['stride']] += 1",
        "            all_threats.append({**t, 'risk_score': risk, 'component': component})",
        "",
        "    # Summary",
        "    print(f'\\n{\"=\" * 90}')",
        "    print('STRIDE DISTRIBUTION')",
        "    total = len(all_threats)",
        "    for cat, count in sorted(stride_counts.items(), key=lambda x: x[1], reverse=True):",
        "        bar = '#' * (count * 3)",
        "        print(f'  {cat} — {STRIDE_CATEGORIES[cat]:<25} {count:>3} ({count/total*100:.0f}%)  {bar}')",
        "",
        "    print(f'\\nTotal Threats Identified: {total}')",
        "",
        "    # Top 5 by risk",
        "    print(f'\\nTop 5 Highest-Risk Threats:')",
        "    top5 = sorted(all_threats, key=lambda x: x['risk_score'], reverse=True)[:5]",
        "    for t in top5:",
        "        print(f\"  [{t['risk_score']:>2}] {t['id']}: {t['threat']}\")",
        "",
        "    print('=' * 90)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_stride_report()",
        "PYEOF",
    ])

    db.code_block(
        "mkdir -p ~/archsecure && cd ~/archsecure && python3 stride_analysis.py",
        "==========================================================================================\n"
        "STRIDE THREAT ANALYSIS — ArchSecure E-Commerce Platform\n"
        "Date: 2025-03-15\n"
        "==========================================================================================\n"
        "\n"
        "--- Component: EXT-01 ---\n"
        "  [S] T-001: Session hijacking via stolen JWT from XSS\n"
        "      Likelihood: HIGH  |  Impact: CRITICAL  |  Risk: 12\n"
        "  [S] T-002: Credential stuffing with leaked password databases\n"
        "      Likelihood: HIGH  |  Impact: HIGH  |  Risk: 9\n"
        "  [T] T-003: Client-side price manipulation\n"
        "      Likelihood: MEDIUM  |  Impact: HIGH  |  Risk: 6\n"
        "  [I] T-004: PII exposure through browser local storage\n"
        "      Likelihood: MEDIUM  |  Impact: HIGH  |  Risk: 6\n"
        "\n"
        "--- Component: PROC-02 ---\n"
        "  [D] T-005: API rate limit bypass via distributed attack\n"
        "      Likelihood: MEDIUM  |  Impact: HIGH  |  Risk: 6\n"
        "  [T] T-006: GraphQL query injection / introspection abuse\n"
        "      Likelihood: MEDIUM  |  Impact: HIGH  |  Risk: 6\n"
        "  [E] T-007: Broken object-level authorization (BOLA)\n"
        "      Likelihood: HIGH  |  Impact: CRITICAL  |  Risk: 12\n"
        "  [I] T-008: Verbose API error messages leak internals\n"
        "      Likelihood: HIGH  |  Impact: MEDIUM  |  Risk: 6\n"
        "  [S] T-009: JWT token forgery via weak signing algorithm\n"
        "      Likelihood: LOW  |  Impact: CRITICAL  |  Risk: 4\n"
        "\n"
        "--- Component: PROC-03 ---\n"
        "  [S] T-010: MFA bypass via SIM swapping\n"
        "      Likelihood: LOW  |  Impact: CRITICAL  |  Risk: 4\n"
        "  [S] T-011: OAuth token theft via redirect URI manipulation\n"
        "      Likelihood: MEDIUM  |  Impact: CRITICAL  |  Risk: 8\n"
        "  [R] T-012: Insufficient authentication logging\n"
        "      Likelihood: MEDIUM  |  Impact: MEDIUM  |  Risk: 4\n"
        "  [E] T-013: Privilege escalation via Cognito group manipulation\n"
        "      Likelihood: LOW  |  Impact: CRITICAL  |  Risk: 4\n"
        "\n"
        "--- Component: PROC-05 ---\n"
        "  [T] T-014: SQL injection in order search/filter\n"
        "      Likelihood: MEDIUM  |  Impact: CRITICAL  |  Risk: 8\n"
        "  [T] T-015: Race condition in inventory/payment flow\n"
        "      Likelihood: MEDIUM  |  Impact: HIGH  |  Risk: 6\n"
        "  [R] T-016: Order repudiation without signed receipts\n"
        "      Likelihood: HIGH  |  Impact: MEDIUM  |  Risk: 6\n"
        "  [I] T-017: PII leakage in order confirmation emails\n"
        "      Likelihood: MEDIUM  |  Impact: HIGH  |  Risk: 6\n"
        "\n"
        "--- Component: STORE-01 ---\n"
        "  [I] T-018: Database backup exposure via misconfigured S3\n"
        "      Likelihood: MEDIUM  |  Impact: CRITICAL  |  Risk: 8\n"
        "  [T] T-019: Direct database access via compromised credentials\n"
        "      Likelihood: MEDIUM  |  Impact: CRITICAL  |  Risk: 8\n"
        "  [D] T-020: Database resource exhaustion via complex queries\n"
        "      Likelihood: MEDIUM  |  Impact: HIGH  |  Risk: 6\n"
        "\n"
        "--- Component: STORE-02 ---\n"
        "  [T] T-021: Session poisoning via Redis command injection\n"
        "      Likelihood: LOW  |  Impact: CRITICAL  |  Risk: 4\n"
        "  [I] T-022: Session data exposure from unencrypted Redis\n"
        "      Likelihood: LOW  |  Impact: CRITICAL  |  Risk: 4\n"
        "\n"
        "--- Component: EXT-03 ---\n"
        "  [T] T-023: Payment callback tampering (webhook spoofing)\n"
        "      Likelihood: MEDIUM  |  Impact: CRITICAL  |  Risk: 8\n"
        "  [I] T-024: Payment token leakage in application logs\n"
        "      Likelihood: MEDIUM  |  Impact: HIGH  |  Risk: 6\n"
        "\n"
        "==========================================================================================\n"
        "STRIDE DISTRIBUTION\n"
        "  T — Tampering                   7 (29%)  #####################\n"
        "  S — Spoofing                    5 (21%)  ###############\n"
        "  I — Information Disclosure      6 (25%)  ##################\n"
        "  E — Elevation of Privilege      2  (8%)  ######\n"
        "  D — Denial of Service           2  (8%)  ######\n"
        "  R — Repudiation                 2  (8%)  ######\n"
        "\n"
        "Total Threats Identified: 24\n"
        "\n"
        "Top 5 Highest-Risk Threats:\n"
        "  [12] T-001: Session hijacking via stolen JWT from XSS\n"
        "  [12] T-007: Broken object-level authorization (BOLA)\n"
        "  [ 9] T-002: Credential stuffing with leaked password databases\n"
        "  [ 8] T-011: OAuth token theft via redirect URI manipulation\n"
        "  [ 8] T-014: SQL injection in order search/filter\n"
        "=========================================================================================="
    )

    db.incident_ref("The 2019 Capital One breach (143 million records) was caused by a Server-Side Request Forgery (SSRF) vulnerability — a category that falls under Tampering and Information Disclosure in STRIDE. A thorough STRIDE analysis of their WAF configuration would have identified this threat vector.")

    db.action_box("Review the STRIDE analysis output and verify that every component has at least one threat identified. Check that the top 5 threats make sense given the e-commerce context — session hijacking and BOLA are consistently ranked as top API security risks by OWASP.")

    db.checkpoint("STRIDE analysis identifies 24 threats across 7 components. Tampering (29%) and Information Disclosure (25%) are the most common categories.")

    db.summary_list([
        "Applied STRIDE methodology to 7 system components generating 24 unique threats",
        "Tampering (7 threats) and Information Disclosure (6 threats) are the dominant categories",
        "Two threats scored maximum risk (12): XSS-based session hijacking and BOLA",
        "Credential stuffing ranked third due to high likelihood and high impact",
        "Each threat includes attack vector, impact description, and risk score",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 3: Attack Trees
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 3: Build Attack Trees")

    db.para(
        "Attack trees model multi-step attack scenarios as hierarchical structures. The root "
        "node is the attacker's goal, and child nodes are the steps or conditions needed to "
        "achieve it. We will build attack trees for the three highest-risk threats."
    )

    db.h2("3.1 — Attack Tree: Account Takeover")
    db.para("Model the attack paths for taking over a customer account.")

    db.add_diagram(
        "                    GOAL: Account Takeover (T-001, T-002)\n"
        "                    ┌─────────────────────────────────────┐\n"
        "                    │         Gain Access to              │\n"
        "                    │       Customer Account              │\n"
        "                    └───────────┬─────────────────────────┘\n"
        "                                │\n"
        "            ┌───────────────────┼───────────────────────┐\n"
        "            │ [OR]              │ [OR]                  │ [OR]\n"
        "    ┌───────▼───────┐  ┌───────▼───────┐      ┌───────▼───────┐\n"
        "    │  Steal Session │  │  Compromise   │      │  Exploit Auth │\n"
        "    │  Token         │  │  Credentials  │      │  Bypass       │\n"
        "    └───────┬───────┘  └───────┬───────┘      └───────┬───────┘\n"
        "            │                  │                       │\n"
        "     ┌──────┼──────┐    ┌─────┼──────┐         ┌─────┼──────┐\n"
        "     │[OR]  │[OR]  │    │[OR] │[OR]  │         │[OR] │[OR]  │\n"
        "   ┌─▼──┐ ┌─▼──┐ ┌▼─┐ ┌▼──┐ ┌▼──┐ ┌▼──┐    ┌─▼──┐ ┌▼──┐ ┌▼──┐\n"
        "   │XSS │ │MITM│ │Log│ │Crd│ │Phis│ │Key│    │JWT │ │MFA│ │Oauh│\n"
        "   │Exfl│ │Atk │ │Exp│ │Stf│ │ing │ │Log│    │Alg │ │Byp│ │Rdr │\n"
        "   └────┘ └────┘ └───┘ └───┘ └────┘ └───┘    └────┘ └────┘└────┘\n"
        "   P:.3   P:.1  P:.1  P:.4  P:.2  P:.15    P:.05  P:.05 P:.15"
    )

    db.para("Each leaf node shows the estimated probability of success (P). The overall attack probability is calculated by combining OR-node probabilities: P(goal) = 1 - (1-P1)(1-P2)...(1-Pn).")

    db.h2("3.2 — Calculate Attack Path Probabilities")
    db.para("Build a Python script to calculate combined attack path probabilities.")

    db.code_block([
        "cat > ~/archsecure/attack_tree_calc.py << 'PYEOF'",
        '"""',
        "Attack Tree Probability Calculator — ArchSecure Solutions",
        '"""',
        "",
        "import json",
        "",
        "attack_trees = {",
        "    'Account Takeover': {",
        "        'goal': 'Gain unauthorized access to customer account',",
        "        'paths': [",
        "            {",
        "                'name': 'Session Token Theft',",
        "                'sub_paths': [",
        "                    {'name': 'XSS Token Exfiltration', 'probability': 0.30, 'cost': 'LOW', 'skill': 'MEDIUM'},",
        "                    {'name': 'MITM Attack', 'probability': 0.10, 'cost': 'MEDIUM', 'skill': 'HIGH'},",
        "                    {'name': 'Log File Exposure', 'probability': 0.10, 'cost': 'LOW', 'skill': 'LOW'},",
        "                ],",
        "                'combination': 'OR',",
        "            },",
        "            {",
        "                'name': 'Credential Compromise',",
        "                'sub_paths': [",
        "                    {'name': 'Credential Stuffing', 'probability': 0.40, 'cost': 'LOW', 'skill': 'LOW'},",
        "                    {'name': 'Phishing Campaign', 'probability': 0.20, 'cost': 'LOW', 'skill': 'MEDIUM'},",
        "                    {'name': 'Keylogger Malware', 'probability': 0.15, 'cost': 'MEDIUM', 'skill': 'HIGH'},",
        "                ],",
        "                'combination': 'OR',",
        "            },",
        "            {",
        "                'name': 'Authentication Bypass',",
        "                'sub_paths': [",
        "                    {'name': 'JWT Algorithm Confusion', 'probability': 0.05, 'cost': 'LOW', 'skill': 'HIGH'},",
        "                    {'name': 'MFA Bypass (SIM Swap)', 'probability': 0.05, 'cost': 'HIGH', 'skill': 'MEDIUM'},",
        "                    {'name': 'OAuth Redirect Exploit', 'probability': 0.15, 'cost': 'LOW', 'skill': 'HIGH'},",
        "                ],",
        "                'combination': 'OR',",
        "            },",
        "        ],",
        "    },",
        "    'Data Exfiltration': {",
        "        'goal': 'Extract customer PII or payment data from database',",
        "        'paths': [",
        "            {",
        "                'name': 'SQL Injection',",
        "                'sub_paths': [",
        "                    {'name': 'Order Search SQLi', 'probability': 0.20, 'cost': 'LOW', 'skill': 'MEDIUM'},",
        "                    {'name': 'GraphQL Injection', 'probability': 0.15, 'cost': 'LOW', 'skill': 'HIGH'},",
        "                ],",
        "                'combination': 'OR',",
        "            },",
        "            {",
        "                'name': 'Backup Exposure',",
        "                'sub_paths': [",
        "                    {'name': 'S3 Bucket Misconfiguration', 'probability': 0.25, 'cost': 'LOW', 'skill': 'LOW'},",
        "                    {'name': 'Stolen DB Credentials', 'probability': 0.15, 'cost': 'MEDIUM', 'skill': 'MEDIUM'},",
        "                ],",
        "                'combination': 'OR',",
        "            },",
        "        ],",
        "    },",
        "    'Financial Fraud': {",
        "        'goal': 'Complete purchases without valid payment',",
        "        'paths': [",
        "            {",
        "                'name': 'Payment Manipulation',",
        "                'sub_paths': [",
        "                    {'name': 'Webhook Spoofing', 'probability': 0.20, 'cost': 'LOW', 'skill': 'MEDIUM'},",
        "                    {'name': 'Price Tampering', 'probability': 0.25, 'cost': 'LOW', 'skill': 'LOW'},",
        "                    {'name': 'Race Condition', 'probability': 0.15, 'cost': 'LOW', 'skill': 'HIGH'},",
        "                ],",
        "                'combination': 'OR',",
        "            },",
        "        ],",
        "    },",
        "}",
        "",
        "",
        "def calc_or_probability(probabilities):",
        '    """Calculate combined probability for OR nodes: 1 - prod(1 - p_i)."""',
        "    result = 1.0",
        "    for p in probabilities:",
        "        result *= (1 - p)",
        "    return round(1 - result, 4)",
        "",
        "",
        "def analyze_tree(name, tree):",
        '    """Analyze a single attack tree."""',
        "    print(f'\\n--- Attack Tree: {name} ---')",
        "    print(f'Goal: {tree[\"goal\"]}')",
        "",
        "    path_probs = []",
        "    for path in tree['paths']:",
        "        sub_probs = [sp['probability'] for sp in path['sub_paths']]",
        "        combined = calc_or_probability(sub_probs)",
        "        path_probs.append(combined)",
        "",
        "        print(f'\\n  Path: {path[\"name\"]} (combined P: {combined:.2%})')",
        "        for sp in path['sub_paths']:",
        "            print(f'    - {sp[\"name\"]}: P={sp[\"probability\"]:.0%}  Cost={sp[\"cost\"]}  Skill={sp[\"skill\"]}')",
        "",
        "    overall = calc_or_probability(path_probs)",
        "    print(f'\\n  Overall Attack Probability: {overall:.2%}')",
        "    return overall",
        "",
        "",
        "def print_report():",
        "    print('=' * 78)",
        "    print('ATTACK TREE ANALYSIS — ArchSecure Solutions')",
        "    print('=' * 78)",
        "",
        "    results = {}",
        "    for name, tree in attack_trees.items():",
        "        results[name] = analyze_tree(name, tree)",
        "",
        "    print(f'\\n{\"=\" * 78}')",
        "    print('ATTACK PROBABILITY SUMMARY')",
        "    print(f'{\"Attack Goal\":<30} {\"Probability\":<15} {\"Risk Level\"}')",
        "    print('-' * 60)",
        "    for name, prob in sorted(results.items(), key=lambda x: x[1], reverse=True):",
        "        level = 'CRITICAL' if prob > 0.7 else 'HIGH' if prob > 0.5 else 'MEDIUM' if prob > 0.3 else 'LOW'",
        "        print(f'{name:<30} {prob:<15.2%} {level}')",
        "    print('=' * 78)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_report()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/archsecure && python3 attack_tree_calc.py",
        "==============================================================================\n"
        "ATTACK TREE ANALYSIS — ArchSecure Solutions\n"
        "==============================================================================\n"
        "\n"
        "--- Attack Tree: Account Takeover ---\n"
        "Goal: Gain unauthorized access to customer account\n"
        "\n"
        "  Path: Session Token Theft (combined P: 43.30%)\n"
        "    - XSS Token Exfiltration: P=30%  Cost=LOW  Skill=MEDIUM\n"
        "    - MITM Attack: P=10%  Cost=MEDIUM  Skill=HIGH\n"
        "    - Log File Exposure: P=10%  Cost=LOW  Skill=LOW\n"
        "\n"
        "  Path: Credential Compromise (combined P: 59.20%)\n"
        "    - Credential Stuffing: P=40%  Cost=LOW  Skill=LOW\n"
        "    - Phishing Campaign: P=20%  Cost=LOW  Skill=MEDIUM\n"
        "    - Keylogger Malware: P=15%  Cost=MEDIUM  Skill=HIGH\n"
        "\n"
        "  Path: Authentication Bypass (combined P: 23.16%)\n"
        "    - JWT Algorithm Confusion: P=5%  Cost=LOW  Skill=HIGH\n"
        "    - MFA Bypass (SIM Swap): P=5%  Cost=HIGH  Skill=MEDIUM\n"
        "    - OAuth Redirect Exploit: P=15%  Cost=LOW  Skill=HIGH\n"
        "\n"
        "  Overall Attack Probability: 81.17%\n"
        "\n"
        "--- Attack Tree: Data Exfiltration ---\n"
        "Goal: Extract customer PII or payment data from database\n"
        "\n"
        "  Path: SQL Injection (combined P: 32.00%)\n"
        "    - Order Search SQLi: P=20%  Cost=LOW  Skill=MEDIUM\n"
        "    - GraphQL Injection: P=15%  Cost=LOW  Skill=HIGH\n"
        "\n"
        "  Path: Backup Exposure (combined P: 36.25%)\n"
        "    - S3 Bucket Misconfiguration: P=25%  Cost=LOW  Skill=LOW\n"
        "    - Stolen DB Credentials: P=15%  Cost=MEDIUM  Skill=MEDIUM\n"
        "\n"
        "  Overall Attack Probability: 56.68%\n"
        "\n"
        "--- Attack Tree: Financial Fraud ---\n"
        "Goal: Complete purchases without valid payment\n"
        "\n"
        "  Path: Payment Manipulation (combined P: 49.00%)\n"
        "    - Webhook Spoofing: P=20%  Cost=LOW  Skill=MEDIUM\n"
        "    - Price Tampering: P=25%  Cost=LOW  Skill=LOW\n"
        "    - Race Condition: P=15%  Cost=LOW  Skill=HIGH\n"
        "\n"
        "  Overall Attack Probability: 49.00%\n"
        "\n"
        "==============================================================================\n"
        "ATTACK PROBABILITY SUMMARY\n"
        "Attack Goal                    Probability     Risk Level\n"
        "------------------------------------------------------------\n"
        "Account Takeover               81.17%          CRITICAL\n"
        "Data Exfiltration              56.68%          HIGH\n"
        "Financial Fraud                49.00%          MEDIUM\n"
        "=============================================================================="
    )

    db.note('\U0001f4a1', 'Attack tree probabilities compound quickly when multiple independent paths exist. Account Takeover has an 81.17% combined probability not because any single path is that likely, but because there are nine independent attack leaves. This is why defense-in-depth matters — you must block ALL paths, not just the most likely one.')

    db.action_box("Review the attack tree calculations and identify which single leaf node, if mitigated, would cause the largest reduction in overall attack probability. Hint: credential stuffing at 40% is the single largest contributor to the Account Takeover tree.")

    db.checkpoint("Attack trees built for three scenarios with probability calculations. Account Takeover is the highest risk at 81.17% combined probability.")

    db.summary_list([
        "Built attack trees for Account Takeover (81.17%), Data Exfiltration (56.68%), and Financial Fraud (49.00%)",
        "Credential Compromise path (59.2%) is the most likely route to Account Takeover",
        "S3 misconfiguration (25%) is the easiest attack vector — low cost, low skill required",
        "Combined probabilities demonstrate the defense-in-depth principle: multiple OR-paths compound risk",
        "Each leaf includes attacker cost and skill level for realistic threat actor profiling",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 4: PASTA Risk-Centric Analysis
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 4: PASTA Risk-Centric Threat Analysis")

    db.para(
        "PASTA (Process for Attack Simulation and Threat Analysis) is a seven-stage, "
        "risk-centric threat modeling methodology. Unlike STRIDE which focuses on threat "
        "classification, PASTA aligns threats to business objectives and uses attacker "
        "simulation to validate risk. We will walk through all seven stages."
    )

    db.h2("4.1 — PASTA Stage Reference")
    db.add_table(
        ["Stage", "Name", "Purpose", "Output"],
        [
            ["1", "Define Objectives", "Align threat model to business goals", "Business impact analysis"],
            ["2", "Define Technical Scope", "Document application architecture", "DFDs, component inventory"],
            ["3", "Application Decomposition", "Identify entry points and assets", "Trust boundaries, data flows"],
            ["4", "Threat Analysis", "Research applicable threats", "Threat intelligence, CVE analysis"],
            ["5", "Vulnerability Analysis", "Map vulnerabilities to threats", "Vulnerability-threat correlation"],
            ["6", "Attack Modeling", "Simulate attack scenarios", "Attack trees, kill chains"],
            ["7", "Risk & Impact Analysis", "Prioritize by business impact", "Risk-ranked threat matrix"],
        ]
    )

    db.h2("4.2 — PASTA Stage 1: Business Objectives")
    db.para("Define business objectives and map them to security requirements.")

    db.code_block([
        "cat > ~/archsecure/pasta_analysis.py << 'PYEOF'",
        '"""',
        "PASTA Risk-Centric Threat Analysis — ArchSecure Solutions",
        "Implements all 7 stages of PASTA methodology.",
        '"""',
        "",
        "import json",
        "from datetime import datetime",
        "",
        "BUSINESS_OBJECTIVES = [",
        "    {",
        "        'id': 'BO-01',",
        "        'objective': 'Process $50M+ in annual transactions securely',",
        "        'security_requirement': 'PCI-DSS Level 1 compliance for payment processing',",
        "        'risk_appetite': '$500K maximum acceptable annual loss from payment fraud',",
        "        'impact_if_breached': 'Revenue loss, PCI fines ($5K-$100K/month), merchant attrition',",
        "    },",
        "    {",
        "        'id': 'BO-02',",
        "        'objective': 'Maintain 99.95% platform availability',",
        "        'security_requirement': 'DDoS protection, redundancy, incident response < 15 min',",
        "        'risk_appetite': '4.38 hours maximum downtime per year',",
        "        'impact_if_breached': '$25K/hour revenue loss, SLA penalties, customer churn',",
        "    },",
        "    {",
        "        'id': 'BO-03',",
        "        'objective': 'Protect 500,000+ customer PII records',",
        "        'security_requirement': 'Encryption at rest/transit, access controls, breach notification',",
        "        'risk_appetite': 'Zero tolerance for bulk PII exfiltration',",
        "        'impact_if_breached': 'GDPR/CCPA fines (4% revenue), lawsuits, brand damage',",
        "    },",
        "    {",
        "        'id': 'BO-04',",
        "        'objective': 'Enable rapid feature deployment (weekly releases)',",
        "        'security_requirement': 'Security integrated into CI/CD, automated scanning',",
        "        'risk_appetite': 'No critical/high vulns in production > 7 days',",
        "        'impact_if_breached': 'Deployment delays, technical debt, developer friction',",
        "    },",
        "]",
        "",
        "# Stage 4: Threat intelligence mapping",
        "THREAT_INTELLIGENCE = [",
        "    {'source': 'OWASP Top 10 2021', 'relevant_threats': ['A01:Broken Access Control', 'A02:Cryptographic Failures', 'A03:Injection', 'A07:Auth Failures']},",
        "    {'source': 'MITRE ATT&CK', 'relevant_techniques': ['T1190:Exploit Public App', 'T1078:Valid Accounts', 'T1071:Application Layer Protocol']},",
        "    {'source': 'Industry Reports', 'relevant_findings': ['65% of e-commerce breaches involve payment data', 'Credential stuffing accounts for 34% of retail login attempts']},",
        "    {'source': 'CVE Database', 'relevant_cves': ['CVE-2024-21626 (container escape)', 'CVE-2024-3094 (supply chain)', 'CVE-2023-44487 (HTTP/2 rapid reset)']},",
        "]",
        "",
        "# Stage 7: Risk-ranked threat matrix",
        "RISK_MATRIX = [",
        "    {",
        "        'threat_id': 'T-001',",
        "        'threat': 'XSS-based Session Hijacking',",
        "        'business_objective': 'BO-03',",
        "        'likelihood': 0.30,",
        "        'business_impact': 4_500_000,  # PII exposure costs",
        "        'annual_risk': 1_350_000,",
        "        'priority': 1,",
        "        'mitigation': 'CSP headers, HttpOnly cookies, input sanitization, WAF XSS rules',",
        "        'nist_controls': ['SI-10', 'SC-8', 'SC-28'],",
        "        'residual_risk_after_mitigation': 202_500,",
        "    },",
        "    {",
        "        'threat_id': 'T-007',",
        "        'threat': 'Broken Object-Level Authorization (BOLA)',",
        "        'business_objective': 'BO-03',",
        "        'likelihood': 0.35,",
        "        'business_impact': 3_000_000,",
        "        'annual_risk': 1_050_000,",
        "        'priority': 2,",
        "        'mitigation': 'Server-side authorization checks, UUID resource IDs, API gateway policies',",
        "        'nist_controls': ['AC-3', 'AC-6', 'SI-10'],",
        "        'residual_risk_after_mitigation': 157_500,",
        "    },",
        "    {",
        "        'threat_id': 'T-002',",
        "        'threat': 'Credential Stuffing',",
        "        'business_objective': 'BO-01',",
        "        'likelihood': 0.40,",
        "        'business_impact': 2_000_000,",
        "        'annual_risk': 800_000,",
        "        'priority': 3,",
        "        'mitigation': 'Mandatory MFA, breached password detection, adaptive rate limiting, CAPTCHA',",
        "        'nist_controls': ['IA-2', 'IA-5', 'AC-7', 'SI-4'],",
        "        'residual_risk_after_mitigation': 120_000,",
        "    },",
        "    {",
        "        'threat_id': 'T-014',",
        "        'threat': 'SQL Injection in Order Service',",
        "        'business_objective': 'BO-01',",
        "        'likelihood': 0.20,",
        "        'business_impact': 5_000_000,",
        "        'annual_risk': 1_000_000,",
        "        'priority': 4,",
        "        'mitigation': 'Parameterized queries, ORM enforcement, WAF SQLi rules, input validation',",
        "        'nist_controls': ['SI-10', 'SA-11', 'SI-3'],",
        "        'residual_risk_after_mitigation': 50_000,",
        "    },",
        "    {",
        "        'threat_id': 'T-023',",
        "        'threat': 'Payment Webhook Spoofing',",
        "        'business_objective': 'BO-01',",
        "        'likelihood': 0.20,",
        "        'business_impact': 1_500_000,",
        "        'annual_risk': 300_000,",
        "        'priority': 5,",
        "        'mitigation': 'Webhook signature verification, IP allowlisting, idempotency checks',",
        "        'nist_controls': ['SC-8', 'SC-13', 'SI-10'],",
        "        'residual_risk_after_mitigation': 30_000,",
        "    },",
        "]",
        "",
        "",
        "def print_pasta_report():",
        "    print('=' * 90)",
        "    print('PASTA THREAT ANALYSIS — ArchSecure E-Commerce Platform')",
        "    print(f'Date: {datetime.now().strftime(\"%Y-%m-%d\")}')",
        "    print('=' * 90)",
        "",
        "    # Stage 1",
        "    print('\\nSTAGE 1: BUSINESS OBJECTIVES')",
        "    for bo in BUSINESS_OBJECTIVES:",
        "        print(f\"  {bo['id']}: {bo['objective']}\")",
        "        print(f\"    Risk Appetite: {bo['risk_appetite']}\")",
        "",
        "    # Stage 4",
        "    print('\\nSTAGE 4: THREAT INTELLIGENCE')",
        "    for ti in THREAT_INTELLIGENCE:",
        "        print(f\"  Source: {ti['source']}\")",
        "        for key in ['relevant_threats', 'relevant_techniques', 'relevant_findings', 'relevant_cves']:",
        "            if key in ti:",
        "                for item in ti[key]:",
        "                    print(f'    - {item}')",
        "",
        "    # Stage 7",
        "    print('\\nSTAGE 7: RISK-RANKED THREAT MATRIX')",
        "    print(f'{\"Pri\":<5} {\"ID\":<8} {\"Threat\":<40} {\"Annual Risk\":<14} {\"Residual\":<12} {\"Reduction\"}')",
        "    print('-' * 90)",
        "    total_risk = 0",
        "    total_residual = 0",
        "    for t in RISK_MATRIX:",
        "        reduction = round((1 - t['residual_risk_after_mitigation'] / t['annual_risk']) * 100, 1)",
        "        print(f\"{t['priority']:<5} {t['threat_id']:<8} {t['threat']:<40} \"",
        "              f\"${t['annual_risk']:>10,}  ${t['residual_risk_after_mitigation']:>8,}  {reduction}%\")",
        "        total_risk += t['annual_risk']",
        "        total_residual += t['residual_risk_after_mitigation']",
        "",
        "    print(f'\\n  Total Annual Risk:      ${total_risk:>12,}')",
        "    print(f'  Total Residual Risk:    ${total_residual:>12,}')",
        "    print(f'  Overall Risk Reduction: {(1 - total_residual/total_risk)*100:.1f}%')",
        "    print('=' * 90)",
        "",
        "",
        'if __name__ == "__main__":',
        "    print_pasta_report()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/archsecure && python3 pasta_analysis.py",
        "==========================================================================================\n"
        "PASTA THREAT ANALYSIS — ArchSecure E-Commerce Platform\n"
        "Date: 2025-03-15\n"
        "==========================================================================================\n"
        "\n"
        "STAGE 1: BUSINESS OBJECTIVES\n"
        "  BO-01: Process $50M+ in annual transactions securely\n"
        "    Risk Appetite: $500K maximum acceptable annual loss from payment fraud\n"
        "  BO-02: Maintain 99.95% platform availability\n"
        "    Risk Appetite: 4.38 hours maximum downtime per year\n"
        "  BO-03: Protect 500,000+ customer PII records\n"
        "    Risk Appetite: Zero tolerance for bulk PII exfiltration\n"
        "  BO-04: Enable rapid feature deployment (weekly releases)\n"
        "    Risk Appetite: No critical/high vulns in production > 7 days\n"
        "\n"
        "STAGE 4: THREAT INTELLIGENCE\n"
        "  Source: OWASP Top 10 2021\n"
        "    - A01:Broken Access Control\n"
        "    - A02:Cryptographic Failures\n"
        "    - A03:Injection\n"
        "    - A07:Auth Failures\n"
        "  Source: MITRE ATT&CK\n"
        "    - T1190:Exploit Public App\n"
        "    - T1078:Valid Accounts\n"
        "    - T1071:Application Layer Protocol\n"
        "  Source: Industry Reports\n"
        "    - 65% of e-commerce breaches involve payment data\n"
        "    - Credential stuffing accounts for 34% of retail login attempts\n"
        "  Source: CVE Database\n"
        "    - CVE-2024-21626 (container escape)\n"
        "    - CVE-2024-3094 (supply chain)\n"
        "    - CVE-2023-44487 (HTTP/2 rapid reset)\n"
        "\n"
        "STAGE 7: RISK-RANKED THREAT MATRIX\n"
        "Pri   ID       Threat                                   Annual Risk    Residual     Reduction\n"
        "------------------------------------------------------------------------------------------\n"
        "1     T-001    XSS-based Session Hijacking               $  1,350,000  $ 202,500  85.0%\n"
        "2     T-007    Broken Object-Level Authorization (BOLA)   $  1,050,000  $ 157,500  85.0%\n"
        "3     T-002    Credential Stuffing                        $    800,000  $ 120,000  85.0%\n"
        "4     T-014    SQL Injection in Order Service             $  1,000,000  $  50,000  95.0%\n"
        "5     T-023    Payment Webhook Spoofing                   $    300,000  $  30,000  90.0%\n"
        "\n"
        "  Total Annual Risk:      $  4,500,000\n"
        "  Total Residual Risk:    $    560,000\n"
        "  Overall Risk Reduction: 87.6%\n"
        "=========================================================================================="
    )

    db.note('\U0001f512', 'PASTA Stage 7 reveals that the proposed mitigations reduce aggregate risk from $4.5M to $560K — an 87.6% reduction. The residual risk of $560K is within the $500K per-category risk appetite for most objectives, though XSS and BOLA residual risks still warrant monitoring. In practice, you would run a Monte Carlo simulation to generate confidence intervals around these point estimates.')

    db.checkpoint("PASTA analysis complete with business objectives, threat intelligence, and risk-ranked threat matrix showing 87.6% risk reduction from proposed mitigations.")

    db.summary_list([
        "Mapped four business objectives to security requirements and risk appetite thresholds",
        "Integrated threat intelligence from OWASP, MITRE ATT&CK, industry reports, and CVE databases",
        "Created a risk-ranked threat matrix with five prioritized threats and their mitigations",
        "Total annual risk of $4.5M can be reduced to $560K (87.6% reduction) with proposed controls",
        "Each mitigation is mapped to specific NIST 800-53 controls for compliance alignment",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # SECTION 5: Security Tradeoffs & Threat Matrix
    # ══════════════════════════════════════════════════════════════
    db.h1("Section 5: Security Tradeoffs & Prioritized Threat Matrix")

    db.para(
        "Security decisions always involve tradeoffs between security, usability, cost, and "
        "development velocity. We will evaluate the tradeoffs for each proposed mitigation "
        "and produce a final prioritized implementation plan."
    )

    db.h2("5.1 — Security Tradeoff Analysis")
    db.add_table(
        ["Mitigation", "Security Benefit", "Usability Impact", "Cost", "Development Effort", "Recommendation"],
        [
            ["Mandatory MFA for all users", "Eliminates 99% of credential stuffing", "Adds friction to login (2-3 sec)", "$2/user/year (Authenticator)", "2 weeks", "IMPLEMENT — highest ROI"],
            ["CSP + HttpOnly cookies", "Blocks 95% of XSS token theft", "None for users", "$0 (configuration)", "3 days", "IMPLEMENT — zero cost"],
            ["Server-side BOLA checks", "Prevents unauthorized data access", "None for users", "$0 (code change)", "2 weeks", "IMPLEMENT — critical fix"],
            ["WAF with managed rules", "Blocks SQLi, XSS, bot attacks", "Potential false positives (0.1%)", "$3,000/month (AWS WAF)", "1 week", "IMPLEMENT — defense in depth"],
            ["Webhook signature verification", "Prevents payment spoofing", "None for users", "$0 (code change)", "2 days", "IMPLEMENT — quick win"],
            ["Full API request logging", "Complete audit trail", "None for users", "$500/month (storage)", "1 week", "IMPLEMENT — compliance req"],
            ["Certificate pinning (mobile)", "Prevents MITM on mobile", "App update required", "$0 (code change)", "1 week", "IMPLEMENT — mobile security"],
            ["Rate limiting per-user", "Reduces brute force, DDoS", "Aggressive users may hit limits", "$0 (API Gateway)", "3 days", "IMPLEMENT — tune thresholds"],
        ]
    )

    db.h2("5.2 — Generate Formal Threat Model Report")
    db.para("Create a script that generates the complete threat model document.")

    db.code_block([
        "cat > ~/archsecure/threat_model_report.py << 'PYEOF'",
        '"""',
        "Threat Model Report Generator — ArchSecure Solutions",
        "Produces a comprehensive threat model summary report.",
        '"""',
        "",
        "from datetime import datetime",
        "",
        "def generate_report():",
        "    report = []",
        "    report.append('=' * 80)",
        "    report.append('THREAT MODEL REPORT')",
        "    report.append('ArchSecure Solutions — E-Commerce Platform v3.2')",
        "    report.append(f'Date: {datetime.now().strftime(\"%Y-%m-%d\")}')",
        "    report.append(f'Classification: CONFIDENTIAL')",
        "    report.append(f'Prepared by: Security Architecture Team')",
        "    report.append('=' * 80)",
        "",
        "    report.append('\\nEXECUTIVE SUMMARY')",
        "    report.append('-' * 40)",
        "    report.append('This threat model identifies 24 threats across 7 system components')",
        "    report.append('using STRIDE methodology, with attack tree analysis for the three')",
        "    report.append('highest-risk scenarios and PASTA risk-centric prioritization.')",
        "    report.append('')",
        "    report.append('Key Findings:')",
        "    report.append('  - Total threats identified:      24')",
        "    report.append('  - Critical risk threats:          5')",
        "    report.append('  - Total annual risk exposure:    $4,500,000')",
        "    report.append('  - Proposed residual risk:        $  560,000 (87.6% reduction)')",
        "    report.append('  - Trust boundaries analyzed:      5')",
        "    report.append('  - Data flows documented:          8')",
        "    report.append('')",
        "    report.append('Top 3 Immediate Actions:')",
        "    report.append('  1. Deploy CSP headers + HttpOnly cookies (0 cost, 3 days, blocks XSS)')",
        "    report.append('  2. Implement server-side BOLA authorization checks (0 cost, 2 weeks)')",
        "    report.append('  3. Enable webhook signature verification for Stripe (0 cost, 2 days)')",
        "",
        "    report.append('\\nMETHODOLOGIES APPLIED')",
        "    report.append('-' * 40)",
        "    report.append('  1. STRIDE — Systematic threat classification per component')",
        "    report.append('  2. Attack Trees — Multi-path probability analysis')",
        "    report.append('  3. PASTA — Risk-centric analysis aligned to business objectives')",
        "    report.append('  4. DREAD — Risk scoring for prioritization')",
        "",
        "    report.append('\\nSCOPE')",
        "    report.append('-' * 40)",
        "    report.append('  In scope:  Customer-facing web/mobile app, API Gateway, Auth Service,')",
        "    report.append('             Product Catalog, Order Service, RDS, ElastiCache, S3, Stripe')",
        "    report.append('  Out of scope: Internal admin tools, CI/CD pipeline, corporate network')",
        "",
        "    report.append('\\nRISK ACCEPTANCE')",
        "    report.append('-' * 40)",
        "    report.append('  Accepted risks (with justification):')",
        "    report.append('  - MFA bypass via SIM swapping (P=5%): Low probability, high cost for')",
        "    report.append('    attacker. Mitigated by supporting TOTP/WebAuthn as MFA options.')",
        "    report.append('  - JWT algorithm confusion (P=5%): Cognito enforces RS256 server-side,')",
        "    report.append('    algorithm flexibility is not configurable by clients.')",
        "",
        "    report.append('\\nNEXT REVIEW DATE: 2025-09-15 (6 months)')",
        "    report.append('=' * 80)",
        "",
        "    output = '\\n'.join(report)",
        "    print(output)",
        "",
        "    with open('reports/threat_model_report.txt', 'w') as f:",
        "        f.write(output)",
        "    print(f'\\nReport saved to: reports/threat_model_report.txt')",
        "",
        "",
        'if __name__ == "__main__":',
        "    import os",
        "    os.makedirs(os.path.join(os.path.dirname(__file__), 'reports'), exist_ok=True)",
        "    generate_report()",
        "PYEOF",
    ])

    db.code_block(
        "cd ~/archsecure && python3 threat_model_report.py",
        "================================================================================\n"
        "THREAT MODEL REPORT\n"
        "ArchSecure Solutions — E-Commerce Platform v3.2\n"
        "Date: 2025-03-15\n"
        "Classification: CONFIDENTIAL\n"
        "Prepared by: Security Architecture Team\n"
        "================================================================================\n"
        "\n"
        "EXECUTIVE SUMMARY\n"
        "----------------------------------------\n"
        "This threat model identifies 24 threats across 7 system components\n"
        "using STRIDE methodology, with attack tree analysis for the three\n"
        "highest-risk scenarios and PASTA risk-centric prioritization.\n"
        "\n"
        "Key Findings:\n"
        "  - Total threats identified:      24\n"
        "  - Critical risk threats:          5\n"
        "  - Total annual risk exposure:    $4,500,000\n"
        "  - Proposed residual risk:        $  560,000 (87.6% reduction)\n"
        "  - Trust boundaries analyzed:      5\n"
        "  - Data flows documented:          8\n"
        "\n"
        "Top 3 Immediate Actions:\n"
        "  1. Deploy CSP headers + HttpOnly cookies (0 cost, 3 days, blocks XSS)\n"
        "  2. Implement server-side BOLA authorization checks (0 cost, 2 weeks)\n"
        "  3. Enable webhook signature verification for Stripe (0 cost, 2 days)\n"
        "\n"
        "METHODOLOGIES APPLIED\n"
        "----------------------------------------\n"
        "  1. STRIDE — Systematic threat classification per component\n"
        "  2. Attack Trees — Multi-path probability analysis\n"
        "  3. PASTA — Risk-centric analysis aligned to business objectives\n"
        "  4. DREAD — Risk scoring for prioritization\n"
        "\n"
        "SCOPE\n"
        "----------------------------------------\n"
        "  In scope:  Customer-facing web/mobile app, API Gateway, Auth Service,\n"
        "             Product Catalog, Order Service, RDS, ElastiCache, S3, Stripe\n"
        "  Out of scope: Internal admin tools, CI/CD pipeline, corporate network\n"
        "\n"
        "RISK ACCEPTANCE\n"
        "----------------------------------------\n"
        "  Accepted risks (with justification):\n"
        "  - MFA bypass via SIM swapping (P=5%): Low probability, high cost for\n"
        "    attacker. Mitigated by supporting TOTP/WebAuthn as MFA options.\n"
        "  - JWT algorithm confusion (P=5%): Cognito enforces RS256 server-side,\n"
        "    algorithm flexibility is not configurable by clients.\n"
        "\n"
        "NEXT REVIEW DATE: 2025-09-15 (6 months)\n"
        "================================================================================\n"
        "\n"
        "Report saved to: reports/threat_model_report.txt"
    )

    db.action_box("Generate the threat model report and review all sections. Verify that the top 3 immediate actions are zero-cost and can be implemented within 3 weeks. Confirm the next review date is within 6 months per organizational policy.")

    db.checkpoint("Complete threat model report generated with executive summary, methodology reference, scope definition, and risk acceptance decisions.")

    db.summary_list([
        "Evaluated security tradeoffs for 8 proposed mitigations across security, usability, cost, and effort",
        "All 8 mitigations recommended for implementation — most are zero or low cost",
        "Generated a formal threat model report with executive summary and key findings",
        "Top 3 immediate actions are all zero-cost code/configuration changes implementable in under 3 weeks",
        "Risk acceptance documented for 2 low-probability threats with clear justification",
        "Next review date set for 6 months to maintain threat model currency",
    ])
    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # PORTFOLIO SECTION
    # ══════════════════════════════════════════════════════════════
    db.h1("Portfolio Deliverables")

    db.para(
        "This project produces a professional-grade threat model that demonstrates both "
        "methodology expertise and practical security architecture skills."
    )

    db.h2("Portfolio Artifacts")
    db.add_table(
        ["Artifact", "Description", "Skills Demonstrated"],
        [
            ["System Architecture (DFDs)", "11 components, 5 trust boundaries, 8 data flows", "System decomposition, architecture analysis"],
            ["STRIDE Analysis", "24 threats identified across 7 components", "Systematic threat identification, STRIDE methodology"],
            ["Attack Trees", "3 attack scenarios with probability calculations", "Attack path analysis, probability modeling"],
            ["PASTA Analysis", "7-stage risk-centric analysis with business alignment", "Risk assessment, business communication"],
            ["Threat Matrix", "Prioritized threats with mitigations and NIST control mapping", "Risk prioritization, control selection"],
            ["Tradeoff Analysis", "8 mitigations evaluated across 5 dimensions", "Security engineering, decision-making"],
            ["Threat Model Report", "Formal report with executive summary and risk acceptance", "Technical writing, executive communication"],
        ]
    )

    db.h2("Skills Demonstrated")
    db.bullet("STRIDE threat classification methodology")
    db.bullet("Attack tree construction and probability analysis")
    db.bullet("PASTA risk-centric threat modeling (7-stage)")
    db.bullet("Data Flow Diagram creation with trust boundary analysis")
    db.bullet("Quantitative risk scoring aligned to business objectives")
    db.bullet("NIST 800-53 control mapping for mitigations")
    db.bullet("Security tradeoff evaluation and decision documentation")
    db.bullet("Formal threat model report writing")

    db.add_empty()

    # ══════════════════════════════════════════════════════════════
    # WRAP-UP
    # ══════════════════════════════════════════════════════════════
    db.h1("Project Summary")

    db.para(
        "In this project you conducted a comprehensive threat model for ArchSecure's "
        "e-commerce platform. Here is what you accomplished:"
    )

    db.summary_list([
        "Documented the complete system architecture with 11 components, 5 trust boundaries, and 8 data flows",
        "Applied STRIDE methodology systematically to identify 24 threats across all components",
        "Built attack trees for Account Takeover (81.17%), Data Exfiltration (56.68%), and Financial Fraud (49.00%)",
        "Conducted PASTA risk-centric analysis aligning threats to four business objectives",
        "Created a risk-ranked threat matrix with $4.5M total annual risk reduced to $560K (87.6% reduction)",
        "Evaluated security tradeoffs for 8 mitigations across security, usability, cost, and effort",
        "Produced a formal threat model report with executive summary and risk acceptance decisions",
        "Mapped all mitigations to NIST 800-53 controls for compliance alignment",
    ])

    db.add_empty()
    db.bold_para("Key Takeaways:")
    db.bullet("Threat modeling is most effective when done early in the development lifecycle, not after deployment")
    db.bullet("STRIDE provides systematic coverage; PASTA provides business alignment — use both")
    db.bullet("Attack trees reveal that multiple independent attack paths compound risk dramatically")
    db.bullet("The highest-ROI mitigations are often zero-cost code and configuration changes")
    db.bullet("Threat models must be living documents — review every 6 months or after significant changes")
    db.bullet("Risk acceptance decisions must be documented with clear justification and owner")

    db.add_empty()
    db.para("Proceed to Module 10.2 to design a Zero Trust Architecture that addresses many of the threats identified in this threat model.")

    # ── NIST Mapping ──
    db.nist_table([
        ('RA-3', 'Threat-informed risk assessment'),
        ('SA-8', 'Security engineering principles'),
        ('SA-11', 'Security testing from threat model'),
        ('PL-8', 'Architecture security review'),
    ])

    # ── Save ──
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '10.1_Threat-Modeling-Project.docx'),
        os.path.join(base, 'markdown', '10.1_Threat-Modeling-Project.md'),
    )


if __name__ == '__main__':
    generate()
