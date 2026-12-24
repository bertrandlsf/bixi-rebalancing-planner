"""Format public des réponses REST : on peut y ajouter des champs, jamais en retirer."""

from typing import Self

from pydantic import BaseModel, ConfigDict

from application.plan_rebalancing import PlanResult
from domain.models import StopAction


class ApiModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class HealthResponse(ApiModel):
    status: str
    version: str


class StationLocation(ApiModel):
    name: str
    latitude: float
    longitude: float


class StopResponse(ApiModel):
    station: StationLocation
    action: StopAction
    bike_count: int
    arrival_minute: int
    load_after: int


class RouteResponse(ApiModel):
    truck_number: int
    start_load: int
    stops: list[StopResponse]


class MetricsResponse(ApiModel):
    distance_km: float
    duration_minutes: int
    bikes_moved: int
    stations_fixed: int
    stations_skipped: int


class PlanResponse(ApiModel):
    routes: list[RouteResponse]
    metrics: MetricsResponse
    baseline_metrics: MetricsResponse
    skipped_stations: list[StationLocation]
    assumptions: list[str]
    data_credit: str
    computed_in_ms: int

    @classmethod
    def from_result(cls, result: PlanResult) -> Self:
        return cls(
            routes=[RouteResponse.model_validate(route) for route in result.plan.routes],
            metrics=MetricsResponse.model_validate(result.plan.metrics),
            baseline_metrics=MetricsResponse.model_validate(result.plan.baseline_metrics),
            skipped_stations=[
                StationLocation.model_validate(station) for station in result.plan.skipped_stations
            ],
            assumptions=list(result.assumptions),
            data_credit=result.data_credit,
            computed_in_ms=result.computed_in_ms,
        )
