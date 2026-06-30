"""
SprintPilot AI
core/logging.py

Purpose
-------
Centralized logging configuration for the application.

All modules should import the shared `logger`
from this module instead of creating their own
logging instances.

Benefits
--------
- Consistent log formatting
- Console and file logging
- Easy integration with cloud logging later
- Single configuration point
"""

import sys
from pathlib import Path

from loguru import logger

from core.config import settings

# Ensure logs directory exists
LOG_DIRECTORY = Path("logs")
LOG_DIRECTORY.mkdir(exist_ok=True)

# Remove default logger
logger.remove()

# Console logger
logger.add(
    sys.stdout,
    level=settings.LOG_LEVEL,
    colorize=True,
    format=(
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> "
        "- <level>{message}</level>"
    ),
)

# File logger
logger.add(
    LOG_DIRECTORY / "application.log",
    level=settings.LOG_LEVEL,
    rotation="10 MB",
    retention="10 days",
    compression="zip",
    enqueue=True,
)

__all__ = ["logger"]