"""
==========================================================
AgroCrab Agent Parser

Shared parser used by every specialist AI agent.

Responsibilities

✓ Remove Markdown
✓ Extract JSON
✓ Parse JSON
✓ Validate Pydantic models
==========================================================
"""

from __future__ import annotations

import json
import re
from typing import Type

from pydantic import BaseModel


class AgentParser:

    @staticmethod
    def parse(
        raw_response: str,
        model: Type[BaseModel],
    ) -> BaseModel:
        """
        Parse Gemini output into the requested Pydantic model.
        """

        # Remove Markdown code fences
        cleaned = re.sub(
            r"```json|```",
            "",
            raw_response,
            flags=re.IGNORECASE
        ).strip()

        # Extract JSON object
        match = re.search(
            r"\{.*\}",
            cleaned,
            flags=re.DOTALL
        )

        if not match:
            raise ValueError(
                "No JSON object found in response."
            )

        data = json.loads(
            match.group()
        )

        return model.model_validate(
            data
        )