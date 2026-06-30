"""
SprintPilot AI
services/providers/openai_provider.py

Purpose
-------
Placeholder implementation for OpenAI.

This allows switching providers without modifying
the service or agent layers.
"""

from services.providers.base_provider import BaseProvider


class OpenAIProvider(BaseProvider):
    """
    Placeholder OpenAI implementation.
    """

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        raise NotImplementedError(
            "OpenAI provider is not implemented yet."
        )