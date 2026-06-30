"""
SprintPilot AI
services/providers/base_provider.py

Purpose
-------
Defines the abstract interface for all Large Language Model
providers.

Every provider implementation must inherit from BaseProvider.
"""

from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """
    Abstract base class for all LLM providers.
    """

    @abstractmethod
    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        """
        Generate a response from the provider.

        Args:
            system_prompt:
                Instruction prompt.

            user_prompt:
                User supplied content.

        Returns
        -------
        Generated text.
        """
        raise NotImplementedError