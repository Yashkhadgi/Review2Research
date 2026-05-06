"""
Claude API wrapper with support for both simple completions and chat with system prompts.
"""
import os
import anthropic
from dotenv import load_dotenv

load_dotenv()


class ClaudeClient:
    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found. Please set it in your .env file.")
        self.client = anthropic.Anthropic(api_key=self.api_key)

    def get_completion(
        self,
        prompt: str,
        model: str = "claude-3-5-sonnet-20241022",
        max_tokens: int = 1000,
    ) -> str:
        """
        Sends a simple user prompt and returns the text response.

        Args:
            prompt: The user message.
            model: Claude model to use.
            max_tokens: Max response tokens.

        Returns:
            str: Text response from Claude.
        """
        try:
            response = self.client.messages.create(
                model=model,
                max_tokens=max_tokens,
                messages=[{"role": "user", "content": prompt}],
            )
            return response.content[0].text
        except anthropic.AuthenticationError:
            return "❌ Invalid API key. Please check your ANTHROPIC_API_KEY in the .env file."
        except anthropic.RateLimitError:
            return "⚠️ Rate limit reached. Please wait a moment and try again."
        except Exception as e:
            return f"❌ API Error: {str(e)}"

    def get_completion_with_system(
        self,
        system: str,
        messages: list[dict],
        model: str = "claude-3-5-sonnet-20241022",
        max_tokens: int = 1000,
    ) -> str:
        """
        Sends a chat completion with a system prompt and message history.

        Args:
            system: System prompt string.
            messages: List of {'role': 'user'/'assistant', 'content': '...'} dicts.
            model: Claude model to use.
            max_tokens: Max response tokens.

        Returns:
            str: Text response from Claude.
        """
        try:
            response = self.client.messages.create(
                model=model,
                max_tokens=max_tokens,
                system=system,
                messages=messages,
            )
            return response.content[0].text
        except anthropic.AuthenticationError:
            return "❌ Invalid API key. Please check your ANTHROPIC_API_KEY in the .env file."
        except anthropic.RateLimitError:
            return "⚠️ Rate limit reached. Please wait a moment and try again."
        except Exception as e:
            return f"❌ API Error: {str(e)}"
