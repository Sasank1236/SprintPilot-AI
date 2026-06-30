"""
SprintPilot AI
contracts/meeting_analysis.py

Purpose
-------
Defines the validated output contract returned by the
MeetingAgent.

This contract is consumed by downstream agents and
workflows.
"""

from pydantic import BaseModel, ConfigDict, Field

from core.enums import Priority


class ExtractedTask(BaseModel):
    """
    Action item extracted from meeting notes.
    """

    title: str

    description: str

    owner: str | None = None

    priority: Priority = Priority.MEDIUM

    deadline: str | None = None

    story_points: int | None = None

    model_config = ConfigDict(extra="forbid")


class MeetingAnalysis(BaseModel):
    """
    Structured meeting analysis produced by the MeetingAgent.
    """

    summary: str

    tasks: list[ExtractedTask] = Field(default_factory=list)

    risks: list[str] = Field(default_factory=list)

    decisions: list[str] = Field(default_factory=list)

    recommendations: list[str] = Field(default_factory=list)

    model_config = ConfigDict(extra="forbid")