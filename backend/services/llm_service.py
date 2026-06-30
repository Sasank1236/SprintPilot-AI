"""
SprintPilot AI
services/llm_service.py

Purpose
-------
High-level abstraction for all LLM interactions.

Responsibilities
----------------
- Provider abstraction
- Logging
- Structured output validation
- Automatic Pydantic model parsing
"""

from __future__ import annotations

from typing import Type, TypeVar

from pydantic import BaseModel, ValidationError

from core.logging import logger
from services.providers.provider_factory import get_provider
from utils.json_utils import extract_json


T = TypeVar("T", bound=BaseModel)


class LLMService:
    """
    Central language model service.
    """

    def __init__(self) -> None:
        self.provider = get_provider()

    def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        """
        Generate plain text.
        """

        logger.info("Calling LLM provider.")

        response = self.provider.generate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )

        logger.info("LLM response received.")

        return response

    def generate_structured(
        self,
        output_model: Type[T],
        system_prompt: str,
        user_prompt: str,
    ) -> T:
        """
        Generate validated structured output.
        """

        response = self.generate_text(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )

        data = extract_json(response)

        try:
            return output_model.model_validate(data)

        except ValidationError as exc:
            logger.exception(exc)
            raise