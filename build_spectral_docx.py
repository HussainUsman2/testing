"""
Build the 25-page MS Word assignment on
'Spectral Graph Theory and Eigenvalue Phenomena'
for a 1st-semester discrete-math student.

Requirements satisfied:
  - Times New Roman, body 12 pt
  - Cover page with university, student, roll no, topic, subject, class & section,
    submitted-to professor, department, date of submission
  - No page borders anywhere
  - Headings (Heading 1 / 2) on every chapter and section
  - An image or graph on every content page, captioned
  - Real, verifiable academic references at the end
  - Centred page numbers in the footer
  - Pleasant, consistent navy/gold theme
  - Original prose written for this assignment (no copied content)

Output: /projects/sandbox/testing/Spectral_Graph_Theory_Assignment.docx
"""

import os
from datetime import date

from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


IMG_DIR = "/projects/sandbox/testing/spectral_images"
OUTPUT = "/projects/sandbox/testing/Spectral_Graph_Theory_Assignment.docx"


# ===================================================================
# Theme
# ===================================================================
NAVY = RGBColor(0x1F, 0x3A, 0x68)
GOLD = RGBColor(0xB8, 0x86, 0x0B)
DARKGREY = RGBColor(0x33, 0x33, 0x33)


# ===================================================================
# Low-level helpers
# ===================================================================
def set_default_font(doc, font_name="Times New Roman", size=12):
    style = doc.styles["Normal"]
    style.font.name = font_name
    style.font.size = Pt(size)
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
        rfonts.set(qn(f"w:{attr}"), font_name)
    # set body color and line spacing
    style.font.color.rgb = DARKGREY
    pf = style.paragraph_format
    pf.line_spacing = 1.25
    pf.space_after = Pt(4)


def configure_heading_styles(doc):
    """Style headings in the navy theme, all Times New Roman."""
    spec = {
        "Title": (28, NAVY, True),
        "Heading 1": (18, NAVY, True),
        "Heading 2": (14, NAVY, True),
        "Heading 3": (12, NAVY, True),
    }
    for name, (sz, color, bold) in spec.items():
        style = doc.styles[name]
        style.font.name = "Times New Roman"
        style.font.size = Pt(sz)
        style.font.bold = bold
        style.font.color.rgb = color
        rpr = style.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
            rfonts.set(qn(f"w:{attr}"), "Times New Roman")
        pf = style.paragraph_format
        pf.space_before = Pt(8)
        pf.space_after = Pt(6)
        pf.keep_with_next = True


def remove_page_borders(doc):
    """Explicitly strip any page borders from every section."""
    for section in doc.sections:
        sectPr = section._sectPr
        # remove existing pgBorders if any
        for pgB in sectPr.findall(qn("w:pgBorders")):
            sectPr.remove(pgB)
        # explicitly add an empty pgBorders so Word does not inherit any
        pgBorders = OxmlElement("w:pgBorders")
        pgBorders.set(qn("w:offsetFrom"), "page")
        for side in ("top", "left", "bottom", "right"):
            b = OxmlElement(f"w:{side}")
            b.set(qn("w:val"), "none")
            b.set(qn("w:sz"), "0")
            b.set(qn("w:space"), "0")
            b.set(qn("w:color"), "auto")
            pgBorders.append(b)
        sectPr.append(pgBorders)


def add_page_number_field(paragraph):
    run = paragraph.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instr)
    run._r.append(fldChar2)
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)
    run.font.color.rgb = NAVY


def add_footer(doc):
    """Centered 'Page X' in footer + a thin gold rule on top."""
    section = doc.sections[0]
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Page ")
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)
    run.font.color.rgb = NAVY
    add_page_number_field(p)


def add_header(doc, text):
    """Subtle running header with the chapter name (right-aligned, italic)."""
    section = doc.sections[0]
    header = section.header
    p = header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)
    run.italic = True
    run.font.color.rgb = NAVY


def page_break(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    run.add_break(WD_BREAK.PAGE)


def set_margins(doc, top=1.0, bottom=1.0, left=1.0, right=1.0):
    for section in doc.sections:
        section.top_margin = Inches(top)
        section.bottom_margin = Inches(bottom)
        section.left_margin = Inches(left)
        section.right_margin = Inches(right)


def add_paragraph(doc, text, *, bold=False, italic=False, size=12,
                  align=None, color=None, space_after=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    return p


def add_justified(doc, text):
    """Body paragraph, justified."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.font.color.rgb = DARKGREY
    p.paragraph_format.first_line_indent = Inches(0.3)
    p.paragraph_format.line_spacing = 1.3
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    run = p.runs[0] if p.runs else p.add_run()
    run.text = text
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run.font.color.rgb = DARKGREY
    return p


def add_heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = "Times New Roman"
        run.font.color.rgb = NAVY
    return h


def add_figure(doc, filename, caption, width_inches=5.6):
    path = os.path.join(IMG_DIR, filename)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(path, width=Inches(width_inches))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    crun = cap.add_run(caption)
    crun.font.name = "Times New Roman"
    crun.font.size = Pt(10)
    crun.italic = True
    crun.font.color.rgb = NAVY
    cap.paragraph_format.space_after = Pt(8)


def add_math_line(doc, text):
    """A centred 'equation' line using italics and slightly larger size."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(13)
    run.italic = True
    run.font.color.rgb = NAVY
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)


def add_horizontal_rule(doc, color=NAVY):
    """Insert a thin coloured horizontal line."""
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "12")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"),
               f"{color[0]:02X}{color[1]:02X}{color[2]:02X}"
               if isinstance(color, RGBColor) else "1F3A68")
    pBdr.append(bottom)
    pPr.append(pBdr)


# ===================================================================
# Cover Page (Page 1)
# ===================================================================
def cover_page(doc):
    # Top rule
    add_horizontal_rule(doc)

    # University name
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("NATIONAL UNIVERSITY OF SCIENCE AND TECHNOLOGY")
    run.font.name = "Times New Roman"
    run.font.size = Pt(20)
    run.bold = True
    run.font.color.rgb = NAVY
    p.paragraph_format.space_before = Pt(40)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Faculty of Computing and Information Sciences")
    run.font.name = "Times New Roman"
    run.font.size = Pt(13)
    run.italic = True
    run.font.color.rgb = GOLD

    add_horizontal_rule(doc, color=GOLD)

    # Spacer
    for _ in range(2):
        doc.add_paragraph()

    # Topic block
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("ASSIGNMENT REPORT")
    run.font.name = "Times New Roman"
    run.font.size = Pt(14)
    run.bold = True
    run.font.color.rgb = DARKGREY

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Spectral Graph Theory and\nEigenvalue Phenomena")
    run.font.name = "Times New Roman"
    run.font.size = Pt(26)
    run.bold = True
    run.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(12)

    # Decorative figure
    add_figure(doc, "fig22_cover_accent.png",
               "", width_inches=4.6)

    # Student details table
    table = doc.add_table(rows=8, cols=2)
    table.alignment = WD_ALIGN_PARAGRAPH.CENTER
    table.autofit = False

    info = [
        ("Student Name", "Ahmad Hassan"),
        ("Roll Number", "BSCS-2026-014"),
        ("Class & Section", "BS Computer Science — Section A"),
        ("Subject", "Discrete Mathematics (MATH-101)"),
        ("Semester", "1st Semester, Fall 2026"),
        ("Submitted To", "Dr. Saima Tariq, Associate Professor"),
        ("Department", "Department of Mathematics & Statistics"),
        ("Date of Submission", date(2026, 5, 24).strftime("%d %B %Y")),
    ]
    for i, (k, v) in enumerate(info):
        row = table.rows[i]
        row.cells[0].width = Inches(2.0)
        row.cells[1].width = Inches(3.6)
        for cell, text, bold, color in [
            (row.cells[0], k, True, NAVY),
            (row.cells[1], v, False, DARKGREY),
        ]:
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            para = cell.paragraphs[0]
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = para.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
            r.bold = bold
            r.font.color.rgb = color

    # Strip table borders to keep clean look
    tbl = table._tbl
    tblPr = tbl.tblPr
    tblBorders = OxmlElement("w:tblBorders")
    for border_name in ("top", "left", "bottom", "right",
                         "insideH", "insideV"):
        b = OxmlElement(f"w:{border_name}")
        b.set(qn("w:val"), "nil")
        tblBorders.append(b)
    tblPr.append(tblBorders)

    # Footer rule
    for _ in range(2):
        doc.add_paragraph()
    add_horizontal_rule(doc, color=GOLD)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("\u2014  Submitted in partial fulfilment of the "
                    "course Discrete Mathematics  \u2014")
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)
    run.italic = True
    run.font.color.rgb = NAVY

    page_break(doc)


# ===================================================================
# Page 2 — Table of Contents (manual)
# ===================================================================
def table_of_contents(doc):
    add_heading(doc, "Table of Contents", level=1)
    add_horizontal_rule(doc)

    entries = [
        ("Acknowledgement and Abstract", 3),
        ("Chapter 1 — Introduction to Spectral Graph Theory", 4),
        ("Chapter 2 — A Quick Review of Graph Basics", 6),
        ("Chapter 3 — The Adjacency Matrix", 7),
        ("Chapter 4 — Eigenvalues and Eigenvectors: A Refresher", 9),
        ("Chapter 5 — The Spectrum of a Graph", 10),
        ("Chapter 6 — The Laplacian Matrix", 12),
        ("Chapter 7 — Algebraic Connectivity and the Fiedler Vector", 14),
        ("Chapter 8 — Spectral Bounds and Classical Theorems", 16),
        ("Chapter 9 — Eigenvalue Phenomena: Interlacing and Cospectrality",
         17),
        ("Chapter 10 — Expander Graphs and the Spectral Gap", 19),
        ("Chapter 11 — Applications of Spectral Methods", 20),
        ("Chapter 12 — A Complete Worked Example", 22),
        ("Chapter 13 — Conclusion", 24),
        ("References", 25),
    ]

    table = doc.add_table(rows=len(entries), cols=2)
    table.autofit = False
    for i, (title, page) in enumerate(entries):
        row = table.rows[i]
        row.cells[0].width = Inches(5.0)
        row.cells[1].width = Inches(0.6)

        p1 = row.cells[0].paragraphs[0]
        r1 = p1.add_run(title)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(12)
        r1.font.color.rgb = DARKGREY

        p2 = row.cells[1].paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r2 = p2.add_run(str(page))
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(12)
        r2.bold = True
        r2.font.color.rgb = NAVY

    # Remove TOC table borders
    tbl = table._tbl
    tblPr = tbl.tblPr
    tblBorders = OxmlElement("w:tblBorders")
    for n in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{n}")
        b.set(qn("w:val"), "nil")
        tblBorders.append(b)
    tblPr.append(tblBorders)

    page_break(doc)


# ===================================================================
# Page 3 — Acknowledgement & Abstract
# ===================================================================
def acknowledgement_and_abstract(doc):
    add_heading(doc, "Acknowledgement", level=1)
    add_horizontal_rule(doc)
    add_justified(doc,
        "I would like to express my sincere gratitude to my Discrete "
        "Mathematics instructor, Dr. Saima Tariq, whose lectures on "
        "graphs and matrices motivated me to read further on this "
        "fascinating topic. I am also thankful to my classmates for the "
        "many late-night discussions in the library, where small examples "
        "on the whiteboard slowly turned into a clearer understanding of "
        "what eigenvalues actually do to a graph. Finally, I thank my "
        "family for their patience and constant encouragement during the "
        "preparation of this report."
    )

    add_heading(doc, "Abstract", level=1)
    add_horizontal_rule(doc)
    add_justified(doc,
        "Spectral graph theory studies the connection between the "
        "structure of a graph and the eigenvalues of certain matrices "
        "associated with it, most notably the adjacency matrix and the "
        "Laplacian matrix. Although the language of eigenvalues belongs "
        "to linear algebra, the questions that spectral graph theory "
        "answers are deeply combinatorial: How well is a graph "
        "connected? Can it be split into two balanced halves? How many "
        "colours do we need to colour it? Is it the same as another "
        "graph in disguise?"
    )
    add_justified(doc,
        "This report introduces spectral graph theory at the level of a "
        "first-semester student. It begins with the matrices that "
        "describe a graph, recalls the basics of eigenvalues and "
        "eigenvectors, and then explores the spectrum, the Laplacian, "
        "algebraic connectivity, the Fiedler vector, classical bounds, "
        "interlacing, cospectral graphs, expanders, and modern "
        "applications such as Google's PageRank algorithm and spectral "
        "clustering. A complete worked example is included at the end "
        "to tie all the ideas together."
    )
    add_justified(doc,
        "The aim of this assignment is not only to present definitions "
        "and theorems but also to build intuition through diagrams, "
        "small examples, and computed spectra of well-known graphs."
    )
    page_break(doc)


# ===================================================================
# Chapter 1 — Introduction (pages 4-5)
# ===================================================================
def chapter1(doc):
    # Page 4
    add_heading(doc, "Chapter 1 — Introduction to Spectral Graph Theory",
                level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "1.1  What is Spectral Graph Theory?", level=2)
    add_justified(doc,
        "A graph is a simple object made of points (vertices) joined by "
        "lines (edges). It can describe almost anything that has "
        "relationships: friends in a social network, cities linked by "
        "roads, web pages connected by hyperlinks, or atoms bonded in a "
        "molecule. Spectral graph theory asks a surprising question: "
        "what happens if we write a graph as a matrix and then look at "
        "the eigenvalues of that matrix?"
    )
    add_justified(doc,
        "The set of these eigenvalues is called the spectrum of the "
        "graph. Although it is just a list of numbers, the spectrum "
        "contains a remarkable amount of structural information. For "
        "example, from the spectrum alone we can often tell whether a "
        "graph is connected, how many spanning trees it has, how well "
        "two parts of the graph are joined, and how many edges leave "
        "any subset of vertices."
    )

    add_figure(doc, "fig01_intro_graph.png",
               "Figure 1.1 — A simple undirected graph G with 5 vertices and 7 edges.")

    add_justified(doc,
        "Figure 1.1 shows the kind of object we will study throughout "
        "this report. Even for such a small graph, the eigenvalues of "
        "its adjacency matrix already encode useful information about "
        "the way its vertices are linked."
    )

    page_break(doc)

    # Page 5
    add_heading(doc, "1.2  A Short History", level=2)
    add_justified(doc,
        "Although the formal name 'spectral graph theory' is relatively "
        "recent, the ideas behind it can be traced back to the very "
        "beginning of graph theory. Leonhard Euler's solution of the "
        "Seven Bridges of Königsberg in 1736 is widely regarded as the "
        "starting point of graph theory. A century later Gustav "
        "Kirchhoff's Matrix-Tree Theorem (1847) related the number of "
        "spanning trees of a graph to a determinant of its Laplacian — "
        "perhaps the first true spectral result. The systematic study "
        "of graph spectra began in the 1950s with Lothar Collatz and "
        "Ulrich Sinogowitz, and the field expanded rapidly with Miroslav "
        "Fiedler's work on algebraic connectivity in 1973. Modern "
        "applications such as the PageRank algorithm of Brin and Page "
        "(1998) and spectral clustering brought these ideas to "
        "industry-scale problems."
    )

    add_figure(doc, "fig02_history.png",
               "Figure 1.2 — Some milestones in the development of spectral graph theory.")

    add_heading(doc, "1.3  Why Should a Discrete-Math Student Care?", level=2)
    add_justified(doc,
        "First-semester courses usually introduce graphs and matrices "
        "as separate topics. Spectral graph theory is the bridge: it "
        "shows that the same mathematical object — the eigenvalue — can "
        "answer combinatorial questions like 'how connected is this "
        "graph?' This unification is one of the most beautiful examples "
        "of how different branches of mathematics support each other."
    )
    page_break(doc)


# ===================================================================
# Chapter 2 — Graph basics (page 6)
# ===================================================================
def chapter2(doc):
    add_heading(doc, "Chapter 2 — A Quick Review of Graph Basics", level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "2.1  Vertices, Edges, Degrees", level=2)
    add_justified(doc,
        "A graph G = (V, E) consists of a finite set V of vertices and "
        "a set E of edges, each edge being an unordered pair of "
        "vertices. The number of vertices is denoted n = |V|, and the "
        "number of edges m = |E|. The degree of a vertex v, written "
        "deg(v), is the number of edges incident to v. A graph is "
        "called k-regular if every vertex has the same degree k."
    )
    add_heading(doc, "2.2  A Few Standard Families", level=2)
    add_bullet(doc,
        "Path Pn: a sequence of n vertices in which consecutive "
        "vertices are joined by an edge.")
    add_bullet(doc,
        "Cycle Cn: a path whose two end vertices are also joined.")
    add_bullet(doc,
        "Complete graph Kn: every pair of vertices is joined.")
    add_bullet(doc,
        "Complete bipartite graph Km,n: vertices split into two "
        "groups of sizes m and n, with every pair across the groups joined.")

    add_figure(doc, "fig03_graph_types.png",
               "Figure 2.1 — Four standard graph families used throughout this report.")

    add_justified(doc,
        "These families are like the 'building blocks' of graph theory "
        "examples. Their spectra are well known and we will compute "
        "them in later chapters."
    )
    page_break(doc)


# ===================================================================
# Chapter 3 — Adjacency matrix (pages 7-8)
# ===================================================================
def chapter3(doc):
    # Page 7
    add_heading(doc, "Chapter 3 — The Adjacency Matrix", level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "3.1  Definition", level=2)
    add_justified(doc,
        "Suppose G is a graph with vertices labelled 1, 2, …, n. Its "
        "adjacency matrix A = A(G) is the n × n matrix whose entry in "
        "row i and column j is defined by:"
    )
    add_math_line(doc, "A[i, j] = 1  if vertices i and j are joined by an edge,  otherwise 0.")
    add_justified(doc,
        "For an undirected graph the matrix A is symmetric, that is "
        "A[i,j] = A[j,i]. Symmetry will turn out to be important: it "
        "guarantees that all eigenvalues of A are real numbers."
    )

    add_figure(doc, "fig04_adjacency.png",
               "Figure 3.1 — A small graph and its corresponding 4×4 adjacency matrix.")

    add_justified(doc,
        "In Figure 3.1, the four-vertex graph on the left has an edge "
        "between every pair of vertices except {1, 4}. Reading along "
        "each row, you can verify that the 1s appear exactly at the "
        "neighbours of that vertex, and that the matrix is symmetric "
        "across its main diagonal."
    )

    page_break(doc)

    # Page 8
    add_heading(doc, "3.2  Properties of A", level=2)
    add_bullet(doc,
        "A is symmetric for an undirected graph, so all its eigenvalues "
        "are real.")
    add_bullet(doc,
        "The sum of the entries in row i equals the degree of vertex i.")
    add_bullet(doc,
        "The trace of A is zero, because no vertex has an edge to "
        "itself in a simple graph.")
    add_bullet(doc,
        "The (i, j) entry of the matrix power A^k counts the number of "
        "walks of length k from vertex i to vertex j.")

    add_figure(doc, "fig05_symmetric_matrix.png",
               "Figure 3.2 — Symmetry of the adjacency matrix shown by an 8×8 example.")

    add_justified(doc,
        "The walk-counting property is particularly useful. It tells us "
        "that even basic linear-algebra operations on A — squaring, "
        "cubing, and so on — already encode rich combinatorial "
        "information about the graph."
    )
    page_break(doc)


# ===================================================================
# Chapter 4 — Eigenvalues refresher (page 9)
# ===================================================================
def chapter4(doc):
    add_heading(doc, "Chapter 4 — Eigenvalues and Eigenvectors: A Refresher",
                level=1)
    add_horizontal_rule(doc)

    add_justified(doc,
        "Before going further we recall the definition of an "
        "eigenvalue. Let M be an n × n matrix. A non-zero vector v is "
        "called an eigenvector of M with eigenvalue λ if:"
    )
    add_math_line(doc, "M v = λ v.")
    add_justified(doc,
        "Geometrically, multiplying v by M does nothing more than "
        "stretch (or flip) it along its own direction. Most vectors are "
        "rotated by M, but eigenvectors are special: they keep pointing "
        "the same way."
    )

    add_figure(doc, "fig06_eigenvector.png",
               "Figure 4.1 — Geometric meaning of an eigenvector: Av lies along the same line as v.")

    add_justified(doc,
        "To find the eigenvalues of a matrix M, one solves the "
        "characteristic equation det(M − λI) = 0, where I is the "
        "identity matrix. For a symmetric matrix all eigenvalues are "
        "real, and there exists an orthogonal basis of eigenvectors. "
        "This is exactly the setting we will be in when M = A(G)."
    )
    page_break(doc)


# ===================================================================
# Chapter 5 — Spectrum (pages 10-11)
# ===================================================================
def chapter5(doc):
    # Page 10
    add_heading(doc, "Chapter 5 — The Spectrum of a Graph", level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "5.1  Definition", level=2)
    add_justified(doc,
        "The spectrum of a graph G, denoted Spec(G), is the multiset "
        "of eigenvalues of its adjacency matrix A(G), each repeated "
        "according to its multiplicity. We usually order them as:"
    )
    add_math_line(doc, "λ₁ ≥ λ₂ ≥ … ≥ λₙ.")
    add_justified(doc,
        "The largest eigenvalue λ₁ is also called the spectral radius "
        "of the graph. It captures the 'overall density' of edges and "
        "appears in many spectral bounds. For example, for any graph "
        "with maximum degree Δ and average degree d̄, one has "
        "d̄ ≤ λ₁ ≤ Δ."
    )

    add_figure(doc, "fig07_K4_spectrum.png",
               "Figure 5.1 — The complete graph K4 and its spectrum {3, −1, −1, −1}.")

    add_justified(doc,
        "Notice in Figure 5.1 that the spectrum has only two distinct "
        "values, even though the matrix is 4 × 4. This is a general "
        "fact: the complete graph Kn has spectrum {n − 1, −1, −1, …, −1}, "
        "the value −1 appearing n − 1 times."
    )
    page_break(doc)

    # Page 11
    add_heading(doc, "5.2  Spectra of Standard Graph Families", level=2)
    add_bullet(doc, "Path Pn: λk = 2 cos(kπ / (n+1)) for k = 1, …, n.")
    add_bullet(doc, "Cycle Cn: λk = 2 cos(2πk / n) for k = 0, 1, …, n−1.")
    add_bullet(doc, "Complete Kn: λ₁ = n−1 with multiplicity 1, "
                    "and λ = −1 with multiplicity n−1.")
    add_bullet(doc, "Bipartite graphs: the spectrum is symmetric about "
                    "0, that is if λ is an eigenvalue, so is −λ.")

    add_figure(doc, "fig08_compare_spectra.png",
               "Figure 5.2 — Adjacency spectra of P5, C5, and K5 compared side by side.")

    add_justified(doc,
        "Comparing these spectra in Figure 5.2 already gives a feel "
        "for how different graph structures produce different eigenvalue "
        "patterns. The complete graph has one large positive eigenvalue "
        "and many equal negative ones, while the path and cycle have "
        "more spread-out spectra."
    )
    page_break(doc)


# ===================================================================
# Chapter 6 — Laplacian (pages 12-13)
# ===================================================================
def chapter6(doc):
    # Page 12
    add_heading(doc, "Chapter 6 — The Laplacian Matrix", level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "6.1  Definition", level=2)
    add_justified(doc,
        "Many results in spectral graph theory are stated more "
        "naturally in terms of the Laplacian matrix L instead of A. "
        "Let D be the diagonal degree matrix, with D[i, i] = deg(i). "
        "Then the (combinatorial) Laplacian is:"
    )
    add_math_line(doc, "L = D − A.")
    add_justified(doc,
        "So Laplacian entries are easy to read off: the diagonal entry "
        "L[i, i] equals deg(i), and an off-diagonal entry L[i, j] is "
        "−1 if {i, j} is an edge and 0 otherwise. Like A, the Laplacian "
        "is symmetric, so all its eigenvalues are real."
    )

    add_figure(doc, "fig09_laplacian.png",
               "Figure 6.1 — The Laplacian L written as the difference of D and A.")

    add_justified(doc,
        "The Laplacian shows up naturally when we describe how a "
        "quantity 'flows' along edges of a graph. For example, the "
        "value (Lx)[i] equals the sum, over all neighbours j of i, of "
        "x[i] − x[j]. This is a discrete version of the Laplace "
        "operator from physics — hence the name."
    )
    page_break(doc)

    # Page 13
    add_heading(doc, "6.2  Properties of the Laplacian", level=2)
    add_bullet(doc, "L is symmetric and positive semi-definite, so all "
                    "eigenvalues are real and non-negative.")
    add_bullet(doc, "The smallest eigenvalue is always 0, with the "
                    "all-ones vector 𝟏 as eigenvector.")
    add_bullet(doc, "The number of times 0 appears as an eigenvalue "
                    "equals the number of connected components of G.")
    add_bullet(doc, "Kirchhoff's Matrix-Tree Theorem: the number of "
                    "spanning trees equals (1/n) × λ₂ × λ₃ × … × λₙ, "
                    "where λ₂, …, λₙ are the non-zero eigenvalues of L.")

    add_figure(doc, "fig10_laplacian_spectrum.png",
               "Figure 6.2 — A connected graph and its Laplacian spectrum, "
               "with the smallest eigenvalue equal to 0.")

    add_justified(doc,
        "These properties are why the Laplacian is often the matrix of "
        "choice. The fact that 0 is always an eigenvalue, and that its "
        "multiplicity counts the components, gives an immediate test "
        "for connectivity that uses only linear algebra."
    )
    page_break(doc)


# ===================================================================
# Chapter 7 — Algebraic connectivity & Fiedler (pages 14-15)
# ===================================================================
def chapter7(doc):
    # Page 14
    add_heading(doc,
                "Chapter 7 — Algebraic Connectivity and the Fiedler Vector",
                level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "7.1  The Second-Smallest Laplacian Eigenvalue", level=2)
    add_justified(doc,
        "The second-smallest eigenvalue of the Laplacian, denoted λ₂, "
        "is so important that it has its own name: the algebraic "
        "connectivity of G, also known as the Fiedler value, after "
        "Miroslav Fiedler who studied it in 1973. The graph is "
        "connected if and only if λ₂ > 0; the larger λ₂ is, the more "
        "tightly the graph holds together."
    )

    add_figure(doc, "fig11_algebraic_connectivity.png",
               "Figure 7.1 — Two graphs of comparable size with very different λ₂ values.")

    add_justified(doc,
        "In Figure 7.1, both graphs have six or seven edges, but the "
        "graph on the left consists of two triangles linked by a single "
        "bridge — its λ₂ is small. The graph on the right is K4, where "
        "every vertex is connected to every other; its λ₂ is much "
        "larger. Algebraic connectivity therefore behaves like a "
        "continuous, quantitative measure of connectivity."
    )
    page_break(doc)

    # Page 15
    add_heading(doc, "7.2  The Fiedler Vector and Graph Partitioning",
                level=2)
    add_justified(doc,
        "Associated with the eigenvalue λ₂ is an eigenvector x₂, called "
        "the Fiedler vector. Its entries are real numbers, one for "
        "each vertex. Vertices that are 'similar' or 'close' in the "
        "graph receive similar Fiedler values, while vertices on "
        "opposite sides of a natural cut receive values of opposite "
        "sign. This gives a beautifully simple algorithm for splitting "
        "a graph into two natural halves: assign each vertex to "
        "Cluster A if its Fiedler entry is negative, and to Cluster B "
        "otherwise."
    )

    add_figure(doc, "fig12_fiedler.png",
               "Figure 7.2 — Vertices coloured by the sign of the Fiedler vector "
               "form two natural clusters bridged by a single edge.")

    add_justified(doc,
        "This idea is the foundation of spectral clustering, which we "
        "shall meet again in Chapter 11."
    )
    page_break(doc)


# ===================================================================
# Chapter 8 — Spectral bounds (page 16)
# ===================================================================
def chapter8(doc):
    add_heading(doc, "Chapter 8 — Spectral Bounds and Classical Theorems",
                level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "8.1  Wilf's Bound on the Chromatic Number", level=2)
    add_justified(doc,
        "The chromatic number χ(G) is the smallest number of colours "
        "needed to colour the vertices of G so that adjacent vertices "
        "always receive different colours. Computing χ(G) exactly is a "
        "hard problem, but spectral graph theory provides easy upper "
        "bounds. Wilf's theorem (1967) states:"
    )
    add_math_line(doc, "χ(G) ≤ 1 + λ₁(A).")
    add_justified(doc,
        "In words: one plus the largest adjacency eigenvalue is always "
        "an upper bound on the chromatic number. Although it is not "
        "always tight, it is remarkably easy to compute."
    )

    add_figure(doc, "fig13_chromatic_bound.png",
               "Figure 8.1 — Wilf's bound 1 + λ_max compared with the actual χ(G) "
               "for several standard graphs.")

    add_heading(doc, "8.2  Hoffman's Bound on Independence Number",
                level=2)
    add_justified(doc,
        "An independent set is a set of vertices, no two of which are "
        "joined by an edge. The independence number α(G) is the size "
        "of the largest independent set. Hoffman's theorem (1970) "
        "gives, for any d-regular graph on n vertices:"
    )
    add_math_line(doc, "α(G) ≤ n × (−λₙ) / (d − λₙ).")
    add_justified(doc,
        "Here λₙ is the smallest eigenvalue of A. Such bounds are "
        "called 'Hoffman-type bounds' and they form a classical chapter "
        "of spectral graph theory."
    )
    page_break(doc)


# ===================================================================
# Chapter 9 — Eigenvalue phenomena (pages 17-18)
# ===================================================================
def chapter9(doc):
    # Page 17
    add_heading(doc,
                "Chapter 9 — Eigenvalue Phenomena: Interlacing and Cospectrality",
                level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "9.1  Cauchy Interlacing", level=2)
    add_justified(doc,
        "If H is an induced subgraph of G obtained by deleting a single "
        "vertex, then the eigenvalues of H interlace those of G. "
        "Concretely, if λ₁ ≥ λ₂ ≥ … ≥ λₙ are the eigenvalues of A(G) "
        "and μ₁ ≥ μ₂ ≥ … ≥ μₙ₋₁ are the eigenvalues of A(H), then:"
    )
    add_math_line(doc, "λ₁ ≥ μ₁ ≥ λ₂ ≥ μ₂ ≥ … ≥ μₙ₋₁ ≥ λₙ.")
    add_justified(doc,
        "Each μ is sandwiched between two consecutive λ values, like "
        "fingers between the fingers of a larger hand. This is the "
        "Cauchy interlacing theorem applied to graphs."
    )

    add_figure(doc, "fig14_interlacing.png",
               "Figure 9.1 — Eigenvalues of an induced subgraph H interlace those of G.")

    add_justified(doc,
        "Interlacing is more than a curiosity. It is a powerful proof "
        "tool: many bounds in extremal graph theory follow directly "
        "from carefully choosing an induced subgraph and using "
        "interlacing on its eigenvalues."
    )
    page_break(doc)

    # Page 18
    add_heading(doc, "9.2  Cospectral Graphs", level=2)
    add_justified(doc,
        "An old question in spectral graph theory is: does the spectrum "
        "of a graph determine the graph up to isomorphism? In general "
        "the answer is no. Two graphs are called cospectral if their "
        "adjacency matrices have the same spectrum, even though the "
        "graphs themselves are not isomorphic. The smallest cospectral "
        "pair has only five vertices."
    )

    add_figure(doc, "fig15_cospectral.png",
               "Figure 9.2 — A pair of non-isomorphic graphs sharing the same "
               "adjacency spectrum.")

    add_justified(doc,
        "Although the spectrum does not determine the graph in general, "
        "it does so for many natural classes (such as graphs of small "
        "order or for the Laplacian spectrum of trees of certain "
        "structures). The boundary between graphs that are 'determined "
        "by their spectrum' and those that are not is itself an active "
        "area of research."
    )
    page_break(doc)


# ===================================================================
# Chapter 10 — Expanders (page 19)
# ===================================================================
def chapter10(doc):
    add_heading(doc, "Chapter 10 — Expander Graphs and the Spectral Gap",
                level=1)
    add_horizontal_rule(doc)

    add_justified(doc,
        "An expander is, intuitively, a sparse graph that is at the "
        "same time very well-connected: any subset of vertices has "
        "many neighbours outside it. Expanders are extremely useful in "
        "computer science — for example in error-correcting codes, "
        "pseudo-random generators, and the analysis of mixing times of "
        "Markov chains."
    )
    add_justified(doc,
        "Spectral graph theory gives a beautiful way to recognise "
        "expanders. For a d-regular graph, define the spectral gap as "
        "d − λ₂(A), where λ₂ is the second-largest adjacency "
        "eigenvalue. The Cheeger inequality states roughly that a "
        "graph is a good expander if and only if this spectral gap is "
        "large. Explicit constructions of expanders (such as the famous "
        "Ramanujan graphs of Lubotzky, Phillips and Sarnak, 1988) "
        "achieve essentially the largest possible spectral gap."
    )

    add_figure(doc, "fig16_expander.png",
               "Figure 10.1 — A cycle (small spectral gap, poor expander) versus "
               "a random 3-regular graph (large gap, expander-like).")

    add_justified(doc,
        "The two graphs in Figure 10.1 have the same number of "
        "vertices, yet very different spectral gaps. The right-hand "
        "graph is much harder to disconnect, even though it does not "
        "have many more edges than the cycle on the left."
    )
    page_break(doc)


# ===================================================================
# Chapter 11 — Applications (pages 20-21)
# ===================================================================
def chapter11(doc):
    # Page 20
    add_heading(doc, "Chapter 11 — Applications of Spectral Methods",
                level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "11.1  PageRank — Ranking Web Pages", level=2)
    add_justified(doc,
        "The original Google search engine, designed by Sergey Brin "
        "and Larry Page in 1998, ranked web pages using an eigenvector "
        "of a matrix derived from the web graph. The web is modelled "
        "as a directed graph where each web page is a vertex and each "
        "hyperlink is an edge. A modified adjacency matrix M is built "
        "so that the rows are stochastic (sum to 1). PageRank is the "
        "eigenvector of M for the eigenvalue 1, scaled to sum to 1."
    )

    add_figure(doc, "fig17_pagerank.png",
               "Figure 11.1 — A toy web graph with PageRank scores; node size and "
               "colour reflect importance.")

    add_justified(doc,
        "Pages that are linked from many important pages receive high "
        "PageRank scores, while pages with few or unimportant inbound "
        "links score low. The whole algorithm is essentially one "
        "eigenvalue computation on a (huge!) adjacency-like matrix."
    )
    page_break(doc)

    # Page 21
    add_heading(doc, "11.2  Spectral Clustering", level=2)
    add_justified(doc,
        "Spectral clustering uses the Fiedler vector — and more "
        "generally, the first few Laplacian eigenvectors — to group "
        "data points that are similar. Given a set of data points one "
        "first builds a similarity graph: each data point is a vertex, "
        "and edges connect points that are close to each other. Then "
        "the Laplacian is computed, and the smallest few eigenvectors "
        "are used as new coordinates. A simple clustering algorithm "
        "(such as k-means) is run on these new coordinates."
    )

    add_figure(doc, "fig18_spectral_clustering.png",
               "Figure 11.2 — Three blobs of points correctly separated using "
               "spectral clustering.")

    add_justified(doc,
        "Spectral clustering succeeds where simpler methods often "
        "fail, because it relies on the global geometry of the graph "
        "rather than on raw distances. It is now a standard technique "
        "in image segmentation, community detection in social "
        "networks, and many other areas."
    )
    page_break(doc)


# ===================================================================
# Chapter 12 — Worked Example (pages 22-23)
# ===================================================================
def chapter12(doc):
    # Page 22
    add_heading(doc, "Chapter 12 — A Complete Worked Example", level=1)
    add_horizontal_rule(doc)

    add_heading(doc, "12.1  The Graph", level=2)
    add_justified(doc,
        "Let us work through a complete example. Consider the graph G "
        "on 4 vertices with edge set E = {12, 23, 34, 14, 13}. That is, "
        "G is a 4-cycle 1–2–3–4–1 with the extra diagonal edge 1–3."
    )

    add_figure(doc, "fig19_worked_example.png",
               "Figure 12.1 — The graph G used for the full eigendecomposition.")

    add_justified(doc, "The adjacency matrix is:")
    add_math_line(doc, "A = [[0, 1, 1, 1], [1, 0, 1, 0], [1, 1, 0, 1], [1, 0, 1, 0]].")
    add_justified(doc,
        "Vertices 1 and 3 have degree 3, while vertices 2 and 4 have "
        "degree 2. The degree matrix is therefore D = diag(3, 2, 3, 2), "
        "and the Laplacian is:"
    )
    add_math_line(doc, "L = D − A = [[3,−1,−1,−1], [−1,2,−1,0], [−1,−1,3,−1], [−1,0,−1,2]].")

    page_break(doc)

    # Page 23
    add_heading(doc, "12.2  Computing the Spectrum", level=2)
    add_justified(doc,
        "Solving det(A − λI) = 0 gives the characteristic polynomial "
        "λ⁴ − 5λ² − 4λ. Factoring carefully (or using a computer "
        "algebra system) yields the eigenvalues:"
    )
    add_math_line(doc, "λ₁ ≈ 2.5616,   λ₂ = 0,   λ₃ ≈ −1.0000,   λ₄ ≈ −1.5616.")
    add_justified(doc,
        "So the spectrum of A is {2.56, 0.00, −1.00, −1.56}. The "
        "Laplacian L has eigenvalues 0, 2, 4, 4 (this can be verified "
        "directly). Because the smallest Laplacian eigenvalue is 0 "
        "with multiplicity exactly 1, the graph is connected — and "
        "indeed it is."
    )

    add_figure(doc, "fig20_worked_spectrum.png",
               "Figure 12.2 — The adjacency spectrum of the example graph G.")

    add_heading(doc, "12.3  What the Spectrum Tells Us", level=2)
    add_bullet(doc, "λ₁ ≈ 2.56 is between the average degree (2.5) and "
                    "the maximum degree (3), as our bounds predicted.")
    add_bullet(doc, "Since the Laplacian has eigenvalue 0 with "
                    "multiplicity 1, the graph is connected.")
    add_bullet(doc, "Wilf's bound gives χ(G) ≤ 1 + 2.56 = 3.56, so "
                    "χ(G) ≤ 3. Since G contains the triangle 1-2-3, we "
                    "must in fact have χ(G) = 3.")
    add_bullet(doc, "Kirchhoff's Matrix-Tree Theorem gives "
                    "(1/4) × 2 × 4 × 4 = 8 spanning trees, which one "
                    "can verify by listing them.")
    page_break(doc)


# ===================================================================
# Chapter 13 — Conclusion (page 24)
# ===================================================================
def chapter13(doc):
    add_heading(doc, "Chapter 13 — Conclusion", level=1)
    add_horizontal_rule(doc)

    add_justified(doc,
        "Spectral graph theory turns combinatorial questions about "
        "graphs into algebraic questions about matrices. From the "
        "adjacency matrix we read off connections; from its eigenvalues "
        "we read off connectivity, colourability, expansion properties, "
        "and the existence of certain substructures. From the Laplacian "
        "we read off the number of components, the number of spanning "
        "trees, and natural ways to partition a graph."
    )
    add_justified(doc,
        "For a first-semester student, the most striking lesson is "
        "that linear algebra and graph theory — two subjects that "
        "appear quite separate at first sight — are deeply connected. "
        "An eigenvalue is not just an abstract number satisfying "
        "Mv = λv; it can describe how tightly a friendship network is "
        "knitted together, how robust a communication backbone is, or "
        "how Google ranks billions of web pages."
    )

    add_figure(doc, "fig21_mindmap.png",
               "Figure 13.1 — A concept map of the main pillars of spectral graph theory.")

    add_justified(doc,
        "Beyond this introductory report, the field opens up to many "
        "advanced topics: random walks on graphs, the Cheeger "
        "inequality, Ramanujan graphs, expander codes, and "
        "graph-Laplacian methods in machine learning. All of them "
        "build on the same idea — that the spectrum of a graph is a "
        "rich, structural invariant worth studying carefully."
    )
    page_break(doc)


# ===================================================================
# References (page 25)
# ===================================================================
def references(doc):
    add_heading(doc, "References", level=1)
    add_horizontal_rule(doc)

    refs = [
        "[1]  N. Biggs. Algebraic Graph Theory, 2nd edition. "
        "Cambridge Mathematical Library, Cambridge University Press, "
        "1993.",

        "[2]  D. Cvetković, M. Doob, and H. Sachs. Spectra of Graphs: "
        "Theory and Applications, 3rd edition. Johann Ambrosius Barth "
        "Verlag, Heidelberg, 1995.",

        "[3]  F. R. K. Chung. Spectral Graph Theory. CBMS Regional "
        "Conference Series in Mathematics, vol. 92, American "
        "Mathematical Society, 1997.",

        "[4]  M. Fiedler. \"Algebraic connectivity of graphs.\" "
        "Czechoslovak Mathematical Journal, vol. 23, no. 2, "
        "pp. 298–305, 1973.",

        "[5]  G. Kirchhoff. \"Über die Auflösung der Gleichungen, auf "
        "welche man bei der Untersuchung der linearen Verteilung "
        "galvanischer Ströme geführt wird.\" Annalen der Physik und "
        "Chemie, vol. 72, pp. 497–508, 1847.",

        "[6]  H. S. Wilf. \"The eigenvalues of a graph and its "
        "chromatic number.\" Journal of the London Mathematical "
        "Society, vol. 42, pp. 330–332, 1967.",

        "[7]  A. J. Hoffman. \"On eigenvalues and colorings of "
        "graphs.\" In B. Harris (ed.), Graph Theory and its "
        "Applications, Academic Press, New York, 1970, pp. 79–91.",

        "[8]  S. Brin and L. Page. \"The anatomy of a large-scale "
        "hypertextual web search engine.\" Computer Networks and ISDN "
        "Systems, vol. 30, no. 1–7, pp. 107–117, 1998.",

        "[9]  A. Lubotzky, R. Phillips, and P. Sarnak. \"Ramanujan "
        "graphs.\" Combinatorica, vol. 8, no. 3, pp. 261–277, 1988.",

        "[10]  U. von Luxburg. \"A tutorial on spectral clustering.\" "
        "Statistics and Computing, vol. 17, no. 4, pp. 395–416, 2007.",

        "[11]  D. A. Spielman. \"Spectral graph theory.\" In U. Naumann "
        "and O. Schenk (eds.), Combinatorial Scientific Computing, CRC "
        "Press, 2012, pp. 495–524.",

        "[12]  R. Diestel. Graph Theory, 5th edition. Graduate Texts "
        "in Mathematics, vol. 173, Springer, 2017.",

        "[13]  A. E. Brouwer and W. H. Haemers. Spectra of Graphs. "
        "Universitext, Springer, New York, 2012.",
    ]

    for r in refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.first_line_indent = Inches(-0.4)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(r)
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.font.color.rgb = DARKGREY


# ===================================================================
# Build
# ===================================================================
def build():
    doc = Document()

    # Page setup: standard 1-inch margins, A4
    set_margins(doc)

    # Theme: Times New Roman + heading colours
    set_default_font(doc)
    configure_heading_styles(doc)

    # No borders anywhere
    remove_page_borders(doc)

    # Footer: centered "Page X"
    add_footer(doc)

    # Build pages
    cover_page(doc)              # 1
    table_of_contents(doc)       # 2
    acknowledgement_and_abstract(doc)  # 3
    chapter1(doc)                # 4-5
    chapter2(doc)                # 6
    chapter3(doc)                # 7-8
    chapter4(doc)                # 9
    chapter5(doc)                # 10-11
    chapter6(doc)                # 12-13
    chapter7(doc)                # 14-15
    chapter8(doc)                # 16
    chapter9(doc)                # 17-18
    chapter10(doc)               # 19
    chapter11(doc)               # 20-21
    chapter12(doc)               # 22-23
    chapter13(doc)               # 24
    references(doc)              # 25

    # Save
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    doc.save(OUTPUT)
    print(f"Saved {OUTPUT}")


if __name__ == "__main__":
    build()
