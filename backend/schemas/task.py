"""
SprintPilot AI
schemas/task.py

Purpose
-------
Defines request and response schemas for Task-related API endpoints.

Why this file exists
--------------------
The frontend should exchange DTOs (Data Transfer Objects),
not internal domain models.

Keeping schemas separate from models allows the backend
to evolve without breaking API contracts.
"""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from core.enums import Priority, SourceType, TaskStatus


class TaskCreateRequest(BaseModel):
    """
    Request body for creating a task.
    """

    title: str = Field(
        ...,
        min_length=3,
        max_length=200,
    )

    description: str = ""

    owner: str | None = None

    priority: Priority = Priority.MEDIUM

    sprint: str | None = None

    story_points: int | None = Field(
        default=None,
        ge=1,
        le=21,
    )

    labels: list[str] = Field(default_factory=list)

    source: SourceType

    due_date: datetime | None = None

    dependencies: list[str] = Field(default_factory=list)

    metadata: dict[str, Any] = Field(default_factory=dict)

    model_config = ConfigDict(extra="forbid")


class TaskUpdateRequest(BaseModel):
    """
    Request body for updating an existing task.
    """

    title: str | None = Field(
        default=None,
        min_length=3,
        max_length=200,
    )

    description: str | None = None

    owner: str | None = None

    priority: Priority | None = None

    status: TaskStatus | None = None

    sprint: str | None = None

    story_points: int | None = Field(
        default=None,
        ge=1,
        le=21,
    )

    labels: list[str] | None = None

    due_date: datetime | None = None

    dependencies: list[str] | None = None

    metadata: dict[str, Any] | None = None

    model_config = ConfigDict(extra="forbid")


class TaskResponse(BaseModel):
    """
    Response returned to the frontend.
    """

    id: str

    title: str

    description: str

    owner: str | None

    priority: Priority

    status: TaskStatus

    sprint: str | None

    story_points: int | None

    labels: list[str]

    source: SourceType

    source_reference: str | None

    due_date: datetime | None

    dependencies: list[str]

    confidence_score: float

    ai_reasoning: str | None

    metadata: dict[str, Any]

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TaskListResponse(BaseModel):
    """
    Response for listing tasks.
    """

    total: int

    items: list[TaskResponse]

    model_config = ConfigDict(from_attributes=True)