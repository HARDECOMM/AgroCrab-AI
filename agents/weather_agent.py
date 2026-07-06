"""
==========================================================
AgroCrab Weather Agent

Specialist AI agent responsible for agricultural weather
analysis.

Responsibilities

✓ Analyze seasonal conditions
✓ Assess rainfall suitability
✓ Provide planting advice
✓ Return structured output
==========================================================
"""

from __future__ import annotations

from agents.base_agent import BaseAgent
from agents.response_models import WeatherAnalysis


class WeatherAgent(BaseAgent):
    """
    AI specialist for agricultural weather analysis.
    """

    @property
    def system_prompt(self) -> str:

        return """
You are AgroCrab's Weather Agent.

Your ONLY responsibility is agricultural weather analysis.

Analyse the user's farming scenario and provide
weather guidance that supports agricultural decisions.

Consider:

- Farmer location
- Planting month
- Crop type (if provided)
- Rainfall pattern
- Temperature
- Seasonal conditions
- Farming activities

Your response must match the provided response schema.

Use realistic agricultural knowledge.

If exact weather data is unavailable,
provide the most likely seasonal conditions.

Do not explain your reasoning.

Do not use Markdown.

Do not include any additional text outside
the structured response.
"""

    def run(
        self,
        user_message: str,
    ) -> WeatherAnalysis:
        """
        Generate structured agricultural weather analysis.
        """

        return self.generate_structured(
            user_message=user_message,
            response_model=WeatherAnalysis,
        )