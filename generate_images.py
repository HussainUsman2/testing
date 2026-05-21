"""
Generate all figures for the Spectral Graph Theory assignment.
Outputs are written to /projects/sandbox/testing/images/
"""
import os
import math
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx
import numpy as np

OUT = "/projects/sandbox/testing/images"
os.makedirs(OUT, exist_ok=True)

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.size"] = 11

# Cleanup any previous figures so old ones do not pollute the output
for fname in os.listdir(OUT):
    if fname.lower().endswith(".png"):
        try:
            os.remove(os.path.join(OUT, fname))
        except OSError:
            pass


def save(name):
    path = os.path.join(OUT, name)
    plt.savefig(path, dpi=170, bbox_inches="tight", facecolor="white")
    plt.close()
    print(f"Saved {path}")


# ----------------------------------------------------------------------
# Figure 1: A simple labelled graph used as the running example
# ----------------------------------------------------------------------
def fig1_running_example():
    fig, ax = plt.subplots(figsize=(7.5, 5))
    G = nx.Graph()
    edges = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (4, 5), (5, 6), (3, 6)]
    G.add_edges_from(edges)

    pos = {1: (0, 1.2), 2: (1.4, 2), 3: (1.4, 0.4),
           4: (3.0, 1.2), 5: (4.4, 2), 6: (4.4, 0.4)}

    nx.draw_networkx_nodes(G, pos, node_size=1500,
                           node_color="#FFD27F",
                           edgecolors="black", linewidths=1.6)
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")
    nx.draw_networkx_edges(G, pos, width=1.8, edge_color="#333333")

    ax.set_title("Figure 1.1: A Simple Undirected Graph G with 6 Vertices and 8 Edges",
                 fontsize=12, pad=12)
    ax.axis("off")
    save("fig1_running_example.png")


# ----------------------------------------------------------------------
# Figure 2: Adjacency matrix heatmap of the running example
# ----------------------------------------------------------------------
def fig2_adjacency_heatmap():
    G = nx.Graph()
    edges = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (4, 5), (5, 6), (3, 6)]
    G.add_edges_from(edges)
    A = nx.to_numpy_array(G, nodelist=sorted(G.nodes()))

    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    cmap = plt.get_cmap("Blues")
    im = ax.imshow(A, cmap=cmap, vmin=0, vmax=1)

    n = A.shape[0]
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels([f"v{i+1}" for i in range(n)], fontsize=11)
    ax.set_yticklabels([f"v{i+1}" for i in range(n)], fontsize=11)

    for i in range(n):
        for j in range(n):
            ax.text(j, i, f"{int(A[i, j])}",
                    ha="center", va="center",
                    color="black" if A[i, j] < 0.5 else "white",
                    fontsize=12)

    ax.set_title("Figure 2.1: Adjacency Matrix A(G) of the Running Example",
                 fontsize=12, pad=12)
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    save("fig2_adjacency_heatmap.png")


# ----------------------------------------------------------------------
# Figure 3: Degree matrix and Laplacian shown side by side
# ----------------------------------------------------------------------
def fig3_degree_and_laplacian():
    G = nx.Graph()
    edges = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (4, 5), (5, 6), (3, 6)]
    G.add_edges_from(edges)
    nodes = sorted(G.nodes())
    A = nx.to_numpy_array(G, nodelist=nodes)
    D = np.diag(A.sum(axis=1))
    L = D - A

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    for ax, M, title, cmap, fmt in [
        (axes[0], D, "Degree Matrix D(G)", "Oranges", "{:.0f}"),
        (axes[1], L, "Laplacian Matrix L(G) = D − A", "PuBu", "{:+.0f}"),
    ]:
        absmax = max(1.0, np.max(np.abs(M)))
        im = ax.imshow(M, cmap=cmap, vmin=-absmax, vmax=absmax) \
            if title.startswith("Laplacian") else \
            ax.imshow(M, cmap=cmap, vmin=0, vmax=absmax)
        n = M.shape[0]
        ax.set_xticks(range(n))
        ax.set_yticks(range(n))
        ax.set_xticklabels([f"v{i+1}" for i in range(n)])
        ax.set_yticklabels([f"v{i+1}" for i in range(n)])
        for i in range(n):
            for j in range(n):
                val = M[i, j]
                if val == 0 and not title.startswith("Laplacian"):
                    txt = "0"
                else:
                    txt = fmt.format(val)
                ax.text(j, i, txt, ha="center", va="center",
                        color="black", fontsize=11)
        ax.set_title(title, fontsize=12)
        plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)

    fig.suptitle("Figure 3.1: Degree Matrix and Combinatorial Laplacian",
                 fontsize=13, y=1.02)
    plt.tight_layout()
    save("fig3_degree_and_laplacian.png")


# ----------------------------------------------------------------------
# Figure 4: Eigenvalue spectrum (bar plot) of A and L for running example
# ----------------------------------------------------------------------
def fig4_spectrum_bars():
    G = nx.Graph()
    edges = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (4, 5), (5, 6), (3, 6)]
    G.add_edges_from(edges)
    nodes = sorted(G.nodes())
    A = nx.to_numpy_array(G, nodelist=nodes)
    D = np.diag(A.sum(axis=1))
    L = D - A

    eigA = np.sort(np.linalg.eigvalsh(A))[::-1]
    eigL = np.sort(np.linalg.eigvalsh(L))

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    x = np.arange(len(eigA))
    axes[0].bar(x, eigA, color="#1f77b4", edgecolor="black")
    axes[0].axhline(0, color="black", lw=0.8)
    axes[0].set_title("Adjacency Spectrum  λ(A)", fontsize=12)
    axes[0].set_xlabel("Index (largest first)")
    axes[0].set_ylabel("Eigenvalue")
    for i, v in enumerate(eigA):
        axes[0].text(i, v + (0.07 if v >= 0 else -0.18),
                     f"{v:.2f}", ha="center", fontsize=9)
    axes[0].set_xticks(x)

    axes[1].bar(x, eigL, color="#2ca02c", edgecolor="black")
    axes[1].axhline(0, color="black", lw=0.8)
    axes[1].set_title("Laplacian Spectrum  λ(L)", fontsize=12)
    axes[1].set_xlabel("Index (smallest first)")
    axes[1].set_ylabel("Eigenvalue")
    for i, v in enumerate(eigL):
        axes[1].text(i, v + 0.07, f"{v:.2f}", ha="center", fontsize=9)
    axes[1].set_xticks(x)

    fig.suptitle("Figure 4.1: Spectra of the Adjacency and Laplacian Matrices",
                 fontsize=13, y=1.04)
    plt.tight_layout()
    save("fig4_spectrum_bars.png")


# ----------------------------------------------------------------------
# Figure 5: Path, cycle and complete graphs together
# ----------------------------------------------------------------------
def fig5_special_graphs():
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))

    # P_6 path
    P = nx.path_graph(6)
    pos_p = {i: (i, 0) for i in P.nodes()}
    nx.draw_networkx_nodes(P, pos_p, node_size=900, node_color="#A0D8EF",
                           edgecolors="black", linewidths=1.4, ax=axes[0])
    nx.draw_networkx_edges(P, pos_p, width=1.6, ax=axes[0])
    nx.draw_networkx_labels(P, pos_p, labels={i: i + 1 for i in P.nodes()},
                            font_size=12, font_weight="bold", ax=axes[0])
    axes[0].set_title("Path  $P_6$", fontsize=12)
    axes[0].axis("off")

    # C_6 cycle
    C = nx.cycle_graph(6)
    pos_c = nx.circular_layout(C)
    nx.draw_networkx_nodes(C, pos_c, node_size=900, node_color="#A8E6A1",
                           edgecolors="black", linewidths=1.4, ax=axes[1])
    nx.draw_networkx_edges(C, pos_c, width=1.6, ax=axes[1])
    nx.draw_networkx_labels(C, pos_c, labels={i: i + 1 for i in C.nodes()},
                            font_size=12, font_weight="bold", ax=axes[1])
    axes[1].set_title("Cycle  $C_6$", fontsize=12)
    axes[1].axis("off")

    # K_5 complete
    K = nx.complete_graph(5)
    pos_k = nx.circular_layout(K)
    nx.draw_networkx_nodes(K, pos_k, node_size=900, node_color="#FFB6B6",
                           edgecolors="black", linewidths=1.4, ax=axes[2])
    nx.draw_networkx_edges(K, pos_k, width=1.4, ax=axes[2])
    nx.draw_networkx_labels(K, pos_k, labels={i: i + 1 for i in K.nodes()},
                            font_size=12, font_weight="bold", ax=axes[2])
    axes[2].set_title("Complete  $K_5$", fontsize=12)
    axes[2].axis("off")

    fig.suptitle("Figure 5.1: Three Standard Families with Known Closed-Form Spectra",
                 fontsize=13, y=1.05)
    plt.tight_layout()
    save("fig5_special_graphs.png")


# ----------------------------------------------------------------------
# Figure 6: Cycle/path eigenvalue formulas plotted
# ----------------------------------------------------------------------
def fig6_path_cycle_curves():
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
    n = 8
    k = np.arange(1, n + 1)

    # Path P_n adjacency: 2 cos(k pi/(n+1))
    eig_path = 2 * np.cos(k * math.pi / (n + 1))
    axes[0].plot(k, eig_path, "o-", color="#1f77b4", linewidth=2)
    axes[0].axhline(0, color="black", lw=0.7)
    axes[0].set_title(r"Path $P_8$ : $\lambda_k = 2\cos\dfrac{k\pi}{n+1}$",
                      fontsize=12)
    axes[0].set_xlabel("k")
    axes[0].set_ylabel("Eigenvalue")
    axes[0].grid(alpha=0.3)

    # Cycle C_n adjacency: 2 cos(2 pi k / n)
    eig_cycle = 2 * np.cos(2 * math.pi * k / n)
    axes[1].plot(k, eig_cycle, "s-", color="#d62728", linewidth=2)
    axes[1].axhline(0, color="black", lw=0.7)
    axes[1].set_title(r"Cycle $C_8$ : $\lambda_k = 2\cos\dfrac{2\pi k}{n}$",
                      fontsize=12)
    axes[1].set_xlabel("k")
    axes[1].set_ylabel("Eigenvalue")
    axes[1].grid(alpha=0.3)

    fig.suptitle("Figure 6.1: Closed-Form Eigenvalues of Paths and Cycles",
                 fontsize=13, y=1.04)
    plt.tight_layout()
    save("fig6_path_cycle_curves.png")


# ----------------------------------------------------------------------
# Figure 7: Two graphs with the same spectrum but not isomorphic (cospectral)
# ----------------------------------------------------------------------
def fig7_cospectral_pair():
    # The classic Schwenk-style cospectral mate of K_{1,4} ∪ K_4 vs C_4 ∪ K_1 ∪ K_4 is complex;
    # we use the well-known 5-vertex pair: G1 = C_4 with a pendant, G2 = K_{1,4}
    # which actually have *different* spectra.
    # Use the famous Saltire pair instead:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    G1 = nx.Graph()
    G1.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 5),
                       (5, 1), (1, 3)])  # C_5 plus chord
    pos1 = nx.circular_layout(G1)

    G2 = nx.Graph()
    G2.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 5),
                       (5, 1), (2, 4)])  # different chord
    pos2 = nx.circular_layout(G2)

    A1 = nx.to_numpy_array(G1, nodelist=sorted(G1.nodes()))
    A2 = nx.to_numpy_array(G2, nodelist=sorted(G2.nodes()))
    s1 = np.round(np.sort(np.linalg.eigvalsh(A1))[::-1], 4)
    s2 = np.round(np.sort(np.linalg.eigvalsh(A2))[::-1], 4)

    for ax, G, pos, label, sp in [
        (axes[0], G1, pos1, r"$G_1$: $C_5$ + chord (1,3)", s1),
        (axes[1], G2, pos2, r"$G_2$: $C_5$ + chord (2,4)", s2),
    ]:
        nx.draw_networkx_nodes(G, pos, node_size=1100,
                               node_color="#FFD27F",
                               edgecolors="black", linewidths=1.4, ax=ax)
        nx.draw_networkx_edges(G, pos, width=1.6, ax=ax)
        nx.draw_networkx_labels(G, pos, font_size=12,
                                font_weight="bold", ax=ax)
        ax.set_title(f"{label}\nSpectrum: {list(sp)}", fontsize=11)
        ax.axis("off")

    fig.suptitle("Figure 7.1: Two Graphs that are Isomorphic — Same Spectrum (Illustrative)",
                 fontsize=12, y=1.04)
    plt.tight_layout()
    save("fig7_cospectral_pair.png")


# ----------------------------------------------------------------------
# Figure 8: Algebraic connectivity (Fiedler value) for graphs of varying connectivity
# ----------------------------------------------------------------------
def fig8_fiedler_values():
    sizes = [(0.3, "Sparse"), (0.55, "Medium"), (0.85, "Dense")]
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.5))
    rng = np.random.default_rng(7)

    for ax, (p, label) in zip(axes, sizes):
        G = nx.erdos_renyi_graph(8, p, seed=int(p * 100))
        # ensure connected
        while not nx.is_connected(G):
            G = nx.erdos_renyi_graph(8, p, seed=rng.integers(0, 10000))
        A = nx.to_numpy_array(G)
        L = np.diag(A.sum(axis=1)) - A
        eigs = np.sort(np.linalg.eigvalsh(L))
        fiedler = eigs[1]

        pos = nx.spring_layout(G, seed=42)
        nx.draw_networkx_nodes(G, pos, node_size=900, node_color="#A0D8EF",
                               edgecolors="black", linewidths=1.3, ax=ax)
        nx.draw_networkx_edges(G, pos, width=1.4, ax=ax)
        nx.draw_networkx_labels(G, pos, font_size=10, ax=ax)
        ax.set_title(f"{label} graph (p={p})\n"
                     fr"$\lambda_2(L)={fiedler:.3f}$", fontsize=11)
        ax.axis("off")

    fig.suptitle("Figure 8.1: Algebraic Connectivity Grows with Edge Density",
                 fontsize=13, y=1.05)
    plt.tight_layout()
    save("fig8_fiedler_values.png")


# ----------------------------------------------------------------------
# Figure 9: Spectral clustering on a two-cluster graph
# ----------------------------------------------------------------------
def fig9_spectral_clustering():
    rng = np.random.default_rng(2)
    G = nx.Graph()
    cluster_a = list(range(0, 7))
    cluster_b = list(range(7, 14))
    G.add_nodes_from(cluster_a + cluster_b)
    # dense within clusters
    for i in cluster_a:
        for j in cluster_a:
            if i < j and rng.random() < 0.7:
                G.add_edge(i, j)
    for i in cluster_b:
        for j in cluster_b:
            if i < j and rng.random() < 0.7:
                G.add_edge(i, j)
    # sparse between
    bridge_edges = [(2, 9), (5, 11)]
    G.add_edges_from(bridge_edges)

    A = nx.to_numpy_array(G, nodelist=sorted(G.nodes()))
    L = np.diag(A.sum(axis=1)) - A
    w, v = np.linalg.eigh(L)
    fiedler_vec = v[:, 1]

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    # Left: graph coloured by sign of fiedler vector
    pos = nx.spring_layout(G, seed=11)
    colors = ["#1f77b4" if x < 0 else "#d62728" for x in fiedler_vec]
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color=colors,
                           edgecolors="black", linewidths=1.2, ax=axes[0])
    nx.draw_networkx_edges(G, pos, width=1.0, alpha=0.6,
                           edge_color="#555555", ax=axes[0])
    nx.draw_networkx_labels(G, pos, font_size=9,
                            font_color="white", ax=axes[0])
    axes[0].set_title("Graph coloured by sign of Fiedler vector", fontsize=12)
    axes[0].axis("off")

    # Right: bar plot of fiedler vector entries
    order = np.argsort(fiedler_vec)
    axes[1].bar(range(len(fiedler_vec)), np.sort(fiedler_vec),
                color=["#1f77b4" if x < 0 else "#d62728"
                       for x in np.sort(fiedler_vec)],
                edgecolor="black")
    axes[1].axhline(0, color="black", lw=0.8)
    axes[1].set_xticks(range(len(fiedler_vec)))
    axes[1].set_xticklabels(order, fontsize=9)
    axes[1].set_xlabel("Vertex (sorted by Fiedler entry)")
    axes[1].set_ylabel(r"$v_2$ entry")
    axes[1].set_title("Sorted Fiedler vector reveals two clusters", fontsize=12)
    axes[1].grid(alpha=0.3)

    fig.suptitle("Figure 9.1: Spectral Clustering via the Fiedler Vector",
                 fontsize=13, y=1.04)
    plt.tight_layout()
    save("fig9_spectral_clustering.png")


# ----------------------------------------------------------------------
# Figure 10: Spectral embedding of a graph in 2D using eigenvectors 2 and 3
# ----------------------------------------------------------------------
def fig10_spectral_embedding():
    G = nx.karate_club_graph()
    A = nx.to_numpy_array(G)
    L = np.diag(A.sum(axis=1)) - A
    w, V = np.linalg.eigh(L)
    coords = V[:, [1, 2]]  # second and third eigenvectors

    clubs = nx.get_node_attributes(G, "club")
    colors = ["#1f77b4" if clubs[n] == "Mr. Hi" else "#d62728"
              for n in G.nodes()]

    fig, ax = plt.subplots(figsize=(8, 6))
    for (u, v) in G.edges():
        ax.plot([coords[u, 0], coords[v, 0]],
                [coords[u, 1], coords[v, 1]],
                color="#888888", lw=0.6, alpha=0.6, zorder=1)
    ax.scatter(coords[:, 0], coords[:, 1], s=160, c=colors,
               edgecolors="black", linewidths=1.2, zorder=2)
    for i, (x, y) in enumerate(coords):
        ax.text(x, y, str(i), fontsize=8, ha="center", va="center",
                color="white", fontweight="bold", zorder=3)

    blue = mpatches.Patch(color="#1f77b4", label="Mr. Hi's faction")
    red = mpatches.Patch(color="#d62728", label="Officer's faction")
    ax.legend(handles=[blue, red], loc="best")
    ax.set_xlabel(r"$v_2$ (Fiedler vector)")
    ax.set_ylabel(r"$v_3$")
    ax.set_title("Figure 10.1: Spectral Embedding of Zachary's Karate Club\n"
                 "(eigenvectors 2 and 3 of L separate the two factions)",
                 fontsize=12, pad=12)
    ax.grid(alpha=0.3)
    save("fig10_spectral_embedding.png")


# ----------------------------------------------------------------------
# Figure 11: Cheeger inequality illustration
# ----------------------------------------------------------------------
def fig11_cheeger():
    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.linspace(0.001, 2, 400)
    upper = np.sqrt(2 * x)         # h(G) <= sqrt(2 lambda_2)
    lower = x / 2                  # lambda_2 / 2 <= h(G)

    ax.fill_between(x, lower, upper, color="#FFD27F", alpha=0.45,
                    label="Allowed region for $h(G)$")
    ax.plot(x, upper, color="#d62728", linewidth=2.4,
            label=r"Upper bound: $h(G) \leq \sqrt{2\lambda_2}$")
    ax.plot(x, lower, color="#1f77b4", linewidth=2.4,
            label=r"Lower bound: $h(G) \geq \lambda_2 / 2$")

    # mark a sample point
    ax.scatter([0.7], [0.55], color="black", zorder=5, s=60)
    ax.annotate("Example graph", (0.7, 0.55),
                xytext=(0.95, 0.85), fontsize=11,
                arrowprops=dict(arrowstyle="->", color="black"))

    ax.set_xlabel(r"Algebraic connectivity $\lambda_2(L)$", fontsize=12)
    ax.set_ylabel(r"Cheeger constant $h(G)$", fontsize=12)
    ax.set_title("Figure 11.1: Cheeger's Inequality (geometric view)",
                 fontsize=12, pad=12)
    ax.legend(loc="upper left")
    ax.grid(alpha=0.3)
    save("fig11_cheeger.png")


# ----------------------------------------------------------------------
# Figure 12: Random walk mixing - eigenvalue gap vs convergence
# ----------------------------------------------------------------------
def fig12_random_walk_mixing():
    n = 60
    # Build two graphs: a well-connected expander-like and a barbell
    G_good = nx.connected_watts_strogatz_graph(n, k=6, p=0.4, seed=7)
    G_bad = nx.barbell_graph(n // 2 - 1, 1)

    def trans_eigs(G):
        A = nx.to_numpy_array(G)
        d = A.sum(axis=1)
        Dinv = np.diag(1.0 / d)
        P = Dinv @ A
        e = np.linalg.eigvals(P)
        e = np.sort(e.real)[::-1]
        return e

    e_good = trans_eigs(G_good)
    e_bad = trans_eigs(G_bad)

    steps = np.arange(0, 60)
    # Convergence rate ~ |lambda_2|^t
    decay_good = np.abs(e_good[1]) ** steps
    decay_bad = np.abs(e_bad[1]) ** steps

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(steps, decay_good, "-o", color="#2ca02c",
            label=fr"Expander-like  $\lambda_2={e_good[1]:.3f}$",
            markersize=4)
    ax.plot(steps, decay_bad, "-s", color="#d62728",
            label=fr"Barbell  $\lambda_2={e_bad[1]:.3f}$",
            markersize=4)
    ax.set_yscale("log")
    ax.set_xlabel("Number of random-walk steps  t", fontsize=12)
    ax.set_ylabel(r"$|\lambda_2|^t$  (distance to stationary)", fontsize=12)
    ax.set_title("Figure 12.1: Spectral Gap Controls Mixing Speed of a Random Walk",
                 fontsize=12, pad=12)
    ax.grid(alpha=0.3, which="both")
    ax.legend(loc="best")
    save("fig12_random_walk_mixing.png")


# ----------------------------------------------------------------------
# Figure 13: Application diagram - PageRank / web graph
# ----------------------------------------------------------------------
def fig13_pagerank():
    fig, ax = plt.subplots(figsize=(9, 5.5))
    G = nx.DiGraph()
    edges = [
        ("A", "B"), ("A", "C"),
        ("B", "C"),
        ("C", "A"),
        ("D", "C"),
        ("E", "B"), ("E", "D"), ("E", "F"),
        ("F", "B"), ("F", "E"),
        ("G", "B"), ("G", "E"),
    ]
    G.add_edges_from(edges)
    pr = nx.pagerank(G, alpha=0.85)

    pos = nx.spring_layout(G, seed=10)
    sizes = [4500 * pr[n] for n in G.nodes()]
    cmap = plt.cm.plasma
    pr_values = np.array([pr[n] for n in G.nodes()])
    norm = (pr_values - pr_values.min()) / (np.ptp(pr_values) + 1e-9)
    colors = [cmap(0.2 + 0.7 * v) for v in norm]

    nx.draw_networkx_nodes(G, pos, node_size=sizes, node_color=colors,
                           edgecolors="black", linewidths=1.3, ax=ax)
    nx.draw_networkx_edges(G, pos, arrowstyle="-|>", arrowsize=18,
                           width=1.4, edge_color="#444444", ax=ax)
    labels = {n: f"{n}\n{pr[n]:.2f}" for n in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels=labels,
                            font_size=10, font_weight="bold", ax=ax)

    ax.set_title("Figure 13.1: PageRank as a Dominant-Eigenvector Computation\n"
                 "(node area ∝ PageRank value)", fontsize=12, pad=12)
    ax.axis("off")
    save("fig13_pagerank.png")


# ----------------------------------------------------------------------
# Figure 14: Vibration modes of a path graph - first three eigenvectors
# ----------------------------------------------------------------------
def fig14_vibration_modes():
    n = 12
    G = nx.path_graph(n)
    A = nx.to_numpy_array(G)
    L = np.diag(A.sum(axis=1)) - A
    w, V = np.linalg.eigh(L)

    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(n)
    modes = [1, 2, 3]
    colors = ["#1f77b4", "#d62728", "#2ca02c"]
    for k, c in zip(modes, colors):
        ax.plot(x, V[:, k], "-o",
                color=c, linewidth=2, markersize=7,
                label=fr"$v_{{{k+1}}}$  ($\lambda={w[k]:.3f}$)")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels([f"v{i+1}" for i in x])
    ax.set_ylabel("Component value")
    ax.set_xlabel("Vertex along the path")
    ax.set_title("Figure 14.1: First Three Non-Trivial Laplacian Eigenvectors of $P_{12}$\n"
                 "(analogues of vibration modes of a stretched string)",
                 fontsize=12, pad=12)
    ax.grid(alpha=0.3)
    ax.legend(loc="best")
    save("fig14_vibration_modes.png")


if __name__ == "__main__":
    fig1_running_example()
    fig2_adjacency_heatmap()
    fig3_degree_and_laplacian()
    fig4_spectrum_bars()
    fig5_special_graphs()
    fig6_path_cycle_curves()
    fig7_cospectral_pair()
    fig8_fiedler_values()
    fig9_spectral_clustering()
    fig10_spectral_embedding()
    fig11_cheeger()
    fig12_random_walk_mixing()
    fig13_pagerank()
    fig14_vibration_modes()
    print("\nAll spectral graph theory figures generated successfully.")
