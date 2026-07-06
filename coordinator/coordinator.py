"""
==========================================================
AgroCrab Coordinator Agent

The Coordinator is responsible for planning.

Responsibilities

✓ Understand user intent
✓ Decide required agents
✓ Detect missing information
✓ Ask next question

The Coordinator NEVER answers agricultural questions.
==========================================================
"""

from __future__ import annotations

from google import genai
from google.genai.types import GenerateContentConfig

from config import settings
from coordinator.parser import CoordinatorParser
from coordinator.prompt import COORDINATOR_SYSTEM_PROMPT
from shared.models import CoordinatorDecision


class Coordinator:
    """
    AgroCrab Coordinator Agent.
    """

    def __init__(self) -> None:

        self.client = genai.Client(
            api_key=settings.gemini_api_key
        )

    def run(
        self,
        user_message: str,
    ) -> CoordinatorDecision:
        """
        Analyse a user's request and
        produce a planning decision.
        """

        response = self.client.models.generate_content(

            model=settings.model_name,

            contents=user_message,

            config=GenerateContentConfig(

                system_instruction=COORDINATOR_SYSTEM_PROMPT,

                temperature=settings.temperature,

                max_output_tokens=settings.max_output_tokens,

                top_p=settings.top_p,

            )

        )

        parsed = CoordinatorParser.parse(
            response.text
        )

        return CoordinatorDecision(
            intent=parsed.intent,
            confidence=parsed.confidence,
            required_agents=parsed.required_agents,
            missing_information=parsed.missing_information,
            next_question=parsed.next_question
        )