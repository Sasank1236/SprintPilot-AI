"""
SprintPilot AI
models/sprint.py

Purpose
-------
Represents a sprint and its planning metrics.

Unlike traditional sprint models, this entity stores
AI-generated planning insights that are used by the
Sprint Planner Agent and Analytics Agent.
"""

from datetime import date

from pydantic import ConfigDict, Field

from core.base import BaseEntity
from core.enums import SprintStatus


class Sprint(BaseEntity):
    """
    Sprint planning model.
    """

    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Sprint name."
    )

    goal: str = Field(
        default="",
        description="Sprint objective."
    )

    start_date: date

    end_date: date

    status: SprintStatus = SprintStatus.PLANNED

    task_ids: list[str] = Field(
        default_factory=list,
        description="Tasks assigned to this sprint."
    )

    capacity_story_points: int = Field(
        default=0,
        ge=0,
    )

    committed_story_points: int = Field(
        default=0,
        ge=0,
    )

    completed_story_points: int = Field(
        default=0,
        ge=0,
    )

    velocity: float = Field(
        default=0.0,
        ge=0.0,
    )

    completion_percentage: float = Field(
        default=0.0,
        ge=0.0,
        le=100.0,
    )

    blocked_task_count: int = Field(
        default=0,
        ge=0,
    )

    ai_health_score: float = Field(
        default=100.0,
        ge=0.0,
        le=100.0,
    )

    risk_summary: str = ""

    recommendations: list[str] = Field(
        default_factory=list
    )

    model_config = ConfigDict(
        validate_assignment=True,
        extra="forbid",
    )