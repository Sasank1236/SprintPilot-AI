"""
SprintPilot AI
models/meeting.py

Purpose
-------
Represents a processed engineering meeting.

A meeting is one of the primary sources of sprint work.
The Meeting Agent extracts summaries, action items,
owners, deadlines and risks from meeting notes.
"""

from datetime import datetime

from pydantic import ConfigDict, Field

from core.base import BaseEntity


class Meeting(BaseEntity):
    """
    Processed meeting information.
    """

    title: str = Field(
        ...,
        min_length=3,
        max_length=200,
        description="Meeting title."
    )

    meeting_date: datetime

    organizer: str | None = None

    participants: list[str] = Field(default_factory=list)

    raw_notes: str = Field(
        ...,
        description="Original meeting transcript or notes."
    )

    summary: str = ""

    action_item_ids: list[str] = Field(
        default_factory=list,
        description="IDs of Tasks generated from this meeting."
    )

    risks: list[str] = Field(default_factory=list)

    decisions: list[str] = Field(default_factory=list)

    tags: list[str] = Field(default_factory=list)

    model_config = ConfigDict(
        validate_assignment=True,
        extra="forbid",
    )