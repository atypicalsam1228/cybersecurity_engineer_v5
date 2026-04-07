"""
Shared DocumentBuilder for Cybersecurity Engineer v5 Training Projects.
Produces both .docx and .md output simultaneously.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


class DocumentBuilder:
    """Builds a training project document in both .docx and .md format."""

    def __init__(self):
        self.doc = Document()
        self.md_lines = []
        self._apply_styles()

    # ── Style overrides ──────────────────────────────────────────────
    def _apply_styles(self):
        style = self.doc.styles['Title']
        style.font.size = Pt(24)
        style.font.color.rgb = RGBColor(0, 51, 102)

        for level, size, color in [
            ('Heading 1', 18, RGBColor(0, 51, 102)),
            ('Heading 2', 14, RGBColor(0, 80, 140)),
            ('Heading 3', 12, RGBColor(0, 100, 160)),
        ]:
            s = self.doc.styles[level]
            s.font.size = Pt(size)
            s.font.color.rgb = color

    # ── Internal helpers ─────────────────────────────────────────────
    def _md(self, text=''):
        self.md_lines.append(text)

    def _apply_shading(self, paragraph, color='F3F3F3'):
        pPr = paragraph._element.get_or_add_pPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'solid')
        shd.set(qn('w:color'), color)
        shd.set(qn('w:fill'), color)
        pPr.append(shd)

    # ── Headings ─────────────────────────────────────────────────────
    def add_title(self, text):
        self.doc.add_heading(text, level=0)
        self._md(f'# {text}')
        self._md()

    def h1(self, text):
        self.doc.add_heading(text, level=1)
        self._md(f'## {text}')
        self._md()

    def h2(self, text):
        self.doc.add_heading(text, level=2)
        self._md(f'### {text}')
        self._md()

    def h3(self, text):
        self.doc.add_heading(text, level=3)
        self._md(f'#### {text}')
        self._md()

    # ── Text ─────────────────────────────────────────────────────────
    def para(self, text):
        p = self.doc.add_paragraph(text)
        for r in p.runs:
            r.font.size = Pt(11)
        if text:
            self._md(text)
            self._md()
        return p

    def bold_para(self, text):
        p = self.doc.add_paragraph()
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(11)
        self._md(f'**{text}**')
        self._md()
        return p

    def bullet(self, text):
        p = self.doc.add_paragraph(text, style='List Bullet')
        p.paragraph_format.space_after = Pt(2)
        for r in p.runs:
            r.font.size = Pt(11)
        self._md(f'- {text}')
        return p

    def numbered(self, text):
        p = self.doc.add_paragraph(text, style='List Number')
        for r in p.runs:
            r.font.size = Pt(11)
        self._md(f'1. {text}')
        return p

    # ── Code and output ──────────────────────────────────────────────
    def code_block(self, lines, lang='bash'):
        text_lines = lines if isinstance(lines, list) else lines.split('\n')
        for line in text_lines:
            p = self.doc.add_paragraph()
            run = p.add_run(line)
            run.font.name = 'Consolas'
            run.font.size = Pt(10)
            run.font.color.rgb = RGBColor(30, 30, 30)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            self._apply_shading(p)
        self.doc.add_paragraph('')
        text = '\n'.join(text_lines)
        self._md(f'```{lang}')
        self._md(text)
        self._md('```')
        self._md()

    def expected_output(self, lines):
        text_lines = lines if isinstance(lines, list) else lines.split('\n')
        for line in text_lines:
            p = self.doc.add_paragraph()
            run = p.add_run(line)
            run.font.name = 'Consolas'
            run.font.size = Pt(9)
            run.font.color.rgb = RGBColor(0, 100, 0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            self._apply_shading(p, 'F0F8F0')
        self.doc.add_paragraph('')
        text = '\n'.join(text_lines)
        self._md('```')
        self._md(text)
        self._md('```')
        self._md()

    def output_label(self):
        p = self.doc.add_paragraph()
        run = p.add_run('Expected Output:')
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0, 100, 0)
        self._md('**Expected Output:**')
        self._md()
        return p

    # ── Interactive elements ─────────────────────────────────────────
    def action_box(self, text):
        p = self.doc.add_paragraph()
        run = p.add_run(f'\u25b6 YOUR TURN: {text}')
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 80, 160)
        self._md(f'> **\u25b6 YOUR TURN:** {text}')
        self._md()
        return p

    def checkpoint(self, text):
        p = self.doc.add_paragraph()
        run = p.add_run(f'\u2705 CHECKPOINT: {text}')
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 120, 60)
        self._md(f'> **\u2705 CHECKPOINT:** {text}')
        self._md()
        return p

    def note(self, emoji, text):
        p = self.doc.add_paragraph()
        run = p.add_run(f'{emoji} ')
        run.font.size = Pt(11)
        run = p.add_run(text)
        run.font.size = Pt(11)
        run.font.italic = True
        self._md(f'> {emoji} *{text}*')
        self._md()
        return p

    def production_note(self, text):
        p = self.doc.add_paragraph()
        run = p.add_run(f'\U0001f3ed IN PRODUCTION: {text}')
        run.font.size = Pt(10)
        run.font.italic = True
        run.font.color.rgb = RGBColor(100, 100, 100)
        self._md(f'> *\U0001f3ed IN PRODUCTION: {text}*')
        self._md()
        return p

    def incident_ref(self, text):
        p = self.doc.add_paragraph()
        run = p.add_run(f'\U0001f4f0 REAL-WORLD: {text}')
        run.font.size = Pt(10)
        run.font.italic = True
        run.font.color.rgb = RGBColor(140, 80, 0)
        self._md(f'> *\U0001f4f0 REAL-WORLD: {text}*')
        self._md()
        return p

    # ── Diagrams ─────────────────────────────────────────────────────
    def add_diagram(self, text):
        lines = text.split('\n') if isinstance(text, str) else text
        for line in lines:
            p = self.doc.add_paragraph()
            run = p.add_run(line)
            run.font.name = 'Consolas'
            run.font.size = Pt(10)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(0)
        self.doc.add_paragraph('')
        text_str = '\n'.join(lines) if isinstance(text, list) else text
        self._md('```text')
        self._md(text_str)
        self._md('```')
        self._md()

    # ── Summary ──────────────────────────────────────────────────────
    def summary_list(self, items):
        self.para('')
        p = self.doc.add_paragraph()
        run = p.add_run('Key Takeaways:')
        run.bold = True
        run.font.size = Pt(11)
        self._md('**Key Takeaways:**')
        self._md()
        for item in items:
            self.bullet(item)
        self._md()

    # ── Tables ───────────────────────────────────────────────────────
    def add_table(self, headers, rows):
        table = self.doc.add_table(rows=1, cols=len(headers))
        table.style = 'Light Grid Accent 1'
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, h in enumerate(headers):
            cell = table.rows[0].cells[i]
            cell.text = h
            for p in cell.paragraphs:
                for r in p.runs:
                    r.bold = True
                    r.font.size = Pt(10)
        for row_data in rows:
            row = table.add_row()
            for i in range(len(headers)):
                val = row_data[i] if i < len(row_data) else ''
                row.cells[i].text = str(val)
                for p in row.cells[i].paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(10)
        self.doc.add_paragraph('')
        self._md('| ' + ' | '.join(headers) + ' |')
        self._md('| ' + ' | '.join(['---'] * len(headers)) + ' |')
        for row_data in rows:
            self._md('| ' + ' | '.join(str(v) for v in row_data) + ' |')
        self._md()
        return table

    def nist_table(self, controls):
        """Render NIST 800-53 Controls Covered table.

        Args:
            controls: list of (control_id, where_tested) tuples.
                      Control names are looked up from nist_controls.py.
        """
        from nist_controls import NIST_CONTROLS
        self.h2('NIST 800-53 Controls Covered')
        rows = []
        for ctrl_id, where in controls:
            name = NIST_CONTROLS.get(ctrl_id, ctrl_id)
            rows.append((ctrl_id, name, where))
        self.add_table(['Control', 'Name', 'Where Addressed'], rows)

    # ── Spacing ──────────────────────────────────────────────────────
    def add_empty(self):
        self.doc.add_paragraph('')
        self._md()

    # ── Save ─────────────────────────────────────────────────────────
    def save(self, docx_path, md_path):
        self.doc.save(docx_path)
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(self.md_lines))
        print(f'  DOCX: {docx_path}')
        print(f'  MD:   {md_path}')
