"""
SprintPilot AI
services/providers/provider_factory.py

Purpose
-------
Creates the configured LLM provider.
"""

from core.config import settings

from services.providers.base_provider import BaseProvider
from services.providers.gemini_provider import GeminiProvider
from services.providers.openai_provider import OpenAIProvider


def get_provider() -> BaseProvider:
    """
    Return the configured provider.
    """

    provider = settings.LLM_PROVIDER.lower()

    if provider == "gemini":
        return GeminiProvider()

    if provider == "openai":
        return OpenAIProvider()

    raise ValueError(
        f"Unsupported provider: {provider}"
    )