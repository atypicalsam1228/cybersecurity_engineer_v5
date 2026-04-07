"""
Generates Module 8.2 — Secure Data Handling
Cybersecurity Engineer & Architect Training Protocol

Reads the pre-built markdown from v4 and converts via DocumentBuilder.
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

        # Headings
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
            i += 1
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
            else:
                stripped = content.strip('* ')
                try:
                    if stripped and ord(stripped[0]) > 0x1F000:
                        db.note(stripped[0], stripped[2:].strip())
                    else:
                        db.para(content)
                except (TypeError, IndexError):
                    db.para(content)
            i += 1
            continue

        # Tables
        if '|' in line and i + 1 < len(lines) and '---' in lines[i + 1]:
            headers = [c.strip() for c in line.split('|')[1:-1]]
            if headers:
                i += 2
                rows = []
                while i < len(lines) and '|' in lines[i] and lines[i].strip():
                    row = [c.strip() for c in lines[i].split('|')[1:-1]]
                    rows.append(row)
                    i += 1
                db.add_table(headers, rows)
                continue

        # Bullets
        if line.startswith('- '):
            db.bullet(line[2:])
            i += 1
            continue

        # Numbered
        if re.match(r'^\d+\. ', line):
            db.numbered(re.sub(r'^\d+\. ', '', line))
            i += 1
            continue

        # Bold
        if line.startswith('**') and line.endswith('**') and len(line) > 4:
            db.bold_para(line.strip('*'))
            i += 1
            continue

        # Regular text
        if line.strip():
            db.para(line)

        i += 1


def generate():
    db = DocumentBuilder()

    v4_md = r'C:\Users\samue\OneDrive\Project_\Projects\cybersec_engineer_v4\wordocs\7.2_Secure-Data-Handling-Project.md'

    if os.path.exists(v4_md):
        parse_md_to_builder(db, v4_md)
    else:
        db.add_title('Secure Data Handling')
        db.para('Module 8.2 \u2014 Cybersecurity Engineer & Architect Training Protocol | Phase 8')

    db.nist_table([
        ('SC-28', 'Encryption at rest implementation'),
        ('SC-12', 'Key rotation and management'),
        ('SC-8', 'TLS/mTLS encryption in transit'),
        ('AC-3', 'Data access controls and classification'),
    ])

    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db.save(
        os.path.join(base, 'docx', '8.2_Secure-Data-Handling-Project.docx'),
        os.path.join(base, 'markdown', '8.2_Secure-Data-Handling-Project.md'),
    )


if __name__ == '__main__':
    generate()
