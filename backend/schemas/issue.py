"""
SprintPilot AI
schemas/issue.py

Purpose
-------
Request and response schemas for Issue APIs.
"""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from core.enums import SourceType


class IssueProcessRequest(BaseModel):
    """
    Request body for issue processing.
    """

    title: str = Field(
        ...,
        min_length=3,
        max_length=200,
    )

    description: str = Field(
        ...,
        min_length=5,
    )

    source: SourceType

    reporter: str | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)

    model_config = ConfigDict(extra="forbid")


class IssueResponse(BaseModel):
    """
    Response after AI issue processing.
    """

    issue_id: str

    issue_type: str

    severity: str

    priority: str

    business_impact: str

    customer_impact: str

    suggested_assignee: str | None

    duplicate_detected: bool

    duplicate_issue_id: str | None

    generated_task_ids: list[str]

    model_config = ConfigDict(from_attributes=True)