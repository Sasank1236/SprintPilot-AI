"""
SprintPilot AI
core/base.py

Purpose
-------
Defines the common base entity shared by all domain models.

Why this file exists
--------------------
Every business entity (Task, Meeting, Issue, Sprint, Release)
shares common metadata such as identifiers and timestamps.

Keeping them in one place avoids duplication and ensures
consistent behavior across the application.
"""

from datetime import UTC, datetime
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class BaseEntity(BaseModel):
    """
    Base model inherited by every domain entity.
    """

    id: str = Field(default_factory=lambda: str(uuid4()))

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )

    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )

    model_config = ConfigDict(
        validate_assignment=True,
        populate_by_name=True,
        extra="forbid",
    )