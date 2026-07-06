"""
==========================================================
Coordinator Response Parser

Responsible for converting raw Gemini responses
into validated CoordinatorSchema objects.

Responsibilities

✓ Remove Markdown code blocks
✓ Remove extra explanations
✓ Extract JSON
✓ Validate JSON
✓ Raise meaningful errors
==========================================================
"""

from __future__ import annotations

import json
import re

from shared.models import CoordinatorDecision


class ParserError(Exception):
    """
    Raised when the Coordinator response
    cannot be parsed.
    """
    pass


class CoordinatorParser:
    """
    Parses raw Gemini responses.
    """

    @staticmethod
    def clean_text(text: str) -> str:
        """
        Remove markdown code fences and whitespace.
        """

        text = text.strip()

        # Remove ```json
        text = re.sub(r"^```json", "", text, flags=re.IGNORECASE)

        # Remove ```
        text = re.sub(r"```$", "", text)

        return text.strip()

    @staticmethod
    def extract_json(text: str) -> str:
        """
        Extract the first JSON object found
        inside the response.
        """

        match = re.search(
            r"\{.*\}",
            text,
            re.DOTALL
        )

        if not match:
            raise ParserError(
                "No JSON object found."
            )

        return match.group(0)

    @classmethod
    def parse(cls, response_text: str) -> CoordinatorDecision:
        """
        Convert raw LLM response into
        a validated CoordinatorDecision
        """

        try:

            cleaned = cls.clean_text(
                response_text
            )

            json_string = cls.extract_json(
                cleaned
            )

            data = json.loads(
                json_string
            )

            return CoordinatorDecision.model_validate(
                data
            )

        except json.JSONDecodeError as exc:
            raise ParserError(
                f"Invalid JSON:\n{exc}"
            ) from exc

        except Exception as exc:
            raise ParserError(
                str(exc)
            ) from exc