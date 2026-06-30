"""
SprintPilot AI
models/analytics.py

Purpose
-------
Represents an analytics snapshot generated
by the Analytics Agent.
"""

from datetime import date

from pydantic import ConfigDict, Field

from core.base import BaseEntity


class Analytics(BaseEntity):
    """
    Analytics snapshot.
    """

    snapshot_date: date

    sprint_id: str | None = None

    total_tasks: int = Field(default=0, ge=0)

    completed_tasks: int = Field(default=0, ge=0)

    blocked_tasks: int = Field(default=0, ge=0)

    overdue_tasks: int = Field(default=0, ge=0)

    average_velocity: float = Field(default=0.0, ge=0)

    completion_rate: float = Field(
        default=0.0,
        ge=0,
        le=100,
    )

    priority_distribution: dict[str, int] = Field(
        default_factory=dict
    )

    issue_distribution: dict[str, int] = Field(
        default_factory=dict
    )

    ai_summary: str = ""

    recommendations: list[str] = Field(
        default_factory=list
    )

    model_config = ConfigDict(
        validate_assignment=True,
        extra="forbid",
    )