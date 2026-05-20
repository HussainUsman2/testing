"""
Generate all network flow diagrams and graph images for the assignment.
Outputs go into /projects/sandbox/testing/images/
"""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx
import numpy as np

OUT = "/projects/sandbox/testing/images"
os.makedirs(OUT, exist_ok=True)

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.size"] = 11


def save(name):
    path = os.path.join(OUT, name)
    plt.savefig(path, dpi=170, bbox_inches="tight", facecolor="white")
    plt.close()
    print(f"Saved {path}")


# ----------------------------------------------------------------------
# Image 1: A simple flow network (capacities only) - Source s, Sink t
# ----------------------------------------------------------------------
def img1_basic_flow_network():
    fig, ax = plt.subplots(figsize=(8, 5))
    G = nx.DiGraph()
    edges = [
        ("s", "a", 10), ("s", "b", 8),
        ("a", "b", 2),  ("a", "c", 5),
        ("b", "c", 7),  ("b", "d", 10),
        ("c", "t", 10), ("d", "t", 7),
        ("c", "d", 4),
    ]
    for u, v, c in edges:
        G.add_edge(u, v, capacity=c)

    pos = {"s": (0, 1), "a": (1.5, 2), "b": (1.5, 0),
           "c": (3, 2), "d": (3, 0), "t": (4.5, 1)}

    nx.draw_networkx_nodes(G, pos, node_size=1400,
                           node_color="#FFD27F", edgecolors="black", linewidths=1.5)
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")
    nx.draw_networkx_edges(G, pos, arrowstyle="-|>", arrowsize=22,
                           width=1.6, edge_color="#333333",
                           connectionstyle="arc3,rad=0.06")
    edge_labels = {(u, v): f"{c}" for u, v, c in edges}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels,
                                 font_size=11, label_pos=0.5,
                                 bbox=dict(boxstyle="round,pad=0.2",
                                           fc="white", ec="none", alpha=0.9))
    ax.set_title("Figure 1.1: A Flow Network with Source s and Sink t\n(Edge labels denote capacities)",
                 fontsize=12, pad=14)
    ax.axis("off")
    save("fig1_basic_network.png")


# ----------------------------------------------------------------------
# Image 2: Flow Network with flow/capacity labels (showing a feasible flow)
# ----------------------------------------------------------------------
def img2_feasible_flow():
    fig, ax = plt.subplots(figsize=(8, 5))
    G = nx.DiGraph()
    # edges (u,v,flow,capacity)
    edges = [
        ("s", "a", 8, 10), ("s", "b", 7, 8),
        ("a", "b", 0, 2),  ("a", "c", 5, 5),
        ("b", "c", 3, 7),  ("b", "d", 4, 10),
        ("c", "t", 8, 10), ("d", "t", 4, 7),
        ("c", "d", 0, 4),
    ]
    for u, v, f, c in edges:
        G.add_edge(u, v, label=f"{f}/{c}")

    pos = {"s": (0, 1), "a": (1.5, 2), "b": (1.5, 0),
           "c": (3, 2), "d": (3, 0), "t": (4.5, 1)}

    nx.draw_networkx_nodes(G, pos, node_size=1400,
                           node_color="#A8E6A1", edgecolors="black", linewidths=1.5)
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")
    nx.draw_networkx_edges(G, pos, arrowstyle="-|>", arrowsize=22,
                           width=1.6, edge_color="#333333",
                           connectionstyle="arc3,rad=0.06")
    edge_labels = {(u, v): G[u][v]["label"] for u, v in G.edges()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels,
                                 font_size=10, label_pos=0.5,
                                 bbox=dict(boxstyle="round,pad=0.2",
                                           fc="white", ec="none", alpha=0.9))
    ax.set_title("Figure 2.1: A Feasible Flow (labels: flow / capacity)\nValue of flow |f| = 12",
                 fontsize=12, pad=14)
    ax.axis("off")
    save("fig2_feasible_flow.png")


# ----------------------------------------------------------------------
# Image 3: Residual Graph
# ----------------------------------------------------------------------
def img3_residual_graph():
    fig, ax = plt.subplots(figsize=(8, 5))
    G = nx.DiGraph()
    # forward and reverse residual edges based on the flow above
    residual_edges = [
        # forward residuals: cap - flow
        ("s", "a", 2, "fwd"), ("s", "b", 1, "fwd"),
        ("a", "b", 2, "fwd"), ("b", "c", 4, "fwd"),
        ("b", "d", 6, "fwd"), ("c", "t", 2, "fwd"),
        ("d", "t", 3, "fwd"), ("c", "d", 4, "fwd"),
        # reverse residuals: equal to current flow
        ("a", "s", 8, "rev"), ("b", "s", 7, "rev"),
        ("c", "a", 5, "rev"), ("c", "b", 3, "rev"),
        ("d", "b", 4, "rev"), ("t", "c", 8, "rev"),
        ("t", "d", 4, "rev"),
    ]

    pos = {"s": (0, 1), "a": (1.5, 2), "b": (1.5, 0),
           "c": (3, 2), "d": (3, 0), "t": (4.5, 1)}

    fwd = [(u, v) for u, v, c, t in residual_edges if t == "fwd"]
    rev = [(u, v) for u, v, c, t in residual_edges if t == "rev"]
    fwd_lab = {(u, v): str(c) for u, v, c, t in residual_edges if t == "fwd"}
    rev_lab = {(u, v): str(c) for u, v, c, t in residual_edges if t == "rev"}

    G.add_edges_from(fwd + rev)

    nx.draw_networkx_nodes(G, pos, node_size=1400,
                           node_color="#FFB6B6", edgecolors="black", linewidths=1.5)
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")

    nx.draw_networkx_edges(G, pos, edgelist=fwd, arrowstyle="-|>", arrowsize=20,
                           width=1.6, edge_color="#1f77b4",
                           connectionstyle="arc3,rad=0.12")
    nx.draw_networkx_edges(G, pos, edgelist=rev, arrowstyle="-|>", arrowsize=20,
                           width=1.4, edge_color="#d62728", style="dashed",
                           connectionstyle="arc3,rad=-0.12")

    nx.draw_networkx_edge_labels(G, pos, edge_labels=fwd_lab, font_size=9,
                                 font_color="#1f77b4", label_pos=0.4,
                                 bbox=dict(boxstyle="round,pad=0.15",
                                           fc="white", ec="none", alpha=0.9))
    nx.draw_networkx_edge_labels(G, pos, edge_labels=rev_lab, font_size=9,
                                 font_color="#d62728", label_pos=0.6,
                                 bbox=dict(boxstyle="round,pad=0.15",
                                           fc="white", ec="none", alpha=0.9))

    blue_patch = mpatches.Patch(color="#1f77b4", label="Forward residual edge (c−f)")
    red_patch = mpatches.Patch(color="#d62728", label="Reverse residual edge (f)")
    ax.legend(handles=[blue_patch, red_patch], loc="lower center", fontsize=9,
              bbox_to_anchor=(0.5, -0.08), ncol=2, frameon=False)
    ax.set_title("Figure 3.1: Residual Graph $G_f$ Corresponding to the Flow in Figure 2.1",
                 fontsize=12, pad=14)
    ax.axis("off")
    save("fig3_residual_graph.png")


# ----------------------------------------------------------------------
# Image 4: Augmenting path highlighted
# ----------------------------------------------------------------------
def img4_augmenting_path():
    fig, ax = plt.subplots(figsize=(8, 5))
    G = nx.DiGraph()
    edges = [
        ("s", "a", 10), ("s", "b", 8),
        ("a", "b", 2),  ("a", "c", 5),
        ("b", "c", 7),  ("b", "d", 10),
        ("c", "t", 10), ("d", "t", 7),
        ("c", "d", 4),
    ]
    for u, v, c in edges:
        G.add_edge(u, v, capacity=c)

    pos = {"s": (0, 1), "a": (1.5, 2), "b": (1.5, 0),
           "c": (3, 2), "d": (3, 0), "t": (4.5, 1)}

    path_edges = [("s", "a"), ("a", "c"), ("c", "t")]
    other_edges = [e for e in G.edges() if e not in path_edges]

    nx.draw_networkx_nodes(G, pos, node_size=1400,
                           node_color="#FFD27F", edgecolors="black", linewidths=1.5)
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")

    nx.draw_networkx_edges(G, pos, edgelist=other_edges, arrowstyle="-|>", arrowsize=20,
                           width=1.2, edge_color="#999999",
                           connectionstyle="arc3,rad=0.06")
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, arrowstyle="-|>", arrowsize=26,
                           width=3.2, edge_color="#d62728",
                           connectionstyle="arc3,rad=0.06")

    edge_labels = {(u, v): f"{c}" for u, v, c in edges}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10,
                                 bbox=dict(boxstyle="round,pad=0.2",
                                           fc="white", ec="none", alpha=0.9))
    ax.set_title("Figure 4.1: An Augmenting Path s → a → c → t (bottleneck = min(10,5,10) = 5)",
                 fontsize=12, pad=14)
    ax.axis("off")
    save("fig4_augmenting_path.png")


# ----------------------------------------------------------------------
# Image 5: Min-Cut illustrated on the network
# ----------------------------------------------------------------------
def img5_min_cut():
    fig, ax = plt.subplots(figsize=(8, 5.5))
    G = nx.DiGraph()
    edges = [
        ("s", "a", 10), ("s", "b", 8),
        ("a", "b", 2),  ("a", "c", 5),
        ("b", "c", 7),  ("b", "d", 10),
        ("c", "t", 10), ("d", "t", 7),
        ("c", "d", 4),
    ]
    for u, v, c in edges:
        G.add_edge(u, v, capacity=c)

    pos = {"s": (0, 1), "a": (1.5, 2), "b": (1.5, 0),
           "c": (3, 2), "d": (3, 0), "t": (4.5, 1)}

    S = {"s", "a", "b"}
    cut_edges = [(u, v) for u, v in G.edges() if u in S and v not in S]
    non_cut = [e for e in G.edges() if e not in cut_edges]

    # Shade S region
    rect = mpatches.FancyBboxPatch((-0.5, -0.7), 2.7, 3.4,
                                   boxstyle="round,pad=0.05",
                                   linewidth=1.5, linestyle="--",
                                   edgecolor="#1f77b4",
                                   facecolor="#cce5ff", alpha=0.35)
    ax.add_patch(rect)
    ax.text(-0.35, 2.5, "S = {s, a, b}", color="#1f77b4",
            fontsize=12, fontweight="bold")
    ax.text(3.6, 2.5, "T = {c, d, t}", color="#b03a2e",
            fontsize=12, fontweight="bold")

    nx.draw_networkx_nodes(G, pos, nodelist=list(S), node_size=1400,
                           node_color="#7FBFFF", edgecolors="black", linewidths=1.5)
    nx.draw_networkx_nodes(G, pos, nodelist=["c", "d", "t"], node_size=1400,
                           node_color="#FF9C8A", edgecolors="black", linewidths=1.5)
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")

    nx.draw_networkx_edges(G, pos, edgelist=non_cut, arrowstyle="-|>", arrowsize=20,
                           width=1.2, edge_color="#999999",
                           connectionstyle="arc3,rad=0.06")
    nx.draw_networkx_edges(G, pos, edgelist=cut_edges, arrowstyle="-|>", arrowsize=26,
                           width=3.0, edge_color="#d62728",
                           connectionstyle="arc3,rad=0.06")

    edge_labels = {(u, v): f"{c}" for u, v, c in edges}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10,
                                 bbox=dict(boxstyle="round,pad=0.2",
                                           fc="white", ec="none", alpha=0.9))

    ax.set_title("Figure 5.1: An s–t Cut (S, T)\nCapacity of cut = 5 + 7 + 10 = 22 (red edges)",
                 fontsize=12, pad=14)
    ax.set_xlim(-0.8, 5.3)
    ax.set_ylim(-0.8, 3.0)
    ax.axis("off")
    save("fig5_min_cut.png")


# ----------------------------------------------------------------------
# Image 6: Ford-Fulkerson algorithm flowchart
# ----------------------------------------------------------------------
def img6_ford_fulkerson_flowchart():
    fig, ax = plt.subplots(figsize=(7, 9))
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
        ax.text(x, y, text, ha="center", va="center", fontsize=10, wrap=True)

    def arrow(x1, y1, x2, y2, label=""):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", lw=1.5, color="black"))
        if label:
            ax.text((x1 + x2)/2 + 0.3, (y1 + y2)/2, label, fontsize=10,
                    fontweight="bold", color="#1f77b4")

    box(5, 13, 3.5, 1, "START", color="#90EE90", shape="ellipse")
    arrow(5, 12.5, 5, 12)
    box(5, 11.4, 5.5, 1.2, "Initialize flow f(u,v) = 0\nfor every edge (u,v) ∈ E")
    arrow(5, 10.8, 5, 10.2)
    box(5, 9.5, 5.5, 1.4, "Construct residual graph $G_f$\nand search for an augmenting\npath P from s to t")
    arrow(5, 8.7, 5, 8.0)
    box(5, 7.3, 4.5, 1.6, "Does an augmenting\npath P exist?", color="#FFD27F", shape="diamond")
    # NO branch
    arrow(7.3, 7.3, 9, 7.3, "No")
    box(9, 5, 2, 1.5, "Return f as\nMax Flow", color="#FFB6B6")
    arrow(9, 6.5, 9, 5.8)
    arrow(9, 4.2, 5, 1.5)
    box(5, 1, 3.5, 1, "END", color="#90EE90", shape="ellipse")
    # YES branch
    arrow(5, 6.5, 5, 5.8, "Yes")
    box(5, 5, 5.5, 1.4, "Compute bottleneck\n$c_f(P)$ = min residual\ncapacity along P")
    arrow(5, 4.3, 5, 3.6)
    box(5, 2.9, 5.5, 1.4, "Augment flow:\nf(u,v) += $c_f(P)$ on path,\nupdate residual graph")
    # loop back
    ax.annotate("", xy=(2.0, 9.5), xytext=(2.0, 2.9),
                arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#1f77b4",
                                connectionstyle="arc3,rad=-0.4"))
    ax.text(0.5, 6, "loop", fontsize=10, color="#1f77b4", fontweight="bold")
    arrow(2.2, 2.9, 2.2, 2.9)  # placeholder
    arrow(5, 2.2, 5, 1.5)

    ax.set_title("Figure 6.1: Flowchart of the Ford–Fulkerson Method", fontsize=12, pad=10)
    save("fig6_ford_fulkerson_flowchart.png")


# ----------------------------------------------------------------------
# Image 7: Bipartite matching as a max-flow problem
# ----------------------------------------------------------------------
def img7_bipartite_matching():
    fig, ax = plt.subplots(figsize=(8, 5.5))
    G = nx.DiGraph()

    left = ["L1", "L2", "L3", "L4"]
    right = ["R1", "R2", "R3", "R4"]
    matches = [("L1", "R1"), ("L1", "R2"),
               ("L2", "R1"), ("L2", "R3"),
               ("L3", "R2"), ("L3", "R4"),
               ("L4", "R3"), ("L4", "R4")]

    for l in left:
        G.add_edge("s", l, capacity=1)
    for u, v in matches:
        G.add_edge(u, v, capacity=1)
    for r in right:
        G.add_edge(r, t := "t", capacity=1)

    pos = {"s": (0, 1.5)}
    for i, l in enumerate(left):
        pos[l] = (2, 3 - i)
    for i, r in enumerate(right):
        pos[r] = (4, 3 - i)
    pos["t"] = (6, 1.5)

    nx.draw_networkx_nodes(G, pos, nodelist=["s", "t"], node_size=1400,
                           node_color="#FFD27F", edgecolors="black", linewidths=1.5)
    nx.draw_networkx_nodes(G, pos, nodelist=left, node_size=1300,
                           node_color="#A0D8EF", edgecolors="black", linewidths=1.4)
    nx.draw_networkx_nodes(G, pos, nodelist=right, node_size=1300,
                           node_color="#FFB6B6", edgecolors="black", linewidths=1.4)
    nx.draw_networkx_labels(G, pos, font_size=11, font_weight="bold")

    # all edges
    nx.draw_networkx_edges(G, pos, arrowstyle="-|>", arrowsize=15,
                           width=1.2, edge_color="#444444",
                           connectionstyle="arc3,rad=0.0")

    # highlight an example matching
    M = [("s", "L1"), ("L1", "R1"), ("R1", "t"),
         ("s", "L2"), ("L2", "R3"), ("R3", "t"),
         ("s", "L3"), ("L3", "R2"), ("R2", "t"),
         ("s", "L4"), ("L4", "R4"), ("R4", "t")]
    nx.draw_networkx_edges(G, pos, edgelist=M, arrowstyle="-|>", arrowsize=18,
                           width=2.5, edge_color="#2ca02c",
                           connectionstyle="arc3,rad=0.0")

    ax.text(2, 3.7, "Workers (L)", fontsize=11, fontweight="bold", color="#1f77b4", ha="center")
    ax.text(4, 3.7, "Jobs (R)", fontsize=11, fontweight="bold", color="#b03a2e", ha="center")

    ax.set_title("Figure 7.1: Bipartite Matching Modeled as a Max-Flow Problem\n(Green edges show a perfect matching of value 4)",
                 fontsize=12, pad=10)
    ax.axis("off")
    save("fig7_bipartite_matching.png")


# ----------------------------------------------------------------------
# Image 8: BFS layering for Edmonds–Karp
# ----------------------------------------------------------------------
def img8_edmonds_karp_bfs():
    fig, ax = plt.subplots(figsize=(8, 4.5))
    G = nx.DiGraph()

    layers = {0: ["s"], 1: ["a", "b"], 2: ["c", "d"], 3: ["t"]}
    edges = [("s", "a"), ("s", "b"),
             ("a", "c"), ("a", "d"),
             ("b", "c"), ("b", "d"),
             ("c", "t"), ("d", "t")]
    G.add_edges_from(edges)

    pos = {}
    for level, nodes in layers.items():
        for i, n in enumerate(nodes):
            pos[n] = (level * 2, 2 - i * (3.0 / max(1, len(nodes) - 1)) if len(nodes) > 1 else 1)

    pos = {"s": (0, 1), "a": (2, 2), "b": (2, 0),
           "c": (4, 2), "d": (4, 0), "t": (6, 1)}

    colors_by_level = {"s": "#FFD27F", "a": "#A0D8EF", "b": "#A0D8EF",
                       "c": "#A0E8B0", "d": "#A0E8B0", "t": "#FFB6B6"}
    nodelist = list(G.nodes())
    nx.draw_networkx_nodes(G, pos, nodelist=nodelist,
                           node_color=[colors_by_level[n] for n in nodelist],
                           node_size=1400, edgecolors="black", linewidths=1.5)
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")
    nx.draw_networkx_edges(G, pos, arrowstyle="-|>", arrowsize=22,
                           width=1.6, edge_color="#333333")

    ax.text(0, -0.7, "Level 0", ha="center", fontsize=10, fontweight="bold")
    ax.text(2, -0.7, "Level 1", ha="center", fontsize=10, fontweight="bold")
    ax.text(4, -0.7, "Level 2", ha="center", fontsize=10, fontweight="bold")
    ax.text(6, -0.7, "Level 3", ha="center", fontsize=10, fontweight="bold")

    ax.set_title("Figure 8.1: BFS Level Graph used by the Edmonds–Karp Algorithm\n(Always picks the shortest augmenting path)",
                 fontsize=12, pad=12)
    ax.set_ylim(-1.2, 2.7)
    ax.axis("off")
    save("fig8_edmonds_karp_bfs.png")


# ----------------------------------------------------------------------
# Image 9: Step-by-step Ford-Fulkerson example (4 panels)
# ----------------------------------------------------------------------
def img9_step_by_step():
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    flows_steps = [
        # initial: zero flow
        {"s-a": 0, "s-b": 0, "a-b": 0, "a-c": 0, "b-c": 0, "b-d": 0,
         "c-t": 0, "d-t": 0, "c-d": 0,
         "title": "Step 0: Initial flow = 0", "highlight": []},
        {"s-a": 5, "s-b": 0, "a-b": 0, "a-c": 5, "b-c": 0, "b-d": 0,
         "c-t": 5, "d-t": 0, "c-d": 0,
         "title": "Step 1: Augment s→a→c→t by 5 (|f|=5)",
         "highlight": [("s","a"),("a","c"),("c","t")]},
        {"s-a": 5, "s-b": 7, "a-b": 0, "a-c": 5, "b-c": 0, "b-d": 7,
         "c-t": 5, "d-t": 7, "c-d": 0,
         "title": "Step 2: Augment s→b→d→t by 7 (|f|=12)",
         "highlight": [("s","b"),("b","d"),("d","t")]},
        {"s-a": 5, "s-b": 8, "a-b": 0, "a-c": 5, "b-c": 1, "b-d": 7,
         "c-t": 6, "d-t": 7, "c-d": 0,
         "title": "Step 3: Augment s→b→c→t by 1 (|f|=13 = MAX FLOW)",
         "highlight": [("s","b"),("b","c"),("c","t")]},
    ]
    capacities = {"s-a": 10, "s-b": 8, "a-b": 2, "a-c": 5, "b-c": 7,
                  "b-d": 10, "c-t": 10, "d-t": 7, "c-d": 4}
    edges_keys = list(capacities.keys())
    pos = {"s": (0, 1), "a": (1.5, 2), "b": (1.5, 0),
           "c": (3, 2), "d": (3, 0), "t": (4.5, 1)}

    for ax, step in zip(axes.flat, flows_steps):
        G = nx.DiGraph()
        for k in edges_keys:
            u, v = k.split("-")
            G.add_edge(u, v)
        nx.draw_networkx_nodes(G, pos, node_size=900,
                               node_color="#FFD27F", edgecolors="black",
                               linewidths=1.2, ax=ax)
        nx.draw_networkx_labels(G, pos, font_size=11, font_weight="bold", ax=ax)

        non_h = [(u, v) for u, v in G.edges() if (u, v) not in step["highlight"]]
        nx.draw_networkx_edges(G, pos, edgelist=non_h, arrowstyle="-|>",
                               arrowsize=14, width=1.0,
                               edge_color="#888888",
                               connectionstyle="arc3,rad=0.06", ax=ax)
        if step["highlight"]:
            nx.draw_networkx_edges(G, pos, edgelist=step["highlight"],
                                   arrowstyle="-|>", arrowsize=18, width=2.5,
                                   edge_color="#d62728",
                                   connectionstyle="arc3,rad=0.06", ax=ax)
        labs = {}
        for k, c in capacities.items():
            u, v = k.split("-")
            labs[(u, v)] = f"{step[k]}/{c}"
        nx.draw_networkx_edge_labels(G, pos, edge_labels=labs, font_size=8,
                                     bbox=dict(boxstyle="round,pad=0.15",
                                               fc="white", ec="none",
                                               alpha=0.9), ax=ax)
        ax.set_title(step["title"], fontsize=10)
        ax.axis("off")

    fig.suptitle("Figure 9.1: Step-by-Step Execution of Ford–Fulkerson",
                 fontsize=13, y=1.0)
    plt.tight_layout()
    save("fig9_step_by_step.png")


# ----------------------------------------------------------------------
# Image 10: Real-world application diagram (water/internet pipeline)
# ----------------------------------------------------------------------
def img10_application():
    fig, ax = plt.subplots(figsize=(9, 5))
    G = nx.DiGraph()
    edges = [("Plant", "R1", 50), ("Plant", "R2", 40),
             ("R1", "City1", 30), ("R1", "City2", 20),
             ("R2", "City2", 25), ("R2", "City3", 30),
             ("City1", "Sink", 30), ("City2", "Sink", 45),
             ("City3", "Sink", 30)]
    for u, v, c in edges:
        G.add_edge(u, v, capacity=c)

    pos = {"Plant": (0, 1), "R1": (2, 2), "R2": (2, 0),
           "City1": (4, 2.5), "City2": (4, 1), "City3": (4, -0.5),
           "Sink": (6, 1)}

    colors = {"Plant": "#1f77b4", "R1": "#7FBFFF", "R2": "#7FBFFF",
              "City1": "#FFB6B6", "City2": "#FFB6B6", "City3": "#FFB6B6",
              "Sink": "#2ca02c"}
    node_colors = [colors[n] for n in G.nodes()]
    nx.draw_networkx_nodes(G, pos, node_size=1900,
                           node_color=node_colors, edgecolors="black",
                           linewidths=1.5)
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold",
                            font_color="black")
    nx.draw_networkx_edges(G, pos, arrowstyle="-|>", arrowsize=22,
                           width=1.8, edge_color="#333333",
                           connectionstyle="arc3,rad=0.05")
    edge_labels = {(u, v): f"{c} ML/d" for u, v, c in edges}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10,
                                 bbox=dict(boxstyle="round,pad=0.2",
                                           fc="white", ec="none", alpha=0.9))

    ax.set_title("Figure 10.1: Real-World Application — Water Distribution Network\n(Capacities in Mega-Litres per Day)",
                 fontsize=12, pad=12)
    ax.axis("off")
    save("fig10_application.png")


if __name__ == "__main__":
    img1_basic_flow_network()
    img2_feasible_flow()
    img3_residual_graph()
    img4_augmenting_path()
    img5_min_cut()
    img6_ford_fulkerson_flowchart()
    img7_bipartite_matching()
    img8_edmonds_karp_bfs()
    img9_step_by_step()
    img10_application()
    print("\nAll images generated successfully.")
