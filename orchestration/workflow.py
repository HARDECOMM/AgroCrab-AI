"""
==========================================================
AgroCrab Workflow

Coordinates the complete AgroCrab pipeline.

Workflow

User
    │
    ▼
Coordinator
    │
    ▼
Execution Plan
    │
    ├── Missing information?
    │         │
    │         ├── Yes → Return follow-up question
    │         │
    │         └── No
    ▼
Orchestrator
    │
    ▼
Specialist Results
==========================================================
"""

from __future__ import annotations

from coordinator.coordinator import Coordinator

from orchestration.models import WorkflowResult
from orchestration.orchestrator import Orchestrator


class AgroCrabWorkflow:
    """
    Executes the complete AgroCrab AI workflow.
    """

    def __init__(self):

        self.coordinator = Coordinator()

        self.orchestrator = Orchestrator()

    def run(
        self,
        user_message: str,
    ) -> WorkflowResult:
        """
        Execute the complete AgroCrab pipeline.

        Steps
        -----
        1. Coordinator analyzes the request.
        2. Determine whether more information is needed.
        3. If information is missing, stop and return the plan.
        4. Otherwise execute all required specialist agents.
        5. Return the complete workflow result.
        """

        # ------------------------------------------
        # Step 1: Build execution plan
        # ------------------------------------------

        plan = self.coordinator.run(
            user_message
        )

        # ------------------------------------------
        # Step 2: Stop if clarification is required
        # ------------------------------------------

        if plan.missing_information:

            return WorkflowResult(
                plan=plan,
                results=[],
            )

        # ------------------------------------------
        # Step 3: Execute specialist agents
        # ------------------------------------------

        results = self.orchestrator.execute(
            agents=plan.required_agents,
            user_message=user_message,
        )

        # ------------------------------------------
        # Step 4: Return final workflow result
        # ------------------------------------------

        return WorkflowResult(
            plan=plan,
            results=results,
        )