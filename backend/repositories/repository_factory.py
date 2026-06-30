"""
SprintPilot AI
repositories/repository_factory.py

Purpose
-------
Creates the appropriate repository implementation
based on application configuration.
"""

from core.config import settings
from repositories.base_repository import BaseRepository
from repositories.json_repository import JsonRepository


def get_repository() -> BaseRepository:
    """
    Returns the configured repository implementation.
    """

    if settings.STORAGE_BACKEND.lower() == "json":
        return JsonRepository()

    raise ValueError(
        f"Unsupported storage backend: {settings.STORAGE_BACKEND}"
    )