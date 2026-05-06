"""
Research gap finder, novelty angle suggestions, and future work extractor.
Uses Claude API for deep analysis.
"""
from utils.api_client import ClaudeClient


def find_research_gaps(text: str) -> dict:
    """
    Identifies research gaps, novelty angles, and future work from the paper.

    Returns:
        dict with keys: 'gaps', 'novelty_suggestions', 'future_work'
    """
    client = ClaudeClient()
    snippet = text[:6000]

    prompt = f"""You are an expert research analyst. Analyze this research paper and provide:

1. **Research Gaps** (3-5 bullet points): What limitations or unaddressed problems exist in this work?
2. **Novelty Angles** (3-5 bullet points): What unique research directions or improvements could build on this work?
3. **Future Work** (3-5 bullet points): What does the paper itself suggest or what could naturally follow?

Format your response EXACTLY as follows:
GAPS:
- [gap 1]
- [gap 2]
- [gap 3]

NOVELTY:
- [angle 1]
- [angle 2]
- [angle 3]

FUTURE:
- [item 1]
- [item 2]
- [item 3]

Paper content:
---
{snippet}
---"""

    response = client.get_completion(prompt, max_tokens=800)
    return _parse_gap_response(response)


def _parse_gap_response(response: str) -> dict:
    """Parses the structured response into a dict."""
    result = {"gaps": [], "novelty_suggestions": [], "future_work": [], "raw": response}

    sections = {"GAPS:": "gaps", "NOVELTY:": "novelty_suggestions", "FUTURE:": "future_work"}
    current = None
    for line in response.splitlines():
        line = line.strip()
        if not line:
            continue
        for key, field in sections.items():
            if line.upper().startswith(key.upper()):
                current = field
                break
        else:
            if current and line.startswith("-"):
                result[current].append(line.lstrip("- ").strip())

    return result
