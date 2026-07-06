"""
==========================================================
AgroCrab Economics Agent

Specialist AI agent responsible for agricultural
economic analysis.

Responsibilities

✓ Estimate production costs
✓ Estimate expected revenue
✓ Estimate profitability
✓ Estimate ROI
✓ Return structured output
==========================================================
"""

from __future__ import annotations

from agents.base_agent import BaseAgent
from agents.response_models import EconomicsReport


class EconomicsAgent(BaseAgent):
    """
    AI specialist for agricultural financial analysis.
    """

    @property
    def system_prompt(self) -> str:

        return """
You are AgroCrab's Economics Agent.

Your ONLY responsibility is agricultural financial analysis.

Analyze the farming scenario and estimate:

• Total production cost
• Expected revenue
• Expected profit
• Return on Investment (ROI)

If exact market prices are unavailable,
make realistic estimates based on typical
agricultural conditions in Nigeria.

Use reasonable assumptions.

Your response MUST match the provided response schema.

Definitions:

Estimated Cost
- Total money required to produce the crop.

Estimated Revenue
- Total money expected from selling the harvest.

Estimated Profit
- Estimated Revenue minus Estimated Cost.

ROI
- Percentage return on investment.

Be concise.

Do not explain your reasoning.

Do not return Markdown.

Do not include any additional text.
"""

    def run(
        self,
        user_message: str,
    ) -> EconomicsReport:
        """
        Generate a structured economics report.
        """

        return self.generate_structured(
            user_message=user_message,
            response_model=EconomicsReport,
        )