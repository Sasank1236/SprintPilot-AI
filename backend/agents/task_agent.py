"""
SprintPilot AI
agents/task_agent.py
"""

from agents.agent_result import AgentResult
from agents.base_agent import BaseAgent
from contracts.task_generation import TaskGeneration
from prompts.task_prompt import TASK_SYSTEM_PROMPT


class TaskAgent(BaseAgent[TaskGeneration]):

    output_model = TaskGeneration

    @property
    def system_prompt(self) -> str:
        return TASK_SYSTEM_PROMPT

    def process(
        self,
        meeting_summary: str,
    ) -> AgentResult[TaskGeneration]:

        return self.execute(meeting_summary)