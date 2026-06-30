"""
SprintPilot AI
app/dependencies.py

Purpose
-------
Central dependency providers for FastAPI.

This module provides dependency injection
for repositories, services, and future AI agents.
"""

from repositories.base_repository import BaseRepository
from repositories.repository_factory import get_repository


def get_storage_repository() -> BaseRepository:
    """
    Returns the configured storage repository.
    """
    return get_repository()