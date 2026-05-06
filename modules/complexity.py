"""
Word cloud generation from paper text.
"""
import re
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")
from wordcloud import WordCloud
import io


STOPWORDS_EXTRA = {
    "the", "a", "an", "and", "or", "is", "are", "was", "were", "be",
    "in", "on", "at", "to", "for", "of", "with", "this", "that",
    "these", "those", "it", "its", "we", "our", "their", "they",
    "which", "such", "can", "may", "also", "paper", "show", "use",
    "used", "using", "based", "have", "has", "been", "not", "but",
    "from", "as", "by", "will", "would", "could", "should", "all",
    "each", "than", "into", "while", "that", "then", "more", "fig",
    "et", "al", "section", "figure", "table", "however", "therefore",
}


def clean_text_for_cloud(text: str) -> str:
    """Cleans text for word cloud generation."""
    text = re.sub(r'http\S+|www\.\S+', ' ', text)
    text = re.sub(r'\[\d+\]', ' ', text)
    text = re.sub(r'\b\d+\b', ' ', text)
    text = re.sub(r'[^\w\s]', ' ', text)
    words = text.lower().split()
    words = [w for w in words if w not in STOPWORDS_EXTRA and len(w) > 3]
    return " ".join(words)


def generate_wordcloud(text: str) -> bytes:
    """
    Generates a word cloud image from paper text.

    Returns:
        bytes: PNG image bytes.
    """
    cleaned = clean_text_for_cloud(text)
    if not cleaned.strip():
        cleaned = "research paper analysis"

    wc = WordCloud(
        width=900,
        height=450,
        background_color="#0f172a",
        colormap="cool",
        max_words=100,
        collocations=True,
        contour_width=0,
        prefer_horizontal=0.9,
    ).generate(cleaned)

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    fig.patch.set_facecolor("#0f172a")
    ax.set_facecolor("#0f172a")

    buf = io.BytesIO()
    plt.savefig(buf, format="png", bbox_inches="tight", pad_inches=0, dpi=150,
                facecolor="#0f172a")
    plt.close(fig)
    buf.seek(0)
    return buf.read()
