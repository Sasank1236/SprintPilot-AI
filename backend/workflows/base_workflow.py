"""
SprintPilot AI
workflows/base_workflow.py

Purpose
-------
Defines the base workflow used by every AI workflow.

Responsibilities
----------------
- Workflow logging
- Workflow execution
- Shared utilities
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from core.logging import logger


class BaseWorkflow(ABC):
    """
    Abstract workflow.
    """

    def __init__(self) -> None:
        logger.info(
            "%s initialized.",
            self.__class__.__name__,
        )

    @abstractmethod
    def execute(
        self,
        input_data: Any,
    ) -> Any:
        """
        Execute workflow.
        """
        raise NotImplementedError