from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import re

# Create a new Document
doc = Document()

# Add title
title = doc.add_heading('FreeRTOS Analysis and Interview Guide', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Read the markdown file
with open('FreeRTOS_Interview_Guide.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Parse markdown and add to document
lines = content.split('\n')
in_code_block = False
code_content = []

for line in lines:
    # Code blocks
    if line.startswith('```'):
        if not in_code_block:
            in_code_block = True
            code_content = []
        else:
            in_code_block = False
            # Add code block
            if code_content:
                p = doc.add_paragraph()
                run = p.add_run('\n'.join(code_content))
                run.font.name = 'Courier New'
                run.font.size = Pt(9)
                p.style = 'No Spacing'
            code_content = []
        continue

    if in_code_block:
        code_content.append(line)
        continue

    # Headers
    if line.startswith('# '):
        doc.add_heading(line[2:], level=1)
    elif line.startswith('## '):
        doc.add_heading(line[3:], level=2)
    elif line.startswith('### '):
        doc.add_heading(line[4:], level=3)
    elif line.startswith('#### '):
        doc.add_heading(line[5:], level=4)
    # Tables
    elif line.startswith('|'):
        # Simple table handling - just add as paragraph
        if line.strip():
            doc.add_paragraph(line)
    # Horizontal rule
    elif line.startswith('---'):
        doc.add_paragraph('_' * 50)
    # Bold text
    elif '**' in line:
        p = doc.add_paragraph()
        parts = line.split('**')
        for i, part in enumerate(parts):
            if i % 2 == 1:
                run = p.add_run(part)
                run.bold = True
            else:
                p.add_run(part)
    # Italic text
    elif '*' in line and not line.startswith('*'):
        p = doc.add_paragraph()
        parts = line.split('*')
        for i, part in enumerate(parts):
            if i % 2 == 1:
                run = p.add_run(part)
                run.italic = True
            else:
                p.add_run(part)
    # Code inline
    elif '`' in line:
        p = doc.add_paragraph()
        parts = line.split('`')
        for i, part in enumerate(parts):
            if i % 2 == 1:
                run = p.add_run(part)
                run.font.name = 'Courier New'
                run.font.size = Pt(10)
            else:
                p.add_run(part)
    # Empty line
    elif line.strip() == '':
        doc.add_paragraph()
    # Regular paragraph
    elif line.strip():
        doc.add_paragraph(line)

# Save the document
doc.save('FreeRTOS_Interview_Guide.docx')
print("Document created successfully: FreeRTOS_Interview_Guide.docx")
