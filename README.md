# Cybersecurity Engineer & Architect Training Protocol

**34 hands-on training projects across 11 phases with NIST 800-53 Rev 5 control mapping**

---

## Overview

A complete, self-paced cybersecurity engineering curriculum that progresses from Linux fundamentals through cloud security, STIG compliance, DevSecOps, and executive-level governance. Each module includes a full hands-on project with:

- Realistic scenario (fictional company with specific security challenges)
- Step-by-step instructions with commands and expected outputs
- Interactive elements (checkpoints, action boxes, production notes, real-world references)
- NIST 800-53 Rev 5 Controls Covered table mapping module topics to specific controls
- Portfolio-ready deliverables (Git repos, PDF reports, compliance artifacts)

All projects are generated programmatically using Python and `python-docx`, producing both `.docx` and `.md` output.

---

## Training Protocol

### Phase 1: Linux & Scripting Foundations

| Module | Title | Focus |
|--------|-------|-------|
| 1.1 | Linux Operating Systems Administration | Users, groups, services, cron, logging |
| 1.2 | Linux Hardening | CIS Benchmarks, SSH hardening, SELinux/AppArmor, patch automation |
| 1.3 | Scripting Languages | Bash, Python, PowerShell for security automation |

### Phase 2: Networking & Network Security

| Module | Title | Focus |
|--------|-------|-------|
| 2.1 | Core Networking Concepts | OSI model, TCP/IP, DNS, subnetting, load balancers |
| 2.2 | Network Security Controls | Firewalls, TLS certificates, VPNs, network segmentation |

### Phase 3: STIG Implementation & Compliance Validation

| Module | Title | Focus |
|--------|-------|-------|
| 3.1 | STIG Fundamentals & STIG Viewer | DISA STIG program, STIG Viewer, SCC, severity categories |
| 3.2 | Operating System STIGs | Windows Server, RHEL/Ubuntu STIG hardening, GPO, Ansible |
| 3.3 | Network Device STIGs (Logical) | Router, firewall, switch STIGs, DNS/DNSSEC |
| 3.4 | Application STIGs | Apache, PostgreSQL, browser, ASD STIG |
| 3.5 | STIG Compliance Workflows | Automated scan-remediate-rescan pipeline, OpenSCAP, eMASS |

### Phase 4: Cloud Security Fundamentals

| Module | Title | Focus |
|--------|-------|-------|
| 4.1 | Cloud Platform Foundations (AWS & GCP) | IAM, VPC, core services, shared responsibility |
| 4.2 | Cloud Security Architecture | VPC design, secrets management, reference architectures |
| 4.3 | Government/Regulated Cloud Environments | GovCloud, NIST 800-171, CMMC, FedRAMP |

### Phase 5: Infrastructure as Code & Secure-by-Default Patterns

| Module | Title | Focus |
|--------|-------|-------|
| 5.1 | Terraform | HCL, state management, modules, secure IaC |
| 5.2 | Policy-as-Code & Compliance Automation | OPA/Rego, NIST 800-53 policies, Docker/K8s checks, Sentinel |
| 5.3 | Secure-by-Default Infrastructure Patterns | Golden modules, guardrails, Helm security patterns |

### Phase 6: Containers & Kubernetes Security

| Module | Title | Focus |
|--------|-------|-------|
| 6.1 | Container Fundamentals & Security | Docker, image scanning, minimal images, non-root |
| 6.2 | Kubernetes Security | RBAC, NetworkPolicies, PodSecurityStandards, admission controllers |
| 6.3 | Container Runtime Protection | Falco, image signing, supply chain verification |

### Phase 7: CI/CD Pipeline Security & DevSecOps

| Module | Title | Focus |
|--------|-------|-------|
| 7.1 | CI/CD Pipeline Security | GitHub Actions, runner isolation, security gates |
| 7.2 | Application Security Tooling | SAST, DAST, SBOM, dependency analysis |
| 7.3 | Software Supply Chain Security | SLSA framework, Sigstore/Cosign, provenance |

### Phase 8: Secure API Integration & Application Architecture

| Module | Title | Focus |
|--------|-------|-------|
| 8.1 | Secure API Design & Integration | OAuth2, JWT, mTLS, OWASP API Top 10 |
| 8.2 | Secure Data Handling | Encryption at rest/transit, key management, DLP |
| 8.3 | Design Pattern Guidance | Secure microservice, serverless, event-driven patterns |

### Phase 9: Monitoring, Observability & Incident Detection

| Module | Title | Focus |
|--------|-------|-------|
| 9.1 | Security Monitoring & Observability | Prometheus, Grafana, Loki, SIEM, CloudWatch |
| 9.2 | Attack Surface Monitoring & Automated Remediation | CSPM, Prowler, AWS Config, Lambda remediation |
| 9.3 | Security Metrics & Risk Measurement | KPIs, FAIR risk scoring, executive dashboards |

### Phase 10: Threat Modeling, Risk Assessment & Architecture

| Module | Title | Focus |
|--------|-------|-------|
| 10.1 | Threat Modeling | STRIDE, PASTA, attack trees, threat matrices |
| 10.2 | Zero Trust Architecture | Identity-centric access, microsegmentation, device trust |
| 10.3 | Security Strategy & Roadmaps | NIST CSF gap analysis, 12-month roadmaps, board communication |

### Phase 11: Governance, Compliance & Cross-Functional Leadership

| Module | Title | Focus |
|--------|-------|-------|
| 11.1 | Governance & Compliance | FedRAMP prep, SSP, POA&M, audit evidence |
| 11.2 | Security Playbooks & Control Frameworks | IR playbooks, runbooks, control framework mapping |
| 11.3 | Cross-Functional Partnership | Tabletop exercises, security champions, risk communication |

---

## Project Structure

```
cybersecurity_engineer_v5/
├── README.md
├── generators/
│   ├── docx_helper.py          # Shared DocumentBuilder (dual .docx + .md output)
│   ├── nist_controls.py        # NIST 800-53 Rev 5 control name catalog (130+ controls)
│   ├── generate_all.py         # Master runner — executes all 34 generators
│   ├── generate_1_1.py         # Module 1.1 generator
│   ├── generate_1_2.py         # Module 1.2 generator
│   ├── ...                     # (34 generators total)
│   └── generate_11_3.py        # Module 11.3 generator
├── docx/                       # Generated .docx project files (34 files)
└── markdown/                   # Generated .md project files (34 files)
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- `python-docx` library
- `fpdf2` library (optional, for PDF report generation in projects)

### Installation

```bash
pip install python-docx fpdf2
```

### Generate All Projects

```bash
cd generators/
python generate_all.py
```

This runs all 34 generators and produces output in `docx/` and `markdown/`.

### Generate a Single Project

```bash
cd generators/
python generate_3_1.py    # Generates Module 3.1 STIG Fundamentals
```

---

## Tools & Technologies

Every tool listed below is used in one or more training projects. Links point to official download/documentation pages.

### Operating Systems & Virtualization

| Tool | Purpose | Link |
|------|---------|------|
| Ubuntu Server 24.04 LTS | Primary Linux lab environment | [ubuntu.com/download/server](https://ubuntu.com/download/server) |
| Windows Server 2022 | Windows STIG hardening target | [microsoft.com/evalcenter](https://www.microsoft.com/en-us/evalcenter/evaluate-windows-server-2022) |
| RHEL 9 | Enterprise Linux STIG target | [developers.redhat.com](https://developers.redhat.com/products/rhel/download) |
| VirtualBox | Cross-platform hypervisor | [virtualbox.org](https://www.virtualbox.org/wiki/Downloads) |
| UTM | macOS Apple Silicon hypervisor | [mac.getutm.app](https://mac.getutm.app/) |

### Scripting & Programming

| Tool | Purpose | Link |
|------|---------|------|
| Python 3.10+ | Security automation, scripting | [python.org/downloads](https://www.python.org/downloads/) |
| PowerShell 7+ | Windows/hybrid automation | [github.com/PowerShell](https://github.com/PowerShell/PowerShell/releases) |
| Bash / GNU Bash | Linux shell scripting | Included with Linux |

### STIG & Compliance

| Tool | Purpose | Link |
|------|---------|------|
| DISA STIG Viewer | STIG checklist management (.ckl) | [public.cyber.mil/stigs/srg-stig-tools](https://public.cyber.mil/stigs/srg-stig-tools/) |
| SCAP Compliance Checker (SCC) | Automated STIG scanning | [public.cyber.mil/stigs/scap](https://public.cyber.mil/stigs/scap/) |
| OpenSCAP (oscap) | Open-source SCAP scanner | [open-scap.org](https://www.open-scap.org/tools/openscap-base/) |
| SCAP Security Guide (SSG) | STIG/CIS profiles for OpenSCAP | [github.com/ComplianceAsCode](https://github.com/ComplianceAsCode/content) |
| Lynis | Linux security auditing | [cisofy.com/lynis](https://cisofy.com/lynis/) |

### Networking

| Tool | Purpose | Link |
|------|---------|------|
| Wireshark | Packet capture and analysis | [wireshark.org](https://www.wireshark.org/download.html) |
| pfSense | Open-source firewall/router | [pfsense.org/download](https://www.pfsense.org/download/) |
| GNS3 | Network device emulation | [gns3.com](https://www.gns3.com/software/download) |
| Nmap | Network scanning and discovery | [nmap.org/download](https://nmap.org/download.html) |

### Cloud Platforms

| Tool | Purpose | Link |
|------|---------|------|
| AWS CLI v2 | AWS command-line operations | [aws.amazon.com/cli](https://aws.amazon.com/cli/) |
| Terraform CLI | Infrastructure as Code | [developer.hashicorp.com/terraform](https://developer.hashicorp.com/terraform/install) |
| boto3 | AWS SDK for Python | [pypi.org/project/boto3](https://pypi.org/project/boto3/) |

### Containers & Kubernetes

| Tool | Purpose | Link |
|------|---------|------|
| Docker | Container runtime | [docs.docker.com/get-docker](https://docs.docker.com/get-docker/) |
| minikube | Local Kubernetes cluster | [minikube.sigs.k8s.io](https://minikube.sigs.k8s.io/docs/start/) |
| kubectl | Kubernetes CLI | [kubernetes.io/docs/tasks/tools](https://kubernetes.io/docs/tasks/tools/) |
| Trivy | Container vulnerability scanner | [github.com/aquasecurity/trivy](https://github.com/aquasecurity/trivy) |
| Grype | Artifact vulnerability scanner | [github.com/anchore/grype](https://github.com/anchore/grype) |
| Falco | Container runtime threat detection | [falco.org](https://falco.org/docs/install-operate/installation/) |
| Cosign | Container image signing | [github.com/sigstore/cosign](https://github.com/sigstore/cosign) |
| Hadolint | Dockerfile linter | [github.com/hadolint/hadolint](https://github.com/hadolint/hadolint) |

### IaC Security & Policy

| Tool | Purpose | Link |
|------|---------|------|
| Checkov | IaC security scanner | [checkov.io](https://www.checkov.io/) |
| tfsec | Terraform security scanner | [github.com/aquasecurity/tfsec](https://github.com/aquasecurity/tfsec) |
| OPA (Open Policy Agent) | Policy evaluation engine | [openpolicyagent.org](https://www.openpolicyagent.org/docs/latest/#running-opa) |
| KICS | IaC security scanner | [github.com/Checkmarx/kics](https://github.com/Checkmarx/kics) |

### CI/CD & Supply Chain

| Tool | Purpose | Link |
|------|---------|------|
| GitHub Actions | CI/CD platform | [github.com/features/actions](https://github.com/features/actions) |
| act | Local GitHub Actions runner | [github.com/nektos/act](https://github.com/nektos/act) |
| Semgrep | Multi-language SAST scanner | [semgrep.dev](https://semgrep.dev/docs/getting-started/) |
| Bandit | Python SAST scanner | [github.com/PyCQA/bandit](https://github.com/PyCQA/bandit) |
| OWASP ZAP | Dynamic application security testing | [zaproxy.org](https://www.zaproxy.org/download/) |
| Syft | SBOM generation | [github.com/anchore/syft](https://github.com/anchore/syft) |
| Gitleaks | Secret detection in repos | [github.com/gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) |

### Monitoring & Observability

| Tool | Purpose | Link |
|------|---------|------|
| Prometheus | Time-series metrics collection | [prometheus.io/download](https://prometheus.io/download/) |
| Grafana | Visualization and dashboards | [grafana.com/grafana/download](https://grafana.com/grafana/download) |
| Loki | Log aggregation | [grafana.com/oss/loki](https://grafana.com/oss/loki/) |
| Alertmanager | Alert routing and notification | [prometheus.io/download](https://prometheus.io/download/) |
| ELK Stack | Elasticsearch, Logstash, Kibana | [elastic.co/downloads](https://www.elastic.co/downloads/) |

### Cloud Security Assessment

| Tool | Purpose | Link |
|------|---------|------|
| Prowler | AWS/GCP security assessment | [github.com/prowler-cloud/prowler](https://github.com/prowler-cloud/prowler) |
| ScoutSuite | Multi-cloud security auditing | [github.com/nccgroup/ScoutSuite](https://github.com/nccgroup/ScoutSuite) |
| CloudQuery | Cloud asset inventory | [cloudquery.io](https://www.cloudquery.io/docs/quickstart) |

### API & Application Security

| Tool | Purpose | Link |
|------|---------|------|
| FastAPI | Python API framework | [fastapi.tiangolo.com](https://fastapi.tiangolo.com/) |
| HashiCorp Vault | Secrets management | [developer.hashicorp.com/vault](https://developer.hashicorp.com/vault/install) |
| OpenSSL | TLS/certificate management | [openssl.org](https://www.openssl.org/source/) |

### Automation & Configuration Management

| Tool | Purpose | Link |
|------|---------|------|
| Ansible | Configuration management and orchestration | [docs.ansible.com](https://docs.ansible.com/ansible/latest/installation_guide/) |
| Git | Version control | [git-scm.com](https://git-scm.com/downloads) |

### Python Libraries

| Library | Purpose | Install |
|---------|---------|---------|
| python-docx | DOCX document generation | `pip install python-docx` |
| fpdf2 | PDF report generation | `pip install fpdf2` |
| requests | HTTP API calls | `pip install requests` |
| boto3 | AWS SDK | `pip install boto3` |
| pyyaml | YAML parsing | `pip install pyyaml` |
| cryptography | AES-256-GCM encryption | `pip install cryptography` |
| matplotlib | Chart generation | `pip install matplotlib` |
| jinja2 | Template rendering | `pip install jinja2` |

---

## NIST 800-53 Control Mapping

Each project maps its content to specific NIST 800-53 Rev 5 controls. The mapping spans these control families:

| Control Family | Phases |
|---------------|--------|
| **AC** (Access Control) | 1, 3, 4, 5, 6, 8, 10 |
| **AU** (Audit & Accountability) | 1, 2, 3, 6, 9 |
| **CA** (Assessment & Monitoring) | 3, 4, 9, 11 |
| **CM** (Configuration Management) | 1, 3, 5, 6, 7 |
| **CP** (Contingency Planning) | 11 |
| **IA** (Identification & Auth) | 3, 8, 10 |
| **IR** (Incident Response) | 9, 11 |
| **PL** (Planning) | 8, 10, 11 |
| **PM** (Program Management) | 9, 10, 11 |
| **RA** (Risk Assessment) | 3, 7, 9, 10 |
| **SA** (System Acquisition) | 1, 3, 5, 7, 8, 10, 11 |
| **SC** (System & Comms Protection) | 2, 3, 4, 5, 6, 8, 10 |
| **SI** (System & Info Integrity) | 1, 3, 6, 7, 8, 9 |
| **SR** (Supply Chain Risk) | 7 |
| **AT** (Awareness & Training) | 11 |

---

## Recommended Certification Path

| Order | Certification | Validates |
|-------|--------------|-----------|
| 1 | CompTIA Security+ | Phases 1-2 baseline |
| 2 | AWS Solutions Architect Associate | Phase 4 cloud foundations |
| 3 | HashiCorp Terraform Associate | Phase 5 IaC |
| 4 | CKS (Certified Kubernetes Security Specialist) | Phase 6 container security |
| 5 | CCSP (Certified Cloud Security Professional) | Phases 4-9 cloud security |
| 6 | CISSP | Phases 10-11 strategic thinking |

---

## License

MIT License - See [LICENSE](LICENSE) for details.
