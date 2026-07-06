"""
==========================================================
AgroCrab Workflow Models

Shared models for orchestration.

Responsibilities

✓ Represent specialist outputs
✓ Represent complete workflow results

==========================================================
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel

from shared.models import CoordinatorDecision


class AgentResult(BaseModel):
    """
    Result returned by a single specialist agent.
    """

    agent: str

    output: Any


class WorkflowResult(BaseModel):
    """
    Complete workflow execution result.
    """

    plan: CoordinatorDecision

    results: list[AgentResult]