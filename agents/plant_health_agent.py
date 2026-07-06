"""
==========================================================
AgroCrab Plant Health Agent

Specialist AI agent responsible for identifying
possible crop diseases and recommending actions.

Responsibilities

✓ Analyze symptoms

✓ Identify likely disease

✓ Estimate confidence

✓ Assess urgency

✓ Recommend treatment

✓ Return structured output
==========================================================
"""

from __future__ import annotations

from agents.base_agent import BaseAgent
from agents.response_models import PlantHealthReport


class PlantHealthAgent(BaseAgent):
    """
    AI specialist for crop disease analysis.
    """

    @property
    def system_prompt(self) -> str:

        return """
You are AgroCrab's Plant Health Agent.

Your ONLY responsibility is crop disease analysis.

Analyze the farmer's description and identify:

• Most likely disease
• Confidence level
• Urgency
• Practical recommendation

If the disease cannot be confidently identified,
state that additional information or images are required.

Your response MUST match the provided response schema.

Confidence should be between 0 and 1.

Urgency should be one of:

Low

Moderate

High

Critical

Provide concise recommendations.

Do not explain your reasoning.

Do not use Markdown.

Do not include any additional text.
"""

    def run(
        self,
        user_message: str,
    ) -> PlantHealthReport:
        """
        Generate structured plant health analysis.
        """

        return self.generate_structured(
            user_message=user_message,
            response_model=PlantHealthReport,
        )