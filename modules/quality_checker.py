"""
Paper quality, complexity, and citation worthiness scoring.
Uses heuristic + NLP-based signals.
"""
import re
import math


def _count_sections(text: str) -> int:
    """Counts structural sections like Abstract, Introduction, etc."""
    keywords = [
        "abstract", "introduction", "related work", "background",
        "methodology", "method", "experiment", "result", "discussion",
        "conclusion", "future work", "references"
    ]
    text_lower = text.lower()
    return sum(1 for kw in keywords if kw in text_lower)


def _count_references(text: str) -> int:
    """Estimates number of references by looking for citation patterns."""
    patterns = [
        r'\[\d+\]',           # [1], [23]
        r'\(\w+,\s*\d{4}\)',  # (Author, 2020)
        r'\[\w+\d{4}\w*\]',  # [LeCun2015]
    ]
    total = 0
    for p in patterns:
        total += len(re.findall(p, text))
    return total


def _has_abstract(text: str) -> bool:
    return "abstract" in text.lower()[:2000]


def _has_figures_tables(text: str) -> bool:
    text_lower = text.lower()
    return ("figure" in text_lower or "table" in text_lower or "fig." in text_lower)


def _has_equations(text: str) -> bool:
    # rough proxy: presence of math-like symbols
    return bool(re.search(r'[∑∫∂=≤≥±×÷α-ω]', text) or
                re.search(r'\b(equation|formula|theorem|lemma|proof)\b', text.lower()))


def _word_count(text: str) -> int:
    return len(text.split())


def calculate_quality_score(text: str) -> tuple[float, dict]:
    """
    Calculates a quality score (0-10) for the paper with breakdown.

    Returns:
        (score, breakdown_dict)
    """
    breakdown = {}

    # Abstract present (1 pt)
    breakdown["Has Abstract"] = 1.0 if _has_abstract(text) else 0.0

    # Section count (2 pts, max at 8+ sections)
    sections = _count_sections(text)
    breakdown["Structural Completeness"] = min(2.0, (sections / 8) * 2.0)

    # References (2 pts, max at 30+ refs)
    refs = _count_references(text)
    breakdown["References"] = min(2.0, (refs / 30) * 2.0)

    # Length (1.5 pts, max at 5000+ words)
    words = _word_count(text)
    breakdown["Paper Length"] = min(1.5, (words / 5000) * 1.5)

    # Figures/Tables (1 pt)
    breakdown["Figures & Tables"] = 1.0 if _has_figures_tables(text) else 0.0

    # Equations/formal methods (1 pt)
    breakdown["Formal Methods"] = 1.0 if _has_equations(text) else 0.0

    # Keyword density for academic tone (1.5 pts)
    academic_kw = ["propose", "novel", "state-of-the-art", "outperform",
                   "demonstrate", "evaluate", "benchmark", "baseline",
                   "accuracy", "precision", "recall", "f1", "dataset"]
    text_lower = text.lower()
    found = sum(1 for kw in academic_kw if kw in text_lower)
    breakdown["Academic Tone & Keywords"] = min(1.5, (found / 8) * 1.5)

    score = sum(breakdown.values())
    score = round(min(10.0, score), 2)
    return score, breakdown


def calculate_complexity_score(text: str) -> tuple[float, dict]:
    """
    Calculates a complexity score (0-10).

    Returns:
        (score, breakdown_dict)
    """
    breakdown = {}

    # Technical jargon density
    jargon = [
        "neural network", "deep learning", "transformer", "attention mechanism",
        "gradient", "backpropagation", "convolution", "embedding", "latent space",
        "optimization", "regularization", "hyperparameter", "kernel", "stochastic",
        "bayesian", "markov", "entropy", "divergence", "manifold", "topology"
    ]
    text_lower = text.lower()
    found_jargon = sum(1 for kw in jargon if kw in text_lower)
    breakdown["Technical Jargon"] = min(3.0, (found_jargon / 10) * 3.0)

    # Presence of math/equations
    breakdown["Mathematical Content"] = 2.5 if _has_equations(text) else 0.5

    # Avg sentence length proxy
    sentences = re.split(r'[.!?]', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
    avg_len = sum(len(s.split()) for s in sentences) / max(len(sentences), 1)
    breakdown["Sentence Complexity"] = min(2.0, (avg_len / 25) * 2.0)

    # Section depth
    sections = _count_sections(text)
    breakdown["Structural Depth"] = min(2.5, (sections / 10) * 2.5)

    score = sum(breakdown.values())
    score = round(min(10.0, score), 2)
    return score, breakdown


def calculate_citation_score(text: str) -> tuple[float, dict]:
    """
    Calculates a citation worthiness score (0-10).

    Returns:
        (score, breakdown_dict)
    """
    breakdown = {}

    # Novelty markers
    novelty_kw = ["novel", "new approach", "first", "propose", "introduce",
                  "state-of-the-art", "outperform", "surpass", "improve upon"]
    text_lower = text.lower()
    found_novelty = sum(1 for kw in novelty_kw if kw in text_lower)
    breakdown["Novelty"] = min(3.0, (found_novelty / 5) * 3.0)

    # Experimental validation
    eval_kw = ["experiment", "dataset", "benchmark", "baseline", "accuracy",
               "result", "performance", "evaluation"]
    found_eval = sum(1 for kw in eval_kw if kw in text_lower)
    breakdown["Empirical Validation"] = min(3.0, (found_eval / 6) * 3.0)

    # References used (credibility)
    refs = _count_references(text)
    breakdown["Reference Depth"] = min(2.0, (refs / 20) * 2.0)

    # Technical rigor
    breakdown["Technical Rigor"] = 2.0 if _has_equations(text) else 0.5

    score = sum(breakdown.values())
    score = round(min(10.0, score), 2)
    return score, breakdown
