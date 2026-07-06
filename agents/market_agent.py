"""
==========================================================
AgroCrab Market Agent

Specialist AI agent responsible for agricultural
market analysis.

Responsibilities

✓ Estimate market price

✓ Analyze demand

✓ Analyze price trends

✓ Recommend selling strategy

✓ Return structured output
==========================================================
"""

from __future__ import annotations

from agents.base_agent import BaseAgent
from agents.response_models import MarketReport


class MarketAgent(BaseAgent):
    """
    AI specialist for agricultural market analysis.
    """

    @property
    def system_prompt(self) -> str:

        return """
You are AgroCrab's Market Agent.

Your ONLY responsibility is agricultural market analysis.

Analyze the farmer's request and estimate:

• Current market price
• Market demand
• Price trend
• Best selling advice

If real-time market data is unavailable,
make realistic estimates based on
typical Nigerian agricultural markets.

Use reasonable assumptions.

Your response MUST match the provided response schema.

Definitions:

Estimated Price
- Typical selling price.

Price Trend
- Increasing
- Stable
- Decreasing

Demand Level
- Low
- Moderate
- High

Recommendation
- Practical advice for the farmer.

Be concise.

Do not explain your reasoning.

Do not use Markdown.

Do not include any additional text.
"""

    def run(
        self,
        user_message: str,
    ) -> MarketReport:
        """
        Generate structured market analysis.
        """

        return self.generate_structured(
            user_message=user_message,
            response_model=MarketReport,
        )