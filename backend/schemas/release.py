"""
SprintPilot AI
schemas/release.py

Purpose
-------
API schemas for release generation.
"""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class GenerateReleaseRequest(BaseModel):
    """
    Request body for generating release notes.
    """

    version: str = Field(
        ...,
        min_length=1,
        max_length=30,
    )

    sprint_id: str

    release_date: date

    model_config = ConfigDict(extra="forbid")


class ReleaseResponse(BaseModel):
    """
    Release response.
    """

    release_id: str

    version: str

    title: str

    summary: str

    features: list[str]

    bug_fixes: list[str]

    improvements: list[str]

    breaking_changes: list[str]

    contributors: list[str]

    markdown_notes: str

    html_notes: str

    model_config = ConfigDict(from_attributes=True)