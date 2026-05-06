"""
AI-powered summarizer using Claude API for English summary generation.
"""
from utils.api_client import ClaudeClient


def generate_summary(text: str, max_length: int = 800) -> str:
    """
    Generates a concise English summary of the research paper.

    Args:
        text: Full text of the paper.
        max_length: Approximate word limit hint.

    Returns:
        str: A well-structured English summary.
    """
    client = ClaudeClient()

    # Use first 6000 chars to stay within token limits
    snippet = text[:6000]

    prompt = f"""You are an expert academic paper analyst. Read the following research paper excerpt and write a clear, structured summary in English.

The summary should include:
1. **Core Objective**: What problem is being solved?
2. **Methodology**: What approach/methods are used?
3. **Key Findings**: What are the main results?
4. **Significance**: Why does this work matter?

Keep the summary concise (around 200-300 words) but comprehensive.

Paper excerpt:
---
{snippet}
---

Write the summary now:"""

    return client.get_completion(prompt, max_tokens=600)
