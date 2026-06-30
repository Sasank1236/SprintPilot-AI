"""
SprintPilot AI
workflows/meeting_workflow.py

Purpose
-------
Processes meeting notes through multiple AI agents
to produce structured sprint work.
"""

from agents.meeting_agent import MeetingAgent
from agents.priority_agent import PriorityAgent
from agents.task_agent import TaskAgent
from workflows.base_workflow import BaseWorkflow


class MeetingWorkflow(BaseWorkflow):
    """
    Multi-agent workflow for meeting processing.
    """

    def __init__(self) -> None:
        super().__init__()

        self.meeting_agent = MeetingAgent()
        self.priority_agent = PriorityAgent()
        self.task_agent = TaskAgent()

    def execute(
        self,
        meeting_notes: str,
    ):
        """
        Execute the meeting processing pipeline.
        """

        meeting_result = self.meeting_agent.process(
            meeting_notes
        )

        priority_result = self.priority_agent.process(
            str(meeting_result.data)
        )

        task_result = self.task_agent.process(
            str(meeting_result.data)
        )

        return {
            "meeting": meeting_result,
            "priority": priority_result,
            "tasks": task_result,
        }