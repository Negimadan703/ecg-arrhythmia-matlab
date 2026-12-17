"""
Build PROJECT_REPORT.docx and PROJECT_REPORT.pdf from PROJECT_REPORT.md.

Requires: python-docx, Microsoft Word (for PDF export), PyMuPDF (optional page count).
Run from anywhere: python tools/build_report.py
"""
from __future__ import annotations
import io, os, re, sys, datetime
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn, nsdecls

REPO = Path(__file__).resolve().parents[1]
MD = REPO / "PROJECT_REPORT.md"
DOCX = REPO / "PROJECT_REPORT.docx"
PDF = REPO / "PROJECT_REPORT.pdf"

NAVY = RGBColor(0x12, 0x35, 0x5B)
GREY = RGBColor(0x5A, 0x6B, 0x7B)
BLACK = RGBColor(0x00, 0x00, 0x00)
CODE_BG = "F2F5F8"

CODE_FILES = [
    ("software/src/ecg_rpeak_hr.m", "Main pipeline (ecg_rpeak_hr.m)"),
    ("software/src/detect_rpeaks.m", "R-peak detector (detect_rpeaks.m)"),
    ("software/src/compute_hr.m", "RR/heart-rate computation (compute_hr.m)"),
    ("software/src/make_synthetic_ecg.m", "Synthetic demo/test signal (make_synthetic_ecg.m)"),
    ("software/run_demo.m", "Demo runner (run_demo.m)"),
    ("testing/test_rpeak_detection.m", "Automated tests (test_rpeak_detection.m)"),
]


def set_run_font(run, name="Times New Roman", size=12, bold=False, italic=False, color=BLACK, caps=False):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    run.font.all_caps = caps


def set_para_format(p, before=0, after=6, line=None, align=None, indent=None, first=None, keep=False, keep_next=False):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if line is None:
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    elif isinstance(line, float):
        pf.line_spacing = line
    if align is not None:
        p.alignment = align
    if indent is not None:
        pf.left_indent = Inches(indent)
    if first is not None:
        pf.first_line_indent = Inches(first)
    pf.keepWithNext = keep_next
    pf.keepTogether = keep


def shade_cell(cell, color_hex):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color_hex)
    tcPr.append(shd)


def set_cell_margins(cell, top=50, bottom=50, start=100, end=100):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for name, val in [("top", top), ("bottom", bottom), ("left", start), ("right", end)]:
        node = OxmlElement(f"w:{name}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_para(doc, text="", style="Normal", size=12, bold=False, italic=False, color=BLACK,
             align=None, before=0, after=6, indent=None, first=None, keep_next=False, font="Times New Roman", caps=False):
    p = doc.add_paragraph(style=style)
    if text:
        run = p.add_run(text)
        set_run_font(run, name=font, size=size, bold=bold, italic=italic, color=color, caps=caps)
    set_para_format(p, before=before, after=after, align=align, indent=indent, first=first, keep_next=keep_next)
    return p


def add_mixed_para(doc, segments, style="Normal", align=None, before=0, after=6, indent=None, first=None, size=12):
    p = doc.add_paragraph(style=style)
    for seg in segments:
        text = seg.get("text", "")
        run = p.add_run(text)
        set_run_font(run, size=seg.get("size", size), bold=seg.get("bold", False),
                     italic=seg.get("italic", False), color=seg.get("color", BLACK),
                     font=seg.get("font", "Times New Roman"))
    set_para_format(p, before=before, after=after, align=align, indent=indent, first=first)
    return p


def add_page_break(doc):
    doc.add_page_break()


def add_page_number(paragraph, fmt="decimal"):
    # add simple PAGE field
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    r = OxmlElement("w:r")
    t = OxmlElement("w:t")
    t.text = "1"
    r.append(t)
    fld.append(r)
    paragraph._p.append(fld)


def set_page_number_start(section, start=1, fmt="decimal"):
    sectPr = section._sectPr
    pgNumType = sectPr.find(qn("w:pgNumType"))
    if pgNumType is None:
        pgNumType = OxmlElement("w:pgNumType")
        sectPr.append(pgNumType)
    pgNumType.set(qn("w:start"), str(start))
    pgNumType.set(qn("w:fmt"), fmt)


def add_toc(paragraph):
    fldChar1 = OxmlElement("w:fldChar"); fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText"); instrText.set(qn("xml:space"), "preserve")
    instrText.text = ' TOC \\o "1-3" \\h \\z \\u '
    fldCharSep = OxmlElement("w:fldChar"); fldCharSep.set(qn("w:fldCharType"), "separate")
    run1 = OxmlElement("w:r"); run1.append(fldChar1)
    run2 = OxmlElement("w:r"); run2.append(instrText)
    run3 = OxmlElement("w:r")
    t = OxmlElement("w:t"); t.text = "Right-click and select 'Update Field' to generate the table of contents."
    run3.append(t)
    fldChar2 = OxmlElement("w:fldChar"); fldChar2.set(qn("w:fldCharType"), "end")
    run4 = OxmlElement("w:r"); run4.append(fldChar2)
    paragraph._p.extend([run1, run2, run3, run4])


def add_field(paragraph, instruction, placeholder=""):
    fldChar1 = OxmlElement("w:fldChar"); fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText"); instrText.set(qn("xml:space"), "preserve")
    instrText.text = instruction
    fldCharSep = OxmlElement("w:fldChar"); fldCharSep.set(qn("w:fldCharType"), "separate")
    fldCharEnd = OxmlElement("w:fldChar"); fldCharEnd.set(qn("w:fldCharType"), "end")
    r1 = OxmlElement("w:r"); r1.append(fldChar1)
    r2 = OxmlElement("w:r"); r2.append(instrText)
    r3 = OxmlElement("w:r"); t = OxmlElement("w:t"); t.text = placeholder; r3.append(t)
    r4 = OxmlElement("w:r"); r4.append(fldCharEnd)
    paragraph._p.extend([r1, r2, r3, r4])


def add_caption(doc, text, label="Figure"):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"{label} ")
    set_run_font(run, size=10.5, italic=True, color=GREY)
    # SEQ field
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = f" SEQ {label} \\* ARABIC "
    fldsep = OxmlElement("w:fldChar"); fldsep.set(qn("w:fldCharType"), "separate")
    rnum = OxmlElement("w:r"); tnum = OxmlElement("w:t"); tnum.text = "?"; rnum.append(tnum)
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
    for node in (fld1, instr, fldsep):
        r = OxmlElement("w:r"); r.append(node); p._p.append(r)
    p._p.append(rnum)
    rEnd = OxmlElement("w:r"); rEnd.append(fld2); p._p.append(rEnd)
    run2 = p.add_run(f": {text}")
    set_run_font(run2, size=10.5, italic=True, color=GREY)
    set_para_format(p, before=2, after=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    return p


def set_border(paragraph, top=False, bottom=False, left=False, right=False, color="12355B", sz=8):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    for side, on in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        el = OxmlElement(f"w:{side}")
        if on:
            el.set(qn("w:val"), "single"); el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), "4"); el.set(qn("w:color"), color)
        else:
            el.set(qn("w:val"), "nil")
        pBdr.append(el)
    pPr.append(pBdr)


def add_image(doc, rel_path, width_in=5.8, caption=None, label="Figure"):
    p = REPO / rel_path
    if not p.exists():
        add_para(doc, f"[Image not found: {rel_path}]", italic=True, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER)
        return
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run()
    run.add_picture(str(p), width=Inches(width_in))
    set_para_format(para, before=6, after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    if caption:
        add_caption(doc, caption, label=label)


def parse_md_table(lines, start):
    rows = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        rows.append(row)
        i += 1
    # drop separator
    if len(rows) >= 2 and all(re.match(r'^:?-{3,}:?$', c.replace(' ','')) for c in rows[1]):
        rows.pop(1)
    return rows, i


def style_table(table):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else tbl.add_tblPr()
    borders = OxmlElement("w:tblBorders")
    for name in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        b = OxmlElement(f"w:{name}")
        b.set(qn("w:val"), "single"); b.set(qn("w:sz"), "4")
        b.set(qn("w:space"), "0"); b.set(qn("w:color"), "999999")
        borders.append(b)
    tblPr.append(borders)
    for r_idx, row in enumerate(table.rows):
        for cell in row.cells:
            set_cell_margins(cell, top=40, bottom=40, start=90, end=90)
            if r_idx == 0:
                shade_cell(cell, "D6E4F0")
            for para in cell.paragraphs:
                for run in para.runs:
                    set_run_font(run, size=10.5, bold=(r_idx == 0), color=NAVY if r_idx == 0 else BLACK)
                set_para_format(para, before=1, after=1, line=1.15)


def add_md_table(doc, rows):
    if not rows:
        return
    cols = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=cols)
    t.style = "Table Grid"
    for i, row in enumerate(rows):
        for j in range(cols):
            text = row[j] if j < len(row) else ""
            cell = t.cell(i, j)
            cell.text = ""
            # handle inline bold/code minimally
            p = cell.paragraphs[0]
            add_inline_runs(p, text, size=10.5, bold=(i == 0))
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    style_table(t)
    doc.add_paragraph()  # spacing


def add_inline_runs(paragraph, text, size=11, bold=False, italic=False, color=BLACK, font="Times New Roman"):
    # minimal inline markdown: **bold**, *italic*, `code`, [text](url)
    pattern = re.compile(r'(\*\*(.+?)\*\*|\*(.+?)\*|`(.+?)`|\[(.+?)\]\((.+?)\))')
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            run = paragraph.add_run(text[pos:m.start()])
            set_run_font(run, name=font, size=size, bold=bold, italic=italic, color=color)
        if m.group(2) is not None:
            run = paragraph.add_run(m.group(2)); set_run_font(run, name=font, size=size, bold=True, italic=italic, color=color)
        elif m.group(3) is not None:
            run = paragraph.add_run(m.group(3)); set_run_font(run, name=font, size=size, bold=bold, italic=True, color=color)
        elif m.group(4) is not None:
            run = paragraph.add_run(m.group(4)); set_run_font(run, name="Consolas", size=size, bold=bold, italic=italic, color=RGBColor(0x33,0x33,0x33))
        elif m.group(5) is not None:
            run = paragraph.add_run(m.group(5)); set_run_font(run, name=font, size=size, bold=bold, italic=italic, color=RGBColor(0x05,0x5A,0x8C))
        pos = m.end()
    if pos < len(text):
        run = paragraph.add_run(text[pos:])
        set_run_font(run, name=font, size=size, bold=bold, italic=italic, color=color)
    if not paragraph.runs:
        run = paragraph.add_run("")
        set_run_font(run, name=font, size=size, bold=bold, italic=italic, color=color)


def add_code_block(doc, code, filename=None):
    if filename:
        p = doc.add_paragraph()
        run = p.add_run(filename)
        set_run_font(run, name="Consolas", size=9, bold=True, color=NAVY)
        set_para_format(p, before=6, after=0)
        shade_para(p, "D6E4F0")
    for line in code.rstrip("\n").split("\n"):
        p = doc.add_paragraph()
        # preserve spaces
        run = p.add_run(line if line else " ")
        set_run_font(run, name="Consolas", size=8.5, color=BLACK)
        set_para_format(p, before=0, after=0, line=1.0)
        shade_para(p, CODE_BG)
        p.paragraph_format.left_indent = Cm(0.2)
    doc.add_paragraph()  # spacing


def shade_para(paragraph, color_hex):
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), color_hex)
    pPr.append(shd)


def add_bullet(doc, text, level=0):
    p = doc.add_paragraph(style="List Bullet")
    p.clear()
    add_inline_runs(p, text, size=11)
    set_para_format(p, before=0, after=2, indent=0.3 + level*0.3)
    p.paragraph_format.left_indent = Inches(0.3 + level * 0.3)
    # manual bullet char for reliability
    p._p.get_or_add_pPr()
    return p


def add_numbered(doc, text, num, level=0):
    p = doc.add_paragraph()
    add_inline_runs(p, f"{num}. {text}", size=11)
    set_para_format(p, before=0, after=2, indent=0.3 + level*0.3)
    return p


def heading(doc, text, level=1):
    sizes = {1: 16, 2: 13, 3: 12}
    p = doc.add_paragraph()
    run = p.add_run(text)
    set_run_font(run, size=sizes.get(level, 12), bold=True, color=NAVY)
    set_para_format(p, before=10 if level==1 else 8, after=4, keep_next=True)
    if level == 1:
        set_border(p, bottom=True, color="12355B", sz=6)
    p.style = doc.styles[f"Heading {level}"]
    # re-apply font after style
    for r in p.runs:
        set_run_font(r, size=sizes.get(level, 12), bold=True, color=NAVY)
    return p


def setup_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(12)
    pf = normal.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(6)
    # heading styles
    for i, sz in [(1,16),(2,13),(3,12)]:
        s = doc.styles[f"Heading {i}"]
        s.font.name = "Times New Roman"
        s._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        s.font.size = Pt(sz)
        s.font.bold = True
        s.font.color.rgb = NAVY
        s.paragraph_format.space_before = Pt(10 if i==1 else 6)
        s.paragraph_format.space_after = Pt(4)
        s.paragraph_format.keepWithNext = True
    # caption
    if "Caption" in doc.styles:
        s = doc.styles["Caption"]
        s.font.name = "Times New Roman"
        s.font.size = Pt(10.5)
        s.font.italic = True
        s.font.color.rgb = GREY


def configure_section(section, margins=(1.5,1,1,1)):
    section.page_width = Inches(8.27)   # A4
    section.page_height = Inches(11.69)
    section.left_margin = Inches(margins[0])
    section.right_margin = Inches(margins[1])
    section.top_margin = Inches(margins[2])
    section.bottom_margin = Inches(margins[3])


def add_centered(doc, text, size=12, bold=False, italic=False, color=BLACK, before=0, after=6, caps=False, font="Times New Roman"):
    return add_para(doc, text, size=size, bold=bold, italic=italic, color=color,
                    align=WD_ALIGN_PARAGRAPH.CENTER, before=before, after=after, caps=caps, font=font)


def build_cover(doc):
    for _ in range(1):
        add_para(doc, "", after=0, before=0)
    add_centered(doc, "A MINI PROJECT REPORT", size=13, bold=True, color=NAVY, before=12, after=6, caps=True)
    add_centered(doc, "ON", size=12, bold=True, before=0, after=6)
    add_centered(doc, "ARRHYTHMIA DETECTION AND CLASSIFICATION USING ECG", size=18, bold=True, color=NAVY, before=6, after=2, caps=True)
    add_centered(doc, "WITH MACHINE LEARNING (MATLAB)", size=18, bold=True, color=NAVY, before=0, after=18, caps=True)

    add_centered(doc, "Submitted in partial fulfilment of the requirements for the award of the degree of", size=11, italic=True, before=6, after=6)
    add_centered(doc, "BACHELOR OF TECHNOLOGY", size=14, bold=True, color=NAVY, before=0, after=2)
    add_centered(doc, "in", size=11, italic=True, before=0, after=2)
    add_centered(doc, "ELECTRONICS AND COMMUNICATION ENGINEERING", size=13, bold=True, color=NAVY, before=0, after=18)

    add_centered(doc, "Submitted by", size=11, bold=True, before=6, after=6)
    # names table
    t = doc.add_table(rows=2, cols=3)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    data = [("Priyanshu Bahuguna", "2026429", "B.Tech ECE, Semester IV"),
            ("Madan Singh", "2026940", "B.Tech ECE, Semester IV")]
    for i,(name,roll,prog) in enumerate(data):
        for j,val in enumerate((name,roll,prog)):
            cell = t.cell(i,j)
            cell.text = val
            for para in cell.paragraphs:
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in para.runs:
                    set_run_font(run, size=11, bold=(j==0), color=BLACK)
    doc.add_paragraph()

    add_centered(doc, "Under the guidance of", size=11, bold=True, before=10, after=4)
    add_centered(doc, "Prof. [Guide Name]", size=12, bold=True, before=0, after=2)
    add_centered(doc, "Department of Electronics and Communication Engineering", size=11, before=0, after=18)

    add_centered(doc, "GRAPHIC ERA (DEEMED TO BE UNIVERSITY)", size=14, bold=True, color=NAVY, before=12, after=2)
    add_centered(doc, "Dehradun, Uttarakhand", size=11, before=0, after=2)
    add_centered(doc, "Academic Session 2025–26", size=11, bold=True, before=0, after=6)


def build_certificate(doc):
    heading(doc, "Certificate", 1)
    for para in doc.paragraphs:
        if para.text == "Certificate":
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_para(doc)
    body = ("This is to certify that the mini project report entitled "
            '"Arrhythmia Detection and Classification using ECG with Machine Learning (MATLAB)" '
            "submitted by Priyanshu Bahuguna (Roll No. 2026429) and Madan Singh (Roll No. 2026940) "
            "in partial fulfilment of the requirements for the award of the degree of "
            "Bachelor of Technology in Electronics and Communication Engineering of "
            "Graphic Era (Deemed to be University), Dehradun, is a record of bonafide work carried out "
            "by them under my supervision and guidance during the academic session 2025\u201326.")
    p = doc.add_paragraph(); add_inline_runs(p, body, size=12); set_para_format(p, before=6, after=8, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first=0.4)
    p = doc.add_paragraph(); add_inline_runs(p, "The work embodied in this report has not been submitted elsewhere for the award of any other degree or diploma.", size=12)
    set_para_format(p, before=0, after=30, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first=0.4)

    t = doc.add_table(rows=2, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    left = ["Prof. [Guide Name]", "Project Guide", "Department of ECE", "Graphic Era (Deemed to be University)"]
    right = ["Head of the Department", "Department of Electronics and Communication Engineering", "Graphic Era (Deemed to be University)", "Dehradun"]
    for i, lines in enumerate((left, right)):
        cell = t.cell(0,i); cell.text = ""; 
        for j, line in enumerate(lines):
            para = cell.paragraphs[0] if j==0 else cell.add_paragraph()
            run = para.add_run(line); set_run_font(run, size=11, bold=(j==0))
            set_para_format(para, before=0, after=2)
    # signature lines
    for i in range(2):
        cell = t.cell(1,i); cell.text = ""
        para = cell.paragraphs[0]; run = para.add_run("\n\n__________________________")
        set_run_font(run, size=11)
    doc.add_paragraph()
    add_para(doc, "Date: ________________          Place: Dehradun          External Examiner: ________________________", size=11, before=18, after=6)


def build_declaration(doc):
    heading(doc, "Declaration", 1)
    for para in doc.paragraphs:
        if para.text == "Declaration":
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph(); add_inline_runs(p, ('We hereby declare that the mini project report entitled "Arrhythmia Detection and '
        'Classification using ECG with Machine Learning (MATLAB)", submitted to the Department of Electronics and Communication Engineering, '
        'Graphic Era (Deemed to be University), Dehradun, in partial fulfilment of the requirements for the degree of Bachelor of Technology, is our own work.'), size=12)
    set_para_format(p, before=6, after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first=0.4)
    add_para(doc, "We further declare that:", size=12, before=0, after=4)
    bullets = [
        "The work reported here was carried out by us during the academic session 2025\u201326.",
        "The MATLAB implementation described in this report was written by us. The code in software/ is a faithful reconstruction of the submitted script, made from the code listing and console output retained in the original report; where a value could not be recovered it is marked TBP and exposed as a configurable parameter.",
        "All sources of information, datasets and prior work used in this project have been acknowledged in the References.",
        "This report has not been submitted, in whole or in part, for any other degree or diploma at this or any other institution.",
    ]
    for i,b in enumerate(bullets,1):
        add_numbered(doc, b, i)
    add_para(doc, "The archived submission in resources/original_submission/ is retained unchanged for academic traceability.", size=11, italic=True, before=6, after=18)
    t = doc.add_table(rows=1, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i,(name,roll) in enumerate([("Priyanshu Bahuguna","2026429"),("Madan Singh","2026940")]):
        cell = t.cell(0,i); cell.text=""
        for j,line in enumerate(["\n\n__________________________", name, f"Roll No. {roll}", "B.Tech ECE, Semester IV"]):
            para = cell.paragraphs[0] if j==0 else cell.add_paragraph()
            run = para.add_run(line); set_run_font(run, size=11, bold=(j==1))
            set_para_format(para, before=0, after=2)
    add_para(doc, "\nDate: ________________          Place: Dehradun", size=11, before=18)


def build_ack(doc):
    heading(doc, "Acknowledgement", 1)
    for para in doc.paragraphs:
        if para.text == "Acknowledgement":
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paras = [
        "We express our sincere gratitude to the Department of Electronics and Communication Engineering, Graphic Era (Deemed to be University), Dehradun, for providing the academic environment, laboratory access and MATLAB licences that made this work possible.",
        "We are deeply thankful to our project guide for the direction given during the review meetings, in particular for pressing us on the difference between a working demonstration and a validated detector \u2014 a distinction that shaped the final version of this report. We also thank the Head of the Department and the faculty members of the department for their support and for the timely feedback during the progress reviews.",
        "We acknowledge the authors of the published work cited in this report. Their descriptions of QRS detection, baseline-drift removal and ECG feature extraction formed the technical basis for the design decisions recorded here.",
        "Finally, we thank our families and classmates for their encouragement during the semester.",
    ]
    for text in paras:
        p = doc.add_paragraph(); add_inline_runs(p, text, size=12)
        set_para_format(p, before=0, after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first=0.4)
    add_para(doc, "Priyanshu Bahuguna          Madan Singh", size=12, bold=True, before=18, after=6)


def parse_markdown_body(doc):
    text = MD.read_text(encoding="utf-8")
    lines = text.split("\n")
    i = 0
    # skip until Abstract (we build front matter manually)
    while i < len(lines) and not lines[i].startswith("# Abstract"):
        i += 1
    # parse from Abstract onward
    in_code = False
    code_lines = []
    code_lang = ""
    para_buf = []
    num_counters = {}

    def flush_para():
        nonlocal para_buf
        if not para_buf:
            return
        txt = " ".join([l.strip() for l in para_buf]).strip()
        para_buf = []
        if not txt:
            return
        # image
        m = re.match(r'^!\[(.*?)\]\((.*?)\)\s*$', txt)
        if m:
            cap = m.group(1); path = m.group(2)
            # map paths used in MD to repo-relative
            add_image(doc, path, width_in=5.8, caption=cap, label="Figure")
            return
        # figure caption in italics like *Figure 1: ...*
        if re.match(r'^\*Figure\s+\d+:', txt) or re.match(r'^\*Table\s+\d+:', txt):
            p = doc.add_paragraph()
            add_inline_runs(p, txt.strip("*"), size=10.5, italic=True, color=GREY)
            set_para_format(p, before=0, after=8, align=WD_ALIGN_PARAGRAPH.CENTER)
            return
        # blockquote
        if txt.startswith("> "):
            p = doc.add_paragraph()
            add_inline_runs(p, txt[2:], size=10.5, italic=True, color=RGBColor(0x33,0x33,0x33))
            set_para_format(p, before=2, after=6, indent=0.3)
            set_border(p, left=True, color="999999", sz=12)
            return
        p = doc.add_paragraph()
        add_inline_runs(p, txt, size=12)
        # detect centered keywords line
        if txt.startswith("**Keywords:**"):
            set_para_format(p, before=6, after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        else:
            set_para_format(p, before=0, after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first=0.3)
    
    while i < len(lines):
        line = lines[i]
        # code fence
        if line.strip().startswith("```"):
            if not in_code:
                flush_para()
                in_code = True
                code_lang = line.strip()[3:].strip()
                code_lines = []
            else:
                add_code_block(doc, "\n".join(code_lines))
                in_code = False
                code_lines = []
            i += 1; continue
        if in_code:
            code_lines.append(line)
            i += 1; continue

        # blank line
        if not line.strip():
            flush_para()
            i += 1; continue

        # heading
        m = re.match(r'^(#{1,3})\s+(.*)', line)
        if m:
            flush_para()
            level = len(m.group(1))
            htext = m.group(2).strip()
            if htext == "14. References":
                # handled later
                heading(doc, htext, level)
                i += 1; continue
            if htext.startswith("Appendix A"):
                # special handling
                heading(doc, htext, level)
                # skip until <!-- CODE_APPENDIX -->
                i += 1
                while i < len(lines) and "<!-- CODE_APPENDIX -->" not in lines[i]:
                    if lines[i].strip() and not lines[i].startswith("#"):
                        para_buf.append(lines[i])
                        flush_para()
                    i += 1
                # insert code files
                if i < len(lines) and "<!-- CODE_APPENDIX -->" in lines[i]:
                    for rel, title in CODE_FILES:
                        heading(doc, f"A.{CODE_FILES.index((rel,title))+1} {title}", 3)
                        code = (REPO / rel).read_text(encoding="utf-8")
                        add_code_block(doc, code, filename=rel)
                    i += 1
                continue
            heading(doc, htext, level)
            # center certain headings
            if htext in ("Abstract", "List of Abbreviations", "Certificate", "Declaration", "Acknowledgement"):
                for para in doc.paragraphs:
                    if para.text == htext:
                        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            i += 1; continue

        # table
        if line.strip().startswith("|"):
            flush_para()
            rows, i = parse_md_table(lines, i)
            add_md_table(doc, rows)
            continue

        # bullet
        m = re.match(r'^(\s*)[-*]\s+(.*)', line)
        if m:
            flush_para()
            level = len(m.group(1)) // 2
            add_bullet(doc, m.group(2).strip(), level=level)
            i += 1; continue

        # numbered
        m = re.match(r'^(\s*)(\d+)\.\s+(.*)', line)
        if m:
            flush_para()
            level = len(m.group(1)) // 2
            add_numbered(doc, m.group(3).strip(), m.group(2), level=level)
            i += 1; continue

        # horizontal rule
        if line.strip() in ("---", "***", "<br>"):
            flush_para()
            i += 1; continue

        para_buf.append(line)
        i += 1
    flush_para()


def build_front_lists(doc):
    # List of figures and list of tables as field-based placeholders
    add_page_break(doc)
    heading(doc, "List of Figures", 1)
    for para in doc.paragraphs:
        if para.text == "List of Figures": para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph()
    add_field(p, ' TOC \\h \\z \\c "Figure" ', "Right-click and select 'Update Field' to generate the list of figures.")
    set_para_format(p, before=6, after=6)

    add_page_break(doc)
    heading(doc, "List of Tables", 1)
    for para in doc.paragraphs:
        if para.text == "List of Tables": para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph()
    add_field(p, ' TOC \\h \\z \\c "Table" ', "Right-click and select 'Update Field' to generate the list of tables.")
    set_para_format(p, before=6, after=6)


def add_footer_page_numbers(doc, section, fmt="decimal", start=None):
    if start is not None:
        set_page_number_start(section, start=start, fmt=fmt)
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.clear()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    # "Page X of Y" not used; just page number
    add_page_number(p, fmt=fmt)
    for run in p.runs:
        set_run_font(run, size=10, color=GREY)


def add_header(doc, section, text="Arrhythmia Detection and Classification using ECG with ML (MATLAB)"):
    header = section.header
    header.is_linked_to_previous = False
    p = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
    p.clear()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run(text)
    set_run_font(run, size=9, italic=True, color=GREY)
    set_para_format(p, before=0, after=0)
    set_border(p, bottom=True, color="AAAAAA", sz=4)


def main():
    doc = Document()
    setup_styles(doc)
    sec0 = doc.sections[0]
    configure_section(sec0)

    # Cover (no header/footer page number visible ideally, but simple)
    build_cover(doc)

    # Front matter section (roman numerals)
    front = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_section(front)
    set_page_number_start(front, start=1, fmt="lowerRoman")
    add_footer_page_numbers(doc, front, fmt="lowerRoman", start=1)

    build_certificate(doc)
    add_page_break(doc)
    build_declaration(doc)
    add_page_break(doc)
    build_ack(doc)

    # Abstract & abbreviations will be parsed from MD; insert TOC before Abstract
    add_page_break(doc)
    heading(doc, "Table of Contents", 1)
    for para in doc.paragraphs:
        if para.text == "Table of Contents": para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    toc_para = doc.add_paragraph()
    add_toc(toc_para)
    set_para_format(toc_para, before=6, after=6)

    # Lists of figures/tables
    build_front_lists(doc)

    # Main body section (arabic numerals)
    body = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_section(body)
    set_page_number_start(body, start=1, fmt="decimal")
    add_footer_page_numbers(doc, body, fmt="decimal", start=1)
    add_header(doc, body)

    parse_markdown_body(doc)

    doc.save(str(DOCX))
    print(f"Saved DOCX: {DOCX} ({DOCX.stat().st_size/1024:.0f} KB)")

    # PDF export via Word COM
    try:
        import win32com.client as win32
        word = win32.DispatchEx("Word.Application")
        word.Visible = False
        word.DisplayAlerts = 0
        d = word.Documents.Open(str(DOCX))
        # update fields (TOC, page nums, figure seq)
        d.Fields.Update()
        for toc in d.TablesOfContents:
            toc.Update()
        # update TOC fields that aren't in TablesOfContents collection
        for field in d.Fields:
            field.Update()
        d.Repaginate()
        d.Save()
        d.ExportAsFixedFormat(str(PDF), ExportFormat=17, OpenAfterExport=False,
                              OptimizeFor=0, Range=0, Item=0,
                              IncludeDocProps=True, KeepIRM=True,
                              CreateBookmarks=1, DocStructureTags=True,
                              BitmapMissingFonts=True, UseISO19005_1=False)
        d.Close(False)
        word.Quit()
        print(f"Saved PDF: {PDF} ({PDF.stat().st_size/1024:.0f} KB)")
    except Exception as e:
        print(f"PDF export failed: {e}")
        print("DOCX was saved; export PDF manually from Word.")

    # Page count
    try:
        import fitz
        docp = fitz.open(str(PDF))
        print(f"PDF pages: {docp.page_count}")
        docp.close()
    except Exception as e:
        print(f"Page count unavailable: {e}")


if __name__ == "__main__":
    main()
