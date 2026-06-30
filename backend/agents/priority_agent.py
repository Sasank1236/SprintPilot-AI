"""
SprintPilot AI
agents/priority_agent.py
"""

from agents.agent_result import AgentResult
from agents.base_agent import BaseAgent
from contracts.priority_analysis import PriorityAnalysis
from prompts.priority_prompt import PRIORITY_SYSTEM_PROMPT


class PriorityAgent(BaseAgent[PriorityAnalysis]):

    output_model = PriorityAnalysis

    @property
    def system_prompt(self) -> str:
        return PRIORITY_SYSTEM_PROMPT

    def process(
        self,
        meeting_summary: str,
    ) -> AgentResult[PriorityAnalysis]:

        return self.execute(meeting_summary)