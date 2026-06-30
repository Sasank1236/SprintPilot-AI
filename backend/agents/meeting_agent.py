"""
SprintPilot AI
agents/meeting_agent.py
"""

from agents.agent_result import AgentResult
from agents.base_agent import BaseAgent
from contracts.meeting_analysis import MeetingAnalysis
from prompts.meeting_prompt import MEETING_SYSTEM_PROMPT


class MeetingAgent(BaseAgent[MeetingAnalysis]):

    output_model = MeetingAnalysis

    @property
    def system_prompt(self) -> str:
        return MEETING_SYSTEM_PROMPT

    def process(
        self,
        meeting_notes: str,
    ) -> AgentResult[MeetingAnalysis]:

        return self.execute(meeting_notes)