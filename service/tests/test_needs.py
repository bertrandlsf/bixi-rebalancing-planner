"""Checks how many bikes a station must receive or give."""

from domain.models import Station, StopAction
from domain.needs import compute_station_need, compute_station_needs, select_largest_needs


def create_station(bike_count: int) -> Station:
    return Station("Station test", 45.52, -73.58, 20, bike_count)


def test_low_station_needs_dropoff():
    need = compute_station_need(create_station(2))
    assert need.action == StopAction.DROPOFF
    assert need.bike_count == 5


def test_normal_station_needs_nothing():
    assert compute_station_need(create_station(10)) is None


def test_full_station_needs_pickup():
    need = compute_station_need(create_station(18))
    assert need.action == StopAction.PICKUP
    assert need.bike_count == 5


def test_station_at_empty_threshold_needs_nothing():
    assert compute_station_need(create_station(4)) is None


def test_station_at_full_threshold_needs_nothing():
    assert compute_station_need(create_station(16)) is None


def test_forecast_can_empty_a_normal_station():
    need = compute_station_need(create_station(10), net_flow=-8)
    assert need.action == StopAction.DROPOFF
    assert need.bike_count == 5


def test_forecast_can_fill_a_normal_station():
    need = compute_station_need(create_station(10), net_flow=+8)
    assert need.action == StopAction.PICKUP
    assert need.bike_count == 5


def test_forecast_cannot_go_below_zero_bikes():
    need = compute_station_need(create_station(2), net_flow=-5)
    assert need.action == StopAction.DROPOFF
    assert need.bike_count == 7


def test_forecast_cannot_go_above_capacity():
    need = compute_station_need(create_station(19), net_flow=+6)
    assert need.action == StopAction.PICKUP
    assert need.bike_count == 7


def test_only_stations_with_a_need_are_kept():
    stations = [create_station(2), create_station(10), create_station(18)]
    needs = compute_station_needs(stations)
    assert len(needs) == 2
    assert needs[0].action == StopAction.DROPOFF
    assert needs[1].action == StopAction.PICKUP


def test_largest_needs_come_first():
    stations = [create_station(3), create_station(0), create_station(2)]
    needs = compute_station_needs(stations)
    selected_needs = select_largest_needs(needs, max_stations=2)
    assert len(selected_needs) == 2
    assert selected_needs[0].bike_count == 7
    assert selected_needs[1].bike_count == 5
