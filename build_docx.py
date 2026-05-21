"""
Generate a ~25-page MS Word assignment on
'AVL Trees and Amortized Analysis'.

Formatting:
  - Times New Roman, 12pt body, larger sizes for headings
  - Page numbers (bottom-centre)
  - Headings (Heading 1, 2) navigable in Word
  - Embedded figures on (almost) every content page
  - Cover page + Abstract + Table of Contents + 12 chapters + References
  - Clean professional theme (deep navy headings, gold accent rule)
  - No page borders
"""

import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

IMG_DIR = "/projects/sandbox/testing/images"
OUTPUT = "/projects/sandbox/testing/AVL_Trees_and_Amortized_Analysis_Assignment.docx"

THEME_COLOR = RGBColor(0x1F, 0x3A, 0x68)        # deep navy for headings
ACCENT_COLOR = RGBColor(0xC9, 0xA2, 0x27)       # gold accent


# ----------------------------------------------------------------------
# Helpers (identical to the spectral graph theory build)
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
    for section in doc.sections:
        sectPr = section._sectPr
        for pb in sectPr.findall(qn("w:pgBorders")):
            sectPr.remove(pb)


def add_code_block(doc, lines):
    for line in lines:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.1
        run = p.add_run(line if line else " ")
        run.font.name = "Courier New"
        run.font.size = Pt(10.5)


# ----------------------------------------------------------------------
# Build the document
# ----------------------------------------------------------------------
def build():
    doc = Document()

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
    add_centered(doc, "Department of Computer Science / Mathematics",
                 italic=True, size=14, space_after=14)

    add_horizontal_rule(doc)

    for _ in range(2):
        doc.add_paragraph()

    add_centered(doc, "ASSIGNMENT", bold=True, size=24, color=THEME_COLOR)
    add_centered(doc, "on", italic=True, size=14, space_after=14)

    add_centered(doc, "AVL Trees",
                 bold=True, size=24, color=THEME_COLOR, space_after=4)
    add_centered(doc, "and", italic=True, size=14, space_after=4)
    add_centered(doc, "Amortized Analysis",
                 bold=True, size=24, color=THEME_COLOR, space_after=20)

    add_horizontal_rule(doc)

    for _ in range(2):
        doc.add_paragraph()

    add_centered(doc, "Subject: Discrete Mathematics", bold=True, size=14)
    add_centered(doc, "Class: 1st Semester", size=12)
    add_centered(doc, "Section: ____________", size=12, space_after=14)

    add_centered(doc, "Submitted by", bold=True, size=12, color=THEME_COLOR)
    add_centered(doc, "Name: ____________________________", size=12)
    add_centered(doc, "Roll Number: ____________________", size=12, space_after=12)

    add_centered(doc, "Submitted to", bold=True, size=12, color=THEME_COLOR)
    add_centered(doc, "Prof. ____________________________", size=12)
    add_centered(doc, "Department of Computer Science / Mathematics",
                 size=12, space_after=14)

    add_centered(doc, "Date of Submission: ____________________",
                 italic=True, size=12)

    page_break(doc)

    # ==================================================================
    # ABSTRACT
    # ==================================================================
    add_heading(doc, "Abstract", level=1)
    add_paragraph(doc,
        "Self-balancing search trees and amortized analysis sit at the "
        "heart of modern data-structure design. The first idea — "
        "introduced by Adel'son-Vel'skii and Landis in 1962 — guarantees "
        "that the cost of every individual dictionary operation remains "
        "logarithmic in the number of stored keys, regardless of the "
        "order in which the keys arrive. The second idea — championed in "
        "its modern form by Tarjan in 1985 — supplies a rigorous way of "
        "spreading the occasional expensive operation over the many "
        "cheap ones that surround it, so that a sequence of n operations "
        "may cost no more than O(n) on average even when individual "
        "operations are sometimes large. This assignment presents both "
        "ideas at the level of a first-semester course in Discrete "
        "Mathematics. We begin with binary search trees and motivate "
        "the need for balance, develop the AVL invariant in detail, "
        "explain the four rotation cases, walk through worked insertion "
        "and deletion examples, and prove the classical Fibonacci-based "
        "bound h ≤ 1.44 log₂ n + O(1) on AVL height. The second half of "
        "the report introduces amortized analysis through three "
        "methods — aggregate, accounting and potential — and applies "
        "them to four canonical examples: dynamic arrays with "
        "doubling, the binary counter, the stack with multipop, and "
        "the splay tree. The assignment closes with a comparison table "
        "of self-balancing structures and a list of references suitable "
        "for further study.")

    add_paragraph(doc, "Keywords:", bold=True)
    add_paragraph(doc,
        "binary search tree, AVL tree, balance factor, rotation, "
        "Fibonacci tree, amortized cost, aggregate method, accounting "
        "method, potential method, dynamic array, binary counter, "
        "splay tree.", italic=True)

    page_break(doc)

    # ==================================================================
    # TABLE OF CONTENTS
    # ==================================================================
    add_heading(doc, "Table of Contents", level=1)

    toc_items = [
        ("1.",   "Introduction",                                       "4"),
        ("1.1",  "Why Balanced Trees and Amortized Analysis?",         "4"),
        ("1.2",  "Objectives of the Assignment",                       "4"),
        ("1.3",  "Organization",                                       "5"),
        ("2.",   "Background: Binary Search Trees",                    "6"),
        ("2.1",  "Definition and BST Property",                        "6"),
        ("2.2",  "Search, Insert, Delete in O(h)",                     "7"),
        ("2.3",  "The Worst-Case Problem of an Unbalanced BST",        "7"),
        ("3.",   "AVL Trees: Definition and Invariants",               "8"),
        ("3.1",  "Balance Factor",                                     "8"),
        ("3.2",  "AVL Property",                                       "8"),
        ("3.3",  "Maintaining Heights and Balance Factors",            "9"),
        ("4.",   "Rotations: The Four Cases",                          "10"),
        ("4.1",  "Single Rotations (LL and RR)",                       "10"),
        ("4.2",  "Double Rotations (LR and RL)",                       "11"),
        ("4.3",  "Choosing the Correct Rotation",                      "12"),
        ("5.",   "Insertion in an AVL Tree",                           "13"),
        ("5.1",  "Algorithm",                                          "13"),
        ("5.2",  "Worked Insertion Trace",                             "13"),
        ("5.3",  "Number of Rotations per Insert",                     "14"),
        ("6.",   "Deletion in an AVL Tree",                            "15"),
        ("6.1",  "Algorithm",                                          "15"),
        ("6.2",  "Why Deletion Can Cascade Rotations",                 "15"),
        ("6.3",  "Worked Deletion Example",                            "16"),
        ("7.",   "Height Analysis of AVL Trees",                       "17"),
        ("7.1",  "Minimum Number of Nodes N(h)",                       "17"),
        ("7.2",  "The Fibonacci Tree",                                 "17"),
        ("7.3",  "Logarithmic Height Bound",                           "18"),
        ("8.",   "Introduction to Amortized Analysis",                 "19"),
        ("8.1",  "What does 'Amortized' Mean?",                        "19"),
        ("8.2",  "Why Worst-Case-per-Operation is Sometimes Pessimistic", "19"),
        ("9.",   "The Three Methods of Amortized Analysis",            "20"),
        ("9.1",  "Aggregate Method",                                   "20"),
        ("9.2",  "Accounting Method",                                  "21"),
        ("9.3",  "Potential Method",                                   "21"),
        ("10.",  "Canonical Examples",                                 "23"),
        ("10.1", "Dynamic Array with Capacity Doubling",               "23"),
        ("10.2", "Binary Counter Increment",                           "24"),
        ("10.3", "Stack with PUSH / POP / MULTIPOP",                   "25"),
        ("11.",  "AVL Operations Through the Amortized Lens",          "26"),
        ("11.1", "Why a Single AVL Insert is Worst-Case O(log n)",     "26"),
        ("11.2", "Splay Trees: O(log n) Amortized Without Balance Factors", "26"),
        ("12.",  "Comparison and Concluding Remarks",                  "28"),
        ("12.1", "AVL vs Red-Black vs Splay vs B-Trees (Comparison)",  "28"),
        ("12.2", "Practical Considerations",                           "29"),
        ("13.",  "Conclusion",                                         "30"),
        ("14.",  "References",                                         "31"),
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

    add_heading(doc, "1.1 Why Balanced Trees and Amortized Analysis?",
                level=2)
    add_paragraph(doc,
        "A dictionary is one of the simplest yet most useful abstract "
        "data structures. It stores a collection of keys (often "
        "associated with satellite data) and supports three basic "
        "operations: search for a given key, insert a new key, and "
        "delete an existing key. Almost every non-trivial computer "
        "program builds dictionaries somewhere — in a compiler's symbol "
        "table, in a database index, in an operating system's page "
        "table or in a router's routing table. The asymptotic cost of "
        "each dictionary operation, multiplied by the millions of times "
        "that operation is invoked, dictates the speed of the system as "
        "a whole.")
    add_paragraph(doc,
        "An ordinary binary search tree (BST) supports all three "
        "operations in time proportional to the height of the tree. "
        "Unfortunately, the height of a BST grows linearly with the "
        "number of stored keys whenever those keys arrive in a sorted "
        "or nearly sorted order; the dictionary then degenerates into "
        "a glorified linked list. To avoid this catastrophic worst case "
        "we need a self-balancing variant: a tree that re-arranges "
        "itself after every modification so that its height never "
        "exceeds O(log n). The first such structure ever discovered, "
        "and still one of the most elegant, is the AVL tree.")
    add_paragraph(doc,
        "But there is more than one way to keep a tree fast. Rather "
        "than guaranteeing that every individual operation is "
        "logarithmic in the worst case, we may settle for a weaker but "
        "easier-to-prove guarantee: that any sequence of n operations "
        "takes O(n log n) total time, with the cost of the occasional "
        "expensive operation 'paid for' by a savings account that we "
        "fill during cheap operations. This is the perspective of "
        "amortized analysis. It powers data structures such as the "
        "splay tree and the dynamic array, and it is the right tool to "
        "analyse algorithms whose running time fluctuates wildly from "
        "step to step.")

    add_heading(doc, "1.2 Objectives of the Assignment", level=2)
    add_paragraph(doc, "The assignment has three principal objectives:")
    add_bullets(doc, [
        "To present AVL trees from first principles, including the "
        "balance invariant, the four rotation cases, and a complete "
        "proof that the height of an AVL tree on n nodes is "
        "O(log n).",
        "To introduce amortized analysis through the three classical "
        "methods — aggregate, accounting and potential — and to apply "
        "them to canonical examples (dynamic array, binary counter, "
        "stack with multipop).",
        "To bring the two ideas together by viewing self-balancing "
        "trees through the amortized lens, contrasting AVL trees "
        "(strict per-operation bound) with splay trees (amortized "
        "bound only).",
    ])

    add_heading(doc, "1.3 Organization", level=2)
    add_paragraph(doc,
        "Chapters 2–7 develop AVL trees: starting from the BST review "
        "in Chapter 2, defining the AVL invariant in Chapter 3, "
        "explaining rotations in Chapter 4, presenting insertion and "
        "deletion algorithms in Chapters 5 and 6, and proving the "
        "logarithmic-height bound in Chapter 7. Chapters 8–10 develop "
        "amortized analysis: motivation in Chapter 8, the three "
        "methods in Chapter 9, and four canonical examples in "
        "Chapter 10. Chapter 11 unites the two themes by discussing "
        "splay trees and the amortized cost of AVL operations. "
        "Chapter 12 compares the major self-balancing structures and "
        "Chapter 13 concludes. Chapter 14 lists references.")

    add_image(doc, "fig1_bst_example.png", width_inches=5.6,
              caption="Figure 1.1 — A small binary search tree storing nine "
                      "integer keys. The BST property says that for every node, "
                      "all left-subtree keys are smaller and all right-subtree "
                      "keys are larger.")

    page_break(doc)

    # ==================================================================
    # 2. BST BACKGROUND
    # ==================================================================
    add_heading(doc, "2. Background: Binary Search Trees", level=1)

    add_heading(doc, "2.1 Definition and BST Property", level=2)
    add_paragraph(doc,
        "A binary search tree is a rooted binary tree whose nodes each "
        "store a key drawn from a totally ordered set. The defining "
        "property — the BST property — is that, for every node v with "
        "key v.key,")
    add_bullets(doc, [
        "every key in the left subtree of v is strictly smaller than "
        "v.key, and",
        "every key in the right subtree of v is strictly greater than "
        "v.key.",
    ])
    add_paragraph(doc,
        "An immediate consequence is that an in-order traversal "
        "(left subtree → node → right subtree) outputs the keys in "
        "sorted order. The example in Figure 1.1 has in-order "
        "traversal 20, 30, 35, 40, 45, 50, 60, 70, 80, which is "
        "indeed sorted.")

    add_heading(doc, "2.2 Search, Insert, Delete in O(h)", level=2)
    add_paragraph(doc,
        "All three dictionary operations on a BST follow the same "
        "pattern: descend from the root by comparing the search key "
        "with the current node and going left or right accordingly. "
        "Each comparison drops one level deeper into the tree, so "
        "every operation completes in time proportional to the height "
        "h of the tree. When h = O(log n) the BST behaves like the "
        "ideal dictionary; when h = Θ(n) it does not.")

    add_heading(doc, "2.3 The Worst-Case Problem of an Unbalanced BST",
                level=2)
    add_paragraph(doc,
        "The Achilles' heel of an ordinary BST is that nothing in its "
        "definition keeps the tree shallow. If we insert the keys "
        "1, 2, 3, …, n in this exact order, every new key is larger "
        "than all current keys and is appended as the right child of "
        "the current rightmost leaf. The result is a degenerate tree "
        "of height n − 1 — essentially a linked list with extra "
        "pointers — on which Search, Insert and Delete all take "
        "Θ(n) time. The right-hand panel of Figure 2.1 shows this "
        "phenomenon for n = 7, while the left-hand panel shows the "
        "same seven keys inserted in a more fortunate order.")

    add_image(doc, "fig2_bst_worst_case.png", width_inches=6.0,
              caption="Figure 2.1 — A binary search tree has no built-in "
                      "balancing mechanism: insertion order alone determines "
                      "whether the tree is shallow or pathologically deep.")

    add_paragraph(doc,
        "The lesson is simple. If we want guaranteed logarithmic "
        "running time per operation, we must add balancing logic to "
        "the basic BST. The AVL tree does exactly this with a "
        "particularly transparent rule.")

    page_break(doc)

    # ==================================================================
    # 3. AVL DEFINITION
    # ==================================================================
    add_heading(doc, "3. AVL Trees: Definition and Invariants", level=1)

    add_heading(doc, "3.1 Balance Factor", level=2)
    add_paragraph(doc,
        "Let h(v) denote the height of the subtree rooted at node v, "
        "with the convention h(empty) = 0. The balance factor of v is")
    add_equation_block(doc, "bf(v)  =  h(v.left)  −  h(v.right).")
    add_paragraph(doc,
        "Intuitively, bf(v) measures how much taller the left subtree "
        "of v is than the right subtree. A negative value means the "
        "right subtree is the taller one, and bf(v) = 0 means perfect "
        "local balance.")

    add_heading(doc, "3.2 AVL Property", level=2)
    add_paragraph(doc, "Definition 3.1 (AVL tree).", bold=True)
    add_paragraph(doc,
        "An AVL tree is a binary search tree in which, for every "
        "node v,")
    add_equation_block(doc, "|bf(v)|  ≤  1.")
    add_paragraph(doc,
        "Equivalently, the heights of the two subtrees of every node "
        "differ by at most 1. We call a node 'left-heavy' when "
        "bf = +1, 'right-heavy' when bf = −1, and 'balanced' when "
        "bf = 0. Whenever an insertion or a deletion violates this "
        "invariant at some ancestor of the modified leaf, we restore "
        "it locally with a rotation; this is the subject of the next "
        "chapter.")

    add_image(doc, "fig3_avl_with_balance_factors.png", width_inches=6.0,
              caption="Figure 3.1 — A valid AVL tree: each balance factor "
                      "(shown in navy beside its node) lies in {−1, 0, +1}.")

    add_heading(doc, "3.3 Maintaining Heights and Balance Factors", level=2)
    add_paragraph(doc,
        "There are two classical ways to keep balance information "
        "inside the tree:")
    add_bullets(doc, [
        "Store the height h(v) at every node and recompute it after "
        "each rotation. Heights of all nodes in an AVL tree on n "
        "vertices fit comfortably in a single byte: even with "
        "n = 2⁶⁴ keys the height never exceeds 92.",
        "Store only the balance factor bf(v) ∈ {−1, 0, +1} (which "
        "fits in two bits). This is the original space-saving "
        "encoding used in Adel'son-Vel'skii and Landis's 1962 paper.",
    ])
    add_paragraph(doc,
        "In modern implementations we usually prefer the first "
        "approach: the small overhead is repaid by simpler code. "
        "Throughout this assignment we adopt the convention that "
        "every AVL node stores its own height.")

    page_break(doc)

    # ==================================================================
    # 4. ROTATIONS
    # ==================================================================
    add_heading(doc, "4. Rotations: The Four Cases", level=1)

    add_paragraph(doc,
        "When an insertion or deletion makes the AVL invariant fail "
        "at some node z, the imbalance falls into exactly one of four "
        "patterns, depending on which grand-subtree of z grew. We "
        "name them after the path that leads from z to the offending "
        "leaf: Left-Left (LL), Right-Right (RR), Left-Right (LR) and "
        "Right-Left (RL). The first two are repaired with a single "
        "rotation, the last two with a double rotation.")

    add_heading(doc, "4.1 Single Rotations (LL and RR)", level=2)
    add_paragraph(doc,
        "A right rotation around a node z moves z one step down to "
        "the right and lifts its left child x into z's place; the "
        "right subtree of x becomes the new left subtree of z. A left "
        "rotation is symmetric.")

    add_image(doc, "fig4_avl_rotations.png", width_inches=6.4,
              caption="Figure 4.1 — Single rotations for the LL and RR cases. "
                      "In each row the imbalanced 'spine' on the left is "
                      "transformed into a perfectly balanced subtree on the "
                      "right by exactly one rotation.")

    add_paragraph(doc,
        "Both single rotations preserve the BST property because the "
        "in-order traversal of the affected subtree is unchanged: in "
        "the right rotation we transform (x, T₁, (z, T₂, T₃)) into "
        "(z, (x, T₁, T₂), T₃), but the in-order sequence remains "
        "T₁, x, T₂, z, T₃ in both cases.")

    add_heading(doc, "4.2 Double Rotations (LR and RL)", level=2)
    add_paragraph(doc,
        "When the imbalance has a 'zig-zag' shape — for example the "
        "tall subtree of z is its left child, but the offending leaf "
        "lies in the right subtree of that child — a single rotation "
        "is insufficient. The fix is to perform two rotations in a "
        "row: first one on the unbalanced child, then one on z "
        "itself.")

    add_image(doc, "fig5_avl_double_rotations.png", width_inches=6.4,
              caption="Figure 5.1 — Double rotations. The Left-Right case is "
                      "fixed by a left rotation on the left child followed by a "
                      "right rotation on the parent. The Right-Left case is "
                      "symmetric.")

    add_heading(doc, "4.3 Choosing the Correct Rotation", level=2)
    add_paragraph(doc,
        "After updating the height of the path from the modified leaf "
        "back to the root, we identify the lowest node z where "
        "|bf(z)| > 1. Inspecting the balance factors of z's children "
        "tells us which of the four cases we are in:")
    add_bullets(doc, [
        "bf(z) = +2 and bf(z.left) ≥ 0 → LL case → right-rotate(z).",
        "bf(z) = +2 and bf(z.left) < 0  → LR case → "
        "left-rotate(z.left); right-rotate(z).",
        "bf(z) = −2 and bf(z.right) ≤ 0 → RR case → left-rotate(z).",
        "bf(z) = −2 and bf(z.right) > 0 → RL case → "
        "right-rotate(z.right); left-rotate(z).",
    ])
    add_paragraph(doc,
        "Each rotation modifies a constant number of pointers, so "
        "an AVL operation requires at most O(log n) rotations and runs "
        "in O(log n) total time.")

    page_break(doc)

    # ==================================================================
    # 5. INSERTION
    # ==================================================================
    add_heading(doc, "5. Insertion in an AVL Tree", level=1)

    add_heading(doc, "5.1 Algorithm", level=2)
    add_paragraph(doc,
        "Insertion proceeds in three phases: a standard BST insertion "
        "to attach the new key as a leaf, a height-update walk back to "
        "the root, and a rebalancing rotation at the lowest "
        "unbalanced ancestor (if any).")

    add_paragraph(doc, "Algorithm 5.1 — AVL-Insert.", bold=True)
    add_code_block(doc, [
        "function avl_insert(root, key):",
        "    if root is None: return new Node(key, height=1)",
        "    if key  <  root.key:  root.left  = avl_insert(root.left,  key)",
        "    else if key > root.key: root.right = avl_insert(root.right, key)",
        "    else: return root           # key already present",
        "",
        "    root.height = 1 + max(h(root.left), h(root.right))",
        "    bf = h(root.left) - h(root.right)",
        "",
        "    if bf >  1 and key < root.left.key:   # LL",
        "        return rotate_right(root)",
        "    if bf < -1 and key > root.right.key:  # RR",
        "        return rotate_left(root)",
        "    if bf >  1 and key > root.left.key:   # LR",
        "        root.left  = rotate_left(root.left)",
        "        return rotate_right(root)",
        "    if bf < -1 and key < root.right.key:  # RL",
        "        root.right = rotate_right(root.right)",
        "        return rotate_left(root)",
        "    return root",
    ])

    add_heading(doc, "5.2 Worked Insertion Trace", level=2)
    add_paragraph(doc,
        "Let us insert the sequence 10, 20, 30, 40, 50, 25 into an "
        "initially empty tree. In an unbalanced BST these keys "
        "produce the depth-5 'stick' shown in the upper-left panel of "
        "Figure 6.1. In an AVL tree, however, balance is restored "
        "after every insertion that breaks the invariant.")
    add_bullets(doc, [
        "After {10}: a single node of height 1.",
        "After {10, 20}: 20 is the right child; bf(10) = −1, still "
        "valid.",
        "After {10, 20, 30}: bf(10) = −2; the imbalance is the RR "
        "case, so we left-rotate around 10 to get a tree with root 20 "
        "and children 10, 30.",
        "After {10, 20, 30, 40, 50}: another RR rotation around 30 "
        "produces a tree of height 3 with root 30.",
        "After the full sequence {10, 20, 30, 40, 50, 25}: the new "
        "key 25 is inserted as a left child of 30; the height of "
        "every ancestor is updated, and no further rotations are "
        "needed.",
    ])

    add_image(doc, "fig6_insertion_trace.png", width_inches=6.4,
              caption="Figure 6.1 — Inserting the same six keys into a BST "
                      "and into an AVL tree. The BST grows into a stick of "
                      "height 5; the AVL tree stays at height 3 throughout.")

    add_heading(doc, "5.3 Number of Rotations per Insert", level=2)
    add_paragraph(doc,
        "An important and somewhat surprising fact is that an AVL "
        "insertion needs at most one rotation (single or double) to "
        "restore the invariant. The reason is that any rotation "
        "performed at the lowest unbalanced ancestor lowers the height "
        "of the affected subtree back to its pre-insertion value, so "
        "no ancestor higher up can become imbalanced as a "
        "consequence. Insertion therefore costs O(log n) for the "
        "search, O(log n) for the height-update walk, and O(1) for "
        "the rebalancing — a total of O(log n).")

    page_break(doc)

    # ==================================================================
    # 6. DELETION
    # ==================================================================
    add_heading(doc, "6. Deletion in an AVL Tree", level=1)

    add_heading(doc, "6.1 Algorithm", level=2)
    add_paragraph(doc,
        "Deletion in an AVL tree begins exactly like deletion in a "
        "plain BST: locate the target node, replace it by its "
        "in-order successor (or predecessor) if it has two children, "
        "and finally splice out a node with at most one child. After "
        "the splice, walk back up the tree and at every ancestor "
        "update the height and apply a rotation if necessary.")
    add_paragraph(doc, "Algorithm 6.1 — AVL-Delete.", bold=True)
    add_code_block(doc, [
        "function avl_delete(root, key):",
        "    1. Standard BST-delete to remove key from the tree.",
        "    2. Walk back up from the splice point; at every ancestor v:",
        "         v.height = 1 + max(h(v.left), h(v.right))",
        "         bf = h(v.left) - h(v.right)",
        "         if bf >  1 and h(v.left.left)  >= h(v.left.right):  LL",
        "         if bf >  1 and h(v.left.left)  <  h(v.left.right):  LR",
        "         if bf < -1 and h(v.right.right) >= h(v.right.left):  RR",
        "         if bf < -1 and h(v.right.right) <  h(v.right.left):  RL",
        "    3. Return the (possibly new) root.",
    ])

    add_heading(doc, "6.2 Why Deletion Can Cascade Rotations", level=2)
    add_paragraph(doc,
        "Unlike insertion, AVL deletion may need up to Θ(log n) "
        "rotations in a single call. The reason is that a rotation "
        "performed at one ancestor can shorten the subtree, which in "
        "turn can violate the balance condition at the next ancestor "
        "up. The walk back to the root must therefore continue all "
        "the way and apply rotations as needed. Each individual "
        "rotation is still O(1), so the total cost remains O(log n).")

    add_heading(doc, "6.3 Worked Deletion Example", level=2)
    add_paragraph(doc,
        "Consider the AVL tree of Figure 3.1 and suppose we wish to "
        "delete the key 5. Because 5 is a leaf, BST-delete simply "
        "removes it. The height of node 10 drops by 1, then bf(20) "
        "becomes −1, then bf(30) becomes −1; no rotation is "
        "required. Now suppose instead that we delete the keys 5, "
        "10, 25 in succession. After removing 25, the balance factor "
        "of 30 becomes +2, triggering an LL rotation; the resulting "
        "tree is again a valid AVL tree.")

    add_paragraph(doc,
        "A useful exercise is to verify that, in an AVL tree of "
        "height h, there exists a sequence of fewer than 2h "
        "deletions that triggers a rotation at every level. This "
        "shows that the bound 'up to Θ(log n) rotations per delete' "
        "is tight in the worst case.")

    page_break(doc)

    # ==================================================================
    # 7. HEIGHT ANALYSIS
    # ==================================================================
    add_heading(doc, "7. Height Analysis of AVL Trees", level=1)

    add_heading(doc, "7.1 Minimum Number of Nodes N(h)", level=2)
    add_paragraph(doc,
        "How tall can an AVL tree on n nodes be? The cleanest way to "
        "answer this question is to ask its dual: how few nodes can "
        "an AVL tree of height h contain? Let N(h) denote this "
        "minimum. Clearly N(0) = 1 (just a leaf) and N(1) = 2 "
        "(a root with one child). For h ≥ 2, the sparsest AVL tree "
        "of height h must have at least one subtree of height h − 1 "
        "and the other subtree must be as small as possible without "
        "violating the invariant — which forces it to have height "
        "h − 2. Counting the root we obtain the recurrence")
    add_equation_block(doc, "N(h)  =  N(h − 1)  +  N(h − 2)  +  1.")

    add_heading(doc, "7.2 The Fibonacci Tree", level=2)
    add_paragraph(doc,
        "The recurrence above is the Fibonacci recurrence in "
        "disguise. Adding 1 to both sides we have")
    add_equation_block(doc, "N(h) + 1  =  ( N(h − 1) + 1 )  +  ( N(h − 2) + 1 ),")
    add_paragraph(doc,
        "and a direct verification gives N(h) + 1 = F(h + 2), where "
        "F denotes the Fibonacci sequence with F(1) = F(2) = 1. The "
        "tree that achieves this minimum is called the Fibonacci tree "
        "or AVL tree of order h.")

    add_image(doc, "fig8_avl_minimum_nodes.png", width_inches=6.2,
              caption="Figure 8.1 — Left: N(h) grows like F(h+2) − 1. Right: "
                      "the sparsest AVL tree of height 4 has exactly 12 nodes "
                      "(F(6) − 1 = 7 + 5 = 12).")

    add_heading(doc, "7.3 Logarithmic Height Bound", level=2)
    add_paragraph(doc, "Theorem 7.1.", bold=True)
    add_paragraph(doc,
        "The height h of any AVL tree on n nodes satisfies")
    add_equation_block(doc, "h  ≤  1.4404  log₂(n + 2)  −  0.328.")
    add_paragraph(doc, "Proof.", italic=True)
    add_paragraph(doc,
        "By the closed form of the Fibonacci numbers, "
        "F(k) = (φᵏ − ψᵏ) / √5 with φ = (1 + √5)/2 and "
        "|ψ| < 1. Hence")
    add_equation_block(doc,
        "n + 1  ≥  N(h) + 1  =  F(h + 2)  ≥  φ^{h+2} / √5  −  1.")
    add_paragraph(doc,
        "Solving for h yields h ≤ logφ(√5 (n + 2)) − 2, and using "
        "1/log₂ φ ≈ 1.4404 gives the stated bound. ∎")

    add_paragraph(doc,
        "The bound is remarkably tight. For n = 1 000 000 keys it "
        "guarantees h ≤ 28; in practice, the heights produced by "
        "uniformly random insertions are typically below 22.")

    add_image(doc, "fig7_height_vs_n.png", width_inches=6.0,
              caption="Figure 7.1 — Height as a function of n. A worst-case "
                      "BST grows linearly while AVL and red-black trees stay "
                      "logarithmic.")

    page_break(doc)

    # ==================================================================
    # 8. INTRO TO AMORTIZED
    # ==================================================================
    add_heading(doc, "8. Introduction to Amortized Analysis", level=1)

    add_heading(doc, "8.1 What does 'Amortized' Mean?", level=2)
    add_paragraph(doc,
        "Suppose we run a sequence of n operations on a data "
        "structure and we measure the total time T(n) consumed. The "
        "amortized cost per operation is simply T(n) / n — the "
        "average cost over the entire sequence. The crucial point is "
        "that amortized analysis assumes nothing about the input "
        "distribution: it provides a deterministic bound that holds "
        "for every possible input sequence. In this respect "
        "amortized analysis differs sharply from average-case "
        "analysis, which depends on probabilistic assumptions about "
        "the input.")

    add_heading(doc, "8.2 Why Worst-Case-per-Operation is Sometimes Pessimistic",
                level=2)
    add_paragraph(doc,
        "Many data structures have operations whose worst-case cost "
        "is large but that occur only rarely, with most operations "
        "being cheap. Charging every operation the worst-case cost "
        "would over-estimate the total time by a wide margin. "
        "Consider for example a dynamic array: most push_back "
        "operations cost O(1), but every now and then the underlying "
        "buffer fills up and we must allocate a larger buffer and "
        "copy all current elements — an operation of cost Θ(n). "
        "Pessimistically charging every push_back Θ(n) would give "
        "a total of Θ(n²), but the actual total cost of n "
        "push_backs is only O(n). Amortized analysis is the tool "
        "that makes this O(n) bound rigorous.")
    add_paragraph(doc,
        "The same phenomenon arises in countless other places: a "
        "table that doubles in size only when full, a binary "
        "counter that resets a long run of trailing 1-bits only "
        "occasionally, a stack that supports a multipop operation "
        "but always pops items that were once pushed, a splay tree "
        "whose individual access can be deep but whose total cost "
        "over a sequence of accesses behaves logarithmically. We "
        "shall see all of these in the next two chapters.")

    page_break(doc)

    # ==================================================================
    # 9. THREE METHODS
    # ==================================================================
    add_heading(doc, "9. The Three Methods of Amortized Analysis", level=1)

    add_paragraph(doc,
        "There are three well-established techniques for proving an "
        "amortized cost bound. They are equivalent in power but "
        "differ in what feels natural for a given problem.")

    add_image(doc, "fig10_three_methods.png", width_inches=6.4,
              caption="Figure 10.1 — Pictorial summary of the three methods of "
                      "amortized analysis: aggregate, accounting and potential.")

    add_heading(doc, "9.1 Aggregate Method", level=2)
    add_paragraph(doc,
        "The aggregate method is the simplest of the three. We "
        "directly bound the total cost T(n) of any sequence of n "
        "operations and then divide by n to obtain the amortized cost "
        "per operation.")
    add_equation_block(doc, "amortized cost  =  T(n) / n.")
    add_paragraph(doc,
        "The aggregate method is convenient when the worst case of "
        "the entire sequence is easy to see directly — for example "
        "in the dynamic-array example, where the sum of the "
        "occasional Θ(n) re-allocations turns out to be only "
        "Θ(n) overall.")

    add_heading(doc, "9.2 Accounting Method", level=2)
    add_paragraph(doc,
        "In the accounting method we assign to every operation a "
        "fixed (often small) charge ĉᵢ called its amortized cost. "
        "When the actual cost cᵢ of an operation is smaller than ĉᵢ, "
        "the surplus ĉᵢ − cᵢ is deposited into a 'bank' attached to "
        "the data structure. When the actual cost is larger, the "
        "deficit cᵢ − ĉᵢ is paid for by withdrawing from the bank. "
        "If we can choose the charges so that the bank balance is "
        "never negative, then for every n,")
    add_equation_block(doc, "Σ cᵢ  ≤  Σ ĉᵢ,    i = 1, …, n.")
    add_paragraph(doc,
        "The accounting method is particularly useful when each "
        "expensive operation can be 'pre-paid' by easily-identified "
        "earlier cheap operations. For instance, in the dynamic-array "
        "example we can charge every push_back 3 units: 1 unit pays "
        "the immediate cost of the insertion, 1 unit is kept on the "
        "newly inserted element, and 1 unit is kept on a previously "
        "inserted element that will eventually have to be copied. "
        "When the array doubles, every previously inserted element "
        "has accumulated exactly enough credit to pay for its own "
        "copy.")

    add_heading(doc, "9.3 Potential Method", level=2)
    add_paragraph(doc,
        "The potential method is the most flexible of the three and "
        "is therefore the standard tool for all but the simplest "
        "amortized arguments. We attach to every state Dᵢ of the "
        "data structure a non-negative number Φ(Dᵢ) called its "
        "potential. The amortized cost of the i-th operation is "
        "defined to be")
    add_equation_block(doc,
        "ĉᵢ  =  cᵢ  +  Φ(Dᵢ)  −  Φ(Dᵢ₋₁).")
    add_paragraph(doc,
        "Summing over all n operations the differences telescope, so "
        "we obtain")
    add_equation_block(doc,
        "Σ ĉᵢ  =  Σ cᵢ  +  Φ(Dₙ)  −  Φ(D₀).")
    add_paragraph(doc,
        "If Φ(D₀) = 0 and Φ is always non-negative, then "
        "Σ cᵢ ≤ Σ ĉᵢ. Hence to bound the actual cost it suffices to "
        "bound the amortized cost ĉᵢ — which often turns out to be "
        "constant even when the actual cost cᵢ fluctuates wildly.")

    add_paragraph(doc, "Theorem 9.1 (Equivalence).", bold=True)
    add_paragraph(doc,
        "The three methods are equivalent: any amortized bound "
        "provable by one of them is provable by each of the other "
        "two.")
    add_paragraph(doc,
        "The choice of method is therefore a question of "
        "convenience, not of expressive power.")

    page_break(doc)

    # ==================================================================
    # 10. CANONICAL EXAMPLES
    # ==================================================================
    add_heading(doc, "10. Canonical Examples", level=1)

    add_heading(doc, "10.1 Dynamic Array with Capacity Doubling", level=2)
    add_paragraph(doc,
        "Consider a dynamic array (Java's ArrayList, C++'s std::vector, "
        "Python's list) that starts with capacity 1 and doubles its "
        "internal buffer whenever push_back is called on a full "
        "array. The cost of a push_back is 1 unit of work plus, if a "
        "doubling occurs, the cost of copying all current elements.")

    add_paragraph(doc,
        "Aggregate analysis. After n push_backs the array has "
        "doubled at sizes 1, 2, 4, …, 2^⌊log₂ n⌋. The total copying "
        "cost is")
    add_equation_block(doc,
        "1 + 2 + 4 + ⋯ + 2^{⌊log₂ n⌋}  ≤  2 n.")
    add_paragraph(doc,
        "Adding the n unit costs of the actual insertions gives a "
        "grand total ≤ 3n, so the amortized cost per push_back is "
        "at most 3 = O(1). Figure 9.1 visualises the actual cost of "
        "each push_back together with the running average.")

    add_image(doc, "fig9_dynamic_array_doubling.png", width_inches=6.2,
              caption="Figure 9.1 — Actual cost of each push_back into a "
                      "doubling array (yellow bars), the constant amortized "
                      "bound of 3 (red dashed line), and the running average "
                      "of the actual cost (blue curve).")

    add_paragraph(doc,
        "Accounting analysis. Charge every push_back 3 units. When "
        "no resize occurs the operation costs 1 unit, leaving 2 in "
        "the bank — one anchored to the newly inserted element and "
        "one anchored to a previously inserted element that has not "
        "yet been copied. When a resize at capacity k occurs, every "
        "one of the k existing elements has its own credit, which it "
        "uses to pay for its copy. The bank balance therefore "
        "remains non-negative, and the amortized cost of 3 per "
        "push_back is rigorously justified.")

    add_paragraph(doc,
        "Potential analysis. Define "
        "Φ = 2 × (size − capacity / 2). Then Φ is non-negative "
        "(because size ≥ capacity / 2 right after a resize) and the "
        "potential gain of a non-resizing push_back is exactly 2, so "
        "the amortized cost is 1 + 2 = 3. A resize at size = "
        "capacity costs n + 1 actual work but reduces the potential "
        "by 2(n − n/2) = n, giving an amortized cost of n + 1 − n + "
        "2 = 3. Either way, ĉ = 3.")

    add_heading(doc, "10.2 Binary Counter Increment", level=2)
    add_paragraph(doc,
        "A k-bit binary counter is an array of k bits. The "
        "operation INCREMENT scans the counter from the least "
        "significant end, flipping every 1 into a 0 (with a carry) "
        "until it finds a 0, which it flips into a 1. The actual "
        "cost of an increment equals the number of bits flipped — "
        "which is 1 plus the number of trailing 1s. In the worst "
        "case (a counter of all ones) this cost is k, but on average "
        "the cost is constant. Amortized analysis makes this "
        "rigorous.")

    add_paragraph(doc,
        "Aggregate analysis. In any sequence of n increments, bit i "
        "is flipped only on every 2ⁱ-th increment. The total number "
        "of bit flips is therefore at most")
    add_equation_block(doc,
        "Σ ⌊n/2ⁱ⌋  ≤  n  Σ 1/2ⁱ  =  2n.")
    add_paragraph(doc,
        "Hence the amortized cost per increment is at most 2.")

    add_image(doc, "fig11_binary_counter.png", width_inches=6.2,
              caption="Figure 11.1 — Cost of the i-th INCREMENT versus the "
                      "running average. The Hamming weight (right) is the "
                      "potential function used in the proof.")

    add_paragraph(doc,
        "Potential analysis. Take Φ to be the Hamming weight of the "
        "counter (number of 1-bits). An increment that flips t "
        "trailing 1s into 0s and one 0 into a 1 changes Φ by 1 − t, "
        "so the amortized cost is (t + 1) + (1 − t) = 2. The bound "
        "is once again 2, but now with a remarkably clean argument.")

    add_heading(doc, "10.3 Stack with PUSH / POP / MULTIPOP", level=2)
    add_paragraph(doc,
        "A stack supporting PUSH(x), POP() and MULTIPOP(k) — which "
        "removes the top min(k, size) elements — is a textbook "
        "example because the worst-case cost of MULTIPOP is "
        "Θ(stack size) but each item that is multipopped must once "
        "have been pushed.")

    add_paragraph(doc,
        "Define the potential Φ to be the current size of the stack. "
        "PUSH costs 1 actual unit and increases Φ by 1, so the "
        "amortized cost is 2. POP costs 1 actual unit and decreases "
        "Φ by 1, so the amortized cost is 0. MULTIPOP(k) on a stack "
        "of size s actually pops min(k, s) elements; the actual cost "
        "is min(k, s) and the potential decreases by min(k, s), so "
        "the amortized cost is also 0. Each operation therefore has "
        "amortized cost at most 2, regardless of the value of k.")

    add_image(doc, "fig12_stack_multipop.png", width_inches=6.2,
              caption="Figure 12.1 — Cost of a random sequence of PUSH and "
                      "MULTIPOP operations. Spikes coincide with multipops, "
                      "but the running average converges towards the "
                      "amortized bound of 2.")

    page_break(doc)

    # ==================================================================
    # 11. AMORTIZED VIEW OF AVL & SPLAY
    # ==================================================================
    add_heading(doc, "11. AVL Operations Through the Amortized Lens",
                level=1)

    add_heading(doc, "11.1 Why a Single AVL Insert is Worst-Case O(log n)",
                level=2)
    add_paragraph(doc,
        "AVL trees enjoy a stronger guarantee than amortized "
        "logarithmic time — every individual operation costs "
        "O(log n) in the worst case. In this sense AVL trees are "
        "'worst-case-optimal' rather than 'amortized-optimal'. The "
        "argument is straightforward: by Theorem 7.1 the height is "
        "always O(log n); the search descends one level per step; "
        "the rebalancing performs O(1) rotations per insert and "
        "O(log n) rotations per delete; therefore every operation "
        "costs O(log n).")

    add_paragraph(doc,
        "We can re-derive an amortized cost bound by setting the "
        "potential to be 0 and observing that each individual ĉᵢ = "
        "cᵢ ≤ O(log n). The amortized analysis adds nothing in this "
        "case, which is exactly the point: when the worst case is "
        "already small, amortized analysis offers no further "
        "savings.")

    add_image(doc, "fig13_avl_vs_bst_empirical.png", width_inches=6.0,
              caption="Figure 13.1 — Empirical comparison of AVL vs. BST after "
                      "sorted-input insertions. The AVL tree height stays close "
                      "to the theoretical bound 1.44 log₂(n+2); the BST height "
                      "grows linearly.")

    add_heading(doc, "11.2 Splay Trees: O(log n) Amortized Without Balance Factors",
                level=2)
    add_paragraph(doc,
        "A splay tree is a binary search tree that does NOT maintain "
        "any explicit balance information. Instead, after every "
        "operation it 'splays' the accessed node to the root through "
        "a sequence of rotations called zig, zig-zig and zig-zag. "
        "The amazing fact, due to Sleator and Tarjan in 1985, is "
        "that any sequence of m operations on a splay tree of size "
        "at most n takes total time O((m + n) log n) — the amortized "
        "cost per operation is O(log n) — even though individual "
        "operations may cost as much as Θ(n). The proof uses a "
        "potential function defined as the sum of log₂ of the "
        "subtree size at every node.")

    add_image(doc, "fig14_splay_intuition.png", width_inches=6.4,
              caption="Figure 14.1 — Splaying brings the accessed node to "
                      "the root through repeated rotations. Frequently accessed "
                      "keys remain near the top, giving an amortized "
                      "logarithmic bound without any balance factors.")

    add_paragraph(doc,
        "Splay trees illustrate the power of the amortized "
        "perspective: by sacrificing a worst-case per-operation "
        "guarantee, we obtain a structure that is simpler to "
        "implement (no height fields, no balance factors) and that "
        "even adapts to the access pattern — frequently used keys "
        "drift towards the root, so the actual cost of a workload "
        "skewed towards a few popular keys can be much smaller than "
        "the amortized bound suggests.")

    page_break(doc)

    # ==================================================================
    # 12. COMPARISON
    # ==================================================================
    add_heading(doc, "12. Comparison and Concluding Remarks", level=1)

    add_heading(doc, "12.1 AVL vs Red-Black vs Splay vs B-Trees (Comparison)",
                level=2)
    add_paragraph(doc,
        "The table below summarises the height bounds and the "
        "guaranteed cost per operation for the four most common "
        "self-balancing dictionaries. A 'wc' bound holds in the worst "
        "case for every individual operation; an 'amortized' bound "
        "holds only on average over a long sequence of operations.")

    table = doc.add_table(rows=1, cols=4)
    table.style = "Light Grid Accent 1"
    hdr = table.rows[0].cells
    headings = ["Structure", "Height bound", "Search / Insert / Delete",
                "Notes"]
    for i, h in enumerate(headings):
        hdr[i].text = h
        for run in hdr[i].paragraphs[0].runs:
            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)

    rows = [
        ("AVL tree",            "≤ 1.44 log₂(n+2)",
         "O(log n) wc",
         "≤ 1 rotation per insert"),
        ("Red-Black tree",      "≤ 2 log₂(n+1)",
         "O(log n) wc",
         "≤ 2 / ≤ 3 rotations per insert/delete"),
        ("Splay tree",          "Θ(n) (no bound)",
         "O(log n) amortized",
         "Adapts to access pattern"),
        ("B-tree (order m)",    "O(log_m n)",
         "O(log n) wc",
         "Optimal for disk I/O"),
        ("Skip list",           "Θ(log n) expected",
         "O(log n) expected",
         "Probabilistic balancing"),
        ("Treap",               "Θ(log n) expected",
         "O(log n) expected",
         "Combines BST + heap priority"),
    ]
    for r in rows:
        cells = table.add_row().cells
        for i, val in enumerate(r):
            cells[i].text = val
            for para in cells[i].paragraphs:
                for run in para.runs:
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(11)

    add_heading(doc, "12.2 Practical Considerations", level=2)
    add_paragraph(doc,
        "In practice, the choice of self-balancing tree depends on "
        "factors that asymptotic analysis hides:")
    add_bullets(doc, [
        "AVL trees re-balance more aggressively than red-black "
        "trees, which keeps them slightly shallower and therefore "
        "faster for read-heavy workloads. Inserts are correspondingly "
        "slightly slower because of the more frequent rotations.",
        "Red-black trees perform fewer rotations per update and are "
        "the workhorse of most C++ STL maps and Java TreeMaps. The "
        "Linux kernel's CFS scheduler uses red-black trees to order "
        "tasks by virtual runtime.",
        "Splay trees are the simplest of the three to implement and "
        "have excellent locality of reference — recently accessed "
        "keys remain near the root — which makes them attractive in "
        "caches and undo-stacks.",
        "B-trees and B+-trees dominate database indices and "
        "filesystems because their high branching factor matches the "
        "block-oriented nature of disks.",
        "When randomization is acceptable, skip lists and treaps "
        "provide expected logarithmic time with simpler code than any "
        "deterministic structure.",
    ])

    page_break(doc)

    # ==================================================================
    # 13. CONCLUSION
    # ==================================================================
    add_heading(doc, "13. Conclusion", level=1)

    add_paragraph(doc,
        "This assignment has presented two of the most enduring "
        "ideas in algorithm design and analysis. AVL trees, "
        "introduced by Adel'son-Vel'skii and Landis in 1962, were "
        "the first self-balancing binary search trees and remain a "
        "model of clean design: a single, easily checked invariant "
        "(|bf(v)| ≤ 1) guarantees that every search, insert and "
        "delete completes in O(log n) time in the worst case. We "
        "developed the four rotation cases, proved by a Fibonacci "
        "argument that the AVL height is at most "
        "1.44 log₂(n + 2) − 0.328, and walked through worked "
        "examples for both insertion and deletion.")
    add_paragraph(doc,
        "Amortized analysis, formalised by Tarjan in 1985, supplies "
        "a powerful complementary perspective. Rather than insisting "
        "that every individual operation be cheap, we are content "
        "with an average-cost bound over an arbitrary sequence of n "
        "operations. We met the three classical methods (aggregate, "
        "accounting and potential) and applied them to the "
        "doubling-array, the binary counter and the stack with "
        "multipop. We then closed the loop by considering AVL trees "
        "and splay trees side by side: AVL trees offer a strong "
        "per-operation worst-case bound, whereas splay trees offer "
        "only an amortized bound but in exchange dispense with "
        "balance factors entirely and adapt automatically to the "
        "workload.")
    add_paragraph(doc,
        "The principal lessons we draw are the following.")
    add_bullets(doc, [
        "A small, simple invariant is enough to keep a search tree "
        "balanced — provided we are willing to perform a handful of "
        "constant-time rotations after every modification.",
        "The worst-case-per-operation guarantee of an AVL tree is "
        "stronger than the amortized guarantee of a splay tree, but "
        "splay trees are simpler and adapt to the input.",
        "Amortized analysis is the right framework whenever the "
        "individual operations of a data structure can be expensive "
        "but the total cost of any plausible sequence is bounded.",
        "The three methods of amortized analysis are equivalent in "
        "expressive power, so the choice between them is a question "
        "of convenience: aggregate when the total is easy to bound, "
        "accounting when each expensive operation can be 'pre-paid', "
        "and potential when neither of the first two is natural.",
    ])
    add_paragraph(doc,
        "AVL trees and amortized analysis together stand as a "
        "small but illuminating microcosm of algorithm design: a "
        "concrete data structure on the one hand, an analytical "
        "technique on the other, with each enriching our "
        "understanding of the other.")

    page_break(doc)

    # ==================================================================
    # 14. REFERENCES
    # ==================================================================
    add_heading(doc, "14. References", level=1)

    refs = [
        "Adel'son-Vel'skii, G. M., & Landis, E. M. (1962). An "
        "algorithm for the organization of information. "
        "Doklady Akademii Nauk SSSR, 146, 263–266. "
        "(English translation: Soviet Mathematics Doklady, 3, "
        "1259–1263.)",
        "Knuth, D. E. (1998). The Art of Computer Programming, Vol. 3: "
        "Sorting and Searching (2nd ed.). Addison-Wesley. "
        "[Section 6.2.3 on AVL trees.]",
        "Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. "
        "(2009). Introduction to Algorithms (3rd ed.). MIT Press. "
        "[Chapter 13 on Red-Black Trees and Chapter 17 on Amortized "
        "Analysis.]",
        "Tarjan, R. E. (1985). Amortized computational complexity. "
        "SIAM Journal on Algebraic and Discrete Methods, 6(2), "
        "306–318.",
        "Sleator, D. D., & Tarjan, R. E. (1985). Self-adjusting binary "
        "search trees. Journal of the ACM, 32(3), 652–686.",
        "Sedgewick, R., & Wayne, K. (2011). Algorithms (4th ed.). "
        "Addison-Wesley.",
        "Goodrich, M. T., Tamassia, R., & Goldwasser, M. H. (2014). "
        "Data Structures and Algorithms in Python. Wiley.",
        "Weiss, M. A. (2013). Data Structures and Algorithm Analysis "
        "in C++ (4th ed.). Pearson.",
        "Bayer, R., & McCreight, E. M. (1972). Organization and "
        "maintenance of large ordered indexes. Acta Informatica, "
        "1(3), 173–189. [Original B-tree paper, included for "
        "comparison.]",
        "Pugh, W. (1990). Skip lists: a probabilistic alternative to "
        "balanced trees. Communications of the ACM, 33(6), 668–676.",
        "Seidel, R., & Aragon, C. R. (1996). Randomized search trees. "
        "Algorithmica, 16(4–5), 464–497. [Treaps.]",
        "Aragon, C. R., & Seidel, R. (1989). Randomized search trees. "
        "In Proceedings of the 30th Annual Symposium on Foundations "
        "of Computer Science (pp. 540–545). IEEE.",
        "Mehlhorn, K., & Sanders, P. (2008). Algorithms and Data "
        "Structures: The Basic Toolbox. Springer.",
        "Tarjan, R. E. (1983). Data Structures and Network Algorithms. "
        "SIAM.",
        "Pătraşcu, M., & Demaine, E. D. (2006). Logarithmic lower "
        "bounds in the cell-probe model. SIAM Journal on Computing, "
        "35(4), 932–963.",
        "Iacono, J. (2001). Alternatives to splay trees with "
        "O(log n) worst-case access times. In Proceedings of the "
        "12th Annual ACM-SIAM Symposium on Discrete Algorithms "
        "(pp. 516–522).",
        "Andersson, A. (1993). Balanced search trees made simple. "
        "In Workshop on Algorithms and Data Structures (pp. 60–71). "
        "Springer. [AA-trees.]",
        "Brodal, G. S., Lagogiannis, G., & Tarjan, R. E. (2012). "
        "Strict Fibonacci heaps. In Proceedings of the 44th Annual "
        "ACM Symposium on Theory of Computing (pp. 1177–1184). "
        "[For comparison with strict structures.]",
        "Comer, D. (1979). Ubiquitous B-tree. ACM Computing Surveys, "
        "11(2), 121–137.",
        "Sleator, D. D., Tarjan, R. E., & Thurston, W. P. (1986). "
        "Rotation distance, triangulations, and hyperbolic geometry. "
        "In Proceedings of the 18th Annual ACM Symposium on Theory "
        "of Computing (pp. 122–135).",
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

    doc.save(OUTPUT)
    print(f"\nDocument written to: {OUTPUT}")


if __name__ == "__main__":
    build()
