"""
==========================================================
AgroCrab Shared Utilities

Reusable helper functions used across the project.
==========================================================
"""

from __future__ import annotations

import json
import time
from datetime import datetime
from typing import Any


def current_timestamp() -> str:
    """
    Return the current UTC timestamp in ISO format.
    """
    return datetime.utcnow().isoformat()


def clean_text(text: str) -> str:
    """
    Normalize user input by stripping whitespace.
    """
    return " ".join(text.strip().split())


def pretty_json(data: Any) -> str:
    """
    Convert a Python object into formatted JSON.
    """
    return json.dumps(
        data,
        indent=4,
        ensure_ascii=False
    )


class Timer:
    """
    Simple execution timer.

    Example

    timer = Timer()

    ...

    print(timer.elapsed())
    """

    def __init__(self):
        self.start = time.perf_counter()

    def elapsed(self) -> float:
        return round(
            time.perf_counter() - self.start,
            4
        )