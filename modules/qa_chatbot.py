"""
QA Chatbot for research papers using Claude API.
Supports conversation history and suggested starter questions.
"""
from utils.api_client import ClaudeClient


STARTER_QUESTIONS = [
    "What is the main contribution of this paper?",
    "What dataset was used and how large is it?",
    "What baseline models were compared against?",
    "What are the key limitations mentioned by the authors?",
    "How does this method differ from previous approaches?",
    "What evaluation metrics were used and what were the results?",
    "Can you explain the architecture in simple terms?",
    "What future work do the authors suggest?",
]


def answer_question(text: str, question: str, history: list[dict] | None = None) -> str:
    """
    Answers a question about the paper using Claude API.

    Args:
        text: Full paper text (used as context).
        question: User's question.
        history: List of {'role': 'user'/'assistant', 'content': '...'} dicts.

    Returns:
        str: Claude's answer.
    """
    client = ClaudeClient()
    snippet = text[:7000]

    system_prompt = f"""You are an expert research paper analyst. You have been given a research paper to analyze and answer questions about.

Paper Content:
---
{snippet}
---

Instructions:
- Answer ONLY based on the paper content above
- If information is not in the paper, say so clearly
- Be concise but thorough
- Use bullet points for lists
- Quote specific numbers/metrics when available"""

    messages = []
    if history:
        messages.extend(history[-6:])  # last 3 turns
    messages.append({"role": "user", "content": question})

    return client.get_completion_with_system(
        system=system_prompt,
        messages=messages,
        max_tokens=500
    )


def get_starter_questions() -> list[str]:
    """Returns a list of suggested starter questions."""
    return STARTER_QUESTIONS
