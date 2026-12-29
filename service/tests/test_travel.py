"""Checks the estimated distance and duration between two stations."""

import pytest

from domain.models import Station
from domain.travel import build_travel_matrix, compute_distance_km, compute_travel_minutes


def create_station_at(latitude: float, longitude: float) -> Station:
    return Station("Station test", latitude, longitude, 20, 10)


def test_distance_follows_the_streets():
    start = create_station_at(45.50, -73.57)
    end = create_station_at(45.51, -73.57)
    assert compute_distance_km(start, end) == pytest.approx(1.557, abs=0.001)


def test_distance_to_same_place_is_zero():
    start = create_station_at(45.50, -73.57)
    assert compute_distance_km(start, start) == 0


def test_travel_minutes_use_average_speed():
    assert compute_travel_minutes(10) == pytest.approx(24)


def create_three_stations() -> list[Station]:
    return [
        create_station_at(45.50, -73.57),
        create_station_at(45.51, -73.57),
        create_station_at(45.53, -73.57),
    ]


def test_matrix_gives_minutes_between_stations():
    matrix = build_travel_matrix(create_three_stations())
    assert matrix[0][0] == 0
    assert matrix[0][1] == pytest.approx(3.7, abs=0.1)


def test_matrix_is_the_same_both_ways():
    matrix = build_travel_matrix(create_three_stations())
    assert matrix[0][2] == pytest.approx(matrix[2][0])
