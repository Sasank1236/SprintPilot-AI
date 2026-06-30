"""
SprintPilot AI
services/providers/gemini_provider.py

Purpose
-------
Gemini implementation of BaseProvider.
"""

from google import generativeai as genai

from core.config import settings
from services.providers.base_provider import BaseProvider


class GeminiProvider(BaseProvider):
    """
    Google Gemini implementation.
    """

    def __init__(self) -> None:

        genai.configure(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        response = self.model.generate_content(
            [
                system_prompt,
                user_prompt,
            ]
        )

        return response.text