"""
SprintPilot AI
core/config.py

Purpose
-------
Central configuration management for the entire application.

Every module imports the singleton `settings`
instead of reading environment variables directly.

Benefits
--------
- Single source of truth
- Easy testing
- Supports multiple environments
- Type-safe configuration
"""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Global application configuration.
    """

    APP_NAME: str = "SprintPilot AI"

    APP_VERSION: str = "1.0.0"

    APP_ENV: str = "development"

    HOST: str = "127.0.0.1"

    PORT: int = 8000

    LOG_LEVEL: str = "INFO"

    STORAGE_BACKEND: str = "json"

    OPENAI_API_KEY: str = Field(default="")

    GEMINI_API_KEY: str = Field(default="")

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """
    Returns cached application settings.
    """
    return Settings()


settings = get_settings()