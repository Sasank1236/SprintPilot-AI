"""
SprintPilot AI
agents/agent_result.py

Purpose
-------
Defines the standard response wrapper returned by every AI agent.

The wrapper is generic so the payload remains strongly typed.
"""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field

T = TypeVar("T")


class AgentResult(BaseModel, Generic[T]):
    """
    Generic AI agent response.
    """

    success: bool = True

    agent_name: str

    data: T

    confidence_score: float = Field(
        default=1.0,
        ge=0.0,
        le=1.0,
    )

    execution_time_ms: float = Field(
        default=0.0,
        ge=0.0,
    )

    warnings: list[str] = Field(default_factory=list)

    metadata: dict[str, str] = Field(default_factory=dict)

    generated_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )

    model_config = ConfigDict(
        validate_assignment=True,
        extra="forbid",
    )