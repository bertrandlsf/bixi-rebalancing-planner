"""Estimates the distance and duration of a trip between two stations."""

from collections.abc import Sequence
from math import asin, cos, radians, sin, sqrt

from domain.models import Station

EARTH_RADIUS_KM = 6371
DETOUR_FACTOR = 1.4
AVERAGE_SPEED_KMH = 25


def compute_distance_km(start: Station, end: Station) -> float:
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


def build_travel_matrix(stations: Sequence[Station]) -> list[list[float]]:
    matrix = []
    for start in stations:
        row = []
        for end in stations:
            distance_km = compute_distance_km(start, end)
            row.append(compute_travel_minutes(distance_km))
        matrix.append(row)
    return matrix
