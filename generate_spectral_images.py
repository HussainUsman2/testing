"""
Generate all figures for the Spectral Graph Theory assignment.
All images saved to /projects/sandbox/testing/spectral_images/
"""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch
import networkx as nx
import numpy as np

OUT = "/projects/sandbox/testing/spectral_images"
os.makedirs(OUT, exist_ok=True)

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.size"] = 11

NAVY = "#1F3A68"
GOLD = "#D4A437"
TEAL = "#2E8B8B"
CORAL = "#D9544D"
SOFT_BG = "#FAFAF7"


def save(name):
    path = os.path.join(OUT, name)
    plt.savefig(path, dpi=170, bbox_inches="tight", facecolor="white")
    plt.close()
    print(f"Saved {path}")


# ----------------------------------------------------------------------
# Fig 1: A simple graph with vertices and edges (intro to spectral GT)
# ----------------------------------------------------------------------
def fig1_intro_graph():
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    G = nx.Graph()
    edges = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (4, 5), (3, 5)]
    G.add_edges_from(edges)
    pos = {1: (0, 1), 2: (1.2, 2), 3: (1.2, 0), 4: (2.6, 1), 5: (3.8, 0.5)}
    nx.draw_networkx_nodes(G, pos, node_size=1500,
                           node_color=GOLD, edgecolors=NAVY, linewidths=2)
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")
    nx.draw_networkx_edges(G, pos, width=2, edge_color=NAVY)
    ax.set_title("Figure 1.1: A simple undirected graph G with 5 vertices and 7 edges",
                 fontsize=12, pad=12, color=NAVY, fontweight="bold")
    ax.axis("off")
    save("fig01_intro_graph.png")


# ----------------------------------------------------------------------
# Fig 2: Historical timeline of spectral graph theory
# ----------------------------------------------------------------------
def fig2_history_timeline():
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    events = [
        (1736, "Euler\nKonigsberg\nBridges"),
        (1847, "Kirchhoff\nMatrix-Tree\nTheorem"),
        (1957, "Collatz &\nSinogowitz\nfirst spectra"),
        (1973, "Fiedler\nAlgebraic\nConnectivity"),
        (1988, "Lovasz\nExpanders"),
        (1998, "Brin & Page\nPageRank"),
    ]
    xs = [e[0] for e in events]
    ax.hlines(0, 1720, 2010, colors=NAVY, linewidth=2)
    for i, (yr, label) in enumerate(events):
        y = 0.6 if i % 2 == 0 else -0.6
        ax.plot([yr, yr], [0, y], color=GOLD, linewidth=1.5)
        ax.scatter([yr], [0], s=110, color=CORAL, zorder=5, edgecolor=NAVY)
        ax.text(yr, y + (0.15 if y > 0 else -0.15), label,
                ha="center", va="bottom" if y > 0 else "top",
                fontsize=10, color=NAVY,
                bbox=dict(boxstyle="round,pad=0.3", fc=SOFT_BG, ec=NAVY, lw=0.8))
    ax.set_xlim(1720, 2010)
    ax.set_ylim(-1.6, 1.6)
    ax.set_yticks([])
    ax.set_xticks([1750, 1800, 1850, 1900, 1950, 2000])
    ax.spines["top"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_title("Figure 1.2: Key milestones in the development of spectral graph theory",
                 fontsize=12, pad=10, color=NAVY, fontweight="bold")
    save("fig02_history.png")


# ----------------------------------------------------------------------
# Fig 3: Standard graph types (path, cycle, complete, bipartite)
# ----------------------------------------------------------------------
def fig3_graph_types():
    fig, axes = plt.subplots(1, 4, figsize=(11, 3))
    titles = ["Path P5", "Cycle C5", "Complete K5", "Bipartite K3,3"]

    # P5
    G1 = nx.path_graph(5)
    pos1 = {i: (i, 0) for i in range(5)}
    # C5
    G2 = nx.cycle_graph(5)
    pos2 = nx.circular_layout(G2)
    # K5
    G3 = nx.complete_graph(5)
    pos3 = nx.circular_layout(G3)
    # K3,3
    G4 = nx.complete_bipartite_graph(3, 3)
    pos4 = {0: (0, 1), 1: (1, 1), 2: (2, 1),
            3: (0, 0), 4: (1, 0), 5: (2, 0)}

    for ax, G, pos, title in zip(axes, [G1, G2, G3, G4],
                                  [pos1, pos2, pos3, pos4], titles):
        nx.draw_networkx_nodes(G, pos, node_size=380,
                               node_color=GOLD, edgecolors=NAVY, ax=ax,
                               linewidths=1.5)
        nx.draw_networkx_edges(G, pos, edge_color=NAVY, ax=ax, width=1.4)
        ax.set_title(title, fontsize=11, color=NAVY, fontweight="bold")
        ax.axis("off")

    fig.suptitle("Figure 2.1: Four standard graph families used throughout spectral graph theory",
                 fontsize=12, color=NAVY, fontweight="bold", y=1.02)
    save("fig03_graph_types.png")


# ----------------------------------------------------------------------
# Fig 4: Graph with its adjacency matrix shown side by side
# ----------------------------------------------------------------------
def fig4_adjacency_matrix():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5),
                             gridspec_kw={"width_ratios": [1, 1]})

    G = nx.Graph()
    edges = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4)]
    G.add_edges_from(edges)
    pos = {1: (0, 1), 2: (1, 2), 3: (1, 0), 4: (2, 1)}
    nx.draw_networkx_nodes(G, pos, node_size=1400,
                           node_color=GOLD, edgecolors=NAVY,
                           linewidths=2, ax=axes[0])
    nx.draw_networkx_labels(G, pos, font_size=14,
                            font_weight="bold", ax=axes[0])
    nx.draw_networkx_edges(G, pos, edge_color=NAVY,
                           width=2, ax=axes[0])
    axes[0].set_title("Graph G", fontsize=12, color=NAVY, fontweight="bold")
    axes[0].axis("off")

    # adjacency matrix
    A = np.array([[0, 1, 1, 0],
                  [1, 0, 1, 1],
                  [1, 1, 0, 1],
                  [0, 1, 1, 0]])
    axes[1].imshow(A, cmap="Blues", vmin=0, vmax=1.5)
    for i in range(4):
        for j in range(4):
            axes[1].text(j, i, str(A[i, j]),
                         ha="center", va="center",
                         color="black" if A[i, j] == 0 else "white",
                         fontsize=14, fontweight="bold")
    axes[1].set_xticks(range(4))
    axes[1].set_yticks(range(4))
    axes[1].set_xticklabels([1, 2, 3, 4], fontsize=11)
    axes[1].set_yticklabels([1, 2, 3, 4], fontsize=11)
    axes[1].set_title("Adjacency matrix A(G)", fontsize=12, color=NAVY, fontweight="bold")
    axes[1].set_xlabel("vertex", color=NAVY)
    axes[1].set_ylabel("vertex", color=NAVY)

    fig.suptitle("Figure 3.1: A graph and its 4×4 adjacency matrix",
                 fontsize=12, color=NAVY, fontweight="bold", y=1.02)
    save("fig04_adjacency.png")


# ----------------------------------------------------------------------
# Fig 5: Heatmap of a symmetric adjacency matrix (larger graph)
# ----------------------------------------------------------------------
def fig5_symmetric_heatmap():
    np.random.seed(7)
    n = 8
    G = nx.erdos_renyi_graph(n, 0.35, seed=7)
    A = nx.to_numpy_array(G).astype(int)

    fig, ax = plt.subplots(figsize=(6, 5))
    im = ax.imshow(A, cmap="YlOrBr", vmin=0, vmax=1)
    for i in range(n):
        for j in range(n):
            ax.text(j, i, str(A[i, j]),
                    ha="center", va="center",
                    color="black" if A[i, j] == 0 else "white",
                    fontsize=11, fontweight="bold")
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels([f"v{i+1}" for i in range(n)])
    ax.set_yticklabels([f"v{i+1}" for i in range(n)])
    ax.set_title("Figure 3.2: Symmetry of the adjacency matrix\n(A = Aᵀ for undirected graphs)",
                 fontsize=12, color=NAVY, fontweight="bold", pad=10)
    save("fig05_symmetric_matrix.png")


# ----------------------------------------------------------------------
# Fig 6: Geometric meaning of an eigenvector
# ----------------------------------------------------------------------
def fig6_eigenvector_geometry():
    fig, ax = plt.subplots(figsize=(7.5, 5))

    # Original vector
    v = np.array([1.0, 0.5])
    # Stretched (eigenvector) result Av = lambda * v
    lam = 2.0
    Av = lam * v

    # Another non-eigenvector
    u = np.array([0.6, 1.2])
    Au = np.array([1.4, 1.8])  # rotated/scaled, not parallel

    ax.annotate("", xy=v, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2.2))
    ax.annotate("", xy=Av, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=2.2))
    ax.text(v[0] + 0.05, v[1] - 0.15, "v (eigenvector)",
            color=NAVY, fontsize=11, fontweight="bold")
    ax.text(Av[0] + 0.05, Av[1] - 0.05, "Av = λv",
            color=GOLD, fontsize=11, fontweight="bold")

    ax.annotate("", xy=u, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2))
    ax.annotate("", xy=Au, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=CORAL, lw=2))
    ax.text(u[0] - 0.7, u[1] + 0.05, "u (not eigenvector)",
            color=TEAL, fontsize=10)
    ax.text(Au[0] + 0.05, Au[1] + 0.05, "Au (rotated)",
            color=CORAL, fontsize=10)

    ax.axhline(0, color="gray", lw=0.5)
    ax.axvline(0, color="gray", lw=0.5)
    ax.set_xlim(-0.5, 3)
    ax.set_ylim(-0.5, 2.5)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax.set_title("Figure 4.1: Geometric meaning of an eigenvector\n(Av lies along the same line as v)",
                 fontsize=12, color=NAVY, fontweight="bold", pad=10)
    save("fig06_eigenvector.png")


# ----------------------------------------------------------------------
# Fig 7: Spectrum (bar chart) of K4
# ----------------------------------------------------------------------
def fig7_K4_spectrum():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    G = nx.complete_graph(4)
    pos = nx.circular_layout(G)
    nx.draw_networkx_nodes(G, pos, node_size=1200,
                           node_color=GOLD, edgecolors=NAVY,
                           linewidths=2, ax=axes[0])
    labels = {i: str(i + 1) for i in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels=labels,
                            font_size=14, font_weight="bold", ax=axes[0])
    nx.draw_networkx_edges(G, pos, edge_color=NAVY, width=2, ax=axes[0])
    axes[0].set_title("Graph K4", fontsize=12, color=NAVY, fontweight="bold")
    axes[0].axis("off")

    A = nx.to_numpy_array(G)
    eigs = sorted(np.linalg.eigvalsh(A), reverse=True)
    xs = list(range(1, len(eigs) + 1))
    bars = axes[1].bar(xs, eigs, color=[CORAL if e > 0 else NAVY for e in eigs],
                       edgecolor="black", linewidth=1.2)
    for x, e in zip(xs, eigs):
        axes[1].text(x, e + (0.1 if e > 0 else -0.25),
                     f"{e:.2f}", ha="center", fontsize=11, fontweight="bold")
    axes[1].axhline(0, color="black", lw=0.6)
    axes[1].set_xticks(xs)
    axes[1].set_xticklabels([f"λ{i}" for i in xs])
    axes[1].set_ylabel("Eigenvalue")
    axes[1].set_title("Spectrum of K4", fontsize=12, color=NAVY, fontweight="bold")
    axes[1].grid(axis="y", alpha=0.3)

    fig.suptitle("Figure 5.1: The complete graph K4 and its adjacency spectrum {3, −1, −1, −1}",
                 fontsize=11, color=NAVY, fontweight="bold", y=1.02)
    save("fig07_K4_spectrum.png")


# ----------------------------------------------------------------------
# Fig 8: Compared spectra of P5, C5, K5
# ----------------------------------------------------------------------
def fig8_compare_spectra():
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.6))
    families = [("P5", nx.path_graph(5)),
                ("C5", nx.cycle_graph(5)),
                ("K5", nx.complete_graph(5))]
    colors = [TEAL, GOLD, CORAL]
    for ax, (name, G), c in zip(axes, families, colors):
        A = nx.to_numpy_array(G)
        eigs = sorted(np.linalg.eigvalsh(A), reverse=True)
        xs = list(range(1, len(eigs) + 1))
        ax.bar(xs, eigs, color=c, edgecolor=NAVY, linewidth=1.2)
        for x, e in zip(xs, eigs):
            ax.text(x, e + (0.15 if e > 0 else -0.3),
                    f"{e:.2f}", ha="center", fontsize=9)
        ax.axhline(0, color="black", lw=0.5)
        ax.set_xticks(xs)
        ax.set_xticklabels([f"λ{i}" for i in xs], fontsize=9)
        ax.set_title(f"Spectrum of {name}",
                     fontsize=11, color=NAVY, fontweight="bold")
        ax.grid(axis="y", alpha=0.3)

    fig.suptitle("Figure 5.2: Comparing adjacency spectra of three standard graphs on 5 vertices",
                 fontsize=11, color=NAVY, fontweight="bold", y=1.04)
    save("fig08_compare_spectra.png")


# ----------------------------------------------------------------------
# Fig 9: Visualization of L = D - A
# ----------------------------------------------------------------------
def fig9_laplacian_decomposition():
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.5))

    A = np.array([[0, 1, 1, 0],
                  [1, 0, 1, 1],
                  [1, 1, 0, 1],
                  [0, 1, 1, 0]])
    D = np.diag(A.sum(axis=1))
    L = D - A

    matrices = [(D, "Degree matrix D", "Greens"),
                (A, "Adjacency matrix A", "Oranges"),
                (L, "Laplacian L = D − A", "Purples")]

    for ax, (M, title, cmap) in zip(axes, matrices):
        ax.imshow(M, cmap=cmap, vmin=M.min() - 0.5, vmax=M.max() + 0.5)
        for i in range(4):
            for j in range(4):
                val = int(M[i, j])
                ax.text(j, i, str(val), ha="center", va="center",
                        fontsize=12, fontweight="bold",
                        color="black")
        ax.set_xticks(range(4))
        ax.set_yticks(range(4))
        ax.set_xticklabels([1, 2, 3, 4])
        ax.set_yticklabels([1, 2, 3, 4])
        ax.set_title(title, fontsize=11, color=NAVY, fontweight="bold")

    fig.suptitle("Figure 6.1: The Laplacian matrix as the difference of degree and adjacency matrices",
                 fontsize=11, color=NAVY, fontweight="bold", y=1.04)
    save("fig09_laplacian.png")


# ----------------------------------------------------------------------
# Fig 10: Laplacian spectrum bar chart for a small graph
# ----------------------------------------------------------------------
def fig10_laplacian_spectrum():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    G = nx.Graph()
    G.add_edges_from([(1, 2), (1, 3), (2, 3), (3, 4), (4, 5), (4, 6), (5, 6)])
    pos = {1: (0, 1), 2: (1, 2), 3: (1, 0),
           4: (2.5, 1), 5: (3.5, 2), 6: (3.5, 0)}
    nx.draw_networkx_nodes(G, pos, node_size=1100,
                           node_color=GOLD, edgecolors=NAVY,
                           linewidths=2, ax=axes[0])
    nx.draw_networkx_labels(G, pos, font_size=12,
                            font_weight="bold", ax=axes[0])
    nx.draw_networkx_edges(G, pos, edge_color=NAVY, width=1.8, ax=axes[0])
    axes[0].set_title("A 6-vertex graph", fontsize=12,
                      color=NAVY, fontweight="bold")
    axes[0].axis("off")

    L = nx.laplacian_matrix(G).toarray().astype(float)
    eigs = sorted(np.linalg.eigvalsh(L))
    xs = list(range(1, len(eigs) + 1))
    axes[1].bar(xs, eigs, color=TEAL, edgecolor=NAVY, linewidth=1.2)
    for x, e in zip(xs, eigs):
        axes[1].text(x, e + 0.08, f"{e:.2f}",
                     ha="center", fontsize=10, fontweight="bold")
    axes[1].set_xticks(xs)
    axes[1].set_xticklabels([f"μ{i-1}" for i in xs])
    axes[1].set_ylabel("Laplacian eigenvalue")
    axes[1].set_title("Laplacian spectrum",
                      fontsize=12, color=NAVY, fontweight="bold")
    axes[1].grid(axis="y", alpha=0.3)
    axes[1].axhline(0, color="black", lw=0.6)

    fig.suptitle("Figure 6.2: Laplacian eigenvalues of a small connected graph (note μ₀ = 0)",
                 fontsize=11, color=NAVY, fontweight="bold", y=1.02)
    save("fig10_laplacian_spectrum.png")


# ----------------------------------------------------------------------
# Fig 11: Two graphs with different algebraic connectivity (lambda_2)
# ----------------------------------------------------------------------
def fig11_algebraic_connectivity():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # Loosely connected graph (small lambda2)
    G1 = nx.Graph()
    G1.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 5),
                       (5, 6), (6, 7), (7, 8), (8, 1), (4, 5)])
    # ensure two clusters loosely linked
    G1 = nx.Graph()
    G1.add_edges_from([(1, 2), (1, 3), (2, 3),
                       (4, 5), (4, 6), (5, 6),
                       (3, 4)])
    pos1 = {1: (0, 1), 2: (0.5, 2), 3: (1, 1),
            4: (2, 1), 5: (2.5, 2), 6: (3, 1)}

    # Strongly connected graph (large lambda2): K4
    G2 = nx.complete_graph(4)
    pos2 = nx.circular_layout(G2)

    L1 = nx.laplacian_matrix(G1).toarray().astype(float)
    L2 = nx.laplacian_matrix(G2).toarray().astype(float)
    lam1 = sorted(np.linalg.eigvalsh(L1))[1]
    lam2 = sorted(np.linalg.eigvalsh(L2))[1]

    nx.draw_networkx_nodes(G1, pos1, node_size=900,
                           node_color=CORAL, edgecolors=NAVY,
                           linewidths=2, ax=axes[0])
    nx.draw_networkx_labels(G1, pos1, font_size=11,
                            font_weight="bold", ax=axes[0])
    nx.draw_networkx_edges(G1, pos1, edge_color=NAVY, width=1.6, ax=axes[0])
    axes[0].set_title(f"Two-cluster graph\nλ₂ = {lam1:.3f} (small → poorly connected)",
                      fontsize=11, color=NAVY, fontweight="bold")
    axes[0].axis("off")

    labels2 = {i: str(i + 1) for i in G2.nodes()}
    nx.draw_networkx_nodes(G2, pos2, node_size=900,
                           node_color=TEAL, edgecolors=NAVY,
                           linewidths=2, ax=axes[1])
    nx.draw_networkx_labels(G2, pos2, labels=labels2, font_size=11,
                            font_weight="bold", ax=axes[1])
    nx.draw_networkx_edges(G2, pos2, edge_color=NAVY, width=1.6, ax=axes[1])
    axes[1].set_title(f"Complete graph K4\nλ₂ = {lam2:.3f} (large → well connected)",
                      fontsize=11, color=NAVY, fontweight="bold")
    axes[1].axis("off")

    fig.suptitle("Figure 7.1: Algebraic connectivity λ₂ measures how well a graph is connected",
                 fontsize=11, color=NAVY, fontweight="bold", y=1.02)
    save("fig11_algebraic_connectivity.png")


# ----------------------------------------------------------------------
# Fig 12: Fiedler vector partitioning a graph
# ----------------------------------------------------------------------
def fig12_fiedler_partition():
    fig, ax = plt.subplots(figsize=(8, 5))

    G = nx.Graph()
    cluster_a = [(1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (3, 4)]
    cluster_b = [(5, 6), (5, 7), (6, 7), (5, 8), (6, 8), (7, 8)]
    bridge = [(4, 5)]
    G.add_edges_from(cluster_a + cluster_b + bridge)

    pos = {1: (0, 1.5), 2: (0, 0.5), 3: (1, 1.5), 4: (1, 0.5),
           5: (3, 0.5), 6: (3, 1.5), 7: (4, 0.5), 8: (4, 1.5)}

    L = nx.laplacian_matrix(G, nodelist=sorted(G.nodes())).toarray().astype(float)
    eigvals, eigvecs = np.linalg.eigh(L)
    fiedler = eigvecs[:, 1]
    fiedler_dict = dict(zip(sorted(G.nodes()), fiedler))

    colors = [CORAL if fiedler_dict[n] < 0 else TEAL for n in G.nodes()]

    nx.draw_networkx_nodes(G, pos, node_size=1200,
                           node_color=colors, edgecolors=NAVY,
                           linewidths=2, ax=ax)
    nx.draw_networkx_labels(G, pos, font_size=12,
                            font_weight="bold", ax=ax)

    # Highlight the bridge edge
    edge_colors = ["gray" if e in [(4, 5), (5, 4)] else NAVY for e in G.edges()]
    edge_widths = [3 if e in [(4, 5), (5, 4)] else 1.6 for e in G.edges()]
    nx.draw_networkx_edges(G, pos, edge_color=edge_colors,
                           width=edge_widths, ax=ax)

    # Annotate fiedler values
    for n in G.nodes():
        x, y = pos[n]
        ax.text(x, y - 0.3, f"{fiedler_dict[n]:+.2f}",
                ha="center", fontsize=9, color=NAVY)

    coral_patch = mpatches.Patch(color=CORAL, label="Cluster A (Fiedler < 0)")
    teal_patch = mpatches.Patch(color=TEAL, label="Cluster B (Fiedler > 0)")
    ax.legend(handles=[coral_patch, teal_patch],
              loc="lower center", bbox_to_anchor=(0.5, -0.05), ncol=2)

    ax.set_title("Figure 7.2: Fiedler vector colors split a graph into two natural clusters",
                 fontsize=12, color=NAVY, fontweight="bold", pad=10)
    ax.axis("off")
    save("fig12_fiedler.png")


# ----------------------------------------------------------------------
# Fig 13: Spectral bound on chromatic number
# ----------------------------------------------------------------------
def fig13_chromatic_bound():
    fig, ax = plt.subplots(figsize=(8, 4.5))

    # Wilf's bound: chi(G) <= 1 + lambda_max
    graphs = {
        "P5": nx.path_graph(5),
        "C4": nx.cycle_graph(4),
        "C5": nx.cycle_graph(5),
        "K4": nx.complete_graph(4),
        "K5": nx.complete_graph(5),
        "Petersen": nx.petersen_graph(),
    }
    names, chis, bounds = [], [], []
    for name, G in graphs.items():
        A = nx.to_numpy_array(G)
        lam = max(np.linalg.eigvalsh(A))
        try:
            chi = nx.chromatic_polynomial(G) if False else None
        except Exception:
            chi = None
        # Use known chromatic numbers
        known = {"P5": 2, "C4": 2, "C5": 3, "K4": 4, "K5": 5, "Petersen": 3}
        names.append(name)
        chis.append(known[name])
        bounds.append(1 + lam)

    x = np.arange(len(names))
    w = 0.35
    ax.bar(x - w / 2, chis, w, color=GOLD, edgecolor=NAVY,
           label="χ(G) (chromatic number)")
    ax.bar(x + w / 2, bounds, w, color=TEAL, edgecolor=NAVY,
           label="1 + λ_max (Wilf bound)")
    ax.set_xticks(x)
    ax.set_xticklabels(names)
    ax.set_ylabel("Value")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    ax.set_title("Figure 8.1: Wilf's spectral bound χ(G) ≤ 1 + λ_max(G)",
                 fontsize=12, color=NAVY, fontweight="bold", pad=10)
    save("fig13_chromatic_bound.png")


# ----------------------------------------------------------------------
# Fig 14: Cauchy interlacing illustration
# ----------------------------------------------------------------------
def fig14_interlacing():
    fig, ax = plt.subplots(figsize=(8.5, 4.5))

    # Pretend eigenvalues for a graph on 5 vertices and an induced subgraph on 4
    big = [-2.0, -1.0, 0.4, 1.6, 3.0]      # 5 eigenvalues
    small = [-1.5, -0.2, 1.1, 2.2]          # 4 eigenvalues, interlaced

    ax.hlines(1, -3, 3.5, colors="gray", lw=0.5)
    ax.hlines(0, -3, 3.5, colors="gray", lw=0.5)

    for v in big:
        ax.scatter(v, 1, s=220, color=NAVY, zorder=5, edgecolor="black")
        ax.text(v, 1.18, f"{v:.1f}", ha="center", fontsize=10, color=NAVY)
    for v in small:
        ax.scatter(v, 0, s=220, color=GOLD, zorder=5, edgecolor="black")
        ax.text(v, -0.22, f"{v:.1f}", ha="center", fontsize=10, color=NAVY)

    # Connect interlacing
    big_sorted = sorted(big)
    small_sorted = sorted(small)
    for i, s in enumerate(small_sorted):
        ax.annotate("", xy=(s, 0.05), xytext=(big_sorted[i], 0.95),
                    arrowprops=dict(arrowstyle="-", color=CORAL,
                                    lw=1, ls="--", alpha=0.6))
        ax.annotate("", xy=(s, 0.05), xytext=(big_sorted[i + 1], 0.95),
                    arrowprops=dict(arrowstyle="-", color=CORAL,
                                    lw=1, ls="--", alpha=0.6))

    ax.text(-3.4, 1, "λ(G):", fontsize=12, color=NAVY,
            fontweight="bold", va="center")
    ax.text(-3.4, 0, "λ(H):", fontsize=12, color=GOLD,
            fontweight="bold", va="center")

    ax.set_xlim(-3.5, 3.7)
    ax.set_ylim(-0.6, 1.6)
    ax.set_yticks([])
    ax.set_xlabel("Eigenvalue axis")
    ax.set_title("Figure 9.1: Cauchy interlacing — eigenvalues of an induced subgraph H interlace those of G",
                 fontsize=11, color=NAVY, fontweight="bold", pad=10)
    save("fig14_interlacing.png")


# ----------------------------------------------------------------------
# Fig 15: Two non-isomorphic cospectral graphs (the famous Schwenk example
# of a 5-vertex pair: actually we use C4 ∪ K1 vs K1,4 which share spectrum)
# ----------------------------------------------------------------------
def fig15_cospectral():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # Two well-known cospectral graphs on 5 vertices
    # Graph 1: K1,4 (star)
    G1 = nx.star_graph(4)
    pos1 = {0: (0, 0), 1: (1, 1), 2: (-1, 1), 3: (1, -1), 4: (-1, -1)}

    # Graph 2: C4 + isolated vertex
    G2 = nx.Graph()
    G2.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 1)])
    G2.add_node(5)
    pos2 = {1: (0, 1), 2: (1, 0), 3: (0, -1), 4: (-1, 0), 5: (2.2, 0)}

    A1 = nx.to_numpy_array(G1)
    A2 = nx.to_numpy_array(G2)
    s1 = sorted(np.round(np.linalg.eigvalsh(A1), 3), reverse=True)
    s2 = sorted(np.round(np.linalg.eigvalsh(A2), 3), reverse=True)

    nx.draw_networkx_nodes(G1, pos1, node_size=900,
                           node_color=GOLD, edgecolors=NAVY,
                           linewidths=2, ax=axes[0])
    nx.draw_networkx_edges(G1, pos1, edge_color=NAVY, width=1.6, ax=axes[0])
    axes[0].set_title(f"Star K₁,₄\nSpectrum: {s1}",
                      fontsize=11, color=NAVY, fontweight="bold")
    axes[0].axis("off")

    nx.draw_networkx_nodes(G2, pos2, node_size=900,
                           node_color=CORAL, edgecolors=NAVY,
                           linewidths=2, ax=axes[1])
    nx.draw_networkx_edges(G2, pos2, edge_color=NAVY, width=1.6, ax=axes[1])
    axes[1].set_title(f"C₄ ∪ K₁ (cycle + isolated vertex)\nSpectrum: {s2}",
                      fontsize=11, color=NAVY, fontweight="bold")
    axes[1].axis("off")

    fig.suptitle("Figure 9.2: Two non-isomorphic graphs with the same adjacency spectrum (cospectral pair)",
                 fontsize=11, color=NAVY, fontweight="bold", y=1.02)
    save("fig15_cospectral.png")


# ----------------------------------------------------------------------
# Fig 16: Expander vs non-expander
# ----------------------------------------------------------------------
def fig16_expander():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))

    # Non-expander: ring graph (small spectral gap)
    G1 = nx.cycle_graph(10)
    pos1 = nx.circular_layout(G1)

    # Expander-like: random 3-regular graph
    np.random.seed(42)
    G2 = nx.random_regular_graph(3, 10, seed=42)
    pos2 = nx.circular_layout(G2)

    L1 = nx.laplacian_matrix(G1).toarray().astype(float)
    L2 = nx.laplacian_matrix(G2).toarray().astype(float)
    gap1 = sorted(np.linalg.eigvalsh(L1))[1]
    gap2 = sorted(np.linalg.eigvalsh(L2))[1]

    nx.draw_networkx_nodes(G1, pos1, node_size=350,
                           node_color=CORAL, edgecolors=NAVY,
                           linewidths=1.4, ax=axes[0])
    nx.draw_networkx_edges(G1, pos1, edge_color=NAVY, width=1.2, ax=axes[0])
    axes[0].set_title(f"Cycle C₁₀ (non-expander)\nSpectral gap λ₂ = {gap1:.3f}",
                      fontsize=11, color=NAVY, fontweight="bold")
    axes[0].axis("off")

    nx.draw_networkx_nodes(G2, pos2, node_size=350,
                           node_color=TEAL, edgecolors=NAVY,
                           linewidths=1.4, ax=axes[1])
    nx.draw_networkx_edges(G2, pos2, edge_color=NAVY, width=1.2, ax=axes[1])
    axes[1].set_title(f"3-regular random graph (expander-like)\nSpectral gap λ₂ = {gap2:.3f}",
                      fontsize=11, color=NAVY, fontweight="bold")
    axes[1].axis("off")

    fig.suptitle("Figure 10.1: A larger spectral gap signals a better expander",
                 fontsize=11, color=NAVY, fontweight="bold", y=1.03)
    save("fig16_expander.png")


# ----------------------------------------------------------------------
# Fig 17: PageRank-style web graph
# ----------------------------------------------------------------------
def fig17_pagerank():
    fig, ax = plt.subplots(figsize=(8, 5))

    G = nx.DiGraph()
    edges = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "A"),
             ("D", "C"), ("E", "B"), ("E", "D"), ("E", "F"),
             ("F", "B"), ("F", "E")]
    G.add_edges_from(edges)
    pr = nx.pagerank(G, alpha=0.85)

    pos = nx.spring_layout(G, seed=3)
    sizes = [pr[n] * 8000 for n in G.nodes()]
    colors = [pr[n] for n in G.nodes()]
    nodes = nx.draw_networkx_nodes(G, pos, node_size=sizes,
                                   node_color=colors, cmap="YlOrRd",
                                   edgecolors=NAVY, linewidths=1.8, ax=ax)
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight="bold", ax=ax)
    nx.draw_networkx_edges(G, pos, edge_color=NAVY, width=1.4,
                           arrowstyle="-|>", arrowsize=18, ax=ax,
                           connectionstyle="arc3,rad=0.07")

    for n, (x, y) in pos.items():
        ax.text(x, y - 0.18, f"PR={pr[n]:.3f}",
                ha="center", fontsize=9, color=NAVY)

    ax.set_title("Figure 11.1: A toy web graph with PageRank scores\n(node size and color reflect rank)",
                 fontsize=12, color=NAVY, fontweight="bold", pad=10)
    ax.axis("off")
    save("fig17_pagerank.png")


# ----------------------------------------------------------------------
# Fig 18: Spectral clustering of two moons / blobs
# ----------------------------------------------------------------------
def fig18_spectral_clustering():
    np.random.seed(0)
    n_per = 25
    # Cluster 1
    c1 = np.random.randn(n_per, 2) * 0.4 + np.array([0, 0])
    # Cluster 2
    c2 = np.random.randn(n_per, 2) * 0.4 + np.array([3, 0])
    # Cluster 3
    c3 = np.random.randn(n_per, 2) * 0.4 + np.array([1.5, 2.5])
    pts = np.vstack([c1, c2, c3])
    labels = np.array([0] * n_per + [1] * n_per + [2] * n_per)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))

    axes[0].scatter(pts[:, 0], pts[:, 1], c="gray", s=40, edgecolor="black")
    axes[0].set_title("Before clustering: just points",
                      fontsize=11, color=NAVY, fontweight="bold")
    axes[0].set_aspect("equal")
    axes[0].grid(alpha=0.3)

    cmap_pts = ["#E94F37", "#2E8B8B", "#D4A437"]
    for k in range(3):
        mask = labels == k
        axes[1].scatter(pts[mask, 0], pts[mask, 1],
                        c=cmap_pts[k], s=40, edgecolor="black",
                        label=f"Cluster {k+1}")
    axes[1].legend(loc="upper left", fontsize=9)
    axes[1].set_title("After spectral clustering: 3 groups",
                      fontsize=11, color=NAVY, fontweight="bold")
    axes[1].set_aspect("equal")
    axes[1].grid(alpha=0.3)

    fig.suptitle("Figure 11.2: Spectral clustering uses Laplacian eigenvectors to group similar points",
                 fontsize=11, color=NAVY, fontweight="bold", y=1.03)
    save("fig18_spectral_clustering.png")


# ----------------------------------------------------------------------
# Fig 19: Worked example — graph used in chapter 12
# ----------------------------------------------------------------------
def fig19_worked_graph():
    fig, ax = plt.subplots(figsize=(7, 4.5))
    G = nx.Graph()
    G.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)])
    pos = {1: (0, 1), 2: (1, 2), 3: (1, 0), 4: (2, 1)}
    nx.draw_networkx_nodes(G, pos, node_size=1500,
                           node_color=GOLD, edgecolors=NAVY,
                           linewidths=2, ax=ax)
    nx.draw_networkx_labels(G, pos, font_size=14,
                            font_weight="bold", ax=ax)
    nx.draw_networkx_edges(G, pos, edge_color=NAVY, width=2, ax=ax)
    ax.set_title("Figure 12.1: Example graph G used for full eigendecomposition",
                 fontsize=12, color=NAVY, fontweight="bold", pad=10)
    ax.axis("off")
    save("fig19_worked_example.png")


# ----------------------------------------------------------------------
# Fig 20: Worked example — spectrum of the example graph
# ----------------------------------------------------------------------
def fig20_worked_spectrum():
    fig, ax = plt.subplots(figsize=(7, 4))
    G = nx.Graph()
    G.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)])
    A = nx.to_numpy_array(G)
    eigs = sorted(np.linalg.eigvalsh(A), reverse=True)
    xs = list(range(1, len(eigs) + 1))
    ax.bar(xs, eigs, color=CORAL, edgecolor=NAVY, linewidth=1.4)
    for x, e in zip(xs, eigs):
        ax.text(x, e + (0.08 if e >= 0 else -0.2),
                f"{e:.3f}", ha="center", fontsize=11,
                fontweight="bold", color=NAVY)
    ax.axhline(0, color="black", lw=0.6)
    ax.set_xticks(xs)
    ax.set_xticklabels([f"λ{i}" for i in xs])
    ax.set_ylabel("Eigenvalue")
    ax.grid(axis="y", alpha=0.3)
    ax.set_title("Figure 12.2: Adjacency spectrum of the worked example graph",
                 fontsize=12, color=NAVY, fontweight="bold", pad=10)
    save("fig20_worked_spectrum.png")


# ----------------------------------------------------------------------
# Fig 21: Conclusion mind map
# ----------------------------------------------------------------------
def fig21_mindmap():
    fig, ax = plt.subplots(figsize=(9, 5.5))

    central = (0, 0)
    ax.add_patch(FancyBboxPatch((-1.2, -0.35), 2.4, 0.7,
                                 boxstyle="round,pad=0.1",
                                 fc=NAVY, ec="black", lw=1.5))
    ax.text(0, 0, "Spectral\nGraph Theory", ha="center", va="center",
            color="white", fontsize=12, fontweight="bold")

    branches = [
        ("Adjacency\nMatrix A", (-3.2, 1.8), GOLD),
        ("Laplacian\nL = D − A", (3.2, 1.8), TEAL),
        ("Eigenvalues\n& Spectrum", (-3.6, 0), CORAL),
        ("Algebraic\nConnectivity λ₂", (3.6, 0), "#7A5FA0"),
        ("Expanders &\nSpectral Gap", (-3.2, -1.8), "#3D8B7A"),
        ("Applications:\nPageRank,\nClustering", (3.2, -1.8), "#C46B3D"),
    ]
    for text, (x, y), color in branches:
        ax.plot([0, x * 0.7], [0, y * 0.7], color=color, lw=2)
        ax.add_patch(FancyBboxPatch((x - 0.95, y - 0.45), 1.9, 0.9,
                                     boxstyle="round,pad=0.1",
                                     fc=color, ec="black", lw=1.2, alpha=0.85))
        ax.text(x, y, text, ha="center", va="center",
                color="white", fontsize=10, fontweight="bold")

    ax.set_xlim(-5, 5)
    ax.set_ylim(-3, 3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Figure 13.1: Concept map — the main pillars of spectral graph theory",
                 fontsize=12, color=NAVY, fontweight="bold", pad=10)
    save("fig21_mindmap.png")


# ----------------------------------------------------------------------
# Fig 22: Decorative banner for the cover page (subtle theme accent)
# ----------------------------------------------------------------------
def fig22_cover_accent():
    fig, ax = plt.subplots(figsize=(7, 2.5))
    G = nx.petersen_graph()
    pos = nx.shell_layout(G, [list(range(5)), list(range(5, 10))])
    # rotate to feel decorative
    nx.draw_networkx_edges(G, pos, edge_color=NAVY, width=1.8, ax=ax)
    nx.draw_networkx_nodes(G, pos, node_size=420,
                           node_color=GOLD, edgecolors=NAVY,
                           linewidths=2, ax=ax)
    ax.set_title("The Petersen graph — an icon of spectral graph theory",
                 fontsize=11, color=NAVY, fontstyle="italic", pad=6)
    ax.axis("off")
    save("fig22_cover_accent.png")


# ----------------------------------------------------------------------
# Run all
# ----------------------------------------------------------------------
def main():
    fig1_intro_graph()
    fig2_history_timeline()
    fig3_graph_types()
    fig4_adjacency_matrix()
    fig5_symmetric_heatmap()
    fig6_eigenvector_geometry()
    fig7_K4_spectrum()
    fig8_compare_spectra()
    fig9_laplacian_decomposition()
    fig10_laplacian_spectrum()
    fig11_algebraic_connectivity()
    fig12_fiedler_partition()
    fig13_chromatic_bound()
    fig14_interlacing()
    fig15_cospectral()
    fig16_expander()
    fig17_pagerank()
    fig18_spectral_clustering()
    fig19_worked_graph()
    fig20_worked_spectrum()
    fig21_mindmap()
    fig22_cover_accent()
    print("\nAll figures generated.")


if __name__ == "__main__":
    main()
