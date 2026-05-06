"""
IEEE Abstract generator, section outline suggester, and word count checker.
"""
from utils.api_client import ClaudeClient


def generate_ieee_abstract(text: str) -> str:
    """
    Generates a formal abstract following IEEE guidelines.

    IEEE Abstract format:
    - Single paragraph, 150-250 words
    - No citations, equations, or figures
    - Covers: context, problem, approach, results, implications

    Returns:
        str: A ready-to-use IEEE-style abstract.
    """
    client = ClaudeClient()
    snippet = text[:6000]

    prompt = f"""You are an expert IEEE paper editor. Generate a professional IEEE-format abstract for this research paper.

IEEE Abstract Requirements:
- Single paragraph ONLY (no line breaks or bullet points)
- 150-250 words exactly
- No citations, footnotes, or references
- Structure: Context → Problem → Approach/Method → Key Results → Implications
- Use past tense for what was done, present tense for conclusions
- Be precise and specific with numbers/metrics if available
- Start with context, NOT with "This paper" or "We"

Paper content:
---
{snippet}
---

Write ONLY the abstract paragraph, nothing else:"""

    return client.get_completion(prompt, max_tokens=400)


def generate_section_outline(text: str) -> str:
    """
    Suggests a structured IEEE paper section outline based on the paper content.

    Returns:
        str: A formatted section outline with descriptions.
    """
    client = ClaudeClient()
    snippet = text[:5000]

    prompt = f"""Based on this research paper, generate a detailed IEEE paper section outline.

For each section, provide:
- Section number and title
- 2-3 sentence description of what to include
- Estimated word count

Format:
## I. Introduction (300-500 words)
[What to include...]

## II. Related Work (400-600 words)
[What to include...]

...and so on.

Paper content:
---
{snippet}
---

Generate the outline:"""

    return client.get_completion(prompt, max_tokens=700)


def check_word_count(text: str) -> dict:
    """
    Analyzes word count and provides IEEE compliance info.

    Returns:
        dict with word count stats and compliance info.
    """
    words = text.split()
    chars = len(text)
    sentences = [s for s in text.split('.') if s.strip()]

    return {
        "word_count": len(words),
        "char_count": chars,
        "sentence_count": len(sentences),
        "avg_sentence_length": round(len(words) / max(len(sentences), 1), 1),
        "estimated_pages": round(len(words) / 500, 1),
        "ieee_compliant": 4000 <= len(words) <= 10000,
        "ieee_recommendation": "4,000 – 10,000 words for full IEEE papers",
    }
