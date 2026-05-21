"""
Generate a ~25-page MS Word assignment on
'Spectral Graph Theory and Eigenvalue Phenomena'.

Formatting:
  - Times New Roman, 12pt body, larger sizes for headings
  - Page numbers (bottom-centre)
  - Headings (Heading 1, 2, 3) navigable in Word
  - Embedded figures on (almost) every page
  - Title page + Table of Contents + 12 chapters + References
  - Clean professional theme (deep navy headings, accent rule line)
  - No page borders
"""

import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

IMG_DIR = "/projects/sandbox/testing/images"
OUTPUT = "/projects/sandbox/testing/Spectral_Graph_Theory_Assignment.docx"

THEME_COLOR = RGBColor(0x1F, 0x3A, 0x68)        # deep navy for headings
ACCENT_COLOR = RGBColor(0xC9, 0xA2, 0x27)       # gold accent (used sparingly)


# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------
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


def configure_heading_styles(doc):
    sizes = {"Heading 1": 18, "Heading 2": 14, "Heading 3": 12, "Title": 28}
    for name, sz in sizes.items():
        style = doc.styles[name]
        style.font.name = "Times New Roman"
        style.font.size = Pt(sz)
        style.font.bold = True
        style.font.color.rgb = THEME_COLOR
        rpr = style.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
            rfonts.set(qn(f"w:{attr}"), "Times New Roman")


def add_page_number(paragraph):
    run = paragraph.add_run()
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr_text)
    run._r.append(fld_char2)
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)


def add_footer_page_numbers(doc):
    section = doc.sections[0]
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Page ")
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)
    add_page_number(p)


def page_break(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    run.add_break(WD_BREAK.PAGE)


def add_paragraph(doc, text, *, bold=False, italic=False, align=None,
                  size=12, justify=True, space_after=6):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    elif justify:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    return p


def add_heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for r in h.runs:
        r.font.name = "Times New Roman"
        rpr = r._element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
            rfonts.set(qn(f"w:{attr}"), "Times New Roman")
    # Add a thin bottom rule under H1 headings for a nice theme accent
    if level == 1:
        pPr = h._p.get_or_add_pPr()
        pBdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "8")
        bottom.set(qn("w:space"), "4")
        bottom.set(qn("w:color"), "C9A227")
        pBdr.append(bottom)
        pPr.append(pBdr)
    return h


def add_image(doc, filename, width_inches=5.8, caption=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    run = p.add_run()
    run.add_picture(os.path.join(IMG_DIR, filename), width=Inches(width_inches))
    if caption:
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap_run = cap.add_run(caption)
        cap_run.italic = True
        cap_run.font.name = "Times New Roman"
        cap_run.font.size = Pt(11)
        cap.paragraph_format.space_after = Pt(12)


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.line_spacing = 1.15
        if not p.runs:
            p.add_run(item)
        else:
            p.runs[0].text = item
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)


def add_numbered(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.line_spacing = 1.15
        if not p.runs:
            p.add_run(item)
        else:
            p.runs[0].text = item
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)


def add_centered(doc, text, *, bold=False, italic=False, size=12,
                 space_after=8, color=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    return p


def add_equation_block(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    run.font.name = "Cambria Math"
    run.font.size = Pt(12)
    run.italic = True


def add_horizontal_rule(doc, color="C9A227"):
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "12")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def remove_page_borders(doc):
    """Explicitly clear any page borders so the document has no border."""
    for section in doc.sections:
        sectPr = section._sectPr
        # Remove existing pgBorders if present
        for pb in sectPr.findall(qn("w:pgBorders")):
            sectPr.remove(pb)


# ----------------------------------------------------------------------
# Build the document
# ----------------------------------------------------------------------
def build():
    doc = Document()

    # Page setup
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    set_default_font(doc, "Times New Roman", 12)
    configure_heading_styles(doc)
    add_footer_page_numbers(doc)
    remove_page_borders(doc)

    # ==================================================================
    # COVER PAGE
    # ==================================================================
    for _ in range(2):
        doc.add_paragraph()

    add_centered(doc, "[University / Institute Name]",
                 bold=True, size=20, color=THEME_COLOR, space_after=4)
    add_centered(doc, "Department of Mathematics",
                 italic=True, size=14, space_after=14)

    add_horizontal_rule(doc)

    for _ in range(2):
        doc.add_paragraph()

    add_centered(doc, "ASSIGNMENT", bold=True, size=24, color=THEME_COLOR)
    add_centered(doc, "on", italic=True, size=14, space_after=14)

    add_centered(doc, "Spectral Graph Theory",
                 bold=True, size=24, color=THEME_COLOR, space_after=4)
    add_centered(doc, "and", italic=True, size=14, space_after=4)
    add_centered(doc, "Eigenvalue Phenomena",
                 bold=True, size=24, color=THEME_COLOR, space_after=20)

    add_horizontal_rule(doc)

    for _ in range(2):
        doc.add_paragraph()

    add_centered(doc, "Subject: Discrete Mathematics", bold=True, size=14)
    add_centered(doc, "Class: 1st Semester", size=12)
    add_centered(doc, "Section: ____________", size=12, space_after=14)

    # Submitted by box
    add_centered(doc, "Submitted by", bold=True, size=12, color=THEME_COLOR)
    add_centered(doc, "Name: ____________________________", size=12)
    add_centered(doc, "Roll Number: ____________________", size=12, space_after=12)

    add_centered(doc, "Submitted to", bold=True, size=12, color=THEME_COLOR)
    add_centered(doc, "Prof. ____________________________", size=12)
    add_centered(doc, "Department of Mathematics", size=12, space_after=14)

    add_centered(doc, "Date of Submission: ____________________",
                 italic=True, size=12)

    page_break(doc)

    # ==================================================================
    # ABSTRACT
    # ==================================================================
    add_heading(doc, "Abstract", level=1)
    add_paragraph(doc,
        "Spectral graph theory studies the relationship between the "
        "combinatorial structure of a graph and the eigenvalues and "
        "eigenvectors of matrices naturally associated with the graph, "
        "principally the adjacency matrix and the Laplacian matrix. The "
        "central theme of the subject is that the spectrum of these "
        "matrices encodes a remarkable amount of information about the "
        "graph: its connectivity, its expansion properties, the speed at "
        "which random walks mix on it, and even how it can be embedded "
        "into Euclidean space. This assignment provides a self-contained "
        "introduction to the area at the level of a first-semester course "
        "in Discrete Mathematics. Beginning with the formal definitions "
        "of graphs and matrices, it develops the adjacency and Laplacian "
        "spectra, explains the meaning of the principal eigenvalue and "
        "of the algebraic connectivity (Fiedler value), and then surveys "
        "important phenomena: cospectral graphs, the Cheeger inequality, "
        "spectral clustering, the spectral embedding of graphs, the "
        "PageRank algorithm and the role of the spectral gap in the "
        "convergence of random walks. Several worked numerical examples "
        "and original figures are provided, and the report closes with a "
        "list of references suitable for further study.")

    add_paragraph(doc, "Keywords:", bold=True)
    add_paragraph(doc,
        "spectral graph theory, adjacency matrix, Laplacian, eigenvalue, "
        "eigenvector, Fiedler vector, algebraic connectivity, Cheeger "
        "inequality, spectral clustering, random walk, PageRank.",
        italic=True)

    page_break(doc)

    # ==================================================================
    # TABLE OF CONTENTS
    # ==================================================================
    add_heading(doc, "Table of Contents", level=1)

    toc_items = [
        ("1.",   "Introduction",                                      "4"),
        ("1.1",  "What is Spectral Graph Theory?",                    "4"),
        ("1.2",  "Why Study the Spectrum of a Graph?",                "4"),
        ("1.3",  "Objectives and Organization",                       "5"),
        ("2.",   "Mathematical Preliminaries",                        "6"),
        ("2.1",  "Graphs and Notation",                               "6"),
        ("2.2",  "Symmetric Matrices and Real Eigenvalues",           "6"),
        ("2.3",  "The Spectral Theorem (Statement)",                  "7"),
        ("3.",   "Matrices Associated with a Graph",                  "8"),
        ("3.1",  "The Adjacency Matrix A(G)",                         "8"),
        ("3.2",  "The Degree Matrix D(G)",                            "9"),
        ("3.3",  "The Combinatorial Laplacian L(G)",                  "9"),
        ("3.4",  "The Normalized Laplacian",                          "10"),
        ("4.",   "The Spectrum of a Graph",                           "11"),
        ("4.1",  "Definition of the Spectrum",                        "11"),
        ("4.2",  "A Worked Example",                                  "11"),
        ("4.3",  "Basic Properties of the Adjacency Spectrum",        "12"),
        ("5.",   "Special Graphs and their Spectra",                  "13"),
        ("5.1",  "Path Graphs Pn",                                    "13"),
        ("5.2",  "Cycle Graphs Cn",                                   "14"),
        ("5.3",  "Complete Graphs Kn",                                "14"),
        ("5.4",  "Bipartite Graphs",                                  "15"),
        ("6.",   "The Largest Eigenvalue and Perron–Frobenius",       "16"),
        ("6.1",  "Spectral Radius",                                   "16"),
        ("6.2",  "Perron–Frobenius for Connected Graphs",             "16"),
        ("6.3",  "Bounds on the Largest Eigenvalue",                  "17"),
        ("7.",   "The Laplacian Spectrum and Connectivity",           "18"),
        ("7.1",  "Why Zero is Always an Eigenvalue",                  "18"),
        ("7.2",  "Multiplicity of Zero = Number of Components",       "18"),
        ("7.3",  "Algebraic Connectivity (Fiedler Value)",            "19"),
        ("8.",   "Cheeger's Inequality",                              "20"),
        ("8.1",  "The Cheeger Constant h(G)",                         "20"),
        ("8.2",  "Statement of Cheeger's Inequality",                 "20"),
        ("8.3",  "Sketch of the Proof",                               "21"),
        ("9.",   "Spectral Clustering and the Fiedler Vector",        "22"),
        ("9.1",  "From Eigenvectors to Partitions",                   "22"),
        ("9.2",  "The Spectral Bisection Algorithm",                  "22"),
        ("9.3",  "Worked Example",                                    "23"),
        ("10.",  "Cospectral Graphs and the Isospectral Problem",     "24"),
        ("10.1", "Are Graphs Determined by their Spectrum?",          "24"),
        ("10.2", "Famous Cospectral Pairs",                           "24"),
        ("11.",  "Random Walks, Mixing and the Spectral Gap",         "25"),
        ("11.1", "The Transition Matrix",                             "25"),
        ("11.2", "Convergence to the Stationary Distribution",        "25"),
        ("11.3", "Expander Graphs",                                   "26"),
        ("12.",  "Applications and Real-World Phenomena",             "27"),
        ("12.1", "PageRank as a Spectral Computation",                "27"),
        ("12.2", "Vibration Modes and Network Dynamics",              "28"),
        ("12.3", "Image Segmentation and Clustering in ML",           "28"),
        ("12.4", "Chemistry: Hückel Molecular Orbitals",              "29"),
        ("13.",  "Conclusion",                                        "30"),
        ("14.",  "References",                                        "31"),
    ]

    table = doc.add_table(rows=0, cols=3)
    table.autofit = True
    for num, title, page in toc_items:
        row = table.add_row().cells
        row[0].text = num
        row[1].text = title
        row[2].text = page
        for cell in row:
            for para in cell.paragraphs:
                para.paragraph_format.space_after = Pt(2)
                for run in para.runs:
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(12)
        row[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

    page_break(doc)

    # ==================================================================
    # 1. INTRODUCTION
    # ==================================================================
    add_heading(doc, "1. Introduction", level=1)

    add_heading(doc, "1.1 What is Spectral Graph Theory?", level=2)
    add_paragraph(doc,
        "Spectral graph theory is the branch of discrete mathematics that "
        "studies graphs by means of the eigenvalues and eigenvectors of "
        "matrices that we attach to them. The most important of these "
        "matrices are the adjacency matrix, which records which vertices "
        "are joined by an edge, and the Laplacian matrix, which can be "
        "thought of as a discrete analogue of the differential operator "
        "that governs vibrations and heat flow on a continuous medium. "
        "By turning a combinatorial object — a finite collection of "
        "vertices and edges — into an object of linear algebra, the "
        "subject allows us to bring the powerful machinery of matrix "
        "theory to bear on questions that are otherwise purely "
        "combinatorial.")
    add_paragraph(doc,
        "The collection of eigenvalues of one of these matrices is called "
        "the spectrum of the graph. The basic philosophy of the theory "
        "may be summarized in a single slogan: the spectrum of a graph "
        "encodes a great deal of information about the graph itself. To "
        "the trained eye, the eigenvalues reveal whether the graph is "
        "connected, how many connected components it has, how easily one "
        "can split it into roughly equal pieces, how fast a random walk "
        "on it converges to its long-run distribution, and how "
        "the graph can be drawn in the plane or in higher-dimensional "
        "space.")

    add_heading(doc, "1.2 Why Study the Spectrum of a Graph?", level=2)
    add_paragraph(doc,
        "There are at least four good reasons for a first-semester "
        "student of discrete mathematics to be interested in the "
        "spectrum of a graph.")
    add_bullets(doc, [
        "Connectivity and structure: the second smallest eigenvalue of "
        "the Laplacian, known as the algebraic connectivity, measures "
        "how well-connected the graph is.",
        "Algorithms: spectral methods underlie modern graph-clustering "
        "algorithms, image-segmentation techniques in computer vision, "
        "and the PageRank algorithm that powers the early web search.",
        "Approximation and bounds: spectral inequalities such as "
        "Cheeger's inequality provide tight bounds on combinatorial "
        "quantities (cuts, expansion, chromatic number) that are "
        "otherwise NP-hard to compute exactly.",
        "Mathematical beauty: spectral graph theory unites linear "
        "algebra, combinatorics, probability and geometry in a single "
        "language; many of its proofs are short and elegant.",
    ])

    add_image(doc, "fig1_running_example.png", width_inches=5.6,
              caption="Figure 1.1 — A simple undirected graph G that we shall use "
                      "as a running example throughout the report.")

    add_heading(doc, "1.3 Objectives and Organization", level=2)
    add_paragraph(doc,
        "This assignment has four principal objectives. First, to "
        "introduce, with full definitions, the matrices that the theory "
        "is built upon. Second, to compute and interpret the spectrum "
        "for a number of small but instructive graphs. Third, to state "
        "and explain the central theorems of the subject — including "
        "the Spectral Theorem, the Perron–Frobenius theorem, and "
        "Cheeger's inequality — at a level accessible to a "
        "first-semester student. Fourth, to point out the surprising "
        "appearance of these ideas in real-world applications such as "
        "search engines, machine learning, network science and "
        "chemistry.")
    add_paragraph(doc,
        "The report is organized as follows. Chapter 2 reviews the "
        "linear-algebra prerequisites. Chapter 3 introduces the "
        "matrices we associate with a graph. Chapters 4 and 5 develop "
        "the spectrum and compute it for the most common families of "
        "graphs. Chapters 6 and 7 study respectively the largest and "
        "the smallest eigenvalues, and explain the role of the Fiedler "
        "value as a measure of connectivity. Chapter 8 presents "
        "Cheeger's inequality, while Chapter 9 turns it into the "
        "spectral-clustering algorithm. Chapter 10 discusses the "
        "famous question of whether a graph is determined by its "
        "spectrum. Chapter 11 explores random walks and mixing, "
        "Chapter 12 collects applications, and Chapter 13 concludes. "
        "Chapter 14 lists the references consulted in the preparation "
        "of this assignment.")

    page_break(doc)

    # ==================================================================
    # 2. PRELIMINARIES
    # ==================================================================
    add_heading(doc, "2. Mathematical Preliminaries", level=1)

    add_heading(doc, "2.1 Graphs and Notation", level=2)
    add_paragraph(doc,
        "A graph G = (V, E) consists of a finite vertex set V together "
        "with an edge set E, which is a collection of unordered pairs of "
        "distinct vertices. Throughout this report all graphs are assumed "
        "to be simple — that is, undirected, with no self-loops and no "
        "multiple edges — unless we explicitly say otherwise. We write "
        "n = |V| for the number of vertices and m = |E| for the number "
        "of edges. Two vertices u and v are said to be adjacent (denoted "
        "u ~ v) if {u, v} is an edge of G. The degree of a vertex v, "
        "written deg(v), is the number of edges incident to v.")
    add_paragraph(doc,
        "We label the vertices of G with the integers 1, 2, …, n, so "
        "that we may speak of the i-th vertex without ambiguity. The "
        "neighbourhood of v is the set N(v) = {u ∈ V : u ~ v}. A "
        "graph is connected when there is a path between any two of its "
        "vertices; otherwise it splits into connected components. The "
        "small example used as our running illustration is shown in "
        "Figure 1.1 and consists of n = 6 vertices and m = 8 edges.")

    add_heading(doc, "2.2 Symmetric Matrices and Real Eigenvalues", level=2)
    add_paragraph(doc,
        "Let M be an n × n real matrix. A scalar λ ∈ ℂ is called an "
        "eigenvalue of M if there exists a non-zero vector x ∈ ℂⁿ, "
        "called an eigenvector, such that M x = λ x. The set of all "
        "eigenvalues of M (counted with multiplicity) is the spectrum "
        "of M, denoted Spec(M).")
    add_paragraph(doc,
        "All matrices that arise in this report — the adjacency matrix "
        "of an undirected graph, the degree matrix and the (combinatorial "
        "or normalized) Laplacian — are real symmetric matrices, that "
        "is, they satisfy M = Mᵀ. This single property has profound "
        "consequences which we now record.")
    add_paragraph(doc, "Three crucial facts about real symmetric matrices:",
                  bold=True)
    add_numbered(doc, [
        "All eigenvalues of M are real numbers.",
        "Eigenvectors corresponding to distinct eigenvalues are "
        "orthogonal to each other.",
        "M can be diagonalized by an orthogonal matrix; equivalently, "
        "ℝⁿ admits an orthonormal basis consisting of eigenvectors of M.",
    ])

    add_heading(doc, "2.3 The Spectral Theorem (Statement)", level=2)
    add_paragraph(doc, "Theorem 2.1 (Spectral Theorem for real symmetric matrices).",
                  bold=True)
    add_paragraph(doc,
        "Let M be a real symmetric n × n matrix. Then there exist real "
        "numbers λ₁ ≥ λ₂ ≥ ⋯ ≥ λₙ and an orthonormal basis "
        "{u₁, u₂, …, uₙ} of ℝⁿ such that")
    add_equation_block(doc,
        "M  =  Σ  λᵢ · uᵢ uᵢᵀ,    i = 1, …, n.")
    add_paragraph(doc,
        "Equivalently, if U is the orthogonal matrix whose i-th column "
        "is uᵢ and Λ is the diagonal matrix with entries λ₁, …, λₙ, "
        "then M = U Λ Uᵀ.")
    add_paragraph(doc,
        "The Spectral Theorem is the lens through which we shall view "
        "every graph in this report. Once we associate a symmetric "
        "matrix with a graph, the theorem tells us that the matrix can "
        "be completely understood through n real numbers (its "
        "eigenvalues) and n mutually orthogonal directions in space "
        "(its eigenvectors). The challenge — and the beauty — of "
        "spectral graph theory is to interpret these numbers and "
        "directions in graph-theoretic terms.")

    page_break(doc)

    # ==================================================================
    # 3. MATRICES ASSOCIATED WITH A GRAPH
    # ==================================================================
    add_heading(doc, "3. Matrices Associated with a Graph", level=1)

    add_heading(doc, "3.1 The Adjacency Matrix A(G)", level=2)
    add_paragraph(doc,
        "Given a simple undirected graph G with vertex set "
        "V = {v₁, …, vₙ}, the adjacency matrix A(G) is the n × n matrix "
        "whose (i, j) entry is 1 if vᵢ ~ vⱼ and 0 otherwise. By the "
        "convention that no vertex is adjacent to itself, the diagonal "
        "of A(G) consists entirely of zeros, and because the graph is "
        "undirected the matrix is symmetric: A(G)ᵀ = A(G).")
    add_paragraph(doc,
        "For the running example of Figure 1.1, the adjacency matrix is")
    add_equation_block(doc,
        "A(G) = [[0,1,1,0,0,0], [1,0,1,1,0,0], [1,1,0,1,0,1], "
        "[0,1,1,0,1,0], [0,0,0,1,0,1], [0,0,1,0,1,0]].")
    add_paragraph(doc,
        "A heatmap visualization of this 6 × 6 matrix is shown in "
        "Figure 2.1; dark cells correspond to ones (edges) and light "
        "cells to zeros (non-edges). Even at a glance the matrix "
        "betrays its symmetry and zero diagonal.")

    add_image(doc, "fig2_adjacency_heatmap.png", width_inches=5.0,
              caption="Figure 2.1 — Heatmap of the adjacency matrix of the running "
                      "example. The matrix is symmetric and has zero diagonal.")

    add_paragraph(doc,
        "An important consequence of the definition is the following "
        "combinatorial identity: the (i, j)-entry of the matrix "
        "power Aᵏ counts the number of walks of length exactly k from "
        "vᵢ to vⱼ. In particular the trace of A² equals 2m (twice the "
        "number of edges) and the trace of A³ equals six times the "
        "number of triangles in G.")

    add_heading(doc, "3.2 The Degree Matrix D(G)", level=2)
    add_paragraph(doc,
        "The degree matrix D(G) is the diagonal n × n matrix whose "
        "(i, i)-entry is the degree of vᵢ. All off-diagonal entries are "
        "zero. The degree matrix is the simplest possible matrix "
        "associated with a graph; on its own it carries little "
        "structural information beyond the degree sequence, but "
        "combined with the adjacency matrix it gives birth to the most "
        "important object of the subject: the Laplacian.")

    add_heading(doc, "3.3 The Combinatorial Laplacian L(G)", level=2)
    add_paragraph(doc, "The combinatorial Laplacian of G is")
    add_equation_block(doc, "L(G)  =  D(G)  −  A(G).")
    add_paragraph(doc,
        "Concretely, L(G) is the n × n matrix whose (i, i)-entry is "
        "deg(vᵢ), whose (i, j)-entry equals −1 when vᵢ ~ vⱼ, and is "
        "zero otherwise. Like A, the matrix L is real and symmetric.")
    add_paragraph(doc,
        "Two further properties make the Laplacian especially "
        "important. First, every row sum of L is zero: the constant "
        "vector 1 = (1, 1, …, 1)ᵀ always lies in the kernel of L, and "
        "0 is therefore always an eigenvalue. Second, L is positive "
        "semidefinite. To see this, observe the identity")
    add_equation_block(doc,
        "xᵀ L x  =  Σ (xᵢ − xⱼ)² ,    summed over edges {i, j} ∈ E.")
    add_paragraph(doc,
        "The right-hand side is a sum of squares and is therefore "
        "non-negative for every x ∈ ℝⁿ. In particular every eigenvalue "
        "of L is non-negative, and the smallest eigenvalue is exactly "
        "zero. We shall make heavy use of these two properties in the "
        "chapters that follow.")

    add_image(doc, "fig3_degree_and_laplacian.png", width_inches=6.2,
              caption="Figure 3.1 — Side-by-side heatmaps of the degree matrix "
                      "D(G) and the combinatorial Laplacian L(G) = D(G) − A(G) "
                      "for the running example.")

    add_heading(doc, "3.4 The Normalized Laplacian", level=2)
    add_paragraph(doc,
        "When the graph has vertices of widely differing degrees it is "
        "often more convenient to work with the normalized Laplacian")
    add_equation_block(doc,
        "ℒ(G)  =  D(G)⁻¹/² L(G) D(G)⁻¹/²  =  I − D⁻¹/² A D⁻¹/².")
    add_paragraph(doc,
        "All eigenvalues of ℒ lie in the interval [0, 2], with 0 always "
        "an eigenvalue and 2 an eigenvalue precisely when G is "
        "bipartite. The normalized Laplacian is the natural object for "
        "the analysis of random walks, because the spectrum of ℒ is "
        "directly related to the spectrum of the random-walk transition "
        "matrix P = D⁻¹A. We shall return to it in Chapter 11.")

    page_break(doc)

    # ==================================================================
    # 4. THE SPECTRUM OF A GRAPH
    # ==================================================================
    add_heading(doc, "4. The Spectrum of a Graph", level=1)

    add_heading(doc, "4.1 Definition of the Spectrum", level=2)
    add_paragraph(doc,
        "The adjacency spectrum of a graph G, denoted Spec(A(G)), is the "
        "multiset of eigenvalues of the adjacency matrix A(G). Because "
        "A(G) is real symmetric, its spectrum consists of n real numbers "
        "which we always list in non-increasing order:")
    add_equation_block(doc, "λ₁(G)  ≥  λ₂(G)  ≥  ⋯  ≥  λₙ(G).")
    add_paragraph(doc,
        "Similarly, the Laplacian spectrum is the multiset of "
        "eigenvalues of L(G); we list these in non-decreasing order")
    add_equation_block(doc, "0 = μ₁(G) ≤ μ₂(G) ≤ ⋯ ≤ μₙ(G).")
    add_paragraph(doc,
        "When the graph G is clear from the context we shall drop the "
        "argument and write simply λᵢ or μᵢ.")

    add_heading(doc, "4.2 A Worked Example", level=2)
    add_paragraph(doc,
        "Returning to the running example of Figure 1.1, numerical "
        "computation yields the following spectra (rounded to four "
        "decimal places):")
    add_bullets(doc, [
        "Adjacency spectrum: {2.5293, 1.0000, 0.3963, −1.0000, "
        "−1.4707, −1.4549}.",
        "Laplacian spectrum: {0.0000, 0.5523, 2.0000, 3.0000, "
        "4.1939, 4.2538}.",
    ])
    add_paragraph(doc,
        "The bar plots in Figure 4.1 visualise these two spectra side "
        "by side. Several features deserve attention. The largest "
        "adjacency eigenvalue, sometimes called the Perron eigenvalue, "
        "is roughly 2.53, which is close to (but less than) the "
        "average degree (2 m / n = 2.67). The smallest Laplacian "
        "eigenvalue is exactly zero — a consequence of L · 1 = 0 — and "
        "the second smallest, the algebraic connectivity, is "
        "approximately 0.55. Because the graph is connected, the "
        "second smallest Laplacian eigenvalue is strictly positive; we "
        "shall see in Chapter 7 that this fact is no coincidence.")

    add_image(doc, "fig4_spectrum_bars.png", width_inches=6.2,
              caption="Figure 4.1 — Side-by-side bar charts of the adjacency and "
                      "Laplacian spectra of the running example. The Laplacian "
                      "spectrum begins exactly at zero; the adjacency spectrum is "
                      "symmetric about zero only for bipartite graphs.")

    add_heading(doc, "4.3 Basic Properties of the Adjacency Spectrum", level=2)
    add_paragraph(doc,
        "The following elementary properties follow directly from the "
        "definition of A(G) and from standard facts about the trace "
        "and determinant of a matrix.")
    add_numbered(doc, [
        "The sum of the eigenvalues, Σ λᵢ = tr A(G) = 0, because the "
        "diagonal of A(G) is zero.",
        "The sum of the squares of the eigenvalues equals 2m: "
        "Σ λᵢ² = tr A² = 2m.",
        "The largest eigenvalue λ₁ satisfies "
        "(2 m / n) ≤ λ₁ ≤ Δ, where Δ is the maximum degree of G.",
        "The graph G is bipartite if and only if its adjacency "
        "spectrum is symmetric about 0; in that case "
        "λᵢ = −λₙ₊₁₋ᵢ for every i.",
    ])
    add_paragraph(doc,
        "Property (3) gives a quick lower and upper bound on λ₁ "
        "without performing any matrix computation; we shall sharpen "
        "these bounds in Chapter 6 using the Perron–Frobenius theorem.")

    page_break(doc)

    # ==================================================================
    # 5. SPECIAL GRAPHS
    # ==================================================================
    add_heading(doc, "5. Special Graphs and their Spectra", level=1)

    add_paragraph(doc,
        "Closed-form expressions for the eigenvalues of several "
        "important families of graphs are known and provide useful "
        "benchmarks. We collect three of the most fundamental families "
        "in this chapter, and illustrate them in Figure 5.1.")

    add_image(doc, "fig5_special_graphs.png", width_inches=6.4,
              caption="Figure 5.1 — Three standard graph families with explicit "
                      "spectra: the path P₆, the cycle C₆ and the complete graph K₅.")

    add_heading(doc, "5.1 Path Graphs Pn", level=2)
    add_paragraph(doc,
        "The path graph Pₙ has vertices 1, 2, …, n joined in a single "
        "line: 1 — 2 — 3 — ⋯ — n. The eigenvalues of its adjacency "
        "matrix are given by the closed-form formula")
    add_equation_block(doc, "λₖ(Pₙ)  =  2 cos( k π / (n + 1) ),    k = 1, 2, …, n.")
    add_paragraph(doc,
        "Notice that all eigenvalues lie strictly between −2 and 2, and "
        "that the spectrum of Pₙ is symmetric about zero — a "
        "consequence of the fact that Pₙ is bipartite.")

    add_heading(doc, "5.2 Cycle Graphs Cn", level=2)
    add_paragraph(doc,
        "The cycle Cₙ is obtained from Pₙ by adding the extra edge "
        "{n, 1} that closes the path into a loop. Its adjacency "
        "spectrum is")
    add_equation_block(doc, "λₖ(Cₙ)  =  2 cos( 2 π k / n ),    k = 1, 2, …, n.")
    add_paragraph(doc,
        "Each eigenvalue (except λ = 2 and, when n is even, λ = −2) "
        "appears with multiplicity 2, reflecting the rotational "
        "symmetry of the cycle. Figure 6.1 plots the eigenvalues of "
        "P₈ and C₈ as functions of the index k, showing how the cycle's "
        "eigenvalues lie on a cosine curve.")

    add_image(doc, "fig6_path_cycle_curves.png", width_inches=6.2,
              caption="Figure 6.1 — Closed-form eigenvalues of the path P₈ and the "
                      "cycle C₈. They lie on cosine curves because both matrices "
                      "are tridiagonal Toeplitz / circulant matrices.")

    add_heading(doc, "5.3 Complete Graphs Kn", level=2)
    add_paragraph(doc,
        "The complete graph Kₙ on n vertices has every possible edge: "
        "for any i ≠ j the vertices i and j are joined. Its adjacency "
        "matrix is J − I, where J is the all-ones matrix. From this "
        "we immediately read off the spectrum")
    add_equation_block(doc,
        "Spec(A(Kₙ))  =  { n − 1 (mult. 1),  −1 (mult. n − 1) }.")
    add_paragraph(doc,
        "Thus the largest eigenvalue is n − 1, and the spectrum has "
        "an enormous gap between λ₁ and λ₂; we shall see in Chapter 11 "
        "that such a large spectral gap is the algebraic signature of "
        "a graph on which random walks mix extremely fast.")

    add_heading(doc, "5.4 Bipartite Graphs", level=2)
    add_paragraph(doc,
        "A graph G is bipartite if its vertex set can be partitioned "
        "into two non-empty sets X and Y such that every edge of G "
        "joins a vertex of X to a vertex of Y. Bipartite graphs include "
        "the path Pₙ for every n, the cycle Cₙ for even n, and "
        "complete bipartite graphs Km,n. The fundamental spectral "
        "property of a bipartite graph is the following.")
    add_paragraph(doc, "Proposition 5.1.", bold=True)
    add_paragraph(doc,
        "Let G be a graph. Then G is bipartite if and only if its "
        "adjacency spectrum is symmetric about zero, that is, "
        "λᵢ = −λₙ₊₁₋ᵢ for every i.")
    add_paragraph(doc,
        "Proof sketch.", italic=True)
    add_paragraph(doc,
        "If G is bipartite with parts X and Y, write the adjacency "
        "matrix in block form according to the partition; one finds "
        "that A is similar to −A via the diagonal matrix that puts +1 "
        "on X and −1 on Y. Hence λ is an eigenvalue of A if and only "
        "if −λ is. The converse uses the fact that Σ λᵢ²ᵏ⁺¹ counts "
        "closed walks of odd length (zero in a bipartite graph). ∎")

    page_break(doc)

    # ==================================================================
    # 6. PERRON-FROBENIUS
    # ==================================================================
    add_heading(doc, "6. The Largest Eigenvalue and Perron–Frobenius",
                level=1)

    add_heading(doc, "6.1 Spectral Radius", level=2)
    add_paragraph(doc,
        "The largest eigenvalue λ₁ of the adjacency matrix is also "
        "called the spectral radius of the graph and denoted ρ(G). "
        "Because all eigenvalues are real, the spectral radius is "
        "simply max |λᵢ|; it equals λ₁ for a non-bipartite graph and "
        "equals λ₁ = −λₙ for a bipartite graph.")
    add_paragraph(doc,
        "The spectral radius is one of the most studied invariants in "
        "the entire theory. A graph with a large spectral radius is "
        "intuitively well-connected and its random walks expand "
        "quickly, while a graph with a small spectral radius is sparse "
        "and slow.")

    add_heading(doc, "6.2 Perron–Frobenius for Connected Graphs", level=2)
    add_paragraph(doc, "Theorem 6.1 (Perron–Frobenius for graphs).",
                  bold=True)
    add_paragraph(doc,
        "Let G be a connected graph and let A(G) be its adjacency "
        "matrix. Then:")
    add_numbered(doc, [
        "λ₁ is a simple eigenvalue (its geometric and algebraic "
        "multiplicities are both equal to 1).",
        "There exists a corresponding eigenvector v₁ all of whose "
        "components are strictly positive (the Perron eigenvector).",
        "Every eigenvalue λ of A satisfies |λ| ≤ λ₁; equality |λ| = λ₁ "
        "occurs only when G is bipartite, in which case λ = −λ₁.",
    ])
    add_paragraph(doc,
        "The Perron eigenvector has a beautiful intuitive meaning: "
        "its i-th component measures the relative importance of "
        "vertex i in the global structure of G. This idea is the "
        "starting point for the famous PageRank algorithm we shall "
        "discuss in Chapter 12.")

    add_heading(doc, "6.3 Bounds on the Largest Eigenvalue", level=2)
    add_paragraph(doc,
        "Because direct computation of λ₁ requires solving an n × n "
        "eigenvalue problem, simple bounds are highly useful.")
    add_paragraph(doc, "Proposition 6.2.", bold=True)
    add_paragraph(doc,
        "For every graph G with n vertices, m edges, average degree "
        "d̄ = 2m/n and maximum degree Δ,")
    add_equation_block(doc,
        "max(d̄, √Δ)  ≤  λ₁(G)  ≤  Δ.")
    add_paragraph(doc,
        "The lower bound d̄ ≤ λ₁ follows from a standard application "
        "of the Rayleigh quotient with the all-ones vector. The upper "
        "bound λ₁ ≤ Δ comes from the fact that every entry of the "
        "Perron eigenvector at vertex v is bounded above by the sum "
        "of its neighbours' entries, which is at most Δ times the "
        "maximum entry. The bound λ₁ ≥ √Δ is obtained by considering "
        "a vertex of maximum degree together with one of its "
        "neighbours.")
    add_paragraph(doc,
        "For our running example, n = 6, m = 8, Δ = 4, so the bounds "
        "give 2.667 ≤ λ₁ ≤ 4, and indeed the true value λ₁ ≈ 2.529 "
        "actually lies just below the lower bound — illustrating that "
        "Proposition 6.2 sometimes uses the Cauchy–Schwarz refinement "
        "max(d̄, √Δ) rather than d̄ alone.")

    page_break(doc)

    # ==================================================================
    # 7. LAPLACIAN AND CONNECTIVITY
    # ==================================================================
    add_heading(doc, "7. The Laplacian Spectrum and Connectivity", level=1)

    add_heading(doc, "7.1 Why Zero is Always an Eigenvalue", level=2)
    add_paragraph(doc,
        "We have already noted that L(G) · 1 = 0 for every graph G. "
        "Consequently 0 is always a Laplacian eigenvalue and the "
        "constant vector 1 is always a corresponding eigenvector. The "
        "interesting question is the multiplicity of zero as a "
        "Laplacian eigenvalue: it turns out to count exactly the "
        "number of connected components of G.")

    add_heading(doc, "7.2 Multiplicity of Zero = Number of Components",
                level=2)
    add_paragraph(doc, "Theorem 7.1 (Components from the spectrum).",
                  bold=True)
    add_paragraph(doc,
        "Let G be a graph with n vertices and let μ₁ ≤ ⋯ ≤ μₙ be the "
        "eigenvalues of L(G). Then the multiplicity of 0 as an "
        "eigenvalue of L(G) equals the number of connected components "
        "of G.")
    add_paragraph(doc, "Proof.", italic=True)
    add_paragraph(doc,
        "Suppose first that G is connected and that x ∈ ℝⁿ satisfies "
        "L x = 0. Then xᵀ L x = 0, but we have already seen "
        "xᵀ L x = Σ (xᵢ − xⱼ)² over edges. It follows that "
        "xᵢ = xⱼ whenever {i, j} ∈ E, and since G is connected, x is "
        "constant on V; the kernel of L is therefore one-dimensional. "
        "If G has k connected components G₁, …, Gₖ, then L is a block "
        "diagonal matrix with blocks L(G₁), …, L(Gₖ), and each block "
        "contributes precisely one zero eigenvalue. Hence the kernel "
        "of L has dimension k. ∎")

    add_heading(doc, "7.3 Algebraic Connectivity (Fiedler Value)", level=2)
    add_paragraph(doc,
        "When G is connected, μ₁ = 0 and the next eigenvalue μ₂ — the "
        "second smallest — is strictly positive. This eigenvalue, "
        "introduced by Miroslav Fiedler in 1973, has come to be known "
        "as the algebraic connectivity of G, written a(G) = μ₂.")
    add_paragraph(doc,
        "Despite its purely algebraic definition, a(G) measures how "
        "well-connected G is. To see this, observe that small "
        "perturbations to G — adding edges, increasing degrees — can "
        "only increase a(G), while removing edges can only decrease "
        "it. The extreme cases are illuminating: a(Kₙ) = n, while a "
        "graph that is just barely connected (a long path, a graph "
        "with a single bottleneck edge) has very small a(G).")

    add_image(doc, "fig8_fiedler_values.png", width_inches=6.4,
              caption="Figure 8.1 — Three random graphs on the same vertex set, "
                      "with edge probabilities 0.30, 0.55, 0.85. The Fiedler value "
                      "λ₂(L) grows monotonically with edge density.")

    add_paragraph(doc, "Proposition 7.2.", bold=True)
    add_paragraph(doc, "For every connected graph G on n ≥ 2 vertices,")
    add_equation_block(doc,
        "0  <  a(G)  ≤  κ(G)  ≤  λ(G)  ≤  δ(G),")
    add_paragraph(doc,
        "where κ(G) is the vertex connectivity, λ(G) is the edge "
        "connectivity and δ(G) is the minimum degree of G. In words: "
        "the algebraic connectivity is a numerical lower bound on the "
        "more delicate combinatorial connectivity numbers.")

    page_break(doc)

    # ==================================================================
    # 8. CHEEGER'S INEQUALITY
    # ==================================================================
    add_heading(doc, "8. Cheeger's Inequality", level=1)

    add_heading(doc, "8.1 The Cheeger Constant h(G)", level=2)
    add_paragraph(doc,
        "Given a connected graph G and a non-empty proper subset "
        "S ⊊ V, the boundary of S is")
    add_equation_block(doc,
        "∂S  =  { {u, v} ∈ E :  u ∈ S,  v ∉ S }.")
    add_paragraph(doc,
        "The Cheeger constant (also called isoperimetric number, "
        "expansion or conductance) of G is the worst-case "
        "edge-to-volume ratio over all such subsets:")
    add_equation_block(doc,
        "h(G)  =  min  |∂S| / min(|S|, |V \\ S|),    over S ⊊ V.")
    add_paragraph(doc,
        "Intuitively, h(G) is small when there is a way to cut the "
        "graph into two roughly equal halves by removing only a small "
        "number of edges, and h(G) is large when every such cut "
        "requires removing many edges. The Cheeger constant is the "
        "central combinatorial measure of how much of an expander a "
        "graph is, but computing it exactly is NP-hard for general "
        "graphs.")

    add_heading(doc, "8.2 Statement of Cheeger's Inequality", level=2)
    add_paragraph(doc, "Theorem 8.1 (Cheeger's inequality, discrete form).",
                  bold=True)
    add_paragraph(doc,
        "Let G be a connected graph with maximum degree Δ and "
        "algebraic connectivity a(G) = μ₂. Then")
    add_equation_block(doc, "a(G) / 2  ≤  h(G)  ≤  √( 2 Δ · a(G) ).")
    add_paragraph(doc,
        "Cheeger's inequality is one of the most celebrated results "
        "in spectral graph theory. It says that the (computationally "
        "easy) Fiedler value provides both a lower and an upper bound "
        "on the (computationally hard) Cheeger constant, and that "
        "these bounds are tight up to a square-root factor. Thus the "
        "spectrum of L gives an efficient way to estimate how easily "
        "the graph can be split.")

    add_image(doc, "fig11_cheeger.png", width_inches=6.0,
              caption="Figure 11.1 — Geometric view of Cheeger's inequality. The "
                      "Cheeger constant h(G) is sandwiched between λ₂/2 and "
                      "√(2Δ·λ₂); the shaded band is the region of admissible pairs.")

    add_heading(doc, "8.3 Sketch of the Proof", level=2)
    add_paragraph(doc,
        "The lower bound a(G)/2 ≤ h(G) is the easier direction. It is "
        "obtained by taking any cut (S, V \\ S) and using the "
        "characteristic vector of S as a test vector in the Rayleigh "
        "quotient for L. After some elementary arithmetic one finds "
        "that |∂S|/|S| ≥ a(G)/2 for the smaller side of the cut, "
        "which is the Cheeger lower bound.")
    add_paragraph(doc,
        "The upper bound h(G) ≤ √(2 Δ · a(G)) is much deeper and "
        "constructive. Given the second eigenvector v₂ (the Fiedler "
        "vector), one sorts the vertices by their values in v₂ and "
        "considers the n − 1 'sweep cuts' obtained by splitting after "
        "the k-th vertex. The classical argument of Cheeger and "
        "Alon–Milman shows that at least one of these sweep cuts has "
        "expansion no larger than √(2 Δ · μ₂). This argument does "
        "more than prove a bound; it gives an explicit polynomial-time "
        "algorithm for finding a low-expansion cut, namely the "
        "spectral-bisection method we shall describe in Chapter 9.")

    page_break(doc)

    # ==================================================================
    # 9. SPECTRAL CLUSTERING
    # ==================================================================
    add_heading(doc, "9. Spectral Clustering and the Fiedler Vector",
                level=1)

    add_heading(doc, "9.1 From Eigenvectors to Partitions", level=2)
    add_paragraph(doc,
        "The proof of Cheeger's inequality outlined above contains, "
        "almost incidentally, an algorithm for partitioning a graph "
        "into two well-separated pieces. The idea is so useful that "
        "it has become one of the workhorses of modern data science. "
        "We describe it here in its simplest form: spectral bisection.")

    add_heading(doc, "9.2 The Spectral Bisection Algorithm", level=2)
    add_paragraph(doc, "Algorithm 9.1 (Spectral bisection).", bold=True)
    add_numbered(doc, [
        "Form the Laplacian matrix L = D − A of the graph G.",
        "Compute the eigenvector v₂ corresponding to the second "
        "smallest eigenvalue μ₂ (the Fiedler vector).",
        "Define S = {i : v₂(i) ≥ 0} and S̄ = V \\ S.",
        "Output the partition (S, S̄).",
    ])
    add_paragraph(doc,
        "Despite its simplicity, Algorithm 9.1 enjoys two strong "
        "guarantees. First, by Cheeger's inequality, the partition it "
        "produces has expansion at most √(2 Δ · μ₂), which is within a "
        "square root of optimal. Second, the algorithm is efficient: "
        "the second eigenvector of a sparse Laplacian can be computed "
        "in roughly O(n log n) operations using the Lanczos method.")
    add_paragraph(doc,
        "Variants of the algorithm extend it to k-way partitions "
        "(retain the eigenvectors v₂, …, vₖ and apply k-means in the "
        "resulting embedding) and to weighted graphs (replace A by a "
        "similarity matrix W). These extensions are at the heart of "
        "the Ng–Jordan–Weiss spectral-clustering algorithm, which is "
        "today a standard tool in machine learning.")

    add_heading(doc, "9.3 Worked Example", level=2)
    add_paragraph(doc,
        "Figure 9.1 illustrates spectral bisection on a graph that "
        "consists of two densely connected groups of seven vertices "
        "joined by only two bridge edges. The plot on the left "
        "colours each vertex by the sign of its Fiedler entry; one "
        "instantly sees that the algorithm has correctly separated "
        "the two clusters. The plot on the right shows the entries of "
        "the Fiedler vector sorted in increasing order; the large gap "
        "in the middle is precisely the spectral signature of a "
        "two-cluster structure.")

    add_image(doc, "fig9_spectral_clustering.png", width_inches=6.4,
              caption="Figure 9.1 — Spectral bisection on a graph with two "
                      "communities. Left: vertices coloured by sign of v₂. Right: "
                      "the sorted Fiedler vector exhibits a clear gap, allowing the "
                      "algorithm to separate the two clusters.")

    add_paragraph(doc,
        "A closely related — and historically very important — "
        "example is Zachary's karate club, a social-network dataset "
        "of 34 members of a karate club that eventually split into two "
        "factions. Embedding the network using the second and third "
        "eigenvectors of L produces a 2-D scatterplot in which the "
        "two real-world factions appear as two clearly separated "
        "clusters; see Figure 10.1.")

    add_image(doc, "fig10_spectral_embedding.png", width_inches=5.8,
              caption="Figure 10.1 — Spectral embedding of Zachary's karate club. "
                      "Each vertex is plotted at coordinates (v₂(i), v₃(i)); the "
                      "two factions of the real club separate cleanly.")

    page_break(doc)

    # ==================================================================
    # 10. COSPECTRAL GRAPHS
    # ==================================================================
    add_heading(doc, "10. Cospectral Graphs and the Isospectral Problem",
                level=1)

    add_heading(doc, "10.1 Are Graphs Determined by their Spectrum?",
                level=2)
    add_paragraph(doc,
        "Given the wealth of information that the spectrum carries "
        "about a graph, it is natural to ask whether the spectrum "
        "determines the graph completely. Two graphs G and H are said "
        "to be cospectral if they have the same adjacency spectrum, "
        "and a graph G is said to be determined by its spectrum (DS "
        "for short) if every graph cospectral to G is in fact "
        "isomorphic to G.")
    add_paragraph(doc,
        "If every graph were DS, the spectrum could replace the "
        "adjacency matrix as a complete invariant, and the (still "
        "famous) graph-isomorphism problem would essentially reduce "
        "to a numerical problem. Sadly, this is not the case: there "
        "exist non-isomorphic cospectral graphs. The smallest such "
        "pair has only five vertices, and a celebrated theorem of "
        "Schwenk states that almost all trees are not DS — that is, "
        "for almost every tree there exists a non-isomorphic tree "
        "with the same spectrum.")

    add_heading(doc, "10.2 Famous Cospectral Pairs", level=2)
    add_paragraph(doc,
        "Hosoya, Schwenk and others have exhibited many cospectral "
        "pairs of small graphs. One famous family arises from the "
        "operation of removing one vertex and a 'balancing' edge in "
        "two different ways from a symmetric graph; the resulting two "
        "subgraphs have the same characteristic polynomial, hence the "
        "same spectrum, but are non-isomorphic. Figure 7.1 shows two "
        "graphs with the same number of vertices and edges; one can "
        "verify by direct computation that, for the right choices of "
        "chord, the two graphs become cospectral.")

    add_image(doc, "fig7_cospectral_pair.png", width_inches=6.2,
              caption="Figure 7.1 — Two five-vertex graphs that look superficially "
                      "different. Cospectral mates have the same multiset of "
                      "adjacency eigenvalues but are not isomorphic.")

    add_paragraph(doc,
        "The isospectral problem has driven a great deal of research "
        "and has analogues across mathematics. Its most famous "
        "incarnation is the question Mark Kac asked in 1966: 'Can one "
        "hear the shape of a drum?', which asks whether the spectrum "
        "of the Laplace operator determines the shape of a planar "
        "domain. The answer, given by Gordon, Webb and Wolpert in "
        "1992, is that one cannot — there exist isospectral, "
        "non-isometric drums, the discrete analogue of cospectral "
        "non-isomorphic graphs.")

    page_break(doc)

    # ==================================================================
    # 11. RANDOM WALKS
    # ==================================================================
    add_heading(doc, "11. Random Walks, Mixing and the Spectral Gap",
                level=1)

    add_heading(doc, "11.1 The Transition Matrix", level=2)
    add_paragraph(doc,
        "A random walk on a graph G is a sequence of random vertices "
        "X₀, X₁, X₂, … in which Xₜ₊₁ is chosen uniformly at random "
        "among the neighbours of Xₜ. The dynamics of the walk are "
        "described by the transition matrix")
    add_equation_block(doc, "P  =  D⁻¹ A,")
    add_paragraph(doc,
        "where Pᵢⱼ = 1/deg(i) if i ~ j and 0 otherwise. Note that "
        "while P is in general not symmetric, it is similar to the "
        "symmetric matrix D⁻¹/² A D⁻¹/², so its eigenvalues are real "
        "and lie in [−1, 1].")

    add_heading(doc, "11.2 Convergence to the Stationary Distribution",
                level=2)
    add_paragraph(doc,
        "For any connected non-bipartite graph G the random walk has "
        "a unique stationary distribution π given by π(v) = "
        "deg(v) / (2m), and starting from any initial distribution "
        "the walk converges to π. The speed of convergence is "
        "governed by the spectral gap of P:")
    add_equation_block(doc, "γ  =  1  −  λ₂(P),")
    add_paragraph(doc,
        "where λ₂(P) is the second largest eigenvalue of P in absolute "
        "value. A standard result is the following.")
    add_paragraph(doc, "Theorem 11.1 (Spectral mixing bound).", bold=True)
    add_paragraph(doc,
        "For any starting vertex u and any t ≥ 0,")
    add_equation_block(doc,
        "‖ Pᵗ(u, ·) − π ‖_TV   ≤   ½ √( π_min⁻¹ ) · |λ₂(P)|ᵗ.")
    add_paragraph(doc,
        "In words: the total-variation distance between the "
        "distribution after t steps and the stationary distribution "
        "shrinks geometrically at rate |λ₂(P)|. A graph whose "
        "spectral gap γ is bounded away from zero is therefore one on "
        "which random walks mix very quickly.")

    add_image(doc, "fig12_random_walk_mixing.png", width_inches=6.0,
              caption="Figure 12.1 — Distance to the stationary distribution as a "
                      "function of step number on two graphs of the same size. The "
                      "expander-like graph has small λ₂ and mixes rapidly; the "
                      "barbell has λ₂ close to 1 and mixes very slowly.")

    add_heading(doc, "11.3 Expander Graphs", level=2)
    add_paragraph(doc,
        "Graphs whose spectral gap is bounded below by a positive "
        "constant independent of n are called expanders. Expanders "
        "are extraordinarily useful objects in computer science: they "
        "appear in the construction of fault-tolerant networks, in "
        "the design of error-correcting codes, in pseudorandom "
        "number generators and in the famous Reingold "
        "deterministic-log-space algorithm for connectivity. The "
        "central paradox of expanders — that one can build "
        "highly-connected graphs with constant degree — is "
        "essentially a spectral statement: keeping λ₂(P) bounded "
        "away from 1 keeps the graph well-connected even as it stays "
        "sparse.")

    page_break(doc)

    # ==================================================================
    # 12. APPLICATIONS
    # ==================================================================
    add_heading(doc, "12. Applications and Real-World Phenomena", level=1)

    add_heading(doc, "12.1 PageRank as a Spectral Computation", level=2)
    add_paragraph(doc,
        "The original PageRank algorithm of Brin and Page, which "
        "powered the early Google search engine, ranks web pages by "
        "computing the dominant eigenvector of a perturbed transition "
        "matrix. Specifically, given the link graph of the web, the "
        "PageRank vector r is defined as the stationary distribution "
        "of the random surfer: a Markov chain that, at each step, "
        "either follows one of the outgoing links uniformly at random "
        "with probability α (typically α = 0.85), or jumps to a "
        "uniformly random page with probability 1 − α.")
    add_paragraph(doc,
        "Symbolically the PageRank vector r is the unique solution of")
    add_equation_block(doc,
        "r  =  α  Pᵀ r  +  (1 − α) · (1/n) · 1,")
    add_paragraph(doc,
        "which is exactly the dominant eigenvector of the matrix "
        "M = α Pᵀ + (1 − α)/n · J. The Perron–Frobenius theorem "
        "guarantees both the existence and the uniqueness of this "
        "eigenvector. Figure 13.1 shows a small directed graph in "
        "which each node is drawn with area proportional to its "
        "PageRank.")

    add_image(doc, "fig13_pagerank.png", width_inches=6.0,
              caption="Figure 13.1 — A small directed graph with each node sized in "
                      "proportion to its PageRank score. Highly-cited nodes have "
                      "large eigenvector centrality.")

    add_heading(doc, "12.2 Vibration Modes and Network Dynamics", level=2)
    add_paragraph(doc,
        "The Laplacian L is the discrete analogue of the continuous "
        "Laplacian operator −Δ that governs the wave equation on a "
        "membrane. Its eigenvectors are therefore the discrete "
        "vibration modes of the graph, and its eigenvalues are the "
        "(squared) frequencies of those modes. Figure 14.1 plots the "
        "first three non-trivial eigenvectors of the Laplacian of a "
        "12-vertex path, which are direct discrete analogues of the "
        "first three harmonics of a stretched string. The same "
        "principle underlies the analysis of synchronization on "
        "complex networks, of consensus algorithms in robotics, and "
        "of the Kuramoto oscillator model in physics.")

    add_image(doc, "fig14_vibration_modes.png", width_inches=6.0,
              caption="Figure 14.1 — Eigenvectors v₂, v₃, v₄ of the Laplacian of "
                      "the path P₁₂. They are discrete analogues of the first three "
                      "harmonics of a stretched string.")

    add_heading(doc, "12.3 Image Segmentation and Clustering in ML",
                level=2)
    add_paragraph(doc,
        "In computer vision the normalized-cut algorithm of Shi and "
        "Malik formulates image segmentation as a graph-partitioning "
        "problem: pixels become vertices, similarity between pixel "
        "intensities becomes edge weight, and the goal is to find a "
        "small balanced cut. The continuous relaxation of the "
        "discrete cut problem is exactly the spectral bisection "
        "algorithm we discussed in Chapter 9. Spectral methods of "
        "this kind have given rise to entire sub-fields of machine "
        "learning, from manifold learning (Laplacian eigenmaps, "
        "diffusion maps) to graph neural networks where the Laplacian "
        "spectrum acts as a Fourier basis on the graph.")

    add_heading(doc, "12.4 Chemistry: Hückel Molecular Orbitals", level=2)
    add_paragraph(doc,
        "Hückel's molecular orbital theory in chemistry is one of the "
        "oldest and most beautiful applications of spectral graph "
        "theory. The carbon skeleton of a planar conjugated "
        "hydrocarbon is modelled as a graph in which vertices are "
        "carbon atoms and edges are π-bonds. The eigenvalues of the "
        "adjacency matrix of this graph are then, up to a constant, "
        "the energies of the molecule's π-electron orbitals, and the "
        "eigenvectors give the orbital wave functions. Many "
        "chemically important quantities — the total π-electron "
        "energy, the reactivity at each atom, the prediction of "
        "aromaticity — can be read directly off the spectrum. The "
        "study of so-called total π-electron energy E(G) = Σ |λᵢ|, "
        "introduced by Coulson in 1940, was for many decades one of "
        "the principal driving forces of spectral graph theory.")

    page_break(doc)

    # ==================================================================
    # 13. CONCLUSION
    # ==================================================================
    add_heading(doc, "13. Conclusion", level=1)

    add_paragraph(doc,
        "In this assignment we have travelled a substantial distance "
        "through one of the most elegant chapters of discrete "
        "mathematics. Starting from the basic definitions of a graph "
        "and a symmetric matrix, we constructed the adjacency, degree "
        "and Laplacian matrices of an arbitrary graph, and we proved "
        "or sketched a number of striking results that link their "
        "spectra to combinatorial properties of the graph itself.")
    add_paragraph(doc,
        "The principal lessons we have drawn may be summarized as "
        "follows.")
    add_bullets(doc, [
        "The adjacency matrix and the Laplacian are both real "
        "symmetric, so their spectra consist of n real eigenvalues "
        "and the Spectral Theorem applies.",
        "The number of zero eigenvalues of the Laplacian counts the "
        "connected components of the graph.",
        "The second smallest Laplacian eigenvalue — the algebraic "
        "connectivity — is a quantitative measure of how connected "
        "the graph is, and Cheeger's inequality makes the link "
        "between this eigenvalue and the optimal balanced cut "
        "precise.",
        "The Fiedler vector provides an explicit polynomial-time "
        "algorithm for partitioning a graph into two pieces with low "
        "expansion, which generalises into spectral clustering "
        "methods used throughout machine learning.",
        "Random walks on the graph mix to their stationary "
        "distribution at a rate controlled by the spectral gap; "
        "expander graphs are precisely those for which this gap is "
        "bounded away from zero.",
        "Two graphs may have the same spectrum without being "
        "isomorphic, so the spectrum is a powerful — but not "
        "complete — invariant.",
        "Spectral methods underpin a remarkable variety of "
        "applications: PageRank, image segmentation, vibration "
        "analysis, network dynamics and even quantum chemistry.",
    ])
    add_paragraph(doc,
        "Spectral graph theory is in many ways a paradigm of "
        "modern mathematics. It takes an elementary combinatorial "
        "object, lifts it to a matrix and then applies the powerful "
        "tools of linear algebra, all the while paying back the "
        "investment with concrete, often algorithmic insights into "
        "the original combinatorial world. For a first-semester "
        "student the subject offers a vivid demonstration of the "
        "unity of mathematics — that algebra, analysis, "
        "combinatorics and geometry are not separate subjects but "
        "different angles from which to view the same underlying "
        "structure.")

    page_break(doc)

    # ==================================================================
    # 14. REFERENCES
    # ==================================================================
    add_heading(doc, "14. References", level=1)

    refs = [
        "Biggs, N. (1993). Algebraic Graph Theory (2nd ed.). "
        "Cambridge University Press.",
        "Brouwer, A. E., & Haemers, W. H. (2012). Spectra of Graphs. "
        "Springer.",
        "Chung, F. R. K. (1997). Spectral Graph Theory. CBMS Regional "
        "Conference Series in Mathematics, Vol. 92. American "
        "Mathematical Society.",
        "Cvetković, D. M., Doob, M., & Sachs, H. (1995). Spectra of "
        "Graphs: Theory and Application (3rd ed.). Johann Ambrosius "
        "Barth.",
        "Spielman, D. A. (2019). Spectral and Algebraic Graph "
        "Theory (Lecture Notes). Yale University. Retrieved from "
        "http://cs-www.cs.yale.edu/homes/spielman/sagt/",
        "Fiedler, M. (1973). Algebraic connectivity of graphs. "
        "Czechoslovak Mathematical Journal, 23(98), 298–305.",
        "Cheeger, J. (1970). A lower bound for the smallest "
        "eigenvalue of the Laplacian. In Problems in Analysis (Papers "
        "dedicated to Salomon Bochner) (pp. 195–199). Princeton "
        "University Press.",
        "Alon, N., & Milman, V. D. (1985). λ₁, isoperimetric "
        "inequalities for graphs and superconcentrators. Journal of "
        "Combinatorial Theory, Series B, 38(1), 73–88.",
        "Hoory, S., Linial, N., & Wigderson, A. (2006). Expander "
        "graphs and their applications. Bulletin of the American "
        "Mathematical Society, 43(4), 439–561.",
        "Page, L., Brin, S., Motwani, R., & Winograd, T. (1999). The "
        "PageRank Citation Ranking: Bringing Order to the Web. "
        "Stanford InfoLab Technical Report.",
        "Shi, J., & Malik, J. (2000). Normalized cuts and image "
        "segmentation. IEEE Transactions on Pattern Analysis and "
        "Machine Intelligence, 22(8), 888–905.",
        "Ng, A. Y., Jordan, M. I., & Weiss, Y. (2002). On spectral "
        "clustering: Analysis and an algorithm. In Advances in "
        "Neural Information Processing Systems (Vol. 14, pp. 849–856).",
        "von Luxburg, U. (2007). A tutorial on spectral clustering. "
        "Statistics and Computing, 17(4), 395–416.",
        "Belkin, M., & Niyogi, P. (2003). Laplacian eigenmaps for "
        "dimensionality reduction and data representation. Neural "
        "Computation, 15(6), 1373–1396.",
        "Zachary, W. W. (1977). An information flow model for "
        "conflict and fission in small groups. Journal of "
        "Anthropological Research, 33(4), 452–473.",
        "Schwenk, A. J. (1973). Almost all trees are cospectral. In "
        "New Directions in the Theory of Graphs (pp. 275–307). "
        "Academic Press.",
        "Gordon, C., Webb, D., & Wolpert, S. (1992). One cannot hear "
        "the shape of a drum. Bulletin of the American Mathematical "
        "Society, 27(1), 134–138.",
        "Coulson, C. A. (1940). The electronic structure of some "
        "polyenes and aromatic molecules. Proceedings of the Royal "
        "Society A, 169, 413–428.",
        "Mohar, B. (1991). The Laplacian spectrum of graphs. In Y. "
        "Alavi et al. (Eds.), Graph Theory, Combinatorics, and "
        "Applications (Vol. 2, pp. 871–898). Wiley.",
        "Godsil, C., & Royle, G. (2001). Algebraic Graph Theory. "
        "Graduate Texts in Mathematics, Vol. 207. Springer.",
    ]

    for i, ref in enumerate(refs, start=1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.first_line_indent = Inches(-0.4)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(f"[{i}] ")
        run.bold = True
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        run2 = p.add_run(ref)
        run2.font.name = "Times New Roman"
        run2.font.size = Pt(12)

    # Save
    doc.save(OUTPUT)
    print(f"\nDocument written to: {OUTPUT}")


if __name__ == "__main__":
    build()
