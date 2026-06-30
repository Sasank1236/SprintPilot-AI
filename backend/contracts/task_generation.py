"""
SprintPilot AI
contracts/task_generation.py

Purpose
-------
Output contract returned by the TaskAgent.
"""

from pydantic import BaseModel, ConfigDict, Field

from models.task import Task


class TaskGeneration(BaseModel):
    """
    Generated sprint tasks.
    """

    tasks: list[Task] = Field(default_factory=list)

    model_config = ConfigDict(extra="forbid")