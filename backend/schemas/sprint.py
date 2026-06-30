"""
SprintPilot AI
schemas/sprint.py

Purpose
-------
API schemas for sprint planning.
"""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class SprintCreateRequest(BaseModel):
    """
    Request body for creating a sprint.
    """

    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
    )

    goal: str = ""

    start_date: date

    end_date: date

    capacity_story_points: int = Field(
        default=0,
        ge=0,
    )

    model_config = ConfigDict(extra="forbid")


class SprintResponse(BaseModel):
    """
    Response returned to the frontend.
    """

    sprint_id: str

    name: str

    status: str

    completion_percentage: float

    velocity: float

    capacity_story_points: int

    committed_story_points: int

    completed_story_points: int

    blocked_task_count: int

    ai_health_score: float

    recommendations: list[str]

    model_config = ConfigDict(from_attributes=True)