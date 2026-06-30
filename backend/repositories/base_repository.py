"""
SprintPilot AI
repositories/base_repository.py

Purpose
-------
Defines the abstract storage contract that every storage
backend must implement.

Any repository (JSON, Lemma, PostgreSQL, MongoDB, etc.)
must inherit from BaseRepository.

Benefits
--------
- Storage backend can be swapped without changing services
- Encourages SOLID design (Dependency Inversion)
- Makes testing easier with mock repositories
"""

from abc import ABC, abstractmethod
from typing import Any


class BaseRepository(ABC):
    """
    Abstract repository interface.
    """

    @abstractmethod
    def create(self, collection: str, data: dict[str, Any]) -> dict[str, Any]:
        """
        Create a new record.
        """
        raise NotImplementedError

    @abstractmethod
    def get_all(self, collection: str) -> list[dict[str, Any]]:
        """
        Return all records.
        """
        raise NotImplementedError

    @abstractmethod
    def get_by_id(
        self,
        collection: str,
        item_id: str,
    ) -> dict[str, Any] | None:
        """
        Retrieve one record.
        """
        raise NotImplementedError

    @abstractmethod
    def update(
        self,
        collection: str,
        item_id: str,
        data: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Update a record.
        """
        raise NotImplementedError

    @abstractmethod
    def delete(
        self,
        collection: str,
        item_id: str,
    ) -> bool:
        """
        Delete a record.
        """
        raise NotImplementedError