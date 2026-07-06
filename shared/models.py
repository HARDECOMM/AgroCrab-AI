"""
==========================================================
AgroCrab Shared Models

These models are shared across every module
inside AgroCrab.

Future agents should NEVER exchange raw dictionaries.

Instead, they exchange Pydantic models.
==========================================================
"""

from __future__ import annotations

from enum import Enum
from typing import List

from pydantic import BaseModel, Field


# ==========================================================
# Intent Types
# ==========================================================

class IntentType(str, Enum):
    """
    Supported user intents.

    More intents will be added
    in future sprints.
    """

    FARM_PLANNING = "farm_planning"

    CROP_SELECTION = "crop_selection"

    WEATHER = "weather"

    MARKET = "market"

    FARM_BUDGET = "farm_budget"

    DISEASE_DIAGNOSIS = "disease_diagnosis"

    GENERAL_QUESTION = "general_question"

    UNKNOWN = "unknown"


# ==========================================================
# User Request
# ==========================================================

class UserRequest(BaseModel):
    """
    Raw request coming from the user.
    """

    message: str = Field(
        ...,
        description="Original user message."
    )


# ==========================================================
# Coordinator Output
# ==========================================================

class CoordinatorDecision(BaseModel):
    """
    Planner output.

    This model tells AgroCrab
    what to do next.
    """

    intent: IntentType

    confidence: float = Field(
        ge=0.0,
        le=1.0
    )

    required_agents: List[str]

    missing_information: List[str]

    next_question: str


# ==========================================================
# Generic Agent Response
# ==========================================================

class AgentResponse(BaseModel):
    """
    Base response returned
    by specialist agents.

    Future agents will inherit
    from this model.
    """

    success: bool = True

    agent_name: str

    message: str