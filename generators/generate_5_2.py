"""
Generates Module 5.2 — Policy-as-Code & Compliance Automation
Cybersecurity Engineer & Architect Training Protocol

Adapted from the GRC Automation Engineer Module 5.1 Policy-as-Code project.
Reads the pre-built markdown and converts via DocumentBuilder.
"""

import os
import sys
import re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_helper import DocumentBuilder


def parse_md_to_builder(db, md_path):
    """Parse a markdown file and replay its content through DocumentBuilder."""
    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        line = lines[i].rstrip('\n')

        # Headings (check longest prefix first)
        if line.startswith('#### '):
            db.h3(line[5:])
            i += 1
            continue
        if line.startswith('### '):
            db.h2(line[4:])
            i += 1
            continue
        if line.startswith('## '):
            db.h1(line[3:])
            i += 1
            continue
        if line.startswith('# '):
            db.add_title(line[2:])
            i += 1
            continue

        # Code blocks
        if line.startswith('```'):
            lang = line[3:].strip() or 'bash'
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].rstrip('\n').startswith('```'):
                code_lines.append(lines[i].rstrip('\n'))
                i += 1
            i += 1  # skip closing ```
            db.code_block(code_lines, lang)
            continue

        # Blockquotes
        if line.startswith('> '):
            content = line[2:]
            if '\u25b6 YOUR TURN' in content:
                text = re.sub(r'\*?\*?\u25b6 YOUR TURN:?\*?\*?\s*', '', content).strip()
                db.action_box(text)
            elif '\u2705 CHECKPOINT' in content:
                text = re.sub(r'\*?\*?\u2705 CHECKPOINT:?\*?\*?\s*', '', content).strip()
                db.checkpoint(text)
            elif '\U0001f3ed IN PRODUCTION' in content:
                text = content.strip('*').replace('\U0001f3ed IN PRODUCTION: ', '').strip()
                db.production_note(text)
            elif '\U0001f4f0 REAL-WORLD' in content:
                text = content.strip('*').replace('\U0001f4f0 REAL-WORLD: ', '').strip()
                db.incident_ref(text)
            elif content.strip('* ') and len(content.strip('* ')) > 0:
                stripped = content.strip('* ')
                try:
                    if stripped and ord(stripped[0]) > 0x1F000:
                        emoji = stripped[0]
                        text = stripped[2:].strip()
                        db.note(emoji, text)
                    else:
                        db.para(content)
                except (TypeError, IndexError):
                    db.para(content)
            else:
                db.para(content)
            i += 1
            continue

        # Tables
        if '|' in line and i + 1 < len(lines) and '---' in lines[i + 1]:
            headers = [c.strip() for c in line.split('|')[1:-1]]
            if headers:
                i += 2  # skip header and separator
                rows = []
                while i < len(lines) and '|' in lines[i] and lines[i].strip():
                    row = [c.strip() for c in lines[i].split('|')[1:-1]]
                    rows.append(row)
                    i += 1
                db.add_table(headers, rows)
                continue

        # Bullet points
        if line.startswith('- '):
            db.bullet(line[2:])
            i += 1
            continue

        # Numbered lists
        if re.match(r'^\d+\. ', line):
            text = re.sub(r'^\d+\. ', '', line)
            db.numbered(text)
            i += 1
            continue

        # Bold paragraphs
        if line.startswith('**') and line.endswith('**') and len(line) > 4:
            db.bold_para(line.strip('*'))
            i += 1
            continue

        # Regular paragraphs (skip blank lines)
        if line.strip():
            db.para(line)

        i += 1


def generate():
    db = DocumentBuilder()

    # Read the source markdown
    source_md = (
        r'C:\Users\samue\OneDrive\Project_\Projects\AI Projects - Copy'
        r'\grc_automation_engineer_v1\Module-5-1-Policy-as-Code-Fundamentals-Project.md'
    )

    if os.path.exists(source_md):
        parse_md_to_builder(db, source_md)
    else:
        # Fallback: create minimal project
        db.add_title('Policy-as-Code & Compliance Automation')
        db.para('Module 5.2 — Cybersecurity Engineer & Architect Training Protocol | Phase 5: Infrastructure as Code & Secure-by-Default Patterns')
        db.add_empty()
        db.h1('Project Overview')
        db.para('This project covers OPA/Rego policy language, writing policies for NIST 800-53 controls, Docker and Kubernetes security checks, multi-cloud policy comparison, and automated compliance reporting.')

    # Add NIST 800-53 controls table
    db.nist_table([
        ('AC-6', 'IAM least-privilege policy checks'),
        ('SC-28', 'Encryption at rest validation'),
        ('CM-7', 'Least functionality enforcement'),
        ('CM-6', 'Configuration settings validation'),
        ('SC-7', 'Kubernetes namespace isolation'),
        ('AC-3', 'Docker and application access enforcement'),
    ])

    # Save
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '5.2_Policy-as-Code-Compliance-Automation-Project.docx'),
        os.path.join(base, 'markdown', '5.2_Policy-as-Code-Compliance-Automation-Project.md'),
    )


if __name__ == '__main__':
    generate()
