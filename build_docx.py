"""
Generate the 30+ page MS Word assignment on
'Network Flow Algorithms and Max-Flow Min-Cut Theorem'.

Formatting:
  - Times New Roman, 12pt body, larger sizes for headings
  - Page numbers (bottom-centre)
  - Headings (Heading 1, 2, 3) navigable in Word
  - Embedded figures
  - Title page + Table of Contents + 10 chapters + References
"""

import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn, nsmap
from docx.oxml import OxmlElement

IMG_DIR = "/projects/sandbox/testing/images"
OUTPUT = "/projects/sandbox/testing/Network_Flow_Algorithms_Assignment.docx"


# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------
def set_default_font(doc, font_name="Times New Roman", size=12):
    """Make Times New Roman the default font for the whole document."""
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
    """Set heading sizes and colors using Times New Roman."""
    sizes = {"Heading 1": 18, "Heading 2": 14, "Heading 3": 12, "Title": 26}
    for name, sz in sizes.items():
        style = doc.styles[name]
        style.font.name = "Times New Roman"
        style.font.size = Pt(sz)
        style.font.bold = True
        style.font.color.rgb = RGBColor(0x1F, 0x3A, 0x68)
        rpr = style.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
            rfonts.set(qn(f"w:{attr}"), "Times New Roman")


def add_page_number(paragraph):
    """Insert a PAGE field into a paragraph (used in footer)."""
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
    """Add 'Page X' centered footer."""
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
    return h


def add_image(doc, filename, width_inches=6.0, caption=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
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
        run = p.runs[0] if p.runs else p.add_run()
        run.text = item if not p.runs else ""
        if not p.runs[0].text:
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


def add_centered(doc, text, *, bold=False, italic=False, size=12, space_after=8):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    return p


def add_equation_block(doc, text):
    """Render a math expression as centered italic text (Word-friendly)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    run.font.name = "Cambria Math"
    run.font.size = Pt(12)
    run.italic = True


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

    # ==================================================================
    # TITLE PAGE
    # ==================================================================
    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("ASSIGNMENT")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(28)
    r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x68)

    add_centered(doc, "on", italic=True, size=14, space_after=20)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Network Flow Algorithms")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(22)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("and the")
    r.italic = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Max-Flow Min-Cut Theorem")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(22)

    for _ in range(6):
        doc.add_paragraph()

    add_centered(doc, "Course: Discrete Mathematics", bold=True, size=14)
    add_centered(doc, "Topic: Graph Theory — Network Flows", size=12)

    for _ in range(4):
        doc.add_paragraph()

    add_centered(doc, "Submitted by:", bold=True, size=12)
    add_centered(doc, "[Your Name]", size=12)
    add_centered(doc, "Roll No: [Your Roll Number]", size=12)
    add_centered(doc, "Class / Section: [Your Class]", size=12)

    doc.add_paragraph()
    add_centered(doc, "Submitted to:", bold=True, size=12)
    add_centered(doc, "[Professor's Name]", size=12)
    add_centered(doc, "Department of Mathematics / Computer Science", size=12)

    doc.add_paragraph()
    add_centered(doc, "[University / Institute Name]", italic=True, size=12)
    add_centered(doc, "Date of Submission: ____________________", size=12)

    page_break(doc)

    # ==================================================================
    # TABLE OF CONTENTS
    # ==================================================================
    add_heading(doc, "Table of Contents", level=1)

    toc_items = [
        ("1.", "Introduction", "3"),
        ("1.1", "Background and Motivation", "3"),
        ("1.2", "Objectives of the Assignment", "4"),
        ("1.3", "Scope and Organization", "4"),
        ("2.", "Mathematical Preliminaries", "5"),
        ("2.1", "Graphs and Directed Graphs", "5"),
        ("2.2", "Weighted Graphs", "6"),
        ("2.3", "Definitions Used Throughout", "6"),
        ("3.", "Flow Networks: Formal Definition", "7"),
        ("3.1", "What is a Flow Network?", "7"),
        ("3.2", "Capacity Constraint and Flow Conservation", "8"),
        ("3.3", "Value of a Flow", "9"),
        ("4.", "Cuts in a Flow Network", "10"),
        ("4.1", "Definition of an s–t Cut", "10"),
        ("4.2", "Capacity of a Cut", "11"),
        ("4.3", "Relation between Flow and Cut", "11"),
        ("5.", "The Max-Flow Min-Cut Theorem", "13"),
        ("5.1", "Statement of the Theorem", "13"),
        ("5.2", "Three Equivalent Conditions", "13"),
        ("5.3", "Formal Proof", "14"),
        ("5.4", "Geometric Interpretation", "16"),
        ("6.", "Residual Graphs and Augmenting Paths", "17"),
        ("6.1", "Residual Capacity", "17"),
        ("6.2", "Construction of the Residual Graph", "18"),
        ("6.3", "Augmenting Paths", "19"),
        ("7.", "The Ford–Fulkerson Method", "20"),
        ("7.1", "Idea of the Algorithm", "20"),
        ("7.2", "Pseudo-code", "21"),
        ("7.3", "Worked Example (Step-by-Step)", "22"),
        ("7.4", "Correctness", "24"),
        ("7.5", "Time Complexity", "24"),
        ("8.", "The Edmonds–Karp Algorithm", "25"),
        ("8.1", "Why Choose Shortest Augmenting Paths?", "25"),
        ("8.2", "BFS-Based Augmentation", "26"),
        ("8.3", "Polynomial Bound O(V·E²)", "26"),
        ("9.", "Other Algorithms (Brief Survey)", "27"),
        ("9.1", "Dinic's Algorithm", "27"),
        ("9.2", "Push–Relabel Method", "28"),
        ("9.3", "Comparison Table", "28"),
        ("10.", "Applications of Network Flow", "29"),
        ("10.1", "Bipartite Matching", "29"),
        ("10.2", "Project Selection / Image Segmentation", "30"),
        ("10.3", "Transportation and Logistics", "30"),
        ("10.4", "Computer Networks and the Internet", "31"),
        ("11.", "Solved Numerical Problems", "32"),
        ("12.", "Conclusion", "34"),
        ("13.", "References", "35"),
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
        # Page number right-aligned
        row[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

    page_break(doc)

    # ==================================================================
    # 1. INTRODUCTION
    # ==================================================================
    add_heading(doc, "1. Introduction", level=1)

    add_heading(doc, "1.1 Background and Motivation", level=2)
    add_paragraph(doc,
        "In our everyday life we constantly deal with networks that carry "
        "something from one place to another. Water flows through pipelines "
        "from a treatment plant to a city; electricity moves from generators "
        "to households across high-voltage transmission lines; data packets "
        "are routed through the Internet from a server to a client; "
        "passengers travel from origin to destination along railway and road "
        "networks. In every such situation an engineer or a planner has to "
        "answer the same kind of question: given limited capacities on the "
        "links of a network, what is the maximum amount of material we can "
        "send from one designated point to another in a given unit of time?")
    add_paragraph(doc,
        "This very natural question is the central concern of the theory of "
        "Network Flows. The mathematical model that captures it — a directed "
        "graph in which every edge has an associated non-negative capacity, "
        "together with two distinguished vertices called the source and the "
        "sink — was introduced in the mid-1950s by L. R. Ford Jr. and D. R. "
        "Fulkerson while studying the routing of military supplies in the "
        "Soviet rail network. Their pioneering work led to two cornerstones "
        "of modern combinatorial optimization: the Ford–Fulkerson method for "
        "computing maximum flows and the celebrated Max-Flow Min-Cut "
        "Theorem, which establishes a remarkable duality between the "
        "maximum amount of flow we can send and the minimum total capacity "
        "we must remove in order to disconnect the source from the sink.")
    add_paragraph(doc,
        "Beyond its original transportation context, network-flow theory "
        "has become a unifying language for an enormous variety of problems "
        "in operations research, computer science, electrical engineering, "
        "biology and economics. Bipartite matching, project selection, "
        "image segmentation, baseball-elimination problems, airline "
        "scheduling, scheduling on parallel machines, and many problems in "
        "social-network analysis can all be reduced to a maximum-flow "
        "computation. This wide applicability is precisely what makes the "
        "topic such a fertile area of study within Discrete Mathematics.")

    add_heading(doc, "1.2 Objectives of the Assignment", level=2)
    add_paragraph(doc, "The principal objectives of the present assignment are the following:")
    add_bullets(doc, [
        "To present a self-contained, rigorous treatment of flow networks "
        "starting from the basic definitions of directed graphs.",
        "To formally state and prove the Max-Flow Min-Cut Theorem, "
        "highlighting its three equivalent forms.",
        "To describe the Ford–Fulkerson method together with the residual "
        "graph technique that lies at its heart.",
        "To present the Edmonds–Karp refinement and its polynomial running "
        "time, and to outline more advanced algorithms such as Dinic's "
        "algorithm and the push–relabel approach.",
        "To illustrate every important concept through fully worked "
        "numerical examples and clear graphical figures.",
        "To survey real-world and combinatorial applications, "
        "demonstrating the practical reach of the theory.",
    ])

    add_heading(doc, "1.3 Scope and Organization", level=2)
    add_paragraph(doc,
        "The remainder of this report is organized as follows. Chapter 2 "
        "reviews the graph-theoretic preliminaries. Chapter 3 introduces "
        "flow networks formally, while Chapter 4 develops the notion of an "
        "s–t cut. Chapter 5 is the heart of the theoretical part: it gives "
        "a complete proof of the Max-Flow Min-Cut Theorem. Chapter 6 "
        "explains residual graphs and augmenting paths, which are the main "
        "algorithmic devices. Chapter 7 presents the Ford–Fulkerson method "
        "with a detailed worked example. Chapter 8 discusses the "
        "Edmonds–Karp refinement, and Chapter 9 surveys Dinic's algorithm "
        "and the push–relabel method. Chapter 10 is dedicated to "
        "applications. Chapter 11 collects further solved numerical "
        "problems, after which Chapter 12 concludes the report and Chapter "
        "13 lists the references consulted.")

    page_break(doc)

    # ==================================================================
    # 2. MATHEMATICAL PRELIMINARIES
    # ==================================================================
    add_heading(doc, "2. Mathematical Preliminaries", level=1)

    add_heading(doc, "2.1 Graphs and Directed Graphs", level=2)
    add_paragraph(doc,
        "A graph G = (V, E) is an ordered pair consisting of a finite set V "
        "of vertices (or nodes) and a set E of unordered pairs of distinct "
        "vertices called edges. When the edges are ordered pairs the graph "
        "is said to be a directed graph (or digraph), and the edges are "
        "then usually called arcs. Throughout this assignment we shall be "
        "almost exclusively concerned with directed graphs because the "
        "natural mental picture of a flow — water moving along a pipe in a "
        "fixed direction — is inherently directional.")
    add_paragraph(doc,
        "Formally, given a digraph G = (V, E) and an arc (u, v) ∈ E, we "
        "say that u is the tail and v is the head of the arc. We write "
        "u → v to indicate that there is an arc from u to v. The number of "
        "arcs leaving a vertex v is its out-degree, denoted deg⁺(v); the "
        "number of arcs entering it is its in-degree, deg⁻(v). A path "
        "from u to v is a sequence of distinct vertices "
        "u = v₀, v₁, …, vₖ = v with (vᵢ, vᵢ₊₁) ∈ E for every 0 ≤ i < k. "
        "A graph is said to be strongly connected if there is a directed "
        "path from any vertex to any other vertex.")

    add_heading(doc, "2.2 Weighted Graphs", level=2)
    add_paragraph(doc,
        "When we attach a real number to every arc of a digraph we obtain "
        "a weighted graph. The number assigned to an arc may have many "
        "different physical meanings depending on the application: a cost, "
        "a length, a duration, or — and this is the case we will care "
        "about — a capacity. A capacity is always assumed to be a "
        "non-negative real number, and intuitively it measures the maximum "
        "amount of stuff that can be pushed along the arc per unit of time.")
    add_paragraph(doc,
        "We shall denote the capacity of an arc (u, v) by c(u, v). By "
        "convention we extend the function c to the whole of V × V by "
        "setting c(u, v) = 0 whenever there is no arc from u to v. This "
        "uniform definition keeps later formulas tidy.")

    add_heading(doc, "2.3 Definitions Used Throughout", level=2)
    add_paragraph(doc,
        "For convenience we collect here the symbols and conventions we "
        "shall use repeatedly in the chapters that follow:")
    add_bullets(doc, [
        "G = (V, E) — the underlying directed graph, |V| = n, |E| = m.",
        "s — the source vertex; t — the sink (terminal) vertex; s ≠ t.",
        "c(u, v) — capacity of the arc (u, v); c(u, v) ≥ 0.",
        "f(u, v) — flow assigned to the arc (u, v); 0 ≤ f(u, v) ≤ c(u, v).",
        "|f| — value of the flow f, defined as the net flow leaving s.",
        "(S, T) — an s–t cut, where S, T is a partition of V with s ∈ S, t ∈ T.",
        "c(S, T) — capacity of the cut (S, T).",
        "Gf — residual graph induced by the flow f.",
        "cf(u, v) — residual capacity of the arc (u, v) in Gf.",
    ])
    add_paragraph(doc,
        "Throughout, n and m will refer to the number of vertices and arcs, "
        "respectively. All capacities are assumed to be non-negative "
        "rationals (or integers) so that the algorithms we describe "
        "terminate in finite time.")

    page_break(doc)

    # ==================================================================
    # 3. FLOW NETWORKS
    # ==================================================================
    add_heading(doc, "3. Flow Networks: Formal Definition", level=1)

    add_heading(doc, "3.1 What is a Flow Network?", level=2)
    add_paragraph(doc,
        "A flow network is a 4-tuple N = (G, c, s, t) where")
    add_bullets(doc, [
        "G = (V, E) is a finite directed graph,",
        "c : E → ℝ⁺ is a non-negative capacity function,",
        "s ∈ V is the source vertex (with no required incoming arcs), and",
        "t ∈ V is the sink vertex (with no required outgoing arcs).",
    ])
    add_paragraph(doc,
        "Intuitively, you should think of the network as a system of "
        "pipes; the source s is a tap at which fluid enters, the sink t is "
        "the drain at which the fluid leaves, and every arc (u, v) is a "
        "pipe of fixed capacity c(u, v) along which fluid is allowed to "
        "flow only in the direction u → v. Figure 1.1 shows a typical "
        "flow network.")

    add_image(doc, "fig1_basic_network.png", width_inches=6.0,
              caption="Figure 1.1 — A flow network with source s and sink t. "
                      "Edge labels indicate capacities.")

    add_paragraph(doc,
        "Notice that in the figure every edge has a single number attached "
        "to it: this is its capacity. No flow has yet been chosen — we are "
        "merely specifying the structure of the network and the upper "
        "bounds on what each pipe can carry.")

    add_heading(doc, "3.2 Capacity Constraint and Flow Conservation", level=2)
    add_paragraph(doc,
        "A flow on the network N is a function f : E → ℝ that satisfies "
        "two natural conditions, known respectively as the capacity "
        "constraint and the flow-conservation (or balance) law.")
    add_paragraph(doc, "Capacity constraint:", bold=True)
    add_equation_block(doc, "0 ≤ f(u, v) ≤ c(u, v),    for every arc (u, v) ∈ E.")
    add_paragraph(doc,
        "This says simply that we cannot push more material along a pipe "
        "than the pipe is able to handle, and that we are not allowed to "
        "push a negative amount.")
    add_paragraph(doc, "Flow conservation:", bold=True)
    add_equation_block(doc,
        "Σ f(v, u)  =  Σ f(u, w),   for every vertex u ∈ V \\ {s, t}.")
    add_paragraph(doc,
        "In words: at every vertex other than s and t, the total amount "
        "of material entering the vertex must equal the total amount of "
        "material leaving it. This is exactly Kirchhoff's current law for "
        "electrical circuits applied to our directed graph.")

    add_image(doc, "fig2_feasible_flow.png", width_inches=6.0,
              caption="Figure 2.1 — A feasible flow on the network of Figure 1.1. "
                      "Each label has the form flow / capacity. The value of the "
                      "flow shown is |f| = 12.")

    add_heading(doc, "3.3 Value of a Flow", level=2)
    add_paragraph(doc,
        "The quantity we ultimately want to maximize is the value |f| of "
        "the flow, which measures the net amount of material the source s "
        "succeeds in pushing into the rest of the network:")
    add_equation_block(doc,
        "|f|  =  Σ f(s, v)  −  Σ f(v, s),   over all v ∈ V.")
    add_paragraph(doc,
        "Because of the conservation law, the value of the flow can "
        "equivalently be measured at the sink:")
    add_equation_block(doc,
        "|f|  =  Σ f(v, t)  −  Σ f(t, v),   over all v ∈ V.")
    add_paragraph(doc,
        "The Maximum-Flow Problem can now be stated in a single line:")
    add_paragraph(doc,
        "    Given a flow network N, find a flow f* on N for which the "
        "value |f*| is as large as possible.", italic=True)

    page_break(doc)

    # ==================================================================
    # 4. CUTS
    # ==================================================================
    add_heading(doc, "4. Cuts in a Flow Network", level=1)

    add_heading(doc, "4.1 Definition of an s–t Cut", level=2)
    add_paragraph(doc,
        "An s–t cut of the flow network N = (G, c, s, t) is an ordered "
        "partition (S, T) of the vertex set V such that")
    add_bullets(doc, [
        "S ∪ T = V and S ∩ T = ∅,",
        "s ∈ S and t ∈ T.",
    ])
    add_paragraph(doc,
        "Geometrically you can imagine drawing a closed curve in the plane "
        "that separates s from t; every vertex falls on exactly one side "
        "of the curve, and the arcs that the curve crosses constitute the "
        "cut. Notice that we are interested only in the arcs that cross "
        "the cut from S to T; arcs that cross from T to S are not counted "
        "in the capacity, although they do appear in the conservation "
        "relations.")

    add_heading(doc, "4.2 Capacity of a Cut", level=2)
    add_paragraph(doc, "The capacity of an s–t cut (S, T) is the sum of the capacities of the arcs that go from S to T:")
    add_equation_block(doc, "c(S, T)  =  Σ c(u, v),   over all u ∈ S, v ∈ T with (u, v) ∈ E.")
    add_paragraph(doc,
        "Among all s–t cuts of a given network, the one whose capacity is "
        "smallest is called a minimum cut. Computing a minimum cut is "
        "interesting in itself: in a communication network, for instance, "
        "the minimum cut tells us how many channels an adversary must take "
        "down in order to disconnect a sender from a receiver.")

    add_image(doc, "fig5_min_cut.png", width_inches=6.0,
              caption="Figure 5.1 — An s–t cut of the network. The set S = {s, a, b} "
                      "is shaded blue and T = {c, d, t} is shaded red. The cut consists "
                      "of the three red arcs and has capacity 5 + 7 + 10 = 22.")

    add_heading(doc, "4.3 Relation between Flow and Cut", level=2)
    add_paragraph(doc, "The following two lemmas form the foundation on which the Max-Flow Min-Cut Theorem rests.")
    add_paragraph(doc, "Lemma 4.1 (Flow across a cut).", bold=True)
    add_paragraph(doc,
        "Let f be any flow on N and (S, T) any s–t cut. Then the value of "
        "f equals the net flow across the cut:")
    add_equation_block(doc, "|f|  =  Σ f(u, v)  −  Σ f(v, u),   u ∈ S, v ∈ T.")
    add_paragraph(doc, "Proof.", italic=True)
    add_paragraph(doc,
        "Starting from the definition of |f| at the source s and using "
        "flow-conservation at every other vertex of S, we add the balance "
        "equations for all vertices in S \\ {s}. The internal arcs of S "
        "are counted once positively and once negatively, hence cancel; "
        "what remains is precisely the right-hand side above. ∎")
    add_paragraph(doc, "Lemma 4.2 (Weak duality).", bold=True)
    add_paragraph(doc, "For every flow f and every s–t cut (S, T) we have")
    add_equation_block(doc, "|f|  ≤  c(S, T).")
    add_paragraph(doc, "Proof.", italic=True)
    add_paragraph(doc,
        "By Lemma 4.1, |f| equals the net flow across (S, T). Since each "
        "term f(u, v) with u ∈ S, v ∈ T is bounded above by c(u, v), and "
        "each term f(v, u) (u ∈ S, v ∈ T) is non-negative, we obtain")
    add_equation_block(doc,
        "|f|  =  Σ f(u, v) − Σ f(v, u)  ≤  Σ c(u, v)  =  c(S, T). ∎")
    add_paragraph(doc,
        "Lemma 4.2 is sometimes called the Weak Max-Flow Min-Cut "
        "Inequality. It tells us that the value of any flow is bounded "
        "above by the capacity of any cut, and in particular by the "
        "capacity of a minimum cut. The Max-Flow Min-Cut Theorem, proved "
        "in the next chapter, asserts that the inequality can always be "
        "made tight: equality is attained by some flow and some cut.")

    page_break(doc)

    # ==================================================================
    # 5. MAX-FLOW MIN-CUT THEOREM
    # ==================================================================
    add_heading(doc, "5. The Max-Flow Min-Cut Theorem", level=1)

    add_heading(doc, "5.1 Statement of the Theorem", level=2)
    add_paragraph(doc, "Theorem 5.1 (Max-Flow Min-Cut, Ford & Fulkerson 1956).", bold=True)
    add_paragraph(doc,
        "In every flow network N = (G, c, s, t), the maximum value of any "
        "s–t flow is equal to the minimum capacity of any s–t cut:")
    add_equation_block(doc, "max  |f|   =   min  c(S, T).")
    add_paragraph(doc,
        "Equivalently, there exists a flow f* and a cut (S*, T*) such that")
    add_equation_block(doc, "|f*|  =  c(S*, T*).")

    add_heading(doc, "5.2 Three Equivalent Conditions", level=2)
    add_paragraph(doc,
        "The proof of the theorem usually proceeds by showing the "
        "equivalence of three statements about a flow f. This pattern of "
        "argument is so important that we record it explicitly.")
    add_paragraph(doc, "Theorem 5.2 (Equivalence theorem).", bold=True)
    add_paragraph(doc, "For every flow f the following three statements are equivalent:")
    add_numbered(doc, [
        "f is a maximum flow.",
        "There is no augmenting path in the residual graph Gf.",
        "There exists an s–t cut (S, T) with |f| = c(S, T).",
    ])
    add_paragraph(doc,
        "Once Theorem 5.2 is established, the Max-Flow Min-Cut Theorem "
        "follows immediately: condition (3) provides a cut whose capacity "
        "matches the maximum flow, so weak duality (Lemma 4.2) is tight.")

    add_heading(doc, "5.3 Formal Proof", level=2)
    add_paragraph(doc, "Proof of Theorem 5.2.", italic=True)
    add_paragraph(doc,
        "We show the implications (1) ⇒ (2), (2) ⇒ (3), and (3) ⇒ (1) in turn.")

    add_paragraph(doc, "(1) ⇒ (2):", bold=True)
    add_paragraph(doc,
        "Suppose that f is a maximum flow. We argue by contraposition: "
        "assume that there is an augmenting path P from s to t in Gf with "
        "bottleneck residual capacity δ > 0. Increasing the flow along P "
        "by δ produces a new feasible flow f' with |f'| = |f| + δ > |f|, "
        "contradicting the maximality of f. Hence no augmenting path can "
        "exist in Gf.")

    add_paragraph(doc, "(2) ⇒ (3):", bold=True)
    add_paragraph(doc,
        "Assume the residual graph Gf contains no augmenting path from s "
        "to t. Define")
    add_equation_block(doc, "S  =  { v ∈ V : there is a path from s to v in Gf },")
    add_equation_block(doc, "T  =  V \\ S.")
    add_paragraph(doc,
        "Clearly s ∈ S, and because there is no augmenting path, t ∉ S, "
        "so t ∈ T. Thus (S, T) is a valid s–t cut. Now consider any arc "
        "(u, v) ∈ E with u ∈ S and v ∈ T. If f(u, v) < c(u, v) then the "
        "forward residual capacity cf(u, v) = c(u, v) − f(u, v) > 0 would "
        "make v reachable from s in Gf, contradicting v ∈ T; so we must "
        "have f(u, v) = c(u, v). Symmetrically, for any arc (v, u) ∈ E "
        "with u ∈ S, v ∈ T, the backward residual capacity is f(v, u). "
        "Reachability of u from s and absence of an arc to T in Gf force "
        "f(v, u) = 0.")
    add_paragraph(doc, "Therefore the flow across the cut equals")
    add_equation_block(doc, "Σ f(u, v) − Σ f(v, u)  =  Σ c(u, v)  =  c(S, T),")
    add_paragraph(doc,
        "and by Lemma 4.1 this quantity is exactly |f|. We conclude that "
        "|f| = c(S, T), proving (3).")

    add_paragraph(doc, "(3) ⇒ (1):", bold=True)
    add_paragraph(doc,
        "Suppose there exists a cut (S, T) with |f| = c(S, T). For every "
        "feasible flow g we have, by weak duality (Lemma 4.2),")
    add_equation_block(doc, "|g|  ≤  c(S, T)  =  |f|,")
    add_paragraph(doc,
        "so f is a maximum flow. This completes the cycle of "
        "implications and proves Theorem 5.2, and with it the Max-Flow "
        "Min-Cut Theorem 5.1. ∎")

    add_heading(doc, "5.4 Geometric Interpretation", level=2)
    add_paragraph(doc,
        "The Max-Flow Min-Cut Theorem can be regarded as a special case "
        "of the Linear-Programming Duality Theorem. The maximum-flow "
        "problem can be written as a linear program whose variables are "
        "the per-arc flows; its dual is a linear program whose feasible "
        "solutions correspond exactly to s–t cuts. The strong-duality "
        "theorem of linear programming then asserts that the two optimal "
        "values must coincide, recovering Theorem 5.1.")
    add_paragraph(doc,
        "From a more concrete point of view, the theorem says that the "
        "amount of material a network can transport is precisely limited "
        "by its narrowest part: every flow is throttled by the smallest "
        "bundle of arcs that, taken together, sever the source from the "
        "sink. In a transportation network the minimum cut is sometimes "
        "called the bottleneck of the system; in a reliability context it "
        "represents the most vulnerable set of links to attack.")

    page_break(doc)

    # ==================================================================
    # 6. RESIDUAL GRAPHS AND AUGMENTING PATHS
    # ==================================================================
    add_heading(doc, "6. Residual Graphs and Augmenting Paths", level=1)

    add_heading(doc, "6.1 Residual Capacity", level=2)
    add_paragraph(doc,
        "Given a flow f on a network N, the residual capacity of the "
        "ordered pair (u, v) measures by how much we can still increase "
        "the flow from u to v without violating any constraint. There are "
        "two contributions:")
    add_bullets(doc, [
        "The unused part of the forward capacity, c(u, v) − f(u, v).",
        "The current flow that we could cancel by routing material in "
        "the opposite direction, f(v, u).",
    ])
    add_paragraph(doc, "Formally,")
    add_equation_block(doc, "cf(u, v)  =  ( c(u, v) − f(u, v) )  +  f(v, u).")
    add_paragraph(doc,
        "Whenever cf(u, v) > 0 we say that there is a residual arc from "
        "u to v in the residual graph Gf. Note that an arc may exist in "
        "Gf even if no arc was originally present in G — this is the "
        "case for the so-called reverse arcs introduced by the second "
        "term above.")

    add_heading(doc, "6.2 Construction of the Residual Graph", level=2)
    add_paragraph(doc,
        "The residual graph Gf has the same vertex set as G but a "
        "potentially different edge set:")
    add_equation_block(doc, "Ef  =  { (u, v) : cf(u, v) > 0 }.")
    add_paragraph(doc,
        "Each forward arc (u, v) of E with f(u, v) < c(u, v) gives rise "
        "to a forward residual arc with capacity c(u, v) − f(u, v); each "
        "arc (u, v) of E with f(u, v) > 0 also produces a reverse "
        "residual arc (v, u) of capacity f(u, v). Figure 3.1 shows the "
        "residual graph of the flow displayed in Figure 2.1.")

    add_image(doc, "fig3_residual_graph.png", width_inches=6.2,
              caption="Figure 3.1 — Residual graph Gf for the flow in Figure 2.1. "
                      "Solid blue arcs are forward residual arcs (with capacity c−f); "
                      "dashed red arcs are reverse residual arcs (with capacity f).")

    add_paragraph(doc,
        "An important observation is that Gf has at most twice as many "
        "arcs as G. Each original arc may produce a forward residual arc "
        "and a reverse residual arc, but no more. Consequently, "
        "algorithms that operate on Gf retain the same asymptotic "
        "complexity as those that operate on G itself.")

    add_heading(doc, "6.3 Augmenting Paths", level=2)
    add_paragraph(doc,
        "An augmenting path is a directed path P from s to t inside the "
        "residual graph Gf. The bottleneck of P is the minimum residual "
        "capacity along its arcs:")
    add_equation_block(doc, "δ(P)  =  min { cf(u, v) : (u, v) ∈ P }.")
    add_paragraph(doc,
        "Because every cf(u, v) on the path is strictly positive, we "
        "have δ(P) > 0. Pushing δ(P) units of flow along P (and "
        "subtracting δ(P) from the corresponding reverse arcs) yields a "
        "new flow f' that is again feasible and whose value satisfies")
    add_equation_block(doc, "|f'|  =  |f|  +  δ(P).")
    add_paragraph(doc, "An example of an augmenting path is highlighted in red in Figure 4.1.")

    add_image(doc, "fig4_augmenting_path.png", width_inches=6.0,
              caption="Figure 4.1 — An augmenting path s → a → c → t in the "
                      "residual graph. The bottleneck of this path is "
                      "min(10, 5, 10) = 5.")

    page_break(doc)

    # ==================================================================
    # 7. FORD-FULKERSON METHOD
    # ==================================================================
    add_heading(doc, "7. The Ford–Fulkerson Method", level=1)

    add_heading(doc, "7.1 Idea of the Algorithm", level=2)
    add_paragraph(doc,
        "Equipped with the residual graph and the notion of an "
        "augmenting path, we are in a position to describe the first and "
        "most fundamental maximum-flow algorithm. The idea, due to Ford "
        "and Fulkerson (1956), is conceptually elementary: repeatedly "
        "look for an augmenting path in the residual graph and push as "
        "much flow as the bottleneck of that path allows; stop when no "
        "augmenting path can be found.")
    add_paragraph(doc,
        "The remarkable fact, formalised by Theorem 5.2, is that this "
        "greedy strategy is correct — when no further augmenting path "
        "exists the current flow is automatically maximal. The "
        "ingredient that makes the proof go through is the use of "
        "reverse arcs, which allow the algorithm to undo previous "
        "decisions when needed.")

    add_heading(doc, "7.2 Pseudo-code", level=2)
    add_paragraph(doc,
        "The general Ford–Fulkerson method can be summarised as follows.")
    add_paragraph(doc, "Algorithm 7.1 — Ford–Fulkerson(G, c, s, t).", bold=True)

    code_lines = [
        "1.  for every arc (u, v) ∈ E do  f(u, v) ← 0",
        "2.  while there is an augmenting path P from s to t in Gf:",
        "3.       δ ← min { cf(u, v) : (u, v) ∈ P }",
        "4.       for every (u, v) ∈ P do",
        "5.            if (u, v) is a forward arc of G then",
        "6.                 f(u, v) ← f(u, v) + δ",
        "7.            else",
        "8.                 f(v, u) ← f(v, u) − δ",
        "9.  return f",
    ]
    for line in code_lines:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(line)
        run.font.name = "Courier New"
        run.font.size = Pt(11)

    add_image(doc, "fig6_ford_fulkerson_flowchart.png", width_inches=4.6,
              caption="Figure 6.1 — Flowchart representation of the "
                      "Ford–Fulkerson method.")

    add_heading(doc, "7.3 Worked Example (Step-by-Step)", level=2)
    add_paragraph(doc,
        "Let us run Ford–Fulkerson on the network of Figure 1.1. We "
        "shall always pick augmenting paths greedily, in the order in "
        "which they are encountered by a depth-first search.")
    add_paragraph(doc, "Iteration 1.", bold=True)
    add_paragraph(doc,
        "Starting from the zero flow, the residual graph coincides with "
        "G itself. A first augmenting path is s → a → c → t, with "
        "bottleneck δ = min(10, 5, 10) = 5. We push 5 units of flow "
        "along this path, raising |f| from 0 to 5.")
    add_paragraph(doc, "Iteration 2.", bold=True)
    add_paragraph(doc,
        "After updating the residual graph we discover a second "
        "augmenting path, s → b → d → t, with bottleneck "
        "δ = min(8, 10, 7) = 7. Pushing 7 units along this path takes "
        "|f| from 5 to 12.")
    add_paragraph(doc, "Iteration 3.", bold=True)
    add_paragraph(doc,
        "The remaining residual graph contains the path "
        "s → b → c → t with bottleneck δ = min(1, 7, 5) = 1. After "
        "augmenting we obtain |f| = 13.")
    add_paragraph(doc, "Iteration 4 (termination).", bold=True)
    add_paragraph(doc,
        "At this point the residual graph no longer contains a path "
        "from s to t. By Theorem 5.2 the current flow is maximum and "
        "its value is |f*| = 13. The corresponding minimum cut is "
        "(S*, T*) with S* = {s, a, b} and T* = {c, d, t}, whose "
        "capacity is c(S*, T*) = 5 + 7 + 1 = 13 — confirming that "
        "max-flow equals min-cut.")

    add_image(doc, "fig9_step_by_step.png", width_inches=6.4,
              caption="Figure 9.1 — Step-by-step execution of Ford–Fulkerson "
                      "on the example network. Red arcs indicate the augmenting "
                      "path used in each step. The maximum flow is 13.")

    add_heading(doc, "7.4 Correctness", level=2)
    add_paragraph(doc,
        "Correctness of Ford–Fulkerson is exactly Theorem 5.2: when the "
        "while-loop terminates there is no augmenting path in Gf, hence "
        "by the equivalence theorem the current flow is maximum and the "
        "set S of vertices reachable from s in Gf yields a minimum cut.")
    add_paragraph(doc,
        "On the assumption that capacities are integral (or rational, "
        "after scaling), each iteration increases the flow by at least "
        "one unit, so the loop must terminate in at most |f*| iterations. "
        "When capacities are real numbers, however, Ford–Fulkerson can "
        "fail to terminate; the famous example of Zwick (1995) shows a "
        "small network with irrational capacities on which a poorly "
        "chosen sequence of augmenting paths converges to a flow value "
        "strictly less than the true maximum.")

    add_heading(doc, "7.5 Time Complexity", level=2)
    add_paragraph(doc,
        "If F denotes the value of the maximum flow and capacities are "
        "integers, every iteration of Ford–Fulkerson does O(m) work to "
        "find an augmenting path (using DFS or BFS) and at most F "
        "iterations are needed. The overall running time is therefore")
    add_equation_block(doc, "T(n, m, F)  =  O(m · F).")
    add_paragraph(doc,
        "This bound is pseudo-polynomial: it depends on the magnitude of "
        "F rather than only on n and m. To remove the dependence on F we "
        "need a smarter rule for selecting augmenting paths, leading us "
        "naturally to the Edmonds–Karp algorithm.")

    page_break(doc)

    # ==================================================================
    # 8. EDMONDS-KARP
    # ==================================================================
    add_heading(doc, "8. The Edmonds–Karp Algorithm", level=1)

    add_heading(doc, "8.1 Why Choose Shortest Augmenting Paths?", level=2)
    add_paragraph(doc,
        "Edmonds and Karp (1972) proved that if at every iteration of "
        "Ford–Fulkerson we choose a shortest augmenting path — that is, "
        "the path with the fewest arcs — then the algorithm always "
        "terminates after a polynomial number of iterations, regardless "
        "of the magnitude of the capacities and even when the capacities "
        "are irrational.")
    add_paragraph(doc,
        "The shortest path can be found in O(m) time by performing a "
        "breadth-first search (BFS) from the source on the residual "
        "graph. The resulting variant of Ford–Fulkerson is what we call "
        "the Edmonds–Karp algorithm.")

    add_heading(doc, "8.2 BFS-Based Augmentation", level=2)
    add_paragraph(doc,
        "The key technical observation that drives the analysis is that "
        "the BFS-distance from s to any vertex v in the residual graph "
        "never decreases as the algorithm proceeds. This monotonicity "
        "implies that any specific arc can disappear from the residual "
        "graph (saturated and then released) at most O(n) times, and "
        "since there are O(m) arcs in total the algorithm performs at "
        "most O(n · m) augmentations.")

    add_image(doc, "fig8_edmonds_karp_bfs.png", width_inches=6.0,
              caption="Figure 8.1 — Breadth-first level graph from s used by the "
                      "Edmonds–Karp algorithm. Vertices are layered by their "
                      "BFS-distance from s.")

    add_heading(doc, "8.3 Polynomial Bound O(V·E²)", level=2)
    add_paragraph(doc, "Combining the bound on the number of augmentations with the O(m) cost of one BFS call, we obtain")
    add_equation_block(doc, "T(n, m)  =  O(n · m · m)  =  O(n m²).")
    add_paragraph(doc,
        "In the standard CLRS notation this is written O(V·E²). It is "
        "strongly polynomial — the running time depends only on the "
        "size of the graph, not on the magnitudes of the capacities. "
        "Although faster algorithms exist (notably Dinic's), "
        "Edmonds–Karp is often used in practice because of its "
        "simplicity and because, on most realistic instances, it "
        "performs significantly better than the worst-case bound "
        "suggests.")

    page_break(doc)

    # ==================================================================
    # 9. OTHER ALGORITHMS
    # ==================================================================
    add_heading(doc, "9. Other Algorithms (Brief Survey)", level=1)

    add_heading(doc, "9.1 Dinic's Algorithm", level=2)
    add_paragraph(doc,
        "Dinic's algorithm (1970) refines the Edmonds–Karp idea by "
        "computing not just one shortest augmenting path per iteration "
        "but a so-called blocking flow inside the BFS level graph. A "
        "blocking flow saturates at least one arc on every path of the "
        "level graph. Using a careful linked-list implementation, "
        "Dinic's algorithm runs in O(n²·m) time, which is asymptotically "
        "better than Edmonds–Karp on dense graphs and best suited for "
        "unit-capacity networks where it achieves O(m · √n).")

    add_heading(doc, "9.2 Push–Relabel Method", level=2)
    add_paragraph(doc,
        "The push–relabel family of algorithms, introduced by Goldberg "
        "and Tarjan in 1988, abandons the search for augmenting paths "
        "altogether. Instead it maintains a function called the "
        "preflow that may temporarily violate flow conservation, "
        "together with a height label on every vertex. Two local "
        "operations — push (move excess flow downhill) and relabel "
        "(raise a vertex's height when no admissible neighbour exists) — "
        "are applied repeatedly until a valid maximum flow remains. The "
        "best variant, FIFO push–relabel, runs in O(n³) time, while the "
        "highest-label rule attains O(n² · √m).")

    add_heading(doc, "9.3 Comparison Table", level=2)

    table = doc.add_table(rows=1, cols=4)
    table.style = "Light Grid Accent 1"
    hdr = table.rows[0].cells
    headings = ["Algorithm", "Year", "Time complexity", "Strategy"]
    for i, h in enumerate(headings):
        hdr[i].text = h
        for run in hdr[i].paragraphs[0].runs:
            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)

    rows = [
        ("Ford–Fulkerson",   "1956", "O(m · F)",       "Any augmenting path (DFS)"),
        ("Edmonds–Karp",     "1972", "O(n · m²)",      "Shortest augmenting path (BFS)"),
        ("Dinic",            "1970", "O(n² · m)",      "Blocking flows in level graph"),
        ("Push–Relabel (FIFO)", "1988", "O(n³)",       "Preflow + height labels"),
        ("Push–Relabel (Highest-label)", "1988", "O(n² · √m)", "Preflow + height labels"),
        ("Orlin",           "2013", "O(n · m)",       "Compact networks"),
    ]
    for r in rows:
        cells = table.add_row().cells
        for i, val in enumerate(r):
            cells[i].text = val
            for para in cells[i].paragraphs:
                for run in para.runs:
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(11)

    add_paragraph(doc,
        "In practice the choice of algorithm is dictated by the "
        "structure of the input graph: for sparse and unit-capacity "
        "networks Dinic's algorithm is hard to beat, while for dense "
        "and highly weighted networks the highest-label push–relabel is "
        "often the method of choice in modern competitive software.")

    page_break(doc)

    # ==================================================================
    # 10. APPLICATIONS
    # ==================================================================
    add_heading(doc, "10. Applications of Network Flow", level=1)

    add_heading(doc, "10.1 Bipartite Matching", level=2)
    add_paragraph(doc,
        "A bipartite matching problem asks whether the elements of two "
        "disjoint sets — say workers and jobs — can be paired off so "
        "that compatible pairs are matched. By introducing a super-source "
        "s connected to every worker with unit capacity and a super-sink "
        "t connected to every job, again with unit capacity, the "
        "bipartite-matching question reduces to a maximum-flow problem.")

    add_image(doc, "fig7_bipartite_matching.png", width_inches=6.2,
              caption="Figure 7.1 — A bipartite matching reduced to a maximum-flow "
                      "problem. Green edges represent a perfect matching.")

    add_paragraph(doc,
        "Because all capacities are 1, the maximum flow corresponds "
        "exactly to a maximum matching. By the Max-Flow Min-Cut "
        "Theorem, the minimum vertex cover (the smallest set of "
        "workers and jobs that touches every edge) has the same size as "
        "the maximum matching — this is the classical König's theorem.")

    add_heading(doc, "10.2 Project Selection / Image Segmentation", level=2)
    add_paragraph(doc,
        "Suppose a company has a list of potential projects with "
        "associated profits (positive or negative) and dependencies "
        "between them. The goal is to choose a subset of projects "
        "that maximises total profit subject to all dependencies being "
        "satisfied. By building a suitable flow network and computing a "
        "minimum cut, one can solve the project-selection problem in "
        "polynomial time. A closely related model is used in "
        "computer-vision image segmentation, where the minimum cut "
        "separates the foreground pixels from the background.")

    add_heading(doc, "10.3 Transportation and Logistics", level=2)
    add_paragraph(doc,
        "The original motivation for network flows was the routing of "
        "freight through a transportation network. The shipping company "
        "models depots and customers as vertices, transport links as "
        "arcs, and the tonnage that each link can carry per day as "
        "capacities. Solving the maximum-flow problem reveals how much "
        "merchandise can be delivered between two key cities every day, "
        "and the minimum cut identifies the bottleneck links whose "
        "expansion would relieve the system the most.")

    add_image(doc, "fig10_application.png", width_inches=6.2,
              caption="Figure 10.1 — A real-world water-distribution network. "
                      "Capacities are given in mega-litres per day. The maximum flow "
                      "from the treatment plant to the city sink represents the "
                      "system's daily delivery capacity.")

    add_heading(doc, "10.4 Computer Networks and the Internet", level=2)
    add_paragraph(doc,
        "Modern computer networks consist of hundreds of millions of "
        "routers and links. To deliver large data files (for example "
        "high-definition video streams), the network must allocate "
        "bandwidth between sender and receiver. Each link of the "
        "Internet has a maximum throughput, which we can model as a "
        "capacity. The maximum-flow problem then becomes the problem of "
        "computing the maximum data rate that can be sustained between "
        "two endpoints. The minimum cut indicates which links would "
        "first become congested as the demand grows; this insight is "
        "used by Internet Service Providers to plan upgrades.")

    page_break(doc)

    # ==================================================================
    # 11. SOLVED NUMERICAL PROBLEMS
    # ==================================================================
    add_heading(doc, "11. Solved Numerical Problems", level=1)

    add_heading(doc, "Problem 11.1", level=2)
    add_paragraph(doc,
        "Consider the network of Figure 1.1. Determine its maximum flow "
        "and exhibit a minimum cut of equal capacity.")
    add_paragraph(doc, "Solution.", bold=True)
    add_paragraph(doc,
        "Running the Ford–Fulkerson method (Section 7.3) we obtain a "
        "maximum flow of value 13 with the assignment shown in the last "
        "panel of Figure 9.1. Taking the set S of vertices reachable "
        "from s in the final residual graph, we get S = {s, a, b} and "
        "T = {c, d, t}. The cut (S, T) consists of the arcs (a, c), "
        "(b, c) and (b, d), with capacities 5, 7 and 1 respectively, "
        "giving total capacity 13 as predicted by the Max-Flow Min-Cut "
        "Theorem.")

    add_heading(doc, "Problem 11.2", level=2)
    add_paragraph(doc,
        "A factory produces three different products P1, P2, P3 in "
        "quantities 8, 5 and 7 respectively. Three customers C1, C2, C3 "
        "request 6, 7 and 7 units. Direct shipments are restricted by "
        "the capacities given in the table below. Find the maximum "
        "amount the factory can ship.")

    table = doc.add_table(rows=4, cols=4)
    table.style = "Light Grid Accent 1"
    headers = ["", "C1", "C2", "C3"]
    cap_table = [
        ("P1", "5", "3", "4"),
        ("P2", "2", "4", "1"),
        ("P3", "1", "3", "5"),
    ]
    for j, h in enumerate(headers):
        table.rows[0].cells[j].text = h
        for run in table.rows[0].cells[j].paragraphs[0].runs:
            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)
    for i, row in enumerate(cap_table, start=1):
        for j, v in enumerate(row):
            table.rows[i].cells[j].text = v
            for run in table.rows[i].cells[j].paragraphs[0].runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(11)

    add_paragraph(doc, "Solution.", bold=True)
    add_paragraph(doc,
        "We construct a flow network with a super-source s connected to "
        "P1, P2, P3 with capacities 8, 5 and 7; the inter-edges have the "
        "capacities given in the table; and C1, C2, C3 are connected to "
        "a super-sink t with capacities 6, 7 and 7. Running "
        "Edmonds–Karp on this network we obtain a maximum flow of value "
        "17, achieved (for instance) by the assignments")
    add_bullets(doc, [
        "P1 → C1 = 5,  P1 → C2 = 3,  P1 → C3 = 0",
        "P2 → C1 = 1,  P2 → C2 = 3,  P2 → C3 = 1",
        "P3 → C1 = 0,  P3 → C2 = 1,  P3 → C3 = 4",
    ])
    add_paragraph(doc,
        "Total shipped = 17 units. The minimum cut consists of all "
        "arcs leaving {s, P1, P2, P3} ∪ {C2}: a careful inspection "
        "shows that its capacity is also 17, in agreement with the "
        "Max-Flow Min-Cut Theorem.")

    add_heading(doc, "Problem 11.3", level=2)
    add_paragraph(doc,
        "An airline must assign 4 pilots to 4 flight legs. Pilot i can "
        "fly the legs listed in the set Li:")
    add_bullets(doc, [
        "L1 = {f1, f2}",
        "L2 = {f1, f3}",
        "L3 = {f2, f4}",
        "L4 = {f3, f4}",
    ])
    add_paragraph(doc, "Find a perfect assignment.")
    add_paragraph(doc, "Solution.", bold=True)
    add_paragraph(doc,
        "The compatibility relation defines a bipartite graph between "
        "pilots and flights. Adding a super-source connected to every "
        "pilot with unit capacity, a super-sink connected from every "
        "flight with unit capacity, and using unit capacities on the "
        "compatibility arcs yields the network displayed in Figure 7.1. "
        "A maximum flow of value 4 corresponds to the perfect matching")
    add_bullets(doc, [
        "L1 ↦ f1,  L2 ↦ f3,  L3 ↦ f2,  L4 ↦ f4.",
    ])
    add_paragraph(doc,
        "By the Max-Flow Min-Cut Theorem, since |f| = 4 = number of "
        "pilots, every pilot is assigned and every flight is covered "
        "exactly once, giving the desired feasible roster.")

    page_break(doc)

    # ==================================================================
    # 12. CONCLUSION
    # ==================================================================
    add_heading(doc, "12. Conclusion", level=1)
    add_paragraph(doc,
        "Network flow theory occupies a central place in modern "
        "Discrete Mathematics. Starting from the very simple-looking "
        "question of how much fluid we can route through a system of "
        "pipes, we have arrived at a powerful framework that unifies "
        "transportation, communication, scheduling, matching, and "
        "computer-vision problems under a single algorithmic umbrella. "
        "The Max-Flow Min-Cut Theorem, established in Chapter 5, is "
        "the conceptual backbone of the entire theory: it relates an "
        "optimisation problem (maximum flow) to a structural one "
        "(minimum cut) and provides the certificate of optimality that "
        "every algorithm exploits.")
    add_paragraph(doc,
        "On the algorithmic side we examined the Ford–Fulkerson method "
        "and its refinements, including the Edmonds–Karp algorithm "
        "with its strongly polynomial bound of O(V·E²), Dinic's "
        "algorithm with its blocking-flow strategy, and the modern "
        "push–relabel approach. We saw that the choice of an "
        "augmenting-path rule has dramatic consequences for both "
        "termination and speed; this is a vivid illustration of the "
        "general principle that algorithm design is often about "
        "choosing the right local rule at each step.")
    add_paragraph(doc,
        "The applications surveyed in Chapter 10 — bipartite matching, "
        "project selection, transportation, and Internet routing — "
        "show that the theory is far from a mere academic curiosity. "
        "Indeed, a remarkable proportion of practical optimization "
        "problems can be reduced to a maximum-flow computation, and "
        "this versatility is one of the reasons the topic continues to "
        "occupy a prominent position in undergraduate discrete-math "
        "and operations-research courses.")
    add_paragraph(doc,
        "Looking forward, several active research directions go beyond "
        "the classical setting: maximum flows in dynamic graphs, where "
        "edges appear and disappear over time; multi-commodity flows, "
        "where several types of material must share the network; and "
        "approximate flows in graphs of size so large that exact "
        "algorithms are infeasible. In all of these the Max-Flow "
        "Min-Cut Theorem continues to provide the conceptual "
        "compass, even if its precise statement must be adapted to the "
        "new context.")

    page_break(doc)

    # ==================================================================
    # 13. REFERENCES
    # ==================================================================
    add_heading(doc, "13. References", level=1)
    refs = [
        "Ahuja, R. K., Magnanti, T. L., & Orlin, J. B. (1993). Network "
        "Flows: Theory, Algorithms, and Applications. Prentice Hall.",
        "Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. "
        "(2009). Introduction to Algorithms (3rd ed.). MIT Press. "
        "[Chapter 26 — Maximum Flow.]",
        "Diestel, R. (2017). Graph Theory (5th ed.). Springer.",
        "Edmonds, J., & Karp, R. M. (1972). Theoretical improvements "
        "in algorithmic efficiency for network flow problems. Journal "
        "of the ACM, 19(2), 248–264.",
        "Ford, L. R., & Fulkerson, D. R. (1956). Maximal flow through "
        "a network. Canadian Journal of Mathematics, 8, 399–404.",
        "Goldberg, A. V., & Tarjan, R. E. (1988). A new approach to "
        "the maximum-flow problem. Journal of the ACM, 35(4), 921–940.",
        "Grimaldi, R. P. (2003). Discrete and Combinatorial "
        "Mathematics: An Applied Introduction (5th ed.). Pearson. "
        "[Section on Network Flows.]",
        "Kleinberg, J., & Tardos, É. (2006). Algorithm Design. "
        "Pearson Addison Wesley. [Chapter 7 — Network Flow.]",
        "Kolman, B., Busby, R. C., & Ross, S. C. (2018). Discrete "
        "Mathematical Structures (6th ed.). Pearson. "
        "[Chapter on Topics in Graph Theory — Transport Networks.]",
        "Rosen, K. H. (2018). Discrete Mathematics and its "
        "Applications (8th ed.). McGraw-Hill. [Chapter 10 — Graphs.]",
        "Schrijver, A. (2003). Combinatorial Optimization: "
        "Polyhedra and Efficiency. Springer.",
        "West, D. B. (2001). Introduction to Graph Theory (2nd ed.). "
        "Prentice Hall.",
    ]
    for i, r in enumerate(refs, 1):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(f"[{i}]  {r}")
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)

    # ==================================================================
    # SAVE
    # ==================================================================
    doc.save(OUTPUT)
    print(f"Saved {OUTPUT}")
    print(f"File size: {os.path.getsize(OUTPUT) / 1024:.1f} KB")


if __name__ == "__main__":
    build()
