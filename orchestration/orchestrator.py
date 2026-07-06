"""
==========================================================
AgroCrab Orchestrator

Coordinates execution of specialist AI agents.

Responsibilities

✓ Instantiate agents
✓ Execute requested agents
✓ Collect outputs
✓ Handle failures

==========================================================
"""

from __future__ import annotations

from orchestration.models import AgentResult
from orchestration.registry import AGENT_REGISTRY

from shared.logger import logger


class Orchestrator:
    """
    Executes one or more specialist agents.
    """

    def __init__(self):
        logger.info(
            "Orchestrator initialized."
        )

    def execute(
        self,
        agents: list[str],
        user_message: str,
    ) -> list[AgentResult]:
        """
        Execute all requested specialist agents.

        Parameters
        ----------
        agents : list[str]
            List of agent names selected by the Coordinator.

        user_message : str
            Original farmer request.

        Returns
        -------
        list[AgentResult]
            Structured results from every successfully
            executed specialist agent.
        """

        results: list[AgentResult] = []

        for agent_name in agents:

            logger.info(
                "Executing agent: %s",
                agent_name,
            )

            agent_class = AGENT_REGISTRY.get(
                agent_name
            )

            if agent_class is None:

                logger.warning(
                    "Unknown agent requested: %s",
                    agent_name,
                )

                continue

            try:

                agent = agent_class()

                output = agent.run(
                    user_message
                )

                results.append(
                    AgentResult(
                        agent=agent_name,
                        output=output,
                    )
                )

            except Exception as exc:

                logger.exception(
                    "Agent '%s' failed.",
                    agent_name,
                )

                results.append(
                    AgentResult(
                        agent=agent_name,
                        output={
                            "error": str(exc)
                        },
                    )
                )

        logger.info(
            "Executed %d agent(s).",
            len(results),
        )

        return results