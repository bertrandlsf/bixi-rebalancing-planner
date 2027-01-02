"""Estimates the distance and duration of trips, and the time spent at each stop."""

from collections.abc import Sequence
from math import asin, cos, radians, sin, sqrt

from domain.models import Place, StationNeed

EARTH_RADIUS_KM = 6371
DETOUR_FACTOR = 1.4
AVERAGE_SPEED_KMH = 25
MINUTES_PER_STOP = 3
MINUTES_PER_BIKE = 1


def compute_distance_km(start: Place, end: Place) -> float:
    start_latitude = radians(start.latitude)
    end_latitude = radians(end.latitude)
    latitude_gap = end_latitude - start_latitude
    longitude_gap = radians(end.longitude - start.longitude)

    curve = (
        sin(latitude_gap / 2) ** 2
        + cos(start_latitude) * cos(end_latitude) * sin(longitude_gap / 2) ** 2
    )
    straight_line_km = 2 * EARTH_RADIUS_KM * asin(sqrt(curve))
    return straight_line_km * DETOUR_FACTOR


def compute_travel_minutes(distance_km: float) -> float:
    return distance_km / AVERAGE_SPEED_KMH * 60


def build_travel_matrix(places: Sequence[Place]) -> list[list[float]]:
    matrix = []
    for start in places:
        row = []
        for end in places:
            distance_km = compute_distance_km(start, end)
            row.append(compute_travel_minutes(distance_km))
        matrix.append(row)
    return matrix


def compute_stop_minutes(need: StationNeed) -> int:
    return MINUTES_PER_STOP + need.bike_count * MINUTES_PER_BIKE


def compute_arrival_minutes(
    visit_order: Sequence[int],
    needs: Sequence[StationNeed],
    travel_matrix: Sequence[Sequence[float]],
) -> list[float]:
    arrival_minutes = []
    clock_minutes = 0
    current_position = 0
    for next_position in visit_order:
        # 1. Drive: the clock moves by the travel time
        clock_minutes += travel_matrix[current_position][next_position]
        arrival_minutes.append(clock_minutes)

        # 2. Serve: the clock moves by the stop time
        clock_minutes += compute_stop_minutes(needs[next_position - 1])
        current_position = next_position
    return arrival_minutes


def compute_route_minutes(
    visit_order: Sequence[int],
    needs: Sequence[StationNeed],
    travel_matrix: Sequence[Sequence[float]],
) -> float:
    if not visit_order:
        return 0

    last_position = visit_order[-1]
    last_arrival = compute_arrival_minutes(visit_order, needs, travel_matrix)[-1]
    last_stop_minutes = compute_stop_minutes(needs[last_position - 1])
    return_minutes = travel_matrix[last_position][0]
    return last_arrival + last_stop_minutes + return_minutes
