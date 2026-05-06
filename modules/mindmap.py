"""
Interactive concept mind map generation using NetworkX and Plotly.
"""
import re
import networkx as nx
import plotly.graph_objects as go


def extract_key_concepts(text: str, top_n: int = 12) -> list[str]:
    """
    Extracts key concepts from text using simple TF-IDF-like frequency.
    Filters out stopwords and returns top_n terms.
    """
    from sklearn.feature_extraction.text import TfidfVectorizer

    stopwords = [
        "the", "a", "an", "and", "or", "is", "are", "was", "were", "be",
        "in", "on", "at", "to", "for", "of", "with", "this", "that",
        "these", "those", "it", "its", "we", "our", "their", "they",
        "which", "such", "can", "may", "also", "paper", "show", "use",
        "used", "using", "based", "model", "method", "approach"
    ]

    try:
        vectorizer = TfidfVectorizer(
            max_features=top_n,
            stop_words=stopwords,
            ngram_range=(1, 2),
            min_df=1,
        )
        vectorizer.fit_transform([text])
        concepts = vectorizer.get_feature_names_out().tolist()
        return [c.title() for c in concepts]
    except Exception:
        # Fallback: simple word frequency
        words = re.findall(r'\b[a-z]{4,}\b', text.lower())
        stop = set(stopwords)
        freq = {}
        for w in words:
            if w not in stop:
                freq[w] = freq.get(w, 0) + 1
        sorted_words = sorted(freq, key=freq.get, reverse=True)
        return [w.title() for w in sorted_words[:top_n]]


def build_mind_map(text: str, title: str = "Research Paper") -> go.Figure:
    """
    Builds an interactive mind map as a Plotly figure.

    Args:
        text: Full paper text.
        title: Root node label (paper title or topic).

    Returns:
        plotly.graph_objects.Figure
    """
    concepts = extract_key_concepts(text, top_n=10)

    G = nx.Graph()
    root = title[:40] + ("..." if len(title) > 40 else "")
    G.add_node(root)

    # Group concepts into categories
    categories = {
        "🔬 Methods": [],
        "📊 Data": [],
        "📈 Results": [],
        "💡 Ideas": [],
    }

    method_kw = {"network", "learning", "training", "detection", "classification",
                 "model", "algorithm", "optimization", "convolutional", "transformer"}
    data_kw = {"dataset", "data", "image", "text", "sample", "corpus",
               "benchmark", "evaluation", "test", "training"}
    result_kw = {"accuracy", "performance", "score", "result", "metric",
                 "precision", "recall", "f1", "baseline"}

    for concept in concepts:
        c_lower = concept.lower()
        if any(kw in c_lower for kw in method_kw):
            categories["🔬 Methods"].append(concept)
        elif any(kw in c_lower for kw in data_kw):
            categories["📊 Data"].append(concept)
        elif any(kw in c_lower for kw in result_kw):
            categories["📈 Results"].append(concept)
        else:
            categories["💡 Ideas"].append(concept)

    # Add category nodes and concept nodes
    for cat, items in categories.items():
        if items:
            G.add_node(cat)
            G.add_edge(root, cat)
            for item in items:
                G.add_node(item)
                G.add_edge(cat, item)

    # Layout
    pos = nx.spring_layout(G, seed=42, k=2)

    # Build traces
    edge_x, edge_y = [], []
    for u, v in G.edges():
        x0, y0 = pos[u]
        x1, y1 = pos[v]
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])

    edge_trace = go.Scatter(
        x=edge_x, y=edge_y,
        line=dict(width=1.5, color="#6366f1"),
        hoverinfo="none",
        mode="lines",
    )

    node_x = [pos[n][0] for n in G.nodes()]
    node_y = [pos[n][1] for n in G.nodes()]
    node_labels = list(G.nodes())

    # Color by type
    node_colors = []
    for n in G.nodes():
        if n == root:
            node_colors.append("#f43f5e")
        elif n.startswith("🔬"):
            node_colors.append("#6366f1")
        elif n.startswith("📊"):
            node_colors.append("#10b981")
        elif n.startswith("📈"):
            node_colors.append("#f59e0b")
        else:
            node_colors.append("#06b6d4")

    node_sizes = [40 if n == root else (25 if any(n.startswith(c[:2]) for c in categories) else 16)
                  for n in G.nodes()]

    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode="markers+text",
        hoverinfo="text",
        text=node_labels,
        textposition="top center",
        textfont=dict(size=10, color="white"),
        marker=dict(
            size=node_sizes,
            color=node_colors,
            line=dict(width=1, color="white"),
        ),
    )

    fig = go.Figure(
        data=[edge_trace, node_trace],
        layout=go.Layout(
            title=dict(text="🗺️ Concept Mind Map", font=dict(color="white", size=16)),
            showlegend=False,
            hovermode="closest",
            margin=dict(b=10, l=10, r=10, t=40),
            paper_bgcolor="#0f172a",
            plot_bgcolor="#0f172a",
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            height=520,
        ),
    )
    return fig
