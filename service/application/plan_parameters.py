"""Paramètres d'un plan et leurs limites, communs à REST et à MCP."""

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class Scenario(StrEnum):
    LIVE = "live"
    SUMMER_REPLAY = "summer_replay"


class PlanParameters(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    scenario: Scenario = Scenario.LIVE
    horizon_hours: int = Field(default=3, ge=1, le=6)
    truck_count: int = Field(default=1, ge=1, le=4)
    truck_capacity: int = Field(default=20, ge=5, le=40)
    max_stations: int = Field(default=15, ge=5, le=30)
    time_limit_seconds: int = Field(default=5, ge=1, le=10)
    shift_minutes: int = Field(default=120, ge=60, le=240)
