"""Made-up plan for the skeleton, replaced by the real solver in section S1."""

from collections.abc import Sequence

from domain.models import PlanMetrics, RoutePlan, RouteStop, Station, StopAction, TruckRoute

SAMPLE_STOPS = (
    (StopAction.PICKUP, 8, 6),
    (StopAction.PICKUP, 5, 21),
    (StopAction.DROPOFF, 7, 37),
    (StopAction.DROPOFF, 6, 52),
)
SAMPLE_DISTANCE_KM = 9.0
SAMPLE_DURATION_MINUTES = 61


def build_sample_plan(stations: Sequence[Station]) -> RoutePlan:
    # 1. Track: the truck's load changes at every stop
    load = 0
    stops = []
    for station, (action, bike_count, arrival_minute) in zip(stations, SAMPLE_STOPS, strict=False):
        load += bike_count if action is StopAction.PICKUP else -bike_count
        stops.append(RouteStop(station, action, bike_count, arrival_minute, load))

    # 2. Summarize: same figures on both sides, so no made-up gain is suggested
    metrics = PlanMetrics(
        distance_km=SAMPLE_DISTANCE_KM,
        duration_minutes=SAMPLE_DURATION_MINUTES,
        bikes_moved=sum(stop.bike_count for stop in stops if stop.action is StopAction.PICKUP),
        stations_fixed=len(stops),
        stations_skipped=len(stations) - len(stops),
    )
    return RoutePlan(
        routes=(TruckRoute(truck_number=1, start_load=0, stops=tuple(stops)),),
        metrics=metrics,
        baseline_metrics=metrics,
        skipped_stations=tuple(stations[len(stops) :]),
    )
