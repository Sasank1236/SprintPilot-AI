"""
Custom exceptions for SprintPilot AI.
"""


class SprintPilotException(Exception):
    """
    Base application exception.
    """

    pass


class RepositoryException(SprintPilotException):
    """
    Raised when repository operations fail.
    """

    pass


class LLMException(SprintPilotException):
    """
    Raised when LLM calls fail.
    """

    pass


class AgentException(SprintPilotException):
    """
    Raised when an AI agent fails.
    """

    pass