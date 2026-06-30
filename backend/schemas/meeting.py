"""
SprintPilot AI
schemas/meeting.py

Purpose
-------
Request and response schemas for Meeting APIs.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class MeetingProcessRequest(BaseModel):
    """
    Request body for processing meeting notes.
    """

    title: str = Field(
        ...,
        min_length=3,
        max_length=200,
    )

    organizer: str | None = None

    participants: list[str] = Field(default_factory=list)

    meeting_date: datetime

    notes: str = Field(
        ...,
        min_length=10,
    )

    model_config = ConfigDict(extra="forbid")


class MeetingResponse(BaseModel):
    """
    API response after meeting processing.
    """

    meeting_id: str

    summary: str

    tasks_created: int

    task_ids: list[str]

    risks: list[str]

    decisions: list[str]

    model_config = ConfigDict(from_attributes=True)