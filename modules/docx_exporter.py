import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

import re

def clean_markdown(text):
    # Remove ANY number of stars anywhere
    text = re.sub(r'\*+', '', text)

    # Remove markdown bold/italic leftovers
    text = re.sub(r'__+', '', text)

    # Remove backticks
    text = text.replace("`", "")

    return text

def export_to_docx(topic, abstract_text, full_paper, references):

    document = Document()

    # ---- Margins (0.79 inch all sides) ----
    section = document.sections[0]
    section.top_margin = Inches(0.79)
    section.bottom_margin = Inches(0.79)
    section.left_margin = Inches(0.79)
    section.right_margin = Inches(0.79)

    # ---- Font helper ----
    def apply_font(paragraph, size=12, bold=False):
        for run in paragraph.runs:
            run.font.name = "Times New Roman"
            run._element.rPr.rFonts.set(qn('w:eastAsia'), "Times New Roman")
            run.font.size = Pt(size)
            run.bold = bold
            run.font.color.rgb = RGBColor(0, 0, 0)

    # =====================================================
    # TITLE (H1)
    # =====================================================
    title = document.add_heading(topic, level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    apply_font(title, size=16, bold=True)

    # =====================================================
    # ABSTRACT + KEYWORDS CLEANING
    # =====================================================

    text = abstract_text

    # Remove bold markdown
    text = text.replace("**", "")

    # Remove abstract labels
    text = re.sub(r'(?i)abstract:?', '', text)

    # Extract keywords using regex
    keyword_match = re.search(r'(?i)keywords?:?\s*(.*)', text, re.DOTALL)

    keywords = ""
    if keyword_match:
        keywords_block = keyword_match.group(1)

        # Remove line breaks and extra spaces
        keywords_list = [
            k.strip()
            for k in re.split(r'[\n,]+', keywords_block)
            if k.strip()
        ]

        keywords = ", ".join(keywords_list)

        # Remove keywords block from abstract
        text = text[:keyword_match.start()].strip()

    abstract_body = text.strip()

    # =====================================================
    # ABSTRACT (H2)
    # =====================================================
    abs_heading = document.add_heading("Abstract", level=2)
    apply_font(abs_heading, size=14, bold=True)

    abs_para = document.add_paragraph(abstract_body, style="Body Text")
    abs_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    abs_para.paragraph_format.line_spacing = 1.5
    apply_font(abs_para, size=12)

    # =====================================================
    # KEYWORDS (ALWAYS H2, BLACK, BOLD)
    # =====================================================
    if keywords:
        kw_heading = document.add_heading("Keywords", level=2)
        apply_font(kw_heading, size=14, bold=True)

        kw_para = document.add_paragraph(keywords, style="Body Text")
        kw_para.paragraph_format.line_spacing = 1.5
        kw_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        apply_font(kw_para, size=12)

   # =====================================================
    # MAIN PAPER BODY (NUMBERED HEADINGS)
    # =====================================================

    section_counter = 0
    subsection_counter = 0

    lines = full_paper.split("\n")

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Section titles
        if line.startswith("# "):
            section_counter += 1
            subsection_counter = 0

            title_text = f"{section_counter}. {line.replace('#', '').strip()}"
            sec = document.add_heading(title_text, level=2)
            apply_font(sec, size=14, bold=True)

        # Subsections
        elif line.startswith("##"):
            subsection_counter += 1

            subtitle_text = f"{section_counter}.{subsection_counter} {line.replace('##', '').strip()}"
            sub = document.add_heading(subtitle_text, level=3)
            apply_font(sub, size=12, bold=True)

        # Normal paragraphs
        else:
            para = document.add_paragraph(line, style="Body Text")
            para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            para.paragraph_format.line_spacing = 1.5
            apply_font(para, size=12)

    # =====================================================
    # REFERENCES (REMOVE ALL LINKS)
    # =====================================================

    ref_heading = document.add_heading("References", level=2)
    apply_font(ref_heading, size=14, bold=True)

    # Remove all URLs and DOI links
    # Remove URLs
    clean_refs = re.sub(r'http\S+', '', references)

    # Remove DOI
    clean_refs = re.sub(r'doi:\s*\S+', '', clean_refs, flags=re.IGNORECASE)

    # Remove markdown asterisks (italic markers)
    clean_refs = clean_refs.replace("*", "")

    abstract_text = clean_markdown(abstract_text)
    full_paper = clean_markdown(full_paper)
    references = clean_markdown(references)

    ref_para = document.add_paragraph(clean_refs.strip(), style="Body Text")
    ref_para.paragraph_format.line_spacing = 1.5
    ref_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    apply_font(ref_para, size=12)

    document.save("outputs/research_paper.docx")