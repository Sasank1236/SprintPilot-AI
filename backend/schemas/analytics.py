"""
SprintPilot AI
schemas/analytics.py

Purpose
-------
Analytics API response schemas.
"""

from pydantic import BaseModel, ConfigDict


class AnalyticsResponse(BaseModel):
    """
    Analytics dashboard response.
    """

    total_tasks: int

    completed_tasks: int

    blocked_tasks: int

    overdue_tasks: int

    average_velocity: float

    completion_rate: float

    priority_distribution: dict[str, int]

    issue_distribution: dict[str, int]

    ai_summary: str

    recommendations: list[str]

    model_config = ConfigDict(from_attributes=True)