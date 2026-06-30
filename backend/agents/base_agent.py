"""
SprintPilot AI
agents/base_agent.py

Purpose
-------
Abstract base class for all AI agents.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from time import perf_counter
from typing import Generic, Type, TypeVar

from pydantic import BaseModel

from agents.agent_result import AgentResult
from core.logging import logger
from services.llm_service import LLMService

T = TypeVar("T", bound=BaseModel)


class BaseAgent(ABC, Generic[T]):
    """
    Generic base class for all agents.
    """

    output_model: Type[T]

    def __init__(self) -> None:
        self.llm = LLMService()

    @property
    @abstractmethod
    def system_prompt(self) -> str:
        """
        Prompt used by this agent.
        """
        raise NotImplementedError

    def execute(
        self,
        prompt: str,
    ) -> AgentResult[T]:
        """
        Execute the LLM and return a typed AgentResult.
        """

        logger.info(
            "Executing %s",
            self.__class__.__name__,
        )

        start = perf_counter()

        output = self.llm.generate_structured(
            output_model=self.output_model,
            system_prompt=self.system_prompt,
            user_prompt=prompt,
        )

        elapsed = (perf_counter() - start) * 1000

        return AgentResult[T](
            agent_name=self.__class__.__name__,
            data=output,
            execution_time_ms=elapsed,
        )