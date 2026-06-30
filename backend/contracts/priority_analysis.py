"""
SprintPilot AI
contracts/priority_analysis.py

Purpose
-------
Output contract returned by the PriorityAgent.
"""

from pydantic import BaseModel, ConfigDict

from core.enums import Priority


class PriorityAnalysis(BaseModel):
    """
    AI priority estimation.
    """

    priority: Priority

    reasoning: str

    confidence: float

    model_config = ConfigDict(extra="forbid")