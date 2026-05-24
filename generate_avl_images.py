"""
Generate all AVL Tree and Amortized Analysis diagrams for the assignment.
Outputs go into /projects/sandbox/testing/avl_images/
"""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np

OUT = "/projects/sandbox/testing/avl_images"
os.makedirs(OUT, exist_ok=True)

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.size"] = 11


def save(name):
    path = os.path.join(OUT, name)
    plt.savefig(path, dpi=170, bbox_inches="tight", facecolor="white")
    plt.close()
    print(f"Saved {path}")


def draw_node(ax, x, y, label, radius=0.32, fc="#FFD27F", ec="black", fontsize=12):
    circ = Circle((x, y), radius, facecolor=fc, edgecolor=ec, linewidth=1.6, zorder=3)
    ax.add_patch(circ)
    ax.text(x, y, str(label), ha="center", va="center",
            fontsize=fontsize, fontweight="bold", zorder=4)


def draw_edge(ax, x1, y1, x2, y2, color="#333333", lw=1.6):
    ax.plot([x1, x2], [y1, y2], color=color, linewidth=lw, zorder=2)


def draw_balance_label(ax, x, y, bf, dx=0.45, dy=0.0, color="#1f77b4"):
    """Add a balance factor label next to a node."""
    ax.text(x + dx, y + dy, f"BF={bf}", fontsize=9, color=color, fontweight="bold")


def draw_subtree_triangle(ax, x, y, label, w=0.7, h=0.8, fc="#E8E8E8"):
    """Draw a triangle representing a generic subtree."""
    pts = [[x - w/2, y - h], [x + w/2, y - h], [x, y]]
    poly = plt.Polygon(pts, closed=True, facecolor=fc,
                       edgecolor="black", linewidth=1.2)
    ax.add_patch(poly)
    ax.text(x, y - h/2 - 0.05, label, ha="center", va="center",
            fontsize=11, fontweight="bold")


# ----------------------------------------------------------------------
# Figure 1: BST vs AVL height growth (decorative cover/intro)
# ----------------------------------------------------------------------
def fig1_bst_vs_avl_growth():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))

    # Skewed BST (degenerate)
    ax = axes[0]
    nodes = [(1, 5, "10"), (1.6, 4, "20"), (2.2, 3, "30"),
             (2.8, 2, "40"), (3.4, 1, "50")]
    for i in range(len(nodes) - 1):
        draw_edge(ax, nodes[i][0], nodes[i][1], nodes[i+1][0], nodes[i+1][1])
    for x, y, lab in nodes:
        draw_node(ax, x, y, lab, fc="#FFB6B6")
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 6)
    ax.set_title("Unbalanced BST (Height = 4)\nWorst Case: O(n)", fontsize=11)
    ax.axis("off")

    # Balanced AVL tree
    ax = axes[1]
    pts = {"30": (2.5, 5), "20": (1.5, 4), "40": (3.5, 4),
           "10": (1.0, 3), "25": (2.0, 3), "50": (4.0, 3)}
    edges = [("30", "20"), ("30", "40"), ("20", "10"),
             ("20", "25"), ("40", "50")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    ax.set_xlim(0, 5)
    ax.set_ylim(2, 6)
    ax.set_title("Balanced AVL Tree (Height = 2)\nGuaranteed: O(log n)", fontsize=11)
    ax.axis("off")

    fig.suptitle("Figure 1.1: Height Growth - Unbalanced BST vs AVL Tree",
                 fontsize=12, y=1.02)
    plt.tight_layout()
    save("fig1_bst_vs_avl.png")


# ----------------------------------------------------------------------
# Figure 2: Skewed vs balanced for same data
# ----------------------------------------------------------------------
def fig2_skewed_vs_balanced():
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))

    ax = axes[0]
    seq = [10, 20, 30, 40, 50, 60]
    for i, v in enumerate(seq):
        x = 1 + i * 0.7
        y = 5 - i * 0.7
        if i > 0:
            draw_edge(ax, 1 + (i-1)*0.7, 5 - (i-1)*0.7, x, y)
        draw_node(ax, x, y, v, fc="#FFB6B6")
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 6)
    ax.set_title("Naive BST after inserting:\n10, 20, 30, 40, 50, 60\n(Search cost = O(n))",
                 fontsize=11)
    ax.axis("off")

    ax = axes[1]
    pts = {"30": (2.5, 5), "20": (1.5, 4), "50": (3.5, 4),
           "10": (1.0, 3), "40": (3.0, 3), "60": (4.0, 3)}
    edges = [("30", "20"), ("30", "50"), ("20", "10"),
             ("50", "40"), ("50", "60")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    ax.set_xlim(0, 5)
    ax.set_ylim(2, 6)
    ax.set_title("AVL Tree with same keys after\nself-balancing rotations\n(Search cost = O(log n))",
                 fontsize=11)
    ax.axis("off")

    fig.suptitle("Figure 1.2: Why We Need Self-Balancing Trees",
                 fontsize=12, y=1.0)
    plt.tight_layout()
    save("fig2_skewed_vs_balanced.png")


# ----------------------------------------------------------------------
# Figure 3: Binary tree terminology
# ----------------------------------------------------------------------
def fig3_tree_terminology():
    fig, ax = plt.subplots(figsize=(9, 5.5))
    pts = {"A": (4, 5), "B": (2, 4), "C": (6, 4),
           "D": (1, 3), "E": (3, 3), "F": (5, 3), "G": (7, 3),
           "H": (0.5, 2), "I": (1.5, 2)}
    edges = [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"),
             ("C", "F"), ("C", "G"), ("D", "H"), ("D", "I")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    leaves = {"H", "I", "E", "F", "G"}
    for k, (x, y) in pts.items():
        color = "#A8E6A1" if k in leaves else "#FFD27F"
        if k == "A":
            color = "#FF9C8A"
        draw_node(ax, x, y, k, fc=color)

    ax.annotate("Root", xy=(4, 5.4), xytext=(4, 6),
                arrowprops=dict(arrowstyle="->", color="red"),
                fontsize=11, ha="center", color="red", fontweight="bold")
    ax.annotate("Internal\nnode", xy=(2, 4), xytext=(0.3, 4.5),
                arrowprops=dict(arrowstyle="->", color="#1f77b4"),
                fontsize=10, ha="center", color="#1f77b4", fontweight="bold")
    ax.annotate("Leaf nodes", xy=(5, 3), xytext=(5.5, 1.4),
                arrowprops=dict(arrowstyle="->", color="green"),
                fontsize=10, ha="center", color="green", fontweight="bold")
    ax.annotate("Edge", xy=(3, 3.5), xytext=(4.5, 3.7),
                arrowprops=dict(arrowstyle="->", color="purple"),
                fontsize=10, color="purple", fontweight="bold")
    ax.text(8.5, 5, "Level 0", fontsize=10, color="#555")
    ax.text(8.5, 4, "Level 1", fontsize=10, color="#555")
    ax.text(8.5, 3, "Level 2", fontsize=10, color="#555")
    ax.text(8.5, 2, "Level 3", fontsize=10, color="#555")

    ax.set_xlim(-0.5, 9.5)
    ax.set_ylim(1, 7)
    ax.set_title("Figure 2.1: Terminology of a Binary Tree", fontsize=12)
    ax.axis("off")
    save("fig3_tree_terminology.png")


# ----------------------------------------------------------------------
# Figure 4: BST example
# ----------------------------------------------------------------------
def fig4_bst_example():
    fig, ax = plt.subplots(figsize=(9, 5))
    pts = {"50": (4, 5), "30": (2, 4), "70": (6, 4),
           "20": (1, 3), "40": (3, 3), "60": (5, 3), "80": (7, 3),
           "10": (0.5, 2), "25": (1.5, 2)}
    edges = [("50", "30"), ("50", "70"), ("30", "20"), ("30", "40"),
             ("70", "60"), ("70", "80"), ("20", "10"), ("20", "25")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A0D8EF")

    ax.text(0.2, 4.8, "Left subtree:\nall < 50",
            fontsize=10, color="#1f77b4", fontweight="bold")
    ax.text(7.2, 4.8, "Right subtree:\nall > 50",
            fontsize=10, color="#b03a2e", fontweight="bold")

    ax.set_xlim(-0.5, 9)
    ax.set_ylim(1, 6)
    ax.set_title("Figure 2.2: A Binary Search Tree\nIn-order traversal yields: 10, 20, 25, 30, 40, 50, 60, 70, 80",
                 fontsize=12)
    ax.axis("off")
    save("fig4_bst_example.png")


# ----------------------------------------------------------------------
# Figure 5: AVL tree with balance factors
# ----------------------------------------------------------------------
def fig5_avl_with_bf():
    fig, ax = plt.subplots(figsize=(9, 5.5))
    pts = {"40": (4, 5), "20": (2, 4), "60": (6, 4),
           "10": (1, 3), "30": (3, 3), "50": (5, 3), "70": (7, 3),
           "5": (0.5, 2)}
    bfs = {"40": 1, "20": 1, "60": 0, "10": 1, "30": 0, "50": 0, "70": 0, "5": 0}
    edges = [("40", "20"), ("40", "60"), ("20", "10"), ("20", "30"),
             ("60", "50"), ("60", "70"), ("10", "5")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
        draw_balance_label(ax, x, y, bfs[k], dx=0.4, dy=0.1)

    ax.set_xlim(-0.5, 9)
    ax.set_ylim(1, 6)
    ax.set_title("Figure 3.1: An AVL Tree with Balance Factors\n(BF of every node lies in {-1, 0, +1})",
                 fontsize=12)
    ax.axis("off")
    save("fig5_avl_with_bf.png")


# ----------------------------------------------------------------------
# Figure 6: Balance factor calculation - showing imbalanced case
# ----------------------------------------------------------------------
def fig6_balance_factor_calc():
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))

    ax = axes[0]
    pts = {"A": (3, 5), "B": (2, 4), "C": (4, 4),
           "D": (1.5, 3), "E": (2.5, 3)}
    bfs = {"A": 1, "B": 0, "C": 0, "D": 0, "E": 0}
    edges = [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
        draw_balance_label(ax, x, y, bfs[k])
    ax.set_xlim(0, 6)
    ax.set_ylim(2, 6)
    ax.set_title("(a) BALANCED AVL Tree\nAll BF values in {-1, 0, +1}",
                 fontsize=11)
    ax.axis("off")

    ax = axes[1]
    pts = {"A": (3, 5), "B": (2, 4), "C": (4, 4),
           "D": (1.5, 3), "E": (2.5, 3), "F": (1, 2), "G": (2, 2)}
    bfs = {"A": 2, "B": 1, "C": 0, "D": 1, "E": 0, "F": 0, "G": 0}
    edges = [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"),
             ("D", "F"), ("D", "G")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if bfs[k] == 2 else "#A8E6A1"
        draw_node(ax, x, y, k, fc=color)
        col = "red" if abs(bfs[k]) > 1 else "#1f77b4"
        ax.text(x + 0.4, y + 0.1, f"BF={bfs[k]}", fontsize=9,
                color=col, fontweight="bold")
    ax.set_xlim(0, 6)
    ax.set_ylim(1, 6)
    ax.set_title("(b) UNBALANCED Tree\nNode A has BF = 2 (violation!)",
                 fontsize=11)
    ax.axis("off")

    fig.suptitle("Figure 3.2: Balance Factor = height(left) - height(right)",
                 fontsize=12, y=1.01)
    plt.tight_layout()
    save("fig6_balance_factor.png")


# ----------------------------------------------------------------------
# Figure 7: LL and RR rotations
# ----------------------------------------------------------------------
def fig7_ll_rr_rotations():
    fig, axes = plt.subplots(2, 2, figsize=(11, 9))

    # LL Before
    ax = axes[0][0]
    pts = {"z": (3, 5), "y": (2, 4), "x": (1, 3)}
    bfs = {"z": 2, "y": 1, "x": 0}
    edges = [("z", "y"), ("y", "x")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if abs(bfs[k]) > 1 else "#FFD27F"
        draw_node(ax, x, y, k, fc=color)
    draw_subtree_triangle(ax, 0.3, 2.6, "T1", w=0.6, h=0.6)
    draw_subtree_triangle(ax, 1.7, 2.6, "T2", w=0.6, h=0.6)
    draw_edge(ax, 1, 3, 0.3, 2.6)
    draw_edge(ax, 1, 3, 1.7, 2.6)
    draw_subtree_triangle(ax, 2.6, 3.6, "T3", w=0.6, h=0.6)
    draw_edge(ax, 2, 4, 2.6, 3.6)
    draw_subtree_triangle(ax, 3.6, 4.6, "T4", w=0.6, h=0.6)
    draw_edge(ax, 3, 5, 3.6, 4.6)
    ax.set_xlim(-0.5, 4.5)
    ax.set_ylim(1.5, 6)
    ax.set_title("LL Case - Before (Right Rotation needed)", fontsize=11)
    ax.axis("off")

    # LL After
    ax = axes[0][1]
    pts = {"y": (2, 5), "x": (1, 4), "z": (3, 4)}
    bfs = {"y": 0, "x": 0, "z": 0}
    edges = [("y", "x"), ("y", "z")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    draw_subtree_triangle(ax, 0.3, 3.6, "T1", w=0.6, h=0.6)
    draw_subtree_triangle(ax, 1.7, 3.6, "T2", w=0.6, h=0.6)
    draw_edge(ax, 1, 4, 0.3, 3.6)
    draw_edge(ax, 1, 4, 1.7, 3.6)
    draw_subtree_triangle(ax, 2.3, 3.6, "T3", w=0.6, h=0.6)
    draw_subtree_triangle(ax, 3.7, 3.6, "T4", w=0.6, h=0.6)
    draw_edge(ax, 3, 4, 2.3, 3.6)
    draw_edge(ax, 3, 4, 3.7, 3.6)
    ax.set_xlim(-0.5, 4.5)
    ax.set_ylim(1.5, 6)
    ax.set_title("LL Case - After Single Right Rotation", fontsize=11)
    ax.axis("off")

    # RR Before
    ax = axes[1][0]
    pts = {"z": (1, 5), "y": (2, 4), "x": (3, 3)}
    bfs = {"z": -2, "y": -1, "x": 0}
    edges = [("z", "y"), ("y", "x")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if abs(bfs[k]) > 1 else "#FFD27F"
        draw_node(ax, x, y, k, fc=color)
    draw_subtree_triangle(ax, 0.3, 4.6, "T1", w=0.6, h=0.6)
    draw_edge(ax, 1, 5, 0.3, 4.6)
    draw_subtree_triangle(ax, 1.4, 3.6, "T2", w=0.6, h=0.6)
    draw_edge(ax, 2, 4, 1.4, 3.6)
    draw_subtree_triangle(ax, 2.4, 2.6, "T3", w=0.6, h=0.6)
    draw_subtree_triangle(ax, 3.7, 2.6, "T4", w=0.6, h=0.6)
    draw_edge(ax, 3, 3, 2.4, 2.6)
    draw_edge(ax, 3, 3, 3.7, 2.6)
    ax.set_xlim(-0.5, 4.5)
    ax.set_ylim(1.5, 6)
    ax.set_title("RR Case - Before (Left Rotation needed)", fontsize=11)
    ax.axis("off")

    # RR After
    ax = axes[1][1]
    pts = {"y": (2, 5), "z": (1, 4), "x": (3, 4)}
    bfs = {"y": 0, "z": 0, "x": 0}
    edges = [("y", "z"), ("y", "x")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    draw_subtree_triangle(ax, 0.3, 3.6, "T1", w=0.6, h=0.6)
    draw_subtree_triangle(ax, 1.7, 3.6, "T2", w=0.6, h=0.6)
    draw_edge(ax, 1, 4, 0.3, 3.6)
    draw_edge(ax, 1, 4, 1.7, 3.6)
    draw_subtree_triangle(ax, 2.3, 3.6, "T3", w=0.6, h=0.6)
    draw_subtree_triangle(ax, 3.7, 3.6, "T4", w=0.6, h=0.6)
    draw_edge(ax, 3, 4, 2.3, 3.6)
    draw_edge(ax, 3, 4, 3.7, 3.6)
    ax.set_xlim(-0.5, 4.5)
    ax.set_ylim(1.5, 6)
    ax.set_title("RR Case - After Single Left Rotation", fontsize=11)
    ax.axis("off")

    fig.suptitle("Figure 4.1: Single Rotations - LL (Right Rotation) and RR (Left Rotation)",
                 fontsize=12, y=1.0)
    plt.tight_layout()
    save("fig7_ll_rr_rotations.png")


# ----------------------------------------------------------------------
# Figure 8: LR and RL rotations (double rotations)
# ----------------------------------------------------------------------
def fig8_lr_rl_rotations():
    fig, axes = plt.subplots(2, 3, figsize=(13, 9))

    # LR before
    ax = axes[0][0]
    pts = {"z": (3, 5), "y": (1.5, 4), "x": (2.5, 3)}
    bfs = {"z": 2, "y": -1, "x": 0}
    edges = [("z", "y"), ("y", "x")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if abs(bfs[k]) > 1 else "#FFD27F"
        draw_node(ax, x, y, k, fc=color)
    draw_subtree_triangle(ax, 0.6, 3.6, "T1", w=0.5, h=0.5)
    draw_edge(ax, 1.5, 4, 0.6, 3.6)
    draw_subtree_triangle(ax, 2.0, 2.6, "T2", w=0.5, h=0.5)
    draw_subtree_triangle(ax, 3.0, 2.6, "T3", w=0.5, h=0.5)
    draw_edge(ax, 2.5, 3, 2.0, 2.6)
    draw_edge(ax, 2.5, 3, 3.0, 2.6)
    draw_subtree_triangle(ax, 3.7, 4.6, "T4", w=0.5, h=0.5)
    draw_edge(ax, 3, 5, 3.7, 4.6)
    ax.set_xlim(0, 5)
    ax.set_ylim(1.5, 6)
    ax.set_title("LR - Step 0", fontsize=10)
    ax.axis("off")

    # LR after first (left) rotation
    ax = axes[0][1]
    pts = {"z": (3, 5), "x": (1.5, 4), "y": (1, 3)}
    edges = [("z", "x"), ("x", "y")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    bfs = {"z": 2, "x": 1, "y": 0}
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if abs(bfs[k]) > 1 else "#FFD27F"
        draw_node(ax, x, y, k, fc=color)
    draw_subtree_triangle(ax, 0.5, 2.6, "T1", w=0.5, h=0.5)
    draw_subtree_triangle(ax, 1.5, 2.6, "T2", w=0.5, h=0.5)
    draw_edge(ax, 1, 3, 0.5, 2.6)
    draw_edge(ax, 1, 3, 1.5, 2.6)
    draw_subtree_triangle(ax, 2.2, 3.6, "T3", w=0.5, h=0.5)
    draw_edge(ax, 1.5, 4, 2.2, 3.6)
    draw_subtree_triangle(ax, 3.7, 4.6, "T4", w=0.5, h=0.5)
    draw_edge(ax, 3, 5, 3.7, 4.6)
    ax.set_xlim(0, 5)
    ax.set_ylim(1.5, 6)
    ax.set_title("LR - Step 1: Left rotate child", fontsize=10)
    ax.axis("off")

    # LR after second (right) rotation
    ax = axes[0][2]
    pts = {"x": (2, 5), "y": (1, 4), "z": (3, 4)}
    edges = [("x", "y"), ("x", "z")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    draw_subtree_triangle(ax, 0.4, 3.6, "T1", w=0.5, h=0.5)
    draw_subtree_triangle(ax, 1.6, 3.6, "T2", w=0.5, h=0.5)
    draw_edge(ax, 1, 4, 0.4, 3.6)
    draw_edge(ax, 1, 4, 1.6, 3.6)
    draw_subtree_triangle(ax, 2.4, 3.6, "T3", w=0.5, h=0.5)
    draw_subtree_triangle(ax, 3.6, 3.6, "T4", w=0.5, h=0.5)
    draw_edge(ax, 3, 4, 2.4, 3.6)
    draw_edge(ax, 3, 4, 3.6, 3.6)
    ax.set_xlim(0, 5)
    ax.set_ylim(1.5, 6)
    ax.set_title("LR - Step 2: Right rotate root", fontsize=10)
    ax.axis("off")

    # RL before
    ax = axes[1][0]
    pts = {"z": (1, 5), "y": (2.5, 4), "x": (1.5, 3)}
    bfs = {"z": -2, "y": 1, "x": 0}
    edges = [("z", "y"), ("y", "x")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if abs(bfs[k]) > 1 else "#FFD27F"
        draw_node(ax, x, y, k, fc=color)
    draw_subtree_triangle(ax, 0.3, 4.6, "T1", w=0.5, h=0.5)
    draw_edge(ax, 1, 5, 0.3, 4.6)
    draw_subtree_triangle(ax, 1.0, 2.6, "T2", w=0.5, h=0.5)
    draw_subtree_triangle(ax, 2.0, 2.6, "T3", w=0.5, h=0.5)
    draw_edge(ax, 1.5, 3, 1.0, 2.6)
    draw_edge(ax, 1.5, 3, 2.0, 2.6)
    draw_subtree_triangle(ax, 3.4, 3.6, "T4", w=0.5, h=0.5)
    draw_edge(ax, 2.5, 4, 3.4, 3.6)
    ax.set_xlim(0, 5)
    ax.set_ylim(1.5, 6)
    ax.set_title("RL - Step 0", fontsize=10)
    ax.axis("off")

    # RL after first (right) rotation
    ax = axes[1][1]
    pts = {"z": (1, 5), "x": (2.5, 4), "y": (3, 3)}
    edges = [("z", "x"), ("x", "y")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    bfs = {"z": -2, "x": -1, "y": 0}
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if abs(bfs[k]) > 1 else "#FFD27F"
        draw_node(ax, x, y, k, fc=color)
    draw_subtree_triangle(ax, 0.3, 4.6, "T1", w=0.5, h=0.5)
    draw_edge(ax, 1, 5, 0.3, 4.6)
    draw_subtree_triangle(ax, 1.9, 3.6, "T2", w=0.5, h=0.5)
    draw_edge(ax, 2.5, 4, 1.9, 3.6)
    draw_subtree_triangle(ax, 2.5, 2.6, "T3", w=0.5, h=0.5)
    draw_subtree_triangle(ax, 3.5, 2.6, "T4", w=0.5, h=0.5)
    draw_edge(ax, 3, 3, 2.5, 2.6)
    draw_edge(ax, 3, 3, 3.5, 2.6)
    ax.set_xlim(0, 5)
    ax.set_ylim(1.5, 6)
    ax.set_title("RL - Step 1: Right rotate child", fontsize=10)
    ax.axis("off")

    # RL after second (left) rotation
    ax = axes[1][2]
    pts = {"x": (2, 5), "z": (1, 4), "y": (3, 4)}
    edges = [("x", "z"), ("x", "y")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    draw_subtree_triangle(ax, 0.4, 3.6, "T1", w=0.5, h=0.5)
    draw_subtree_triangle(ax, 1.6, 3.6, "T2", w=0.5, h=0.5)
    draw_edge(ax, 1, 4, 0.4, 3.6)
    draw_edge(ax, 1, 4, 1.6, 3.6)
    draw_subtree_triangle(ax, 2.4, 3.6, "T3", w=0.5, h=0.5)
    draw_subtree_triangle(ax, 3.6, 3.6, "T4", w=0.5, h=0.5)
    draw_edge(ax, 3, 4, 2.4, 3.6)
    draw_edge(ax, 3, 4, 3.6, 3.6)
    ax.set_xlim(0, 5)
    ax.set_ylim(1.5, 6)
    ax.set_title("RL - Step 2: Left rotate root", fontsize=10)
    ax.axis("off")

    fig.suptitle("Figure 4.2: Double Rotations - LR and RL Cases (Two Single Rotations Each)",
                 fontsize=12, y=1.0)
    plt.tight_layout()
    save("fig8_lr_rl_rotations.png")


# ----------------------------------------------------------------------
# Figure 9: Insertion flowchart
# ----------------------------------------------------------------------
def fig9_insertion_flowchart():
    fig, ax = plt.subplots(figsize=(8, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)
    ax.axis("off")

    def box(x, y, w, h, text, color="#FFE08A", shape="rect"):
        if shape == "rect":
            patch = mpatches.FancyBboxPatch((x - w/2, y - h/2), w, h,
                                            boxstyle="round,pad=0.1",
                                            linewidth=1.5, edgecolor="black",
                                            facecolor=color)
        elif shape == "diamond":
            from matplotlib.patches import Polygon
            patch = Polygon([[x, y + h/2], [x + w/2, y],
                             [x, y - h/2], [x - w/2, y]],
                            closed=True, linewidth=1.5,
                            edgecolor="black", facecolor=color)
        elif shape == "ellipse":
            patch = mpatches.Ellipse((x, y), w, h, linewidth=1.5,
                                     edgecolor="black", facecolor=color)
        ax.add_patch(patch)
        ax.text(x, y, text, ha="center", va="center", fontsize=9, wrap=True)

    def arrow(x1, y1, x2, y2, label=""):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", lw=1.5, color="black"))
        if label:
            ax.text((x1 + x2)/2 + 0.3, (y1 + y2)/2, label, fontsize=9,
                    fontweight="bold", color="#1f77b4")

    box(5, 13.2, 3, 0.8, "START Insert(key)", color="#90EE90", shape="ellipse")
    arrow(5, 12.8, 5, 12.2)
    box(5, 11.7, 5.5, 1.0, "Perform standard BST\ninsertion of new node")
    arrow(5, 11.2, 5, 10.6)
    box(5, 10.0, 5.5, 1.0, "Walk back up to root,\nupdate height of each ancestor")
    arrow(5, 9.5, 5, 8.9)
    box(5, 8.3, 5.5, 1.0, "Compute Balance Factor\nBF = h(left) - h(right)")
    arrow(5, 7.8, 5, 7.2)
    box(5, 6.5, 4.5, 1.2, "Is |BF| <= 1?", color="#FFD27F", shape="diamond")

    arrow(7.3, 6.5, 9, 6.5, "Yes")
    box(9, 5.0, 1.8, 1.2, "Continue\nupward", color="#A8E6A1")
    arrow(9, 4.4, 9, 3.0)
    box(9, 2.5, 2, 1, "Done", color="#90EE90", shape="ellipse")

    arrow(5, 5.9, 5, 5.0, "No")
    box(5, 4.4, 5.5, 1.0, "Identify case:\nLL / RR / LR / RL")
    arrow(5, 3.9, 5, 3.0)
    box(5, 2.4, 5.5, 1.0, "Apply corresponding\nrotation(s)")
    arrow(5, 1.9, 5, 1.0)
    box(5, 0.6, 3, 0.8, "END", color="#90EE90", shape="ellipse")

    ax.set_title("Figure 5.1: Flowchart of AVL Insertion Algorithm",
                 fontsize=12, pad=10)
    save("fig9_insertion_flowchart.png")


# ----------------------------------------------------------------------
# Figure 10: Step-by-step insertion example
# ----------------------------------------------------------------------
def fig10_insertion_example():
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))

    # Step 1: insert 10
    ax = axes[0][0]
    draw_node(ax, 2, 4, "10", fc="#A8E6A1")
    ax.text(2, 3.4, "BF=0", fontsize=9, ha="center", color="#1f77b4")
    ax.set_xlim(0, 4)
    ax.set_ylim(2, 5)
    ax.set_title("Step 1: Insert 10", fontsize=10)
    ax.axis("off")

    # Step 2: insert 20
    ax = axes[0][1]
    pts = {"10": (2, 4), "20": (3, 3)}
    draw_edge(ax, 2, 4, 3, 3)
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    ax.text(2.4, 4.0, "BF=-1", fontsize=9, color="#1f77b4")
    ax.text(3.4, 3.0, "BF=0", fontsize=9, color="#1f77b4")
    ax.set_xlim(0, 5)
    ax.set_ylim(2, 5)
    ax.set_title("Step 2: Insert 20 (still balanced)", fontsize=10)
    ax.axis("off")

    # Step 3: insert 30 - imbalance at 10, RR rotation
    ax = axes[1][0]
    pts = {"20": (2.5, 4), "10": (1.5, 3), "30": (3.5, 3)}
    edges = [("20", "10"), ("20", "30")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    ax.text(2.9, 4, "BF=0", fontsize=9, color="#1f77b4")
    ax.set_xlim(0, 5)
    ax.set_ylim(2, 5)
    ax.set_title("Step 3: Insert 30 -> RR imbalance -> Left rotate -> Balanced",
                 fontsize=10)
    ax.axis("off")

    # Step 4: After inserting 40, 50 -> more rotations
    ax = axes[1][1]
    pts = {"30": (2.5, 4.5), "20": (1.5, 3.5), "40": (3.5, 3.5),
           "10": (1, 2.5), "50": (4, 2.5)}
    edges = [("30", "20"), ("30", "40"), ("20", "10"), ("40", "50")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    ax.text(2.9, 4.5, "BF=0", fontsize=9, color="#1f77b4")
    ax.set_xlim(0, 5)
    ax.set_ylim(1.5, 5.5)
    ax.set_title("Step 4: After inserting 40, 50 -> Final Balanced AVL Tree",
                 fontsize=10)
    ax.axis("off")

    fig.suptitle("Figure 5.2: Step-by-Step AVL Insertion of 10, 20, 30, 40, 50",
                 fontsize=12, y=1.0)
    plt.tight_layout()
    save("fig10_insertion_example.png")


# ----------------------------------------------------------------------
# Figure 11: Deletion cases
# ----------------------------------------------------------------------
def fig11_deletion_cases():
    fig, axes = plt.subplots(1, 3, figsize=(13, 5))

    # Case 1: Delete leaf
    ax = axes[0]
    pts = {"30": (2.5, 5), "20": (1.5, 4), "40": (3.5, 4),
           "10": (1, 3), "25": (2, 3)}
    edges = [("30", "20"), ("30", "40"), ("20", "10"), ("20", "25")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if k == "10" else "#A8E6A1"
        draw_node(ax, x, y, k, fc=color)
    ax.text(1, 2.4, "DELETE", fontsize=9, ha="center", color="red",
            fontweight="bold")
    ax.set_xlim(0, 5)
    ax.set_ylim(2, 6)
    ax.set_title("Case 1: Leaf node\n(simply remove)", fontsize=11)
    ax.axis("off")

    # Case 2: Delete node with one child
    ax = axes[1]
    pts = {"30": (2.5, 5), "20": (1.5, 4), "40": (3.5, 4),
           "10": (1, 3), "5": (0.5, 2)}
    edges = [("30", "20"), ("30", "40"), ("20", "10"), ("10", "5")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if k == "10" else "#A8E6A1"
        draw_node(ax, x, y, k, fc=color)
    ax.text(1, 2.4, "DELETE", fontsize=9, ha="center", color="red",
            fontweight="bold")
    ax.text(0.5, 1.4, "(replace with child 5)", fontsize=9, ha="center")
    ax.set_xlim(0, 5)
    ax.set_ylim(1, 6)
    ax.set_title("Case 2: Node with one child\n(replace with child)", fontsize=11)
    ax.axis("off")

    # Case 3: Delete node with two children
    ax = axes[2]
    pts = {"30": (2.5, 5), "20": (1.5, 4), "40": (3.5, 4),
           "10": (1, 3), "25": (2, 3), "35": (3, 3), "50": (4, 3)}
    edges = [("30", "20"), ("30", "40"), ("20", "10"),
             ("20", "25"), ("40", "35"), ("40", "50")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if k == "20" else "#A8E6A1"
        if k == "25":
            color = "#FFD27F"
        draw_node(ax, x, y, k, fc=color)
    ax.text(1.5, 4.6, "DELETE", fontsize=9, ha="center", color="red",
            fontweight="bold")
    ax.text(2, 2.4, "in-order successor", fontsize=9, ha="center",
            color="#b35900")
    ax.set_xlim(0, 5)
    ax.set_ylim(2, 6)
    ax.set_title("Case 3: Node with two children\n(replace with in-order successor)",
                 fontsize=11)
    ax.axis("off")

    fig.suptitle("Figure 6.1: Three Cases of AVL Deletion",
                 fontsize=12, y=1.02)
    plt.tight_layout()
    save("fig11_deletion_cases.png")


# ----------------------------------------------------------------------
# Figure 12: Step-by-step deletion example
# ----------------------------------------------------------------------
def fig12_deletion_example():
    fig, axes = plt.subplots(1, 3, figsize=(13, 5))

    # Initial
    ax = axes[0]
    pts = {"30": (2.5, 5), "20": (1.5, 4), "40": (3.5, 4),
           "10": (1, 3), "25": (2, 3), "50": (4, 3)}
    edges = [("30", "20"), ("30", "40"), ("20", "10"),
             ("20", "25"), ("40", "50")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if k == "40" else "#A8E6A1"
        draw_node(ax, x, y, k, fc=color)
    ax.text(3.5, 4.6, "delete 40", fontsize=9, ha="center", color="red",
            fontweight="bold")
    ax.set_xlim(0, 5)
    ax.set_ylim(2, 6)
    ax.set_title("Step 1: Initial tree, delete 40", fontsize=10)
    ax.axis("off")

    # Step 2: replace and check imbalance
    ax = axes[1]
    pts = {"30": (2.5, 5), "20": (1.5, 4), "50": (3.5, 4),
           "10": (1, 3), "25": (2, 3)}
    edges = [("30", "20"), ("30", "50"), ("20", "10"), ("20", "25")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFB6B6" if k == "30" else "#A8E6A1"
        draw_node(ax, x, y, k, fc=color)
    ax.text(2.9, 4.6, "BF=2 (LL)", fontsize=9, color="red", fontweight="bold")
    ax.set_xlim(0, 5)
    ax.set_ylim(2, 6)
    ax.set_title("Step 2: Replace by 50.\nNode 30 becomes unbalanced (BF=2)",
                 fontsize=10)
    ax.axis("off")

    # Step 3: After right rotation
    ax = axes[2]
    pts = {"20": (2.5, 5), "10": (1.5, 4), "30": (3.5, 4),
           "25": (3.0, 3), "50": (4.0, 3)}
    edges = [("20", "10"), ("20", "30"), ("30", "25"), ("30", "50")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    ax.text(2.9, 4.6, "Balanced", fontsize=9, color="green", fontweight="bold")
    ax.set_xlim(0, 5)
    ax.set_ylim(2, 6)
    ax.set_title("Step 3: Right rotation at 30\nBalance restored",
                 fontsize=10)
    ax.axis("off")

    fig.suptitle("Figure 6.2: Step-by-Step AVL Deletion Example",
                 fontsize=12, y=1.02)
    plt.tight_layout()
    save("fig12_deletion_example.png")


# ----------------------------------------------------------------------
# Figure 13: Fibonacci tree (minimum-node AVL of given height)
# ----------------------------------------------------------------------
def fig13_fibonacci_tree():
    fig, axes = plt.subplots(1, 4, figsize=(13, 4))

    # T0 (h=0) - empty represented as small dot
    ax = axes[0]
    ax.text(2, 3, "(empty)", fontsize=11, ha="center", style="italic")
    ax.set_xlim(0, 4)
    ax.set_ylim(2, 4.5)
    ax.set_title("T_0\nN(0) = 0", fontsize=11)
    ax.axis("off")

    # T1 (h=1) - one node
    ax = axes[1]
    draw_node(ax, 2, 3, "1", fc="#A8E6A1")
    ax.set_xlim(0, 4)
    ax.set_ylim(2, 4.5)
    ax.set_title("T_1\nN(1) = 1", fontsize=11)
    ax.axis("off")

    # T2 (h=2) - 2 nodes
    ax = axes[2]
    draw_node(ax, 2, 3.5, "1", fc="#A8E6A1")
    draw_node(ax, 1.5, 2.5, "2", fc="#A8E6A1")
    draw_edge(ax, 2, 3.5, 1.5, 2.5)
    ax.set_xlim(0, 4)
    ax.set_ylim(2, 4.5)
    ax.set_title("T_2\nN(2) = 2", fontsize=11)
    ax.axis("off")

    # T3 (h=3) - 4 nodes
    ax = axes[3]
    draw_node(ax, 2, 4, "1", fc="#A8E6A1")
    draw_node(ax, 1.5, 3, "2", fc="#A8E6A1")
    draw_node(ax, 2.5, 3, "3", fc="#A8E6A1")
    draw_node(ax, 1, 2, "4", fc="#A8E6A1")
    draw_edge(ax, 2, 4, 1.5, 3)
    draw_edge(ax, 2, 4, 2.5, 3)
    draw_edge(ax, 1.5, 3, 1, 2)
    ax.set_xlim(0, 4)
    ax.set_ylim(1.5, 4.5)
    ax.set_title("T_3\nN(3) = 4", fontsize=11)
    ax.axis("off")

    fig.suptitle("Figure 7.1: Fibonacci Trees - Minimum-Node AVL Trees of height h.\n"
                 "Recurrence: N(h) = N(h-1) + N(h-2) + 1",
                 fontsize=12, y=1.05)
    plt.tight_layout()
    save("fig13_fibonacci_tree.png")


# ----------------------------------------------------------------------
# Graph 1: Height vs N comparison (BST worst case vs AVL)
# ----------------------------------------------------------------------
def graph1_height_vs_n():
    fig, ax = plt.subplots(figsize=(8, 5))
    n = np.arange(1, 1001)
    bst_worst = n
    avl_height = 1.44 * np.log2(n + 1)
    perfect = np.log2(n + 1)

    ax.plot(n, bst_worst, label="BST worst-case (skewed)", color="#d62728", lw=2)
    ax.plot(n, avl_height, label="AVL upper bound (1.44 log2(n+1))",
            color="#1f77b4", lw=2)
    ax.plot(n, perfect, label="Perfectly balanced (log2(n+1))",
            color="#2ca02c", lw=2, linestyle="--")
    ax.set_yscale("log")
    ax.set_xscale("log")
    ax.set_xlabel("Number of nodes n")
    ax.set_ylabel("Tree height h")
    ax.set_title("Figure 7.2: Tree Height vs. Number of Nodes\n"
                 "AVL guarantees logarithmic height even in the worst case",
                 fontsize=12)
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(loc="upper left", fontsize=10)
    plt.tight_layout()
    save("graph1_height_vs_n.png")


# ----------------------------------------------------------------------
# Figure 14: Cost over time concept (amortized)
# ----------------------------------------------------------------------
def fig14_cost_over_time():
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    # Worst-case per operation
    ops = np.arange(1, 21)
    worst = np.array([1, 1, 1, 4, 1, 1, 1, 8, 1, 1, 1, 1, 1, 1, 1, 16,
                      1, 1, 1, 1])
    ax = axes[0]
    ax.bar(ops, worst, color="#d62728", edgecolor="black")
    ax.set_xlabel("Operation index i")
    ax.set_ylabel("Actual cost c_i")
    ax.set_title("(a) Actual cost per operation\n(spikes are expensive)",
                 fontsize=11)
    ax.set_xticks(ops)
    ax.grid(axis="y", alpha=0.3)

    # Amortized
    cumulative = np.cumsum(worst)
    avg = cumulative / ops
    ax = axes[1]
    ax.plot(ops, avg, "o-", color="#1f77b4", lw=2, markersize=7)
    ax.axhline(2.5, color="green", linestyle="--", alpha=0.7,
               label="Amortized bound = O(1)")
    ax.set_xlabel("Operation index i")
    ax.set_ylabel("Average cost per op")
    ax.set_title("(b) Amortized (average) cost\nbounded even with spikes",
                 fontsize=11)
    ax.set_xticks(ops)
    ax.legend()
    ax.grid(alpha=0.3)

    fig.suptitle("Figure 8.1: The Idea of Amortized Analysis",
                 fontsize=12, y=1.02)
    plt.tight_layout()
    save("fig14_cost_over_time.png")


# ----------------------------------------------------------------------
# Graph 2: Aggregate method visualization
# ----------------------------------------------------------------------
def graph2_aggregate_method():
    fig, ax = plt.subplots(figsize=(9, 5))
    n = 32
    ops = np.arange(1, n + 1)
    actual = []
    for i in ops:
        if (i & (i - 1)) == 0:  # power of 2
            actual.append(i)
        else:
            actual.append(1)
    actual = np.array(actual)
    cumulative = np.cumsum(actual)
    avg = cumulative / ops

    ax.bar(ops, actual, color="#FFB6B6", edgecolor="black",
           label="Actual cost c_i")
    ax.plot(ops, avg, "o-", color="#1f77b4", lw=2, markersize=6,
            label="Amortized cost (avg)")
    ax.axhline(3, color="green", linestyle="--", lw=2,
               label="Amortized bound = 3")
    ax.set_xlabel("Operation index n")
    ax.set_ylabel("Cost")
    ax.set_title("Figure 8.2: Aggregate Method on a Dynamic Table\n"
                 "Total cost over n operations = O(n), Amortized = O(1)",
                 fontsize=12)
    ax.legend(loc="upper left")
    ax.grid(alpha=0.3)
    plt.tight_layout()
    save("graph2_aggregate_method.png")


# ----------------------------------------------------------------------
# Figure 15: Accounting method (coins/credits)
# ----------------------------------------------------------------------
def fig15_accounting_method():
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")

    # Stack of operations as coins
    for i, x in enumerate([1, 2, 3, 4, 5, 6, 7, 8]):
        n_coins = 3
        for j in range(n_coins):
            circ = Circle((x, 1 + j * 0.4), 0.18,
                          facecolor="#FFD700", edgecolor="black", linewidth=1)
            ax.add_patch(circ)
            ax.text(x, 1 + j * 0.4, "$", ha="center", va="center",
                    fontsize=8, fontweight="bold")
        ax.text(x, 0.4, f"Op {i+1}", ha="center", fontsize=9,
                fontweight="bold")

    # Description boxes
    box1 = mpatches.FancyBboxPatch((0.5, 4), 4, 1.2,
                                   boxstyle="round,pad=0.1",
                                   linewidth=1.5, edgecolor="black",
                                   facecolor="#A0E8B0")
    ax.add_patch(box1)
    ax.text(2.5, 4.6, "Each cheap op pays $3:\n$1 for itself,\n$2 saved as credit",
            ha="center", va="center", fontsize=10)

    box2 = mpatches.FancyBboxPatch((5.5, 4), 4, 1.2,
                                   boxstyle="round,pad=0.1",
                                   linewidth=1.5, edgecolor="black",
                                   facecolor="#FFB6B6")
    ax.add_patch(box2)
    ax.text(7.5, 4.6, "Expensive op uses\nstored credit to pay\nits real cost",
            ha="center", va="center", fontsize=10)

    # Arrow
    ax.annotate("", xy=(7, 2.5), xytext=(3, 2.5),
                arrowprops=dict(arrowstyle="-|>", lw=2, color="#1f77b4"))
    ax.text(5, 2.7, "credits transferred", fontsize=10,
            ha="center", color="#1f77b4", fontweight="bold")

    ax.set_title("Figure 9.1: The Accounting Method\n"
                 "(Cheap operations 'pre-pay' for expensive ones)",
                 fontsize=12)
    save("fig15_accounting_method.png")


# ----------------------------------------------------------------------
# Graph 3: Potential function illustration
# ----------------------------------------------------------------------
def graph3_potential_function():
    fig, ax = plt.subplots(figsize=(9, 5))
    n = 30
    ops = np.arange(0, n + 1)
    # Simulate dynamic table: potential = 2*size - capacity
    size = np.array([0])
    capacity = np.array([1])
    potential = [0]
    actual = [0]
    amortized = [0]

    cur_size = 0
    cur_cap = 1
    for i in range(1, n + 1):
        if cur_size == cur_cap:
            cost = cur_size + 1  # rebuild
            cur_cap *= 2
        else:
            cost = 1
        cur_size += 1
        phi = 2 * cur_size - cur_cap
        actual.append(cost)
        potential.append(phi)
        amortized.append(cost + phi - potential[-2])

    actual = np.array(actual[1:])
    potential = np.array(potential[1:])
    amortized = np.array(amortized[1:])
    ops = ops[1:]

    ax.plot(ops, potential, "o-", color="#2ca02c", lw=2,
            label="Potential Φ(D_i)")
    ax.bar(ops - 0.2, actual, width=0.4, color="#FFB6B6",
           edgecolor="black", label="Actual cost c_i")
    ax.bar(ops + 0.2, amortized, width=0.4, color="#A0D8EF",
           edgecolor="black", label="Amortized cost ĉ_i")
    ax.set_xlabel("Operation index i")
    ax.set_ylabel("Cost / Potential")
    ax.set_title("Figure 9.2: Potential Method on Dynamic Table\n"
                 "Amortized cost is bounded (3) while actual cost spikes",
                 fontsize=12)
    ax.legend(loc="upper left")
    ax.grid(alpha=0.3)
    plt.tight_layout()
    save("graph3_potential_function.png")


# ----------------------------------------------------------------------
# Figure 16: AVL operations cost
# ----------------------------------------------------------------------
def fig16_avl_op_cost():
    fig, ax = plt.subplots(figsize=(9, 5))
    ops = ["Search", "Insert", "Delete", "Min", "Max",
           "Successor", "Predecessor", "Range\nQuery"]
    avl_costs = [1, 1, 1, 1, 1, 1, 1, 2]  # all log n + small const
    bst_costs_avg = [1, 1, 1, 1, 1, 1, 1, 2]
    bst_costs_worst = [3, 3, 3, 3, 3, 3, 3, 4]

    x = np.arange(len(ops))
    width = 0.27

    ax.bar(x - width, avl_costs, width, label="AVL: O(log n)",
           color="#2ca02c", edgecolor="black")
    ax.bar(x, bst_costs_avg, width, label="BST average: O(log n)",
           color="#1f77b4", edgecolor="black")
    ax.bar(x + width, bst_costs_worst, width, label="BST worst: O(n)",
           color="#d62728", edgecolor="black")
    ax.set_xticks(x)
    ax.set_xticklabels(ops, fontsize=9)
    ax.set_ylabel("Relative Cost (units)")
    ax.set_title("Figure 10.1: Cost of AVL Operations vs. BST\n"
                 "AVL guarantees O(log n) for every operation",
                 fontsize=12)
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    save("fig16_avl_op_cost.png")


# ----------------------------------------------------------------------
# Figure 17: Real-world applications diagram
# ----------------------------------------------------------------------
def fig17_applications():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")

    # Center node
    circ = Circle((5, 3.5), 0.9, facecolor="#FFD27F",
                  edgecolor="black", linewidth=2)
    ax.add_patch(circ)
    ax.text(5, 3.5, "AVL\nTrees", ha="center", va="center",
            fontsize=13, fontweight="bold")

    apps = [
        ("Database\nIndexes", 1, 6, "#A0D8EF"),
        ("Memory\nManagement\n(Linux)", 9, 6, "#A0D8EF"),
        ("Compiler\nSymbol\nTables", 1, 3.5, "#A8E6A1"),
        ("Geographic\nInformation\nSystems", 9, 3.5, "#A8E6A1"),
        ("Network\nRouters", 1, 1, "#FFB6B6"),
        ("Game\nAI\n(K-D trees)", 9, 1, "#FFB6B6"),
        ("Real-time\nSpell\nCheckers", 5, 6.5, "#E0BBE4"),
        ("Mathematical\nSets and\nDictionaries", 5, 0.5, "#E0BBE4"),
    ]
    for text, x, y, color in apps:
        circ = Circle((x, y), 0.65, facecolor=color,
                      edgecolor="black", linewidth=1.5)
        ax.add_patch(circ)
        ax.text(x, y, text, ha="center", va="center",
                fontsize=9, fontweight="bold")
        # Connecting line
        ax.plot([x, 5], [y, 3.5], color="#666666", lw=1.2,
                linestyle="--", zorder=1)

    ax.set_title("Figure 11.1: Real-World Applications of AVL Trees",
                 fontsize=12, pad=10)
    save("fig17_applications.png")


# ----------------------------------------------------------------------
# Figure 18: Solved problem worked tree
# ----------------------------------------------------------------------
def fig18_solved_problem():
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))

    # before insert
    ax = axes[0]
    pts = {"50": (3, 5), "30": (2, 4), "70": (4, 4),
           "20": (1.5, 3), "40": (2.5, 3), "60": (3.5, 3), "80": (4.5, 3)}
    edges = [("50", "30"), ("50", "70"), ("30", "20"),
             ("30", "40"), ("70", "60"), ("70", "80")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        draw_node(ax, x, y, k, fc="#A8E6A1")
    ax.set_xlim(0, 6)
    ax.set_ylim(2, 6)
    ax.set_title("Initial AVL Tree (insert 25 next)", fontsize=11)
    ax.axis("off")

    # after insert
    ax = axes[1]
    pts = {"50": (3, 5), "30": (2, 4), "70": (4, 4),
           "20": (1.5, 3), "40": (2.5, 3), "60": (3.5, 3), "80": (4.5, 3),
           "25": (1.7, 2)}
    edges = [("50", "30"), ("50", "70"), ("30", "20"),
             ("30", "40"), ("70", "60"), ("70", "80"), ("20", "25")]
    for u, v in edges:
        draw_edge(ax, pts[u][0], pts[u][1], pts[v][0], pts[v][1])
    for k, (x, y) in pts.items():
        color = "#FFD700" if k == "25" else "#A8E6A1"
        draw_node(ax, x, y, k, fc=color)
    ax.set_xlim(0, 6)
    ax.set_ylim(1, 6)
    ax.set_title("After inserting 25\n(BST insertion - tree still balanced)",
                 fontsize=11)
    ax.axis("off")

    fig.suptitle("Figure 12.1: Worked Problem - Insert 25 into a 7-node AVL Tree",
                 fontsize=12, y=1.0)
    plt.tight_layout()
    save("fig18_solved_problem.png")


# ----------------------------------------------------------------------
# Graph 4: Performance comparison bar chart for conclusion
# ----------------------------------------------------------------------
def graph4_performance_comparison():
    fig, ax = plt.subplots(figsize=(9, 5))
    structures = ["Array\n(unsorted)", "Array\n(sorted)",
                  "Linked\nList", "BST\n(balanced)", "BST\n(worst)",
                  "AVL\nTree", "Hash\nTable"]
    search = [100, 7, 100, 7, 100, 7, 1]
    insert = [1, 50, 1, 7, 100, 7, 1]
    delete = [50, 50, 50, 7, 100, 7, 1]

    x = np.arange(len(structures))
    width = 0.27

    ax.bar(x - width, search, width, label="Search",
           color="#1f77b4", edgecolor="black")
    ax.bar(x, insert, width, label="Insert",
           color="#2ca02c", edgecolor="black")
    ax.bar(x + width, delete, width, label="Delete",
           color="#d62728", edgecolor="black")
    ax.set_xticks(x)
    ax.set_xticklabels(structures, fontsize=9)
    ax.set_ylabel("Relative Cost (units, n=128)")
    ax.set_title("Figure 13.1: Comparing Data Structures\n"
                 "AVL provides reliable O(log n) for all major operations",
                 fontsize=12)
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    save("graph4_performance_comparison.png")


if __name__ == "__main__":
    fig1_bst_vs_avl_growth()
    fig2_skewed_vs_balanced()
    fig3_tree_terminology()
    fig4_bst_example()
    fig5_avl_with_bf()
    fig6_balance_factor_calc()
    fig7_ll_rr_rotations()
    fig8_lr_rl_rotations()
    fig9_insertion_flowchart()
    fig10_insertion_example()
    fig11_deletion_cases()
    fig12_deletion_example()
    fig13_fibonacci_tree()
    graph1_height_vs_n()
    fig14_cost_over_time()
    graph2_aggregate_method()
    fig15_accounting_method()
    graph3_potential_function()
    fig16_avl_op_cost()
    fig17_applications()
    fig18_solved_problem()
    graph4_performance_comparison()
    print("\nAll AVL images generated successfully.")
