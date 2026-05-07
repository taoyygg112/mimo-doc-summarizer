"""
MiMo API Client Wrapper
Handles authentication and communication with the Xiaomi MiMo API.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class MiMoClient:
    """Client for interacting with the Xiaomi MiMo API."""

    BASE_URL = "https://api.xiaomimimo.com/v1"
    DEFAULT_MODEL = "MiMo-7B-RL"

    def __init__(self, api_key: str = None, model: str = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY")
        self.model = model or os.getenv("MIMO_MODEL", self.DEFAULT_MODEL)
        self.max_tokens = int(os.getenv("MAX_TOKENS", 2048))

        if not self.api_key:
            raise ValueError(
                "MiMo API key is required. Set MIMO_API_KEY environment variable "
                "or pass api_key to MiMoClient()."
            )

        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.BASE_URL,
        )

    def chat(self, system_prompt: str, user_message: str, temperature: float = 0.7) -> dict:
        """
        Send a chat completion request to MiMo API.

        Args:
            system_prompt: The system instruction for the model
            user_message: The user's message/document
            temperature: Sampling temperature (0.0 - 1.0)

        Returns:
            dict with 'content', 'tokens_used', 'model' keys
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                max_tokens=self.max_tokens,
                temperature=temperature,
            )

            content = response.choices[0].message.content
            tokens_used = response.usage.total_tokens if response.usage else 0

            return {
                "success": True,
                "content": content,
                "tokens_used": tokens_used,
                "model": self.model,
            }

        except Exception as e:
            return {
                "success": False,
                "content": None,
                "error": str(e),
                "tokens_used": 0,
                "model": self.model,
            }
