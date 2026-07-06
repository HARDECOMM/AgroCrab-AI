"""
==========================================================
AgroCrab Agent Registry

Central registry for all specialist agents.

Responsibilities

✓ Register available agents
✓ Instantiate agents
✓ Provide lookup by name

==========================================================
"""

from agents.crop_advisor import CropAdvisorAgent
from agents.weather_agent import WeatherAgent
from agents.economics_agent import EconomicsAgent
from agents.market_agent import MarketAgent
from agents.plant_health_agent import PlantHealthAgent


AGENT_REGISTRY = {
    "crop_advisor": CropAdvisorAgent,
    "weather": WeatherAgent,
    "economics": EconomicsAgent,
    "market": MarketAgent,
    "plant_health": PlantHealthAgent,
}