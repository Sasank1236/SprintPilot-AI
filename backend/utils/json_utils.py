"""
SprintPilot AI
utils/json_utils.py

Purpose
-------
Utilities for safely extracting and parsing JSON returned
by Large Language Models.
"""

from __future__ import annotations

import json
import re
from typing import Any


class JsonParseError(Exception):
    """
    Raised when JSON cannot be extracted from an LLM response.
    """


def extract_json(text: str) -> dict[str, Any]:
    """
    Extract and parse JSON from an LLM response.

    Supports:

    - Plain JSON
    - Markdown fenced JSON
    - Text surrounding JSON

    Parameters
    ----------
    text:
        Raw LLM response.

    Returns
    -------
    dict

    Raises
    ------
    JsonParseError
    """

    cleaned = text.strip()

    cleaned = re.sub(
        r"^```(?:json)?",
        "",
        cleaned,
        flags=re.IGNORECASE,
    )

    cleaned = re.sub(
        r"```$",
        "",
        cleaned,
    ).strip()

    start = cleaned.find("{")
    end = cleaned.rfind("}")

    if start == -1 or end == -1:
        raise JsonParseError(
            "No JSON object found in response."
        )

    json_string = cleaned[start : end + 1]

    try:
        return json.loads(json_string)

    except json.JSONDecodeError as exc:
        raise JsonParseError(
            f"Invalid JSON returned: {exc}"
        ) from exc