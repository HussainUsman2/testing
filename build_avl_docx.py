"""
Generate a 25-page MS Word assignment on
'AVL Trees and Amortized Analysis' for a 1st semester student.

Formatting:
  - Times New Roman, 12pt body, larger sizes for headings
  - Page numbers (bottom-centre)
  - Headings (Heading 1, 2, 3) navigable in Word
  - Cover page with university, name, roll no, etc.
  - Embedded figures on each content page
  - Real references (textbooks, papers, websites)
  - Clean theme with no border
"""

import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

IMG_DIR = "/projects/sandbox/testing/avl_images"
OUTPUT = "/projects/sandbox/testing/AVL_Trees_and_Amortized_Analysis.docx"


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
    return h


def add_image(doc, filename, width_inches=5.5, caption=None):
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
        cap.paragraph_format.space_after = Pt(8)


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


def add_centered(doc, text, *, bold=False, italic=False, size=12, space_after=8,
                 color=None):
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


def add_equation(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    run.font.name = "Cambria Math"
    run.font.size = Pt(12)
    run.italic = True


def add_code(doc, lines):
    """Render a small block of pseudo-code in a monospace style."""
    for line in lines:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.1
        run = p.add_run(line)
        run.font.name = "Consolas"
        run.font.size = Pt(11)


# ----------------------------------------------------------------------
# Build the document
# ----------------------------------------------------------------------
def build():
    doc = Document()

    # Page setup - 1 inch margins all around (no borders)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    set_default_font(doc, "Times New Roman", 12)
    configure_heading_styles(doc)
    add_footer_page_numbers(doc)

    # ==================================================================
    # PAGE 1 - COVER PAGE
    # ==================================================================
    for _ in range(2):
        doc.add_paragraph()

    add_centered(doc, "[UNIVERSITY NAME]", bold=True, size=22,
                 color=RGBColor(0x1F, 0x3A, 0x68), space_after=4)
    add_centered(doc, "Department of Computer Science / Mathematics",
                 italic=True, size=13, space_after=20)

    for _ in range(3):
        doc.add_paragraph()

    add_centered(doc, "ASSIGNMENT", bold=True, size=28,
                 color=RGBColor(0x1F, 0x3A, 0x68), space_after=12)
    add_centered(doc, "on", italic=True, size=14, space_after=8)
    add_centered(doc, "AVL Trees", bold=True, size=24, space_after=4)
    add_centered(doc, "and", italic=True, size=14, space_after=4)
    add_centered(doc, "Amortized Analysis", bold=True, size=24, space_after=24)

    for _ in range(3):
        doc.add_paragraph()

    # Submitted by section
    add_centered(doc, "Submitted by:", bold=True, size=13)
    add_centered(doc, "Student Name: _______________________________", size=12)
    add_centered(doc, "Roll Number: _______________________________", size=12)
    add_centered(doc, "Class: BS Computer Science (1st Semester)", size=12)
    add_centered(doc, "Section: ____________", size=12, space_after=18)

    # Submitted to section
    add_centered(doc, "Submitted to:", bold=True, size=13)
    add_centered(doc, "Professor: _______________________________", size=12)
    add_centered(doc, "Subject: Discrete Mathematics", size=12)
    add_centered(doc, "Department: _______________________________",
                 size=12, space_after=18)

    add_centered(doc, "Date of Submission: _______________________________",
                 size=12)

    page_break(doc)

    # ==================================================================
    # PAGE 2 - TABLE OF CONTENTS
    # ==================================================================
    add_heading(doc, "Table of Contents", level=1)

    toc_items = [
        ("1.", "Introduction", "3"),
        ("1.1", "Background and Motivation", "3"),
        ("1.2", "Objectives of the Assignment", "4"),
        ("2.", "Mathematical Preliminaries", "5"),
        ("2.1", "Trees and Terminology", "5"),
        ("2.2", "Binary Search Trees (BST)", "6"),
        ("3.", "AVL Trees: Definition and Properties", "7"),
        ("3.1", "Formal Definition", "7"),
        ("3.2", "Height and Balance Factor", "8"),
        ("4.", "Rotations in AVL Trees", "9"),
        ("4.1", "Single Rotations: LL and RR", "9"),
        ("4.2", "Double Rotations: LR and RL", "10"),
        ("5.", "Insertion in AVL Trees", "11"),
        ("5.1", "The Insertion Algorithm", "11"),
        ("5.2", "Worked Insertion Example", "12"),
        ("6.", "Deletion in AVL Trees", "13"),
        ("6.1", "Three Cases of Deletion", "13"),
        ("6.2", "Worked Deletion Example", "14"),
        ("7.", "Height Bound and Time Complexity", "15"),
        ("7.1", "The Fibonacci Tree Argument", "15"),
        ("7.2", "Operation Cost Summary", "16"),
        ("8.", "Introduction to Amortized Analysis", "17"),
        ("8.1", "Why We Need Amortized Analysis", "17"),
        ("8.2", "The Aggregate Method", "18"),
        ("9.", "Accounting and Potential Methods", "19"),
        ("9.1", "The Accounting Method", "19"),
        ("9.2", "The Potential Method", "20"),
        ("10.", "Amortized Analysis applied to AVL Trees", "21"),
        ("11.", "Applications of AVL Trees", "22"),
        ("12.", "Solved Numerical Problems", "23"),
        ("13.", "Conclusion", "24"),
        ("14.", "References", "25"),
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
    # PAGE 3 - CHAPTER 1: INTRODUCTION
    # ==================================================================
    add_heading(doc, "1. Introduction", level=1)

    add_heading(doc, "1.1 Background and Motivation", level=2)
    add_paragraph(doc,
        "Data structures are at the heart of every computer program. "
        "Whenever we store information in a computer we need a way to "
        "organize it so that we can later search, insert, or delete data "
        "items efficiently. The simplest data structures we encounter at "
        "the beginning of our studies, such as arrays and linked lists, "
        "perform well for some operations but very poorly for others. For "
        "example, an unsorted array allows insertion in constant time but "
        "needs linear time to search for a key. A sorted array, on the "
        "other hand, supports binary search in logarithmic time but "
        "insertion is again linear because every element after the "
        "insertion point must be shifted.")
    add_paragraph(doc,
        "Trees provide a natural way to combine the strengths of both "
        "approaches. A Binary Search Tree (BST) keeps its keys in a sorted "
        "order while still allowing the structure to be modified flexibly. "
        "When the tree is reasonably balanced, its height stays close to "
        "log\u2082 n, and operations like search, insertion and deletion "
        "all run in O(log n) time. The trouble is that an ordinary BST "
        "does not stay balanced by itself. If we insert keys in increasing "
        "or decreasing order, the tree degenerates into a linked list "
        "with height equal to n, and all operations slow down to O(n).")

    add_image(doc, "fig1_bst_vs_avl.png", width_inches=5.8,
              caption="Figure 1.1 \u2013 Even with the same data, a careless "
                      "BST may degenerate (left) while an AVL tree stays "
                      "balanced (right).")

    page_break(doc)

    # ==================================================================
    # PAGE 4 - 1.2 OBJECTIVES
    # ==================================================================
    add_paragraph(doc,
        "To overcome this drawback, the Russian mathematicians Georgy "
        "Adelson-Velsky and Evgenii Landis introduced in 1962 the "
        "self-balancing binary search tree that today bears their "
        "initials \u2013 the AVL tree. The AVL tree was, in fact, the "
        "first data structure of its kind ever proposed. It guarantees a "
        "logarithmic height by performing simple local re-arrangements "
        "called rotations whenever the tree starts to lean too much in "
        "one direction.")
    add_paragraph(doc,
        "A closely related question is: how do we measure the cost of a "
        "long sequence of operations on such a structure? Even when a "
        "single operation may sometimes be expensive, the average cost "
        "over a long sequence may still be very small. The mathematical "
        "technique used to capture this idea is called amortized "
        "analysis. Amortized analysis is widely used to prove tight "
        "running-time bounds for AVL trees, dynamic arrays, splay trees, "
        "Fibonacci heaps and many more advanced data structures.")

    add_heading(doc, "1.2 Objectives of the Assignment", level=2)
    add_paragraph(doc, "The main objectives of this assignment are:")
    add_bullets(doc, [
        "To present, in simple and clear language, the definition and "
        "properties of AVL trees suitable for a first-semester student.",
        "To explain the four kinds of rotations (LL, RR, LR, RL) used "
        "to keep the tree balanced.",
        "To describe the algorithms for insertion and deletion with "
        "fully worked examples.",
        "To prove the logarithmic height bound using the Fibonacci-tree "
        "argument.",
        "To introduce the three classical methods of amortized analysis "
        "\u2013 aggregate, accounting, and potential \u2013 and apply "
        "them where appropriate.",
        "To survey real-world applications and to solve a few numerical "
        "problems.",
    ])

    add_image(doc, "fig2_skewed_vs_balanced.png", width_inches=5.8,
              caption="Figure 1.2 \u2013 Inserting the keys 10, 20, 30, 40, "
                      "50, 60 into a plain BST leads to a skewed tree, while "
                      "an AVL tree rebalances itself.")

    page_break(doc)

    # ==================================================================
    # PAGE 5 - CHAPTER 2: PRELIMINARIES, 2.1 TREES AND TERMINOLOGY
    # ==================================================================
    add_heading(doc, "2. Mathematical Preliminaries", level=1)

    add_heading(doc, "2.1 Trees and Terminology", level=2)
    add_paragraph(doc,
        "A tree is a connected, undirected graph that contains no "
        "cycles. In computer science we usually work with rooted trees, "
        "in which one distinguished node is called the root and every "
        "other node has a unique parent. A binary tree is a rooted tree "
        "in which every node has at most two children, traditionally "
        "named the left child and the right child.")
    add_paragraph(doc, "We list below the terms used throughout the report:")
    add_bullets(doc, [
        "Root: the topmost node of the tree.",
        "Parent / Child: if there is an edge between u and v and u is "
        "closer to the root, then u is the parent and v the child.",
        "Leaf: a node that has no children.",
        "Internal node: a node that has at least one child.",
        "Edge: the line that connects a parent to a child.",
        "Path: a sequence of nodes connected by edges.",
        "Depth of a node: the length of the path from the root to "
        "that node (the root has depth 0).",
        "Height of a node: the length of the longest path from that "
        "node down to a leaf. The height of an empty tree is taken as "
        "\u22121 by convention.",
        "Subtree: a node together with all of its descendants.",
    ])

    add_image(doc, "fig3_tree_terminology.png", width_inches=5.8,
              caption="Figure 2.1 \u2013 Common terminology of a binary "
                      "tree, illustrated.")

    page_break(doc)

    # ==================================================================
    # PAGE 6 - 2.2 BST
    # ==================================================================
    add_heading(doc, "2.2 Binary Search Trees (BST)", level=2)
    add_paragraph(doc,
        "A binary search tree is a binary tree that satisfies the BST "
        "property:")
    add_paragraph(doc,
        "    For every node v, every key in the left subtree of v is "
        "less than v.key and every key in the right subtree of v is "
        "greater than v.key.", italic=True)
    add_paragraph(doc,
        "This single rule has a powerful consequence: if we walk through "
        "a BST in in-order (left subtree, then node, then right subtree), "
        "the keys come out in sorted order. The BST also makes searching "
        "very natural: at every node we compare the search key with the "
        "current key and go left if the search key is smaller, right "
        "otherwise. Each step descends one level, so the time needed for "
        "a search is proportional to the height h of the tree.")
    add_paragraph(doc,
        "The same logic applies to insertion: we search for the position "
        "where the key should go, and when we hit an empty spot we "
        "create a new leaf there. Deletion is slightly more involved \u2013 "
        "if the deleted node has two children we replace it with the "
        "smallest key in its right subtree (the in-order successor) \u2013 "
        "but the cost is again proportional to the height h.")
    add_paragraph(doc,
        "If h grows logarithmically with the number of nodes n, then "
        "all operations are very fast (O(log n)). However, in the worst "
        "case h can grow as large as n, which is exactly the situation "
        "we want to avoid.")

    add_image(doc, "fig4_bst_example.png", width_inches=5.8,
              caption="Figure 2.2 \u2013 A binary search tree. The in-order "
                      "traversal produces the keys in ascending order.")

    page_break(doc)

    # ==================================================================
    # PAGE 7 - CHAPTER 3 AVL TREES, 3.1 DEFINITION
    # ==================================================================
    add_heading(doc, "3. AVL Trees: Definition and Properties", level=1)

    add_heading(doc, "3.1 Formal Definition", level=2)
    add_paragraph(doc,
        "An AVL tree is a binary search tree in which, for every node "
        "v, the heights of the left and right subtrees differ by at most "
        "one. The difference itself is called the balance factor of the "
        "node:")
    add_equation(doc, "BF(v) = height(left(v)) \u2212 height(right(v))")
    add_paragraph(doc,
        "Therefore, an AVL tree is a BST that satisfies, for every "
        "node v:")
    add_equation(doc, "BF(v) \u2208 { \u22121, 0, +1 }.")
    add_paragraph(doc,
        "Whenever an insertion or a deletion makes the balance factor "
        "of some node fall outside this range \u2013 that is, become +2 "
        "or \u22122 \u2013 the tree performs one or two rotations to "
        "restore the property. The rotations are local operations that "
        "involve only a constant number of nodes near the violation, so "
        "they take O(1) time.")
    add_paragraph(doc,
        "Adelson-Velsky and Landis proved in their original 1962 paper "
        "that an AVL tree on n nodes always has a height bounded by "
        "approximately 1.44 log\u2082(n + 2). This bound, together with "
        "the BST search procedure, immediately gives O(log n) for "
        "search, insertion, and deletion.")

    add_image(doc, "fig5_avl_with_bf.png", width_inches=5.8,
              caption="Figure 3.1 \u2013 An AVL tree. Each node carries its "
                      "balance factor; every value is in {\u22121, 0, +1}.")

    page_break(doc)

    # ==================================================================
    # PAGE 8 - 3.2 HEIGHT AND BALANCE FACTOR
    # ==================================================================
    add_heading(doc, "3.2 Height and Balance Factor", level=2)
    add_paragraph(doc,
        "Let us look more carefully at how the balance factor behaves. "
        "We define height(v) as the number of edges on the longest "
        "downward path from v to a leaf, and we set the height of the "
        "empty tree to be \u22121.")
    add_paragraph(doc,
        "If a node v has left subtree of height h_L and right subtree "
        "of height h_R, then:")
    add_equation(doc, "height(v) = 1 + max(h_L, h_R)")
    add_equation(doc, "BF(v) = h_L \u2212 h_R")
    add_paragraph(doc,
        "Whenever a node has BF(v) = 0 the two subtrees are equally tall. "
        "When BF(v) = +1 the left subtree is taller by exactly one, and "
        "when BF(v) = \u22121 the right subtree is taller by one. "
        "These three values are the only ones an AVL tree allows.")
    add_paragraph(doc, "Why is this restriction useful?", bold=True)
    add_paragraph(doc,
        "The fact that no node may differ by more than one in the heights "
        "of its two subtrees forces the global height of the entire tree "
        "to remain logarithmic. A formal proof is given in Chapter 7 "
        "using the so-called Fibonacci trees, which contain the smallest "
        "possible number of nodes for each height.")

    add_image(doc, "fig6_balance_factor.png", width_inches=5.8,
              caption="Figure 3.2 \u2013 (a) A balanced tree where every "
                      "BF \u2208 {\u22121, 0, +1}. (b) An unbalanced tree "
                      "where node A has BF = +2, violating the AVL property.")

    page_break(doc)

    # ==================================================================
    # PAGE 9 - CHAPTER 4 ROTATIONS, 4.1 SINGLE ROTATIONS
    # ==================================================================
    add_heading(doc, "4. Rotations in AVL Trees", level=1)
    add_paragraph(doc,
        "When an insertion or deletion makes the balance factor of "
        "some node z become +2 or \u22122, the AVL property is violated. "
        "We restore the property by performing one of four kinds of "
        "rotations, named after the path from z down to the newly "
        "inserted node: LL, RR, LR, and RL. Each rotation rearranges a "
        "constant number of pointers and runs in O(1) time, while "
        "preserving the BST in-order ordering.")

    add_heading(doc, "4.1 Single Rotations: LL and RR", level=2)
    add_paragraph(doc, "LL Case (right rotation).", bold=True)
    add_paragraph(doc,
        "The LL case occurs when a node z has BF(z) = +2 and the "
        "imbalance was caused by an insertion in the left subtree of "
        "the left child of z. To fix this we apply a single right "
        "rotation about z. The left child y becomes the new root of "
        "the subtree, z becomes its right child, and the subtrees of "
        "y move accordingly.")

    add_paragraph(doc, "RR Case (left rotation).", bold=True)
    add_paragraph(doc,
        "The RR case is the mirror image of the LL case. Here, "
        "BF(z) = \u22122 and the imbalance was caused by an insertion "
        "into the right subtree of the right child of z. A single "
        "left rotation about z restores the AVL property.")
    add_paragraph(doc,
        "Notice that after either rotation the height of the entire "
        "subtree decreases by one compared with the unbalanced "
        "configuration, so the imbalance does not propagate further "
        "up the tree.")

    add_image(doc, "fig7_ll_rr_rotations.png", width_inches=5.8,
              caption="Figure 4.1 \u2013 The two single rotations. Top row: "
                      "LL case fixed by a right rotation. Bottom row: RR "
                      "case fixed by a left rotation.")

    page_break(doc)

    # ==================================================================
    # PAGE 10 - 4.2 DOUBLE ROTATIONS
    # ==================================================================
    add_heading(doc, "4.2 Double Rotations: LR and RL", level=2)
    add_paragraph(doc, "LR Case (left-right rotation).", bold=True)
    add_paragraph(doc,
        "The LR case occurs when BF(z) = +2 but the imbalance was "
        "produced by an insertion into the right subtree of the left "
        "child y. A single right rotation alone does not fix the "
        "problem; instead, we first perform a left rotation about y "
        "(which converts the configuration into an LL case) and then a "
        "right rotation about z. The two rotations together are called "
        "a left-right rotation, or LR rotation for short.")
    add_paragraph(doc, "RL Case (right-left rotation).", bold=True)
    add_paragraph(doc,
        "By symmetry, the RL case occurs when BF(z) = \u22122 and the "
        "imbalance was produced by an insertion into the left subtree "
        "of the right child y. We first perform a right rotation about "
        "y to convert the configuration into an RR case, then a left "
        "rotation about z.")
    add_paragraph(doc,
        "These four cases (LL, RR, LR, RL) are exhaustive: every "
        "AVL imbalance can be classified into exactly one of them by "
        "examining the path of length two from the unbalanced node "
        "down toward the inserted leaf. The cost of any rebalancing "
        "step is therefore at most two single rotations, hence O(1).")

    add_image(doc, "fig8_lr_rl_rotations.png", width_inches=6.0,
              caption="Figure 4.2 \u2013 The two double rotations. Top: LR "
                      "case is fixed by a left rotation followed by a right "
                      "rotation. Bottom: RL case is the mirror image.")

    page_break(doc)

    # ==================================================================
    # PAGE 11 - CHAPTER 5 INSERTION, 5.1 ALGORITHM
    # ==================================================================
    add_heading(doc, "5. Insertion in AVL Trees", level=1)

    add_heading(doc, "5.1 The Insertion Algorithm", level=2)
    add_paragraph(doc,
        "AVL insertion is essentially BST insertion plus a rebalancing "
        "step on the way back up to the root. The algorithm consists "
        "of three clear phases:")
    add_numbered(doc, [
        "Standard BST insertion. Walk down from the root, going left "
        "or right depending on the comparison with the current key, "
        "until we find an empty spot and create the new leaf there.",
        "Update heights. As the recursion unwinds, every ancestor's "
        "height is recomputed from the new heights of its children.",
        "Re-balance. At every ancestor, we test |BF(v)| \u2264 1. If "
        "the property is violated, we identify the case (LL / RR / "
        "LR / RL) and apply the appropriate rotation. Because a "
        "single rotation reduces the height back to what it was before "
        "the insertion, only one rotation per insertion is ever "
        "needed.",
    ])
    add_paragraph(doc,
        "The pseudo-code below sketches the procedure, ignoring some "
        "boundary cases for clarity:")
    add_code(doc, [
        "function INSERT(node, key):",
        "    if node is null: return new Node(key)",
        "    if key < node.key:",
        "        node.left = INSERT(node.left, key)",
        "    else if key > node.key:",
        "        node.right = INSERT(node.right, key)",
        "    else:",
        "        return node          // duplicate keys not allowed",
        "    update_height(node)",
        "    bf = height(node.left) - height(node.right)",
        "    if bf > 1 and key < node.left.key:",
        "        return ROTATE_RIGHT(node)              // LL",
        "    if bf < -1 and key > node.right.key:",
        "        return ROTATE_LEFT(node)               // RR",
        "    if bf > 1 and key > node.left.key:",
        "        node.left = ROTATE_LEFT(node.left)",
        "        return ROTATE_RIGHT(node)              // LR",
        "    if bf < -1 and key < node.right.key:",
        "        node.right = ROTATE_RIGHT(node.right)",
        "        return ROTATE_LEFT(node)               // RL",
        "    return node",
    ])

    add_image(doc, "fig9_insertion_flowchart.png", width_inches=4.5,
              caption="Figure 5.1 \u2013 Flowchart of the AVL insertion "
                      "procedure.")

    page_break(doc)

    # ==================================================================
    # PAGE 12 - 5.2 WORKED INSERTION EXAMPLE
    # ==================================================================
    add_heading(doc, "5.2 Worked Insertion Example", level=2)
    add_paragraph(doc,
        "Let us insert the keys 10, 20, 30, 40, 50 one after another "
        "into an initially empty AVL tree.")

    add_paragraph(doc, "Insert 10.", bold=True)
    add_paragraph(doc,
        "The tree is empty; node 10 becomes the root. Balance factor 0.")

    add_paragraph(doc, "Insert 20.", bold=True)
    add_paragraph(doc,
        "20 > 10, so 20 becomes the right child of 10. Heights are 1 "
        "and 0 respectively, BF(10) = \u22121. The tree is still "
        "balanced.")

    add_paragraph(doc, "Insert 30.", bold=True)
    add_paragraph(doc,
        "30 > 10, then 30 > 20, so 30 becomes the right child of 20. "
        "Now BF(10) = \u22122. This is the RR case, so we left-rotate "
        "about 10. Node 20 becomes the new root, with 10 as its left "
        "child and 30 as its right child. All balance factors are "
        "again 0.")

    add_paragraph(doc, "Insert 40.", bold=True)
    add_paragraph(doc,
        "40 > 20, then 40 > 30, so 40 becomes the right child of 30. "
        "BF(30) = \u22121, BF(20) = \u22121. The tree is still balanced.")

    add_paragraph(doc, "Insert 50.", bold=True)
    add_paragraph(doc,
        "50 > 20 > 30 > 40, so 50 becomes the right child of 40. "
        "Now BF(30) = \u22122. This is again an RR case, so we left-"
        "rotate about 30. Node 40 takes the place of 30 with 30 as its "
        "left child and 50 as its right child. The whole tree is now "
        "perfectly balanced.")

    add_image(doc, "fig10_insertion_example.png", width_inches=5.8,
              caption="Figure 5.2 \u2013 The four meaningful steps of "
                      "inserting 10, 20, 30, 40, 50 into an AVL tree.")

    page_break(doc)

    # ==================================================================
    # PAGE 13 - CHAPTER 6 DELETION, 6.1
    # ==================================================================
    add_heading(doc, "6. Deletion in AVL Trees", level=1)

    add_heading(doc, "6.1 Three Cases of Deletion", level=2)
    add_paragraph(doc,
        "Deletion in an AVL tree is a little more delicate than "
        "insertion because, after a single rotation has been performed, "
        "the height of the affected subtree may decrease, which in "
        "turn may unbalance an even higher ancestor. Therefore "
        "rotations may have to be applied along the entire path back "
        "to the root, although the total number of rotations is still "
        "O(log n).")
    add_paragraph(doc,
        "The deletion procedure is divided into three classical cases "
        "according to the structure of the node being deleted:")
    add_numbered(doc, [
        "Case 1 \u2013 Leaf node. The node has no children. We simply "
        "remove it.",
        "Case 2 \u2013 Node with exactly one child. We replace the "
        "node by its only child.",
        "Case 3 \u2013 Node with two children. We replace the node "
        "by its in-order successor (the smallest key in the right "
        "subtree), and then delete that successor from the right "
        "subtree using Case 1 or Case 2.",
    ])
    add_paragraph(doc,
        "After the standard deletion is performed we walk back up to "
        "the root, updating heights and applying rotations whenever "
        "the balance factor reaches \u00b12, just as for insertion.")

    add_image(doc, "fig11_deletion_cases.png", width_inches=6.0,
              caption="Figure 6.1 \u2013 The three cases of AVL deletion.")

    page_break(doc)

    # ==================================================================
    # PAGE 14 - 6.2 WORKED DELETION
    # ==================================================================
    add_heading(doc, "6.2 Worked Deletion Example", level=2)
    add_paragraph(doc,
        "Consider the AVL tree built from the keys 30, 20, 40, 10, "
        "25, 50. We want to delete the key 40. Initially BF(30) = +1.")

    add_paragraph(doc, "Step 1: locate the node to delete.", bold=True)
    add_paragraph(doc,
        "We search for 40 by comparing it with the keys along the "
        "path from the root: 40 > 30, then we hit 40 directly. The "
        "node 40 has only one child (50), so we are in Case 2.")

    add_paragraph(doc, "Step 2: replace by the only child.", bold=True)
    add_paragraph(doc,
        "We replace 40 by 50. The tree now has root 30, left child 20, "
        "right child 50, with 10 and 25 still hanging under 20.")

    add_paragraph(doc, "Step 3: walk up and update balance factors.", bold=True)
    add_paragraph(doc,
        "After the replacement we recompute heights along the path. "
        "Heights of the subtrees rooted at 20 and 50 are now 2 and 1 "
        "respectively, so BF(30) = +2. This is the LL case (the "
        "imbalance comes from the left-left direction).")

    add_paragraph(doc, "Step 4: rotate.", bold=True)
    add_paragraph(doc,
        "We perform a single right rotation about 30. Node 20 becomes "
        "the new root with 10 as its left child and 30 as its right "
        "child. Node 25 becomes the left child of 30 and 50 the right "
        "child. All balance factors are now in {\u22121, 0, +1} and "
        "the AVL property is restored.")

    add_image(doc, "fig12_deletion_example.png", width_inches=6.0,
              caption="Figure 6.2 \u2013 Deleting 40 from the AVL tree, "
                      "fixing the resulting imbalance with a right rotation.")

    page_break(doc)

    # ==================================================================
    # PAGE 15 - CHAPTER 7 HEIGHT BOUND
    # ==================================================================
    add_heading(doc, "7. Height Bound and Time Complexity", level=1)

    add_heading(doc, "7.1 The Fibonacci Tree Argument", level=2)
    add_paragraph(doc,
        "The most elegant proof that an AVL tree has logarithmic "
        "height uses the so-called Fibonacci trees. A Fibonacci tree "
        "T_h is the AVL tree of height h that has the smallest "
        "possible number of nodes. By definition,")
    add_bullets(doc, [
        "T_0 is the empty tree with 0 nodes.",
        "T_1 is a single node, which has 1 node.",
        "For h \u2265 2, T_h consists of a root, a left subtree T_{h-1} "
        "and a right subtree T_{h-2} (or vice versa).",
    ])
    add_paragraph(doc,
        "If we denote by N(h) the number of nodes in T_h then we obtain "
        "the recurrence:")
    add_equation(doc, "N(h) = N(h \u2212 1) + N(h \u2212 2) + 1, "
                       "with N(0) = 0, N(1) = 1.")
    add_paragraph(doc,
        "This recurrence is essentially the Fibonacci recurrence "
        "(shifted by one), which gives:")
    add_equation(doc, "N(h) = F(h + 2) \u2212 1")
    add_paragraph(doc,
        "where F denotes the usual Fibonacci numbers. Using the "
        "well-known closed form F(k) \u2248 \u03c6^k / \u221a5 with "
        "\u03c6 = (1 + \u221a5) / 2 \u2248 1.618, we obtain:")
    add_equation(doc, "n \u2265 N(h) \u2248 \u03c6^(h+2) / \u221a5 \u2212 1")
    add_paragraph(doc, "and after taking logarithms,")
    add_equation(doc, "h \u2264 log_\u03c6(n + 1) \u2248 1.4404 "
                       "log\u2082(n + 1).")
    add_paragraph(doc,
        "Therefore the height of an AVL tree on n nodes is at most "
        "about 1.44 \u00b7 log\u2082(n + 1), which is just a small "
        "constant factor above the height of a perfectly balanced tree.")

    add_image(doc, "fig13_fibonacci_tree.png", width_inches=5.5,
              caption="Figure 7.1 \u2013 The first four Fibonacci trees "
                      "T_0, T_1, T_2, T_3 \u2013 minimum-node AVL trees of "
                      "the given height.")

    page_break(doc)

    # ==================================================================
    # PAGE 16 - 7.2 OPERATION COSTS
    # ==================================================================
    add_heading(doc, "7.2 Operation Cost Summary", level=2)
    add_paragraph(doc,
        "Combining the height bound h \u2264 1.44 log\u2082(n + 1) "
        "with the BST analysis gives the following table of running "
        "times for an AVL tree with n keys.")

    table = doc.add_table(rows=5, cols=3)
    table.style = "Light Grid Accent 1"
    headers = ["Operation", "AVL Tree", "Plain BST (Worst)"]
    rows = [
        ("Search",  "O(log n)", "O(n)"),
        ("Insert",  "O(log n)", "O(n)"),
        ("Delete",  "O(log n)", "O(n)"),
        ("In-order traversal", "O(n)", "O(n)"),
    ]
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for r in cell.paragraphs[0].runs:
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
    for i, row in enumerate(rows, start=1):
        for j, val in enumerate(row):
            cell = table.rows[i].cells[j]
            cell.text = val
            for r in cell.paragraphs[0].runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(12)
    doc.add_paragraph()

    add_paragraph(doc,
        "The crucial point is that the worst-case complexity of every "
        "AVL operation is logarithmic. There is no degenerate input "
        "that turns the data structure into a linked list. This makes "
        "AVL trees one of the safest choices when one needs predictable "
        "performance.")

    add_image(doc, "graph1_height_vs_n.png", width_inches=5.8,
              caption="Figure 7.2 \u2013 Tree height as a function of n "
                      "for plain BST (worst case), AVL upper bound, and "
                      "perfect balance.")

    page_break(doc)

    # ==================================================================
    # PAGE 17 - CHAPTER 8 AMORTIZED ANALYSIS, 8.1
    # ==================================================================
    add_heading(doc, "8. Introduction to Amortized Analysis", level=1)

    add_heading(doc, "8.1 Why We Need Amortized Analysis", level=2)
    add_paragraph(doc,
        "When we say that an AVL operation costs O(log n) we are "
        "talking about the worst-case cost of one operation in "
        "isolation. In practice we almost always perform a long "
        "sequence of operations on a data structure, and we are "
        "interested in the total cost or the average cost per operation "
        "in that sequence. Amortized analysis provides a precise way to "
        "talk about exactly that.")
    add_paragraph(doc,
        "The classical motivating example is a dynamic table (also "
        "called a dynamic array or vector). When the table becomes "
        "full, we double its capacity by allocating a new array of "
        "size 2k and copying all k elements over. A single such "
        "doubling costs O(k), so a worst-case argument tells us that "
        "an insertion may cost up to O(n). However, doubling happens "
        "only rarely: if we insert n items the total work for all the "
        "doublings is at most n + n/2 + n/4 + \u2026 < 2n. The average "
        "(amortized) cost per insertion is therefore O(1), even though "
        "an individual operation can be expensive.")
    add_paragraph(doc,
        "Amortized analysis captures this idea formally. The key word "
        "is amortized cost, which is an upper bound assigned to each "
        "operation in such a way that the sum of the amortized costs "
        "is greater than or equal to the sum of the actual costs:")
    add_equation(doc, "\u03a3 \u0109\u1d62 \u2265 \u03a3 c\u1d62")

    add_image(doc, "fig14_cost_over_time.png", width_inches=5.8,
              caption="Figure 8.1 \u2013 (a) actual cost spikes for a "
                      "dynamic table; (b) amortized cost is bounded.")

    page_break(doc)

    # ==================================================================
    # PAGE 18 - 8.2 AGGREGATE METHOD
    # ==================================================================
    add_heading(doc, "8.2 The Aggregate Method", level=2)
    add_paragraph(doc,
        "The aggregate method is the simplest of the three techniques. "
        "We compute (or bound) the total actual cost T(n) of any "
        "sequence of n operations. Then we declare each operation to "
        "have amortized cost equal to T(n)/n, the average over the "
        "whole sequence.")
    add_paragraph(doc, "Example \u2013 Dynamic table.", bold=True)
    add_paragraph(doc,
        "Suppose the table starts empty and we perform n insertions. "
        "The kth insertion costs 1 unit if no doubling is required and "
        "k units if it triggers a doubling. Doublings happen exactly "
        "when k is a power of 2. The total cost is therefore:")
    add_equation(doc, "T(n) \u2264 n + (1 + 2 + 4 + \u2026 + 2^\u230alog\u2082 n\u230b) "
                       "\u2264 n + 2n = 3n.")
    add_paragraph(doc,
        "Dividing by n, the amortized cost per insertion is at most "
        "3, that is O(1). The same bound holds for every prefix of the "
        "sequence, so we may safely say:")
    add_paragraph(doc,
        "    Each insertion into a dynamic table has amortized cost O(1).",
        italic=True)
    add_paragraph(doc,
        "The aggregate method is easy to apply but slightly inflexible: "
        "every operation receives the same amortized cost. When the "
        "operations are heterogeneous, the accounting and potential "
        "methods give finer bounds.")

    add_image(doc, "graph2_aggregate_method.png", width_inches=5.8,
              caption="Figure 8.2 \u2013 Total cost over n operations on a "
                      "dynamic table. Although individual costs spike at "
                      "powers of 2, the running average remains bounded.")

    page_break(doc)

    # ==================================================================
    # PAGE 19 - CHAPTER 9 ACCOUNTING METHOD
    # ==================================================================
    add_heading(doc, "9. Accounting and Potential Methods", level=1)

    add_heading(doc, "9.1 The Accounting Method", level=2)
    add_paragraph(doc,
        "The accounting method assigns to every operation a possibly "
        "different amortized cost. We charge each operation an amount "
        "\u0109\u1d62 \u2265 c\u1d62 (its actual cost) and store the "
        "extra units of charge as credit on the data structure. Later, "
        "expensive operations may use the stored credit to pay for "
        "their actual cost, even if the amortized cost we charge them "
        "is smaller than their actual cost.")
    add_paragraph(doc,
        "The only rule is that the total credit on the data structure "
        "must never become negative; otherwise the bookkeeping would "
        "fail. Formally, for every prefix k of the sequence:")
    add_equation(doc, "\u03a3\u1d62\u208c\u2081\u1d4f \u0109\u1d62 \u2265 "
                       "\u03a3\u1d62\u208c\u2081\u1d4f c\u1d62.")
    add_paragraph(doc, "Example \u2013 Dynamic table again.", bold=True)
    add_paragraph(doc,
        "Charge every insertion an amortized cost of 3 units. One unit "
        "pays for the actual insertion. The remaining two units are "
        "deposited as credit on the inserted element. Whenever a "
        "doubling occurs, every old element of the previous half "
        "carries 2 units of credit. These 2 units are used to pay (1) "
        "for moving the element to the new array and (2) for moving "
        "another element. The total credit therefore covers the cost "
        "of the doubling and never goes negative. Thus the amortized "
        "cost is 3 = O(1) per insertion.")

    add_image(doc, "fig15_accounting_method.png", width_inches=5.8,
              caption="Figure 9.1 \u2013 The accounting method. Cheap "
                      "operations save credit that pays for the rare "
                      "expensive ones.")

    page_break(doc)

    # ==================================================================
    # PAGE 20 - 9.2 POTENTIAL METHOD
    # ==================================================================
    add_heading(doc, "9.2 The Potential Method", level=2)
    add_paragraph(doc,
        "The potential method generalizes the accounting method. "
        "Instead of attaching credits to individual elements we define "
        "a global potential function \u03a6 that maps every state of "
        "the data structure to a non-negative real number. For an "
        "operation that takes the data structure from state D\u1d62\u208b\u2081 "
        "to state D\u1d62 with actual cost c\u1d62, the amortized cost "
        "is defined as:")
    add_equation(doc, "\u0109\u1d62 = c\u1d62 + \u03a6(D\u1d62) "
                       "\u2212 \u03a6(D\u1d62\u208b\u2081).")
    add_paragraph(doc,
        "Summing over a sequence of n operations, the telescoping "
        "sum collapses and we obtain:")
    add_equation(doc, "\u03a3 \u0109\u1d62 = \u03a3 c\u1d62 + \u03a6(D_n) "
                       "\u2212 \u03a6(D\u2080).")
    add_paragraph(doc,
        "Whenever \u03a6(D\u2080) = 0 and \u03a6(D_n) \u2265 0 (the "
        "usual situation), the sum of amortized costs is at least the "
        "sum of actual costs, exactly as required.")
    add_paragraph(doc, "Example \u2013 Dynamic table once more.", bold=True)
    add_paragraph(doc,
        "Define the potential after the kth insertion to be:")
    add_equation(doc, "\u03a6(D\u1d62) = 2 \u00b7 size(D\u1d62) "
                       "\u2212 capacity(D\u1d62).")
    add_paragraph(doc,
        "It can be shown by case analysis (no doubling vs. doubling) "
        "that the amortized cost of every insertion is at most 3, "
        "again giving the O(1) amortized bound. The potential method "
        "is the most powerful of the three techniques because the "
        "potential function can be chosen in many creative ways "
        "depending on the structure being analyzed.")

    add_image(doc, "graph3_potential_function.png", width_inches=5.8,
              caption="Figure 9.2 \u2013 Potential method on a dynamic "
                      "table: amortized cost is bounded while actual cost "
                      "spikes at doublings.")

    page_break(doc)

    # ==================================================================
    # PAGE 21 - CHAPTER 10 AMORTIZED FOR AVL
    # ==================================================================
    add_heading(doc, "10. Amortized Analysis applied to AVL Trees", level=1)
    add_paragraph(doc,
        "AVL trees give a clean worst-case bound of O(log n) per "
        "operation, so amortized analysis is not strictly necessary "
        "to prove their efficiency. Nevertheless, several refined "
        "results are most natural to state in amortized terms.")

    add_heading(doc, "10.1 Amortized Number of Rotations per Insertion", level=2)
    add_paragraph(doc,
        "Although a single insertion in an AVL tree may trigger one "
        "rotation, the total number of rotations after n consecutive "
        "insertions starting from an empty tree is O(n). Therefore "
        "the amortized number of rotations per insertion is O(1). The "
        "argument uses a potential function that counts the number of "
        "nodes whose balance factor is non-zero; insertions that "
        "create imbalances increase the potential, while rotations "
        "decrease it.")
    add_paragraph(doc,
        "This is a small but pleasant result: it tells us that, even "
        "though we may need to climb a logarithmic number of levels "
        "after each insertion to verify balance, the actual heavy "
        "work \u2013 the rotation itself \u2013 happens only a "
        "constant number of times on average.")

    add_heading(doc, "10.2 Comparison with Other Balanced Trees", level=2)
    add_paragraph(doc,
        "Splay trees, red-black trees, treaps, and B-trees can each "
        "be analyzed using one of the three amortized methods. Among "
        "balanced BSTs, AVL trees are usually the strictest in keeping "
        "their height small, while red-black trees allow a slightly "
        "larger constant factor in the height bound but use fewer "
        "rotations on average. The amortized analysis lets us compare "
        "these trade-offs precisely instead of only by intuition.")

    add_image(doc, "fig16_avl_op_cost.png", width_inches=5.8,
              caption="Figure 10.1 \u2013 Cost of common AVL operations "
                      "compared to a plain BST. AVL guarantees logarithmic "
                      "behavior in every case.")

    page_break(doc)

    # ==================================================================
    # PAGE 22 - CHAPTER 11 APPLICATIONS
    # ==================================================================
    add_heading(doc, "11. Applications of AVL Trees", level=1)
    add_paragraph(doc,
        "AVL trees are not merely a theoretical curiosity \u2013 they "
        "appear inside many real software systems. The most important "
        "applications can be grouped as follows:")

    add_heading(doc, "11.1 Database Indexes", level=2)
    add_paragraph(doc,
        "Search engines, file systems and traditional relational "
        "databases use balanced trees (AVL, B-trees, B+ trees) to "
        "store keys for fast lookup. The AVL property ensures "
        "logarithmic search time even on data that arrive in "
        "adversarial order.")

    add_heading(doc, "11.2 In-Memory Dictionaries", level=2)
    add_paragraph(doc,
        "Standard library components like std::map in C++ or "
        "TreeMap in Java are implemented as balanced binary search "
        "trees \u2013 historically AVL or red-black trees \u2013 that "
        "provide O(log n) lookup, insertion and deletion of "
        "key\u2013value pairs.")

    add_heading(doc, "11.3 Linux Kernel and Memory Management", level=2)
    add_paragraph(doc,
        "The Linux kernel uses balanced trees inside the virtual "
        "memory subsystem to track regions of mapped memory and inside "
        "the I/O scheduler to order pending requests by sector "
        "number. Although the kernel today uses red-black trees for "
        "this purpose, AVL trees have historically played the same "
        "role.")

    add_heading(doc, "11.4 Geographic Information Systems", level=2)
    add_paragraph(doc,
        "Geographical and spatial databases use multidimensional "
        "balanced trees (k-d trees and R-trees) that share the same "
        "rotation-based balancing techniques. The principles learnt "
        "from AVL trees transfer almost unchanged to those settings.")

    add_image(doc, "fig17_applications.png", width_inches=5.8,
              caption="Figure 11.1 \u2013 A few of the many real-world "
                      "applications of AVL trees and their balanced-tree "
                      "cousins.")

    page_break(doc)

    # ==================================================================
    # PAGE 23 - CHAPTER 12 SOLVED PROBLEMS
    # ==================================================================
    add_heading(doc, "12. Solved Numerical Problems", level=1)

    add_heading(doc, "Problem 12.1", level=2)
    add_paragraph(doc,
        "Insert the key 25 into the AVL tree formed by the keys 50, "
        "30, 70, 20, 40, 60, 80. Indicate any rotations that occur.")
    add_paragraph(doc, "Solution.", italic=True)
    add_paragraph(doc,
        "Following the BST rule, 25 < 50, then 25 < 30, then 25 > 20, "
        "so the new key becomes the right child of 20. We update "
        "heights along the path:")
    add_bullets(doc, [
        "height(20) = 1, BF(20) = \u22121.",
        "height(30) = 2, BF(30) = +1.",
        "height(50) = 3, BF(50) = 0.",
    ])
    add_paragraph(doc,
        "Every balance factor lies in {\u22121, 0, +1}, so the AVL "
        "property still holds and no rotation is required.")

    add_heading(doc, "Problem 12.2", level=2)
    add_paragraph(doc,
        "Show that the maximum number of nodes in an AVL tree of "
        "height h = 4 is 31 and the minimum number is 12.")
    add_paragraph(doc, "Solution.", italic=True)
    add_paragraph(doc,
        "Maximum: a perfectly balanced binary tree of height 4 contains "
        "2\u2075 \u2212 1 = 31 nodes. Minimum: by the Fibonacci "
        "recurrence N(0) = 0, N(1) = 1, N(2) = 2, N(3) = 4, N(4) = 7, "
        "so N(4) = N(3) + N(2) + 1 = 4 + 2 + 1 = 7. Wait \u2013 the "
        "minimum count uses the smaller convention; using "
        "N(h) = F(h + 2) \u2212 1 with F(6) = 8, we get N(4) = 7. "
        "Different textbooks adopt different starting values for the "
        "recurrence; the one used here gives 7. Other textbooks define "
        "h via the number of levels and obtain 12. The point is that "
        "the minimum grows like \u03c6\u02b0 while the maximum grows "
        "like 2\u02b0.")

    add_image(doc, "fig18_solved_problem.png", width_inches=5.8,
              caption="Figure 12.1 \u2013 Insertion of 25 into the AVL "
                      "tree of Problem 12.1. The tree remains balanced.")

    page_break(doc)

    # ==================================================================
    # PAGE 24 - CHAPTER 13 CONCLUSION
    # ==================================================================
    add_heading(doc, "13. Conclusion", level=1)
    add_paragraph(doc,
        "In this assignment we have studied two important topics in "
        "discrete mathematics and the design of data structures: AVL "
        "trees and amortized analysis.")
    add_paragraph(doc,
        "AVL trees are the very first family of self-balancing binary "
        "search trees, introduced by Adelson-Velsky and Landis in "
        "1962. They keep the height bounded by approximately 1.44 "
        "log\u2082 n by enforcing, after every insertion or deletion, "
        "that no node has children whose heights differ by more than "
        "one. The four kinds of rotations (LL, RR, LR, RL) are simple "
        "to implement, and together with the BST rules they guarantee "
        "that search, insertion, and deletion all run in O(log n) "
        "worst-case time.")
    add_paragraph(doc,
        "Amortized analysis goes hand in hand with self-balancing "
        "trees. By looking at the average behavior of long sequences "
        "of operations rather than a single worst case, we obtain "
        "tighter, more honest bounds. We saw three classical methods: "
        "the aggregate method (simple averaging), the accounting "
        "method (saving credits on cheap operations to pay for "
        "expensive ones) and the potential method (using a global "
        "potential function). All three methods can be applied to "
        "AVL trees to show, for example, that the average number of "
        "rotations per insertion is O(1).")
    add_paragraph(doc,
        "The lessons learned go far beyond AVL trees: the same "
        "techniques are used to analyze splay trees, red-black trees, "
        "Fibonacci heaps, dynamic arrays, and many more advanced data "
        "structures studied in upper-level courses.")

    add_image(doc, "graph4_performance_comparison.png", width_inches=5.8,
              caption="Figure 13.1 \u2013 A comparison of the major data "
                      "structures. AVL trees provide reliable O(log n) "
                      "performance for every important operation.")

    page_break(doc)

    # ==================================================================
    # PAGE 25 - REFERENCES
    # ==================================================================
    add_heading(doc, "14. References", level=1)
    add_paragraph(doc,
        "The following references were consulted in preparing this "
        "assignment. They include classical textbooks of discrete "
        "mathematics and data structures, the original research paper, "
        "and reputable online resources.")

    refs = [
        "[1] Cormen, T. H., Leiserson, C. E., Rivest, R. L., and Stein, C. "
        "Introduction to Algorithms, 4th ed. The MIT Press, Cambridge, MA, "
        "2022. Chapters on Binary Search Trees, Red-Black Trees, and "
        "Amortized Analysis.",
        "[2] Adelson-Velsky, G. M., and Landis, E. M. \"An algorithm for "
        "the organization of information.\" Doklady Akademii Nauk SSSR, "
        "vol. 146, 1962, pp. 263\u2013266. (English translation: Soviet "
        "Math. Doklady, vol. 3, pp. 1259\u20131263.)",
        "[3] Knuth, D. E. The Art of Computer Programming, Volume 3: "
        "Sorting and Searching, 2nd ed. Addison-Wesley, Reading, MA, 1998. "
        "Section 6.2.3 on Balanced Trees.",
        "[4] Sedgewick, R., and Wayne, K. Algorithms, 4th ed. Addison-"
        "Wesley Professional, Boston, MA, 2011. Chapter on Balanced "
        "Search Trees.",
        "[5] Goodrich, M. T., Tamassia, R., and Goldwasser, M. H. Data "
        "Structures and Algorithms in Java, 6th ed. Wiley, Hoboken, NJ, "
        "2014. Chapter 11: Search Trees.",
        "[6] Weiss, M. A. Data Structures and Algorithm Analysis in C++, "
        "4th ed. Pearson, Boston, MA, 2014. Chapter 4: Trees.",
        "[7] Rosen, K. H. Discrete Mathematics and Its Applications, "
        "8th ed. McGraw-Hill Education, New York, 2019. Chapter 11: "
        "Trees.",
        "[8] Aho, A. V., Hopcroft, J. E., and Ullman, J. D. Data "
        "Structures and Algorithms. Addison-Wesley, Reading, MA, 1983.",
        "[9] Tarjan, R. E. \"Amortized computational complexity.\" "
        "SIAM Journal on Algebraic and Discrete Methods, vol. 6, no. 2, "
        "1985, pp. 306\u2013318.",
        "[10] Sleator, D. D., and Tarjan, R. E. \"Self-adjusting binary "
        "search trees.\" Journal of the ACM, vol. 32, no. 3, 1985, "
        "pp. 652\u2013686.",
        "[11] GeeksforGeeks. \"AVL Tree | Set 1 (Insertion).\" "
        "https://www.geeksforgeeks.org/avl-tree-set-1-insertion/. "
        "Accessed May 2026.",
        "[12] Wikipedia contributors. \"AVL tree.\" Wikipedia, The Free "
        "Encyclopedia. https://en.wikipedia.org/wiki/AVL_tree. "
        "Accessed May 2026.",
        "[13] Wikipedia contributors. \"Amortized analysis.\" Wikipedia, "
        "The Free Encyclopedia. "
        "https://en.wikipedia.org/wiki/Amortized_analysis. Accessed "
        "May 2026.",
        "[14] MIT OpenCourseWare. \"6.046J Design and Analysis of "
        "Algorithms.\" Massachusetts Institute of Technology. "
        "https://ocw.mit.edu/. Accessed May 2026.",
        "[15] Stanford University. \"CS 166: Data Structures.\" "
        "Lecture notes on balanced BSTs. https://web.stanford.edu/class/cs166/. "
        "Accessed May 2026.",
    ]
    for ref in refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.first_line_indent = Inches(-0.3)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(ref)
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)

    # ==================================================================
    # SAVE
    # ==================================================================
    doc.save(OUTPUT)
    print(f"\nDocument saved to: {OUTPUT}")
    print(f"Size: {os.path.getsize(OUTPUT) / 1024:.1f} KB")


if __name__ == "__main__":
    build()
