#!/usr/bin/env python3
"""Generate Movie Ticket Booking System Word document (all black, no highlighting)."""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BLACK = RGBColor(0, 0, 0)
OUTPUT_PATH = "/workspace/docs/Movie_Ticket_Booking_System_Azhaghu_Maathavan.docx"
CPP_PATH = "/workspace/docs/movie_ticket_booking.cpp"


def set_run_black(run, bold=False, size=12, font_name="Times New Roman"):
    run.font.color.rgb = BLACK
    run.font.bold = bold
    run.font.size = Pt(size)
    run.font.name = font_name
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), font_name)
    rFonts.set(qn("w:hAnsi"), font_name)
    rFonts.set(qn("w:cs"), font_name)
    rPr.append(rFonts)


def add_black_paragraph(doc, text, align=WD_ALIGN_PARAGRAPH.LEFT, bold=False, size=12, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    set_run_black(run, bold=bold, size=size)
    return p


def set_cell_black_border(cell):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        element = OxmlElement(f"w:{edge}")
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "4")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), "000000")
        tcBorders.append(element)
    tcPr.append(tcBorders)


def fill_cell_black(cell, text, bold=False, size=12, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    run = p.add_run(text)
    set_run_black(run, bold=bold, size=size)
    set_cell_black_border(cell)


def add_section_heading(doc, title):
    add_black_paragraph(doc, title, bold=True, size=14, space_after=8)


def add_body_text(doc, text):
    add_black_paragraph(doc, text, size=12, space_after=8)


def add_code_block(doc, code):
    for line in code.split("\n"):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        run = p.add_run(line if line else " ")
        set_run_black(run, size=10, font_name="Courier New")


def add_output_space(doc, lines=18):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.rows[0].cells[0]
    set_cell_black_border(cell)
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    blank = "\n" * lines
    run = p.add_run(blank)
    set_run_black(run, size=11, font_name="Courier New")
    for row in table.rows:
        for c in row.cells:
            set_cell_black_border(c)


def build_cover_page(doc):
    add_black_paragraph(doc, "DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, space_after=12)
    add_black_paragraph(doc, "LABORATORY RECORD", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=16, space_after=18)
    add_black_paragraph(doc, "C++ PROGRAMMING", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, space_after=24)

    add_black_paragraph(doc, "EXPERIMENT TITLE", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=12, space_after=8)
    add_black_paragraph(doc, "Movie Ticket Booking System", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, space_after=6)
    add_black_paragraph(doc, "(Constructor and Destructor)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=12, space_after=24)

    info = doc.add_table(rows=4, cols=2)
    info.alignment = WD_TABLE_ALIGNMENT.CENTER
    rows = [
        ("Name", "Azhaghu Maathavan M"),
        ("Register No", "2403727755921003"),
        ("Date", "____________________"),
        ("Batch / Section", "____________________"),
    ]
    for i, (label, value) in enumerate(rows):
        fill_cell_black(info.rows[i].cells[0], label, bold=True, size=12)
        fill_cell_black(info.rows[i].cells[1], value, size=12)

    for row in info.rows:
        row.cells[0].width = Inches(2.0)
        row.cells[1].width = Inches(3.5)

    doc.add_page_break()


def build_document():
    with open(CPP_PATH, "r", encoding="utf-8") as f:
        cpp_code = f.read()

    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    for style_name in ("Normal", "Title", "Heading 1", "Heading 2", "Heading 3"):
        try:
            style = doc.styles[style_name]
            style.font.color.rgb = BLACK
            style.font.name = "Times New Roman"
        except KeyError:
            pass

    build_cover_page(doc)

    add_section_heading(doc, "1. AIM")
    add_body_text(
        doc,
        "To implement a Movie Ticket Booking System using Constructor and Destructor "
        "in C++ and to understand object creation and destruction through a real-life analogy."
    )

    add_section_heading(doc, "2. REAL-LIFE ANALOGY")
    analogy = doc.add_table(rows=3, cols=2)
    analogy.alignment = WD_TABLE_ALIGNMENT.CENTER
    fill_cell_black(analogy.rows[0].cells[0], "Concept", bold=True)
    fill_cell_black(analogy.rows[0].cells[1], "Real-Life Analogy", bold=True)
    fill_cell_black(analogy.rows[1].cells[0], "Constructor")
    fill_cell_black(analogy.rows[1].cells[1], "Ticket booked")
    fill_cell_black(analogy.rows[2].cells[0], "Destructor")
    fill_cell_black(analogy.rows[2].cells[1], "Ticket cancelled or show completed")

    doc.add_paragraph()

    add_section_heading(doc, "3. ALGORITHM")
    algorithm = [
        "Step 1 : Start the program.",
        "Step 2 : Create a class MovieTicket with data members for customer name, movie name, seat number, and ticket price.",
        "Step 3 : Define a constructor to initialize ticket details when a ticket is booked.",
        "Step 4 : Define a destructor to release the ticket when it is cancelled or the show is completed.",
        "Step 5 : Create objects inside a block and display ticket details.",
        "Step 6 : When the block ends, destructors are called automatically.",
        "Step 7 : Stop the program.",
    ]
    for step in algorithm:
        add_black_paragraph(doc, step, size=12, space_after=4)

    add_section_heading(doc, "4. PROGRAM")
    add_code_block(doc, cpp_code)

    add_section_heading(doc, "5. OUTPUT")
    add_body_text(doc, "(Paste the program output in the space below)")
    add_output_space(doc, lines=20)

    add_section_heading(doc, "6. RESULT")
    add_body_text(
        doc,
        "The Movie Ticket Booking System was successfully implemented using Constructor "
        "and Destructor. The constructor books a ticket when an object is created, and "
        "the destructor cancels the ticket or marks the show as completed when the object "
        "is destroyed."
    )

    add_section_heading(doc, "7. VIVA QUESTIONS")
    questions = [
        "1. What is a constructor?",
        "2. What is a destructor?",
        "3. When is a destructor called in C++?",
        "4. What is the difference between constructor and destructor?",
        "5. Why are constructors and destructors important in object-oriented programming?",
    ]
    for q in questions:
        add_black_paragraph(doc, q, size=12, space_after=6)

    doc.save(OUTPUT_PATH)
    print(f"Document saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    build_document()
