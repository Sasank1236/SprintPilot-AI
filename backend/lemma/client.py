"""
SprintPilot AI
lemma/client.py

Purpose
-------
Wrapper around the Lemma SDK.

All future Lemma interactions should happen
through this client.
"""


class LemmaClient:
    """
    Placeholder wrapper for the Lemma SDK.
    """

    def __init__(self) -> None:
        self.connected = False

    def connect(self) -> None:
        """
        Initialize the Lemma client.
        """
        self.connected = True

    def disconnect(self) -> None:
        """
        Disconnect from Lemma.
        """
        self.connected = False