"""
General helper utilities: text cleaning, formatting, and display helpers.
"""
import re


def clean_text(text: str) -> str:
    """Removes extra whitespace and non-printable characters."""
    text = re.sub(r'\s+', ' ', text)
    text = "".join(filter(lambda x: x.isprintable(), text))
    return text.strip()


def truncate_text(text: str, max_chars: int = 500) -> str:
    """Truncates text to max_chars and appends ellipsis."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rsplit(' ', 1)[0] + "..."


def format_score(score: float, out_of: float = 10.0) -> str:
    """Formats a score for display."""
    return f"{score:.1f} / {out_of:.0f}"


def score_to_color(score: float, max_score: float = 10.0) -> str:
    """
    Returns a hex color based on score (red → yellow → green gradient).
    """
    pct = score / max_score
    if pct >= 0.75:
        return "#10b981"   # green
    elif pct >= 0.5:
        return "#f59e0b"   # yellow
    elif pct >= 0.25:
        return "#f97316"   # orange
    else:
        return "#ef4444"   # red


def percentage_to_color(pct: float) -> str:
    """Maps a 0-100 percentage to a status color."""
    if pct >= 70:
        return "#10b981"
    elif pct >= 40:
        return "#f59e0b"
    else:
        return "#ef4444"


def extract_paper_title(text: str) -> str:
    """
    Attempts to extract the paper title from the first few lines of text.
    """
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    for line in lines[:10]:
        if 10 < len(line) < 200 and not line.startswith("http"):
            return line
    return "Research Paper"


def word_count(text: str) -> int:
    return len(text.split())
