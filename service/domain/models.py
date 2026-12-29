"""Business data: stations, routes and rebalancing plan."""

from dataclasses import dataclass
from enum import StrEnum


class StopAction(StrEnum):
    PICKUP = "pickup"
    DROPOFF = "dropoff"


@dataclass(frozen=True)
class Station:
    name: str
    latitude: float
    longitude: float
    capacity: int
    bike_count: int


@dataclass(frozen=True)
class Depot:
    latitude: float
    longitude: float


type Place = Station | Depot


@dataclass(frozen=True)
class StationNeed:
    station: Station
    action: StopAction
    bike_count: int


@dataclass(frozen=True)
class RouteStop:
    station: Station
    action: StopAction
    bike_count: int
    arrival_minute: int
    load_after: int


@dataclass(frozen=True)
class TruckRoute:
    truck_number: int
    start_load: int
    stops: tuple[RouteStop, ...]


@dataclass(frozen=True)
class PlanMetrics:
    distance_km: float
    duration_minutes: int
    bikes_moved: int
    stations_fixed: int
    stations_skipped: int


@dataclass(frozen=True)
class RoutePlan:
    routes: tuple[TruckRoute, ...]
    metrics: PlanMetrics
    baseline_metrics: PlanMetrics
    skipped_stations: tuple[Station, ...]
