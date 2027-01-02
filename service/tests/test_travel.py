"""Checks the estimated distance and duration between two stations."""

import pytest

from domain.models import Depot, Station, StationNeed, StopAction
from domain.travel import (
    build_travel_matrix,
    compute_arrival_minutes,
    compute_distance_km,
    compute_route_minutes,
    compute_stop_minutes,
    compute_travel_minutes,
)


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


def test_matrix_can_start_with_the_depot():
    depot = Depot(45.48, -73.57)
    matrix = build_travel_matrix([depot] + create_three_stations())
    assert len(matrix) == 4
    # From the depot to the first station
    assert matrix[0][1] == pytest.approx(7.5, abs=0.1)
    # From the first to the second station
    assert matrix[1][2] == pytest.approx(3.7, abs=0.1)


def test_stop_takes_longer_with_more_bikes():
    station = create_station_at(45.50, -73.57)
    assert compute_stop_minutes(StationNeed(station, StopAction.PICKUP, 7)) == 10
    assert compute_stop_minutes(StationNeed(station, StopAction.DROPOFF, 5)) == 8


def test_clock_counts_driving_and_stops():
    station = create_station_at(45.50, -73.57)
    needs = [
        StationNeed(station, StopAction.PICKUP, 7),
        StationNeed(station, StopAction.DROPOFF, 5),
        StationNeed(station, StopAction.PICKUP, 4),
    ]
    travel_matrix = [
        [0, 6, 2, 9],
        [6, 0, 5, 3],
        [2, 5, 0, 4],
        [9, 3, 4, 0],
    ]
    assert compute_arrival_minutes([1, 3, 2], needs, travel_matrix) == [6, 19, 30]


def test_route_includes_the_return_to_the_depot():
    station = create_station_at(45.50, -73.57)
    needs = [StationNeed(station, StopAction.PICKUP, 7)]
    travel_matrix = [[0, 6], [5, 0]]
    assert compute_route_minutes([1], needs, travel_matrix) == 21


def test_route_without_stops_takes_no_time():
    assert compute_route_minutes([], [], [[0]]) == 0
