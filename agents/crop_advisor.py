"""
==========================================================
AgroCrab Crop Advisor Agent

Specialist AI agent responsible for crop recommendations.

Responsibilities

✓ Recommend suitable crops
✓ Explain recommendations
✓ Estimate suitability
✓ Return structured response
==========================================================
"""

from __future__ import annotations

from agents.base_agent import BaseAgent
from agents.response_models import CropRecommendation


class CropAdvisorAgent(BaseAgent):
    """
    AI specialist for crop recommendations.
    """

    @property
    def system_prompt(self) -> str:

        return """
You are AgroCrab's Crop Advisor.

Your ONLY responsibility is recommending the most
suitable crop for the farmer.

When making recommendations, consider:

- Location
- Farm size
- Planting season
- Soil conditions (if available)
- User objective
- Climate suitability

Use agricultural best practices and realistic
recommendations.

Return structured data matching the provided schema.

Do not explain your reasoning.

Do not return Markdown.

Do not include any additional text.
"""

    def run(
        self,
        user_message: str,
    ) -> CropRecommendation:
        """
        Generate a structured crop recommendation.
        """

        return self.generate_structured(
            user_message=user_message,
            response_model=CropRecommendation,
        )