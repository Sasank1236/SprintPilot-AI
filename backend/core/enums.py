"""
SprintPilot AI
core/enums.py

Purpose
-------
Defines all shared enumerations used across the application.

Why this file exists
--------------------
Every layer (API, Services, Agents, Repositories, Models)
uses these values.

Keeping them centralized prevents duplicated strings,
improves autocomplete, and ensures consistency.
"""

from enum import Enum


class Priority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class Severity(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class IssueType(str, Enum):
    BUG = "Bug"
    FEATURE = "Feature"
    IMPROVEMENT = "Improvement"
    DOCUMENTATION = "Documentation"
    QUESTION = "Question"


class TaskStatus(str, Enum):
    TODO = "Todo"
    IN_PROGRESS = "In Progress"
    REVIEW = "Review"
    BLOCKED = "Blocked"
    DONE = "Done"


class SprintStatus(str, Enum):
    PLANNED = "Planned"
    ACTIVE = "Active"
    COMPLETED = "Completed"


class RiskLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class SourceType(str, Enum):
    MEETING = "Meeting"
    GITHUB = "GitHub"
    SLACK = "Slack"
    EMAIL = "Email"
    SUPPORT = "Support Ticket"
    CUSTOMER_FEEDBACK = "Customer Feedback"