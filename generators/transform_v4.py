"""
Transforms v4 generator scripts to v5 format.
Reads a v4 .py file, extracts content section, prefixes calls with db., wraps in generate().
"""

import re
import sys
import os


# Map of v4 function names -> db method names
# Pattern A/C: bare function calls
PATTERN_AC_REPLACEMENTS = {
    'add_title(': 'db.add_title(',
    'h1(': 'db.h1(',
    'h2(': 'db.h2(',
    'h3(': 'db.h3(',
    'para(': 'db.para(',
    'bold_para(': 'db.bold_para(',
    'bullet(': 'db.bullet(',
    'numbered(': 'db.numbered(',
    'code_block(': 'db.code_block(',
    'expected_output(': 'db.expected_output(',
    'output_label(': 'db.output_label(',
    'action_box(': 'db.action_box(',
    'checkpoint(': 'db.checkpoint(',
    'note(': 'db.note(',
    'production_note(': 'db.production_note(',
    'incident_ref(': 'db.incident_ref(',
    'add_diagram(': 'db.add_diagram(',
    'summary_list(': 'db.summary_list(',
    'add_table(': 'db.add_table(',
    'add_empty(': 'db.add_empty(',
}

# Pattern B: docx_helper external calls
PATTERN_B_REPLACEMENTS = {
    'add_title(doc, ': 'db.add_title(',
    'add_subtitle(doc, ': 'db.para(',
    'add_heading1(doc, ': 'db.h1(',
    'add_heading2(doc, ': 'db.h2(',
    'add_heading3(doc, ': 'db.h3(',
    'add_normal(doc, ': 'db.para(',
    'add_bold_normal(doc, ': 'db.bold_para(',
    'add_bullet(doc, ': 'db.bullet(',
    'add_numbered(doc, ': 'db.numbered(',
    'add_command(doc, ': 'db.code_block(',
    'add_output_indicator(doc': 'db.output_label(',
    'add_output(doc, ': 'db.expected_output(',
    'add_command_with_output(doc, ': '_COMMAND_WITH_OUTPUT_(',
    'add_diagram(doc, ': 'db.add_diagram(',
    'add_table(doc, ': 'db.add_table(',
    'add_empty(doc': 'db.add_empty(',
    'save_doc(doc, ': '_SKIP_SAVE_(',
}

# NIST control mappings per module
NIST_MAPPINGS = {
    '1_1': [('AC-2', 'User/group management'), ('AC-3', 'File permissions'), ('AU-2', 'Logging configuration'), ('CM-6', 'Service configuration'), ('SI-2', 'System updates')],
    '1_2': [('CM-6', 'Baseline hardening'), ('CM-7', 'Disabling unnecessary services'), ('SC-28', 'Filesystem encryption'), ('AC-6', 'Sudo and privilege restriction'), ('SI-7', 'SUID/SGID auditing')],
    '1_3': [('SA-11', 'Script testing and validation'), ('SA-15', 'Automation tooling'), ('CM-3', 'Automated change tracking'), ('SI-7', 'Log integrity parsing')],
    '2_1': [('SC-7', 'Network segmentation and filtering'), ('SC-8', 'Traffic encryption (TLS)'), ('AC-17', 'Remote access controls'), ('CA-3', 'Network interconnections')],
    '2_2': [('SC-7', 'Firewall rules and DMZ'), ('SC-8', 'TLS certificate deployment'), ('AC-4', 'Network ACLs'), ('SI-4', 'Network monitoring'), ('AU-3', 'Traffic logging')],
    '4_1': [('AC-2', 'IAM user management'), ('AC-6', 'Least-privilege IAM policies'), ('SC-7', 'VPC and security groups'), ('AU-2', 'CloudTrail logging'), ('CM-2', 'Baseline cloud config')],
    '4_2': [('SC-7', 'VPC segmentation'), ('AC-4', 'Security group flow enforcement'), ('SA-8', 'Secure architecture principles'), ('PL-8', 'Reference architecture')],
    '4_3': [('AC-2', 'GovCloud IAM'), ('AU-2', 'Audit logging'), ('SC-12', 'FIPS key management'), ('SC-28', 'Encryption at rest'), ('CA-7', 'Continuous monitoring')],
    '5_1': [('CM-2', 'Infrastructure baseline as code'), ('CM-3', 'Change control via IaC'), ('SA-15', 'Development tooling'), ('SC-7', 'Network controls in Terraform')],
    '5_3': [('CM-6', 'Golden configuration modules'), ('CM-7', 'Minimal-footprint defaults'), ('SA-8', 'Secure-by-design patterns'), ('SC-7', 'Network guardrails')],
    '6_1': [('CM-7', 'Minimal container images'), ('SI-3', 'Image vulnerability scanning'), ('SC-28', 'Container layer integrity'), ('AC-6', 'Non-root containers')],
    '6_2': [('AC-6', 'RBAC and PodSecurityStandards'), ('CM-6', 'Admission controllers'), ('SC-7', 'NetworkPolicies'), ('SI-4', 'Runtime monitoring')],
    '6_3': [('SI-4', 'Falco runtime detection'), ('SI-7', 'Image signing and verification'), ('CM-7', 'Minimal runtime surface'), ('AU-2', 'Container audit events')],
    '7_1': [('SA-11', 'Pipeline security testing'), ('SA-15', 'Secure CI/CD tooling'), ('CM-3', 'Pipeline change control'), ('SI-7', 'Artifact integrity')],
    '7_2': [('SA-11', 'SAST/DAST integration'), ('RA-5', 'Vulnerability scanning'), ('SI-2', 'Flaw remediation workflow'), ('SI-7', 'SBOM integrity')],
    '7_3': [('SA-12', 'Supply chain risk controls'), ('SI-7', 'Artifact signing (Sigstore)'), ('SR-3', 'SLSA framework compliance'), ('SR-4', 'Provenance verification')],
    '8_1': [('AC-3', 'API authorization (OAuth2/JWT)'), ('IA-2', 'API authentication'), ('SC-8', 'TLS for API traffic'), ('SI-10', 'Input validation')],
    '8_2': [('SC-28', 'Encryption at rest'), ('SC-12', 'Key rotation and management'), ('SC-8', 'Encryption in transit'), ('AC-3', 'Data access controls')],
    '8_3': [('PL-8', 'Security architecture patterns'), ('SA-8', 'Secure design principles'), ('SC-7', 'Microsegmentation patterns'), ('AC-4', 'Data flow enforcement')],
    '9_1': [('SI-4', 'SIEM and monitoring stack'), ('AU-6', 'Log analysis and alerting'), ('IR-5', 'Incident detection'), ('AU-2', 'Logging requirements')],
    '9_2': [('RA-5', 'Vulnerability scanning'), ('CM-8', 'Asset inventory'), ('PM-5', 'Attack surface inventory'), ('CA-7', 'Continuous monitoring')],
}


def detect_pattern(content):
    """Detect which v4 pattern the generator uses."""
    if 'from docx_helper import' in content or 'import docx_helper' in content:
        return 'B'
    return 'AC'  # Pattern A and C use same bare function calls


def find_content_start(lines):
    """Find where the document content section begins."""
    for i, line in enumerate(lines):
        if 'DOCUMENT CONTENT' in line:
            # Skip the comment block delimiter
            while i < len(lines) and (lines[i].startswith('#') or lines[i].strip() == ''):
                i += 1
            return i
        # Pattern B: content starts after create_doc() call
        if 'create_doc()' in line or 'doc = create_doc()' in line:
            return i + 1
    # Fallback: look for first add_title or h1 call
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith('add_title(') or stripped.startswith('h1('):
            return i
    return 0


def transform_line(line, pattern, replacements):
    """Transform a single line of content."""
    stripped = line.strip()

    # Skip lines that are just comments or blank
    if stripped.startswith('#') or stripped == '':
        return line

    # Skip save/output path lines
    if 'doc.save(' in stripped or 'md_path' in stripped or 'docx_path' in stripped:
        return None
    if "open(md_path" in stripped or "f.write(" in stripped:
        return None
    if stripped.startswith('out =') or stripped.startswith('output_path'):
        return None
    if 'print(f' in stripped and ('saved' in stripped.lower() or 'document' in stripped.lower()):
        return None

    result = line

    if pattern == 'B':
        # Pattern B: use regex to handle both single-line and multi-line calls
        # e.g., add_normal(doc, "text") and add_normal(doc,\n    "text")
        b_regex_map = [
            (r'add_command_with_output\(doc,\s*', 'db.code_block('),
            (r'add_output_indicator\(doc\)', 'db.output_label()'),
            (r'add_title\(doc,\s*', 'db.add_title('),
            (r'add_subtitle\(doc,\s*', 'db.para('),
            (r'add_heading1\(doc,\s*', 'db.h1('),
            (r'add_heading2\(doc,\s*', 'db.h2('),
            (r'add_heading3\(doc,\s*', 'db.h3('),
            (r'add_normal\(doc,\s*', 'db.para('),
            (r'add_bold_normal\(doc,\s*', 'db.bold_para('),
            (r'add_bullet\(doc,\s*', 'db.bullet('),
            (r'add_numbered\(doc,\s*', 'db.numbered('),
            (r'add_command\(doc,\s*', 'db.code_block('),
            (r'add_output\(doc,\s*', 'db.expected_output('),
            (r'add_diagram\(doc,\s*', 'db.add_diagram('),
            (r'add_table\(doc,\s*', 'db.add_table('),
            (r'add_empty\(doc\)', 'db.add_empty()'),
            (r'save_doc\(doc,\s*', '_SKIP_SAVE_('),
        ]
        for pat, repl in b_regex_map:
            result = re.sub(pat, repl, result)
        if '_SKIP_SAVE_(' in result:
            return None
    else:
        # Pattern A/C: use regex word boundaries to avoid substring collisions
        # e.g., 'note(' must not match inside 'production_note('
        sorted_replacements = sorted(replacements.items(), key=lambda x: len(x[0]), reverse=True)
        for old, new in sorted_replacements:
            if old in result:
                func_name = old.rstrip('(').rstrip(' ')
                pat = r'(?<![.\w])' + re.escape(func_name) + r'(?=\()'
                replacement = new.rstrip('(').rstrip(' ')
                result = re.sub(pat, replacement, result)

    return result


def transform_v4_to_v5(v4_path, v5_module_id, title, subtitle, output_filename):
    """Transform a v4 generator to v5 format."""
    with open(v4_path, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    pattern = detect_pattern(content)
    replacements = PATTERN_B_REPLACEMENTS if pattern == 'B' else PATTERN_AC_REPLACEMENTS

    content_start = find_content_start(lines)
    content_lines = lines[content_start:]

    # Transform content lines
    transformed = []
    for line in content_lines:
        result = transform_line(line, pattern, replacements)
        if result is not None:
            # Add indentation for the generate() function body
            if result.strip():
                transformed.append('    ' + result.lstrip())
            else:
                transformed.append('')

    # Get NIST controls
    nist = NIST_MAPPINGS.get(v5_module_id, [])
    nist_lines = '    db.nist_table([\n'
    for ctrl_id, where in nist:
        nist_lines += f"        ('{ctrl_id}', '{where}'),\n"
    nist_lines += '    ])\n'

    # Build the v5 generator
    v5_content = f'''"""
Generates Module {v5_module_id.replace('_', '.')} — {title}
Cybersecurity Engineer & Architect Training Protocol
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def generate():
    db = DocumentBuilder()

{chr(10).join(transformed)}

    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '{output_filename}.docx'),
        os.path.join(base, 'markdown', '{output_filename}.md'),
    )


if __name__ == '__main__':
    generate()
'''
    return v5_content


# ── Mapping table ────────────────────────────────────────────────────
V4_TO_V5 = [
    # (v4_filename, v5_module_id, title, subtitle, output_filename)
    ('generate_1_1_linux_admin.py', '1_1', 'Linux Systems Administration Fundamentals', 'Phase 1', '1.1_Linux-Systems-Admin-Fundamentals-Project'),
    ('generate_linux_hardening_project.py', '1_2', 'Linux Hardening', 'Phase 1', '1.2_Linux-Hardening-Project'),
    ('generate_scripting_project.py', '1_3', 'Scripting Languages', 'Phase 1', '1.3_Scripting-Languages-Project'),
    ('generate_networking_project.py', '2_1', 'Core Networking Concepts', 'Phase 2', '2.1_Core-Networking-Concepts-Project'),
    ('generate_2.2_network_security_project.py', '2_2', 'Network Security Controls', 'Phase 2', '2.2_Network-Security-Controls-Project'),
    ('generate_3.1_cloud_foundations_project.py', '4_1', 'Cloud Platform Foundations', 'Phase 4', '4.1_Cloud-Platform-Foundations-Project'),
    ('generate_3.2_cloud_security_arch_project.py', '4_2', 'Cloud Security Architecture', 'Phase 4', '4.2_Cloud-Security-Architecture-Project'),
    ('generate_3.3_regulated_cloud_project.py', '4_3', 'Government/Regulated Cloud Environments', 'Phase 4', '4.3_Regulated-Cloud-Environments-Project'),
    ('generate_4.1_terraform_project.py', '5_1', 'Terraform', 'Phase 5', '5.1_Terraform-Project'),
    ('generate_4.3_secure_defaults_project.py', '5_3', 'Secure-by-Default Infrastructure Patterns', 'Phase 5', '5.3_Secure-by-Default-Patterns-Project'),
    ('generate_5.1_container_security_project.py', '6_1', 'Container Fundamentals & Security', 'Phase 6', '6.1_Container-Security-Project'),
    ('generate_5.2_kubernetes_security_project.py', '6_2', 'Kubernetes Security', 'Phase 6', '6.2_Kubernetes-Security-Project'),
    ('generate_5.3_container_runtime_project.py', '6_3', 'Container Runtime Protection', 'Phase 6', '6.3_Container-Runtime-Protection-Project'),
    ('generate_6.1_cicd_security_project.py', '7_1', 'CI/CD Pipeline Security', 'Phase 7', '7.1_CICD-Pipeline-Security-Project'),
    ('generate_6.2_appsec_tooling_project.py', '7_2', 'Application Security Tooling', 'Phase 7', '7.2_AppSec-Tooling-Project'),
    ('generate_6.3_supply_chain_project.py', '7_3', 'Software Supply Chain Security', 'Phase 7', '7.3_Supply-Chain-Security-Project'),
    ('generate_7.1_api_security_project.py', '8_1', 'Secure API Design & Integration', 'Phase 8', '8.1_API-Security-Project'),
    ('generate_7_2.py', '8_2', 'Secure Data Handling', 'Phase 8', '8.2_Secure-Data-Handling-Project'),
    ('generate_7_3.py', '8_3', 'Design Pattern Guidance', 'Phase 8', '8.3_Design-Pattern-Guidance-Project'),
    ('generate_8_1.py', '9_1', 'Security Monitoring & Observability', 'Phase 9', '9.1_Security-Monitoring-Project'),
    ('generate_8.2_attack_surface_monitoring_project.py', '9_2', 'Attack Surface Monitoring & Automated Remediation', 'Phase 9', '9.2_Attack-Surface-Monitoring-Project'),
]


def main():
    v4_dir = r'C:\Users\samue\OneDrive\Project_\Projects\cybersec_engineer_v4\generators'
    v5_dir = r'C:\Users\samue\OneDrive\Project_\Projects\cybersecurity_engineer_v5\generators'

    for v4_file, module_id, title, subtitle, output_name in V4_TO_V5:
        v4_path = os.path.join(v4_dir, v4_file)
        v5_path = os.path.join(v5_dir, f'generate_{module_id}.py')

        if not os.path.exists(v4_path):
            print(f'SKIP (not found): {v4_file}')
            continue

        print(f'Transforming {v4_file} -> generate_{module_id}.py ...')
        try:
            v5_content = transform_v4_to_v5(v4_path, module_id, title, subtitle, output_name)
            with open(v5_path, 'w', encoding='utf-8') as f:
                f.write(v5_content)
            print(f'  OK -> {v5_path}')
        except Exception as e:
            print(f'  FAILED: {e}')


if __name__ == '__main__':
    main()
