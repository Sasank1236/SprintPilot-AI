"""
SprintPilot AI
core/responses.py

Purpose
-------
Shared API response models used across the application.

Why this file exists
--------------------
Using a consistent response structure makes the frontend
simpler and improves API maintainability.
"""

from typing import Any

from pydantic import BaseModel, ConfigDict


class ApiResponse(BaseModel):
    """
    Standard success response.
    """

    success: bool = True

    message: str

    data: Any | None = None

    model_config = ConfigDict(extra="forbid")


class ErrorResponse(BaseModel):
    """
    Standard error response.
    """

    success: bool = False

    message: str

    errors: Any | None = None

    model_config = ConfigDict(extra="forbid")