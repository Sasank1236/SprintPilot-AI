"""
SprintPilot AI
models/issue.py

Purpose
-------
Represents an engineering issue from any supported source.

Supported Sources
-----------------
- GitHub Issues
- Customer Feedback
- Support Tickets
- Emails
- Slack Messages (future)

The Issue Agent enriches this object with AI-generated
classification, severity, business impact and sprint planning
recommendations.
"""

from pydantic import ConfigDict, Field

from core.base import BaseEntity
from core.enums import IssueType, Priority, Severity, SourceType


class Issue(BaseEntity):
    """
    Canonical engineering issue model.
    """

    title: str = Field(
        ...,
        min_length=3,
        max_length=200,
        description="Short issue title."
    )

    description: str = Field(
        default="",
        description="Detailed issue description."
    )

    source: SourceType

    source_reference: str | None = Field(
        default=None,
        description="Original source identifier."
    )

    issue_type: IssueType = IssueType.BUG

    severity: Severity = Severity.MEDIUM

    priority: Priority = Priority.MEDIUM

    reporter: str | None = None

    suggested_assignee: str | None = None

    business_impact: str = ""

    customer_impact: str = ""

    ai_summary: str = ""

    duplicate_of: str | None = None

    duplicate_confidence: float = Field(
        default=0.0,
        ge=0.0,
        le=1.0,
    )

    generated_task_ids: list[str] = Field(
        default_factory=list,
        description="Tasks generated from this issue."
    )

    labels: list[str] = Field(default_factory=list)

    metadata: dict = Field(default_factory=dict)

    model_config = ConfigDict(
        validate_assignment=True,
        extra="forbid",
    )