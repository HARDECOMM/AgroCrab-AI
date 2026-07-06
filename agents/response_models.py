"""
==========================================================
AgroCrab Response Models

Structured outputs returned by specialist agents.

Every AI response is validated using Pydantic before
being returned to the Coordinator.
==========================================================
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class CropRecommendation(BaseModel):
    """
    Structured response returned by Crop Advisor Agent.
    """

    recommended_crop: str = Field(
        description="Best crop recommendation."
    )

    suitability: str = Field(
        description="Suitability level."
    )

    confidence: float = Field(
        ge=0,
        le=1,
        description="Confidence score."
    )

    reason: str = Field(
        description="Explanation."
    )


class WeatherAnalysis(BaseModel):
    """
    Structured response returned by Weather Agent.
    """

    summary: str

    rainfall_forecast: str

    planting_advice: str


class EconomicsReport(BaseModel):
    """
    Structured response returned by Economics Agent.
    """

    estimated_cost: float

    estimated_revenue: float

    estimated_profit: float

    roi: str


class MarketReport(BaseModel):
    """
    Structured response returned by Market Agent.
    """

    crop: str

    estimated_price: str

    price_trend: str

    demand_level: str

    recommendation: str


class PlantHealthReport(BaseModel):
    """
    Structured response returned by PlantHealth Agent.
    """

    possible_disease: str
    confidence: float
    urgency: str
    recommendation: str