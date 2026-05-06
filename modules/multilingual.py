"""
Multilingual summary generation: Hinglish, Hindi, Marathi, Spanish.
Uses Claude API for natural, fluent translations.
"""
from utils.api_client import ClaudeClient


LANGUAGE_PROMPTS = {
    "Hinglish": """Write a Hinglish explanation (mix of Hindi and English, written in Roman script) of this research paper for a general Indian audience. 
Use simple language, like you're explaining to a friend. Mix Hindi words naturally with English technical terms.
Example style: "Is paper mein researchers ne ek naya method develop kiya hai jo..."
Keep it around 150-200 words.""",

    "Hindi": """Is research paper ka ek saral aur samajhne mein aasaan summary Hindi mein likhein. 
Devanagari lipi mein likhein. Technical terms ko English mein rakhein lekin baaki explanation Hindi mein ho.
Lagbhag 150-200 shabdon mein likhein.""",

    "Marathi": """या संशोधन पेपरचा एक सोपा आणि समजण्यास सुलभ सारांश मराठीत लिहा.
Technical terms इंग्रजीत ठेवा पण बाकीचे स्पष्टीकरण मराठीत असू द्या.
साधारण 150-200 शब्दांमध्ये लिहा.""",

    "Spanish": """Escribe un resumen claro y conciso de este artículo de investigación en español.
Incluye el objetivo principal, la metodología y los hallazgos clave.
Usa un lenguaje accesible para un público académico hispanohablante.
Mantén el resumen en alrededor de 150-200 palabras.""",
}


def translate_to_language(text: str, target_language: str) -> str:
    """
    Translates/summarizes a research paper into the target language.

    Args:
        text: Full or partial text of the paper.
        target_language: One of ['Hinglish', 'Hindi', 'Marathi', 'Spanish'].

    Returns:
        str: The summary in the target language.
    """
    if target_language not in LANGUAGE_PROMPTS:
        return f"Language '{target_language}' not supported."

    client = ClaudeClient()
    snippet = text[:5000]
    lang_instruction = LANGUAGE_PROMPTS[target_language]

    prompt = f"""{lang_instruction}

Research Paper Content:
---
{snippet}
---

Write the summary now:"""

    return client.get_completion(prompt, max_tokens=500)


def get_supported_languages() -> list[str]:
    return list(LANGUAGE_PROMPTS.keys())
