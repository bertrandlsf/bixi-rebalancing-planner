"""Checks the choices of the greedy planner."""

from domain.greedy_planner import (
    build_visit_order,
    build_visit_orders,
    can_serve_need,
    find_allowed_positions,
    find_nearest_position,
)
from domain.models import Station, StationNeed, StopAction

TRUCK_CAPACITY = 20


def create_need(action: StopAction, bike_count: int) -> StationNeed:
    station = Station("Station test", 45.52, -73.58, 20, 10)
    return StationNeed(station, action, bike_count)


def test_pickup_can_fill_the_truck_exactly():
    need = create_need(StopAction.PICKUP, 7)
    assert can_serve_need(need, 13, TRUCK_CAPACITY) is True


def test_pickup_cannot_overfill_the_truck():
    need = create_need(StopAction.PICKUP, 7)
    assert can_serve_need(need, 14, TRUCK_CAPACITY) is False


def test_dropoff_can_empty_the_truck_exactly():
    need = create_need(StopAction.DROPOFF, 5)
    assert can_serve_need(need, 5, TRUCK_CAPACITY) is True


def test_dropoff_needs_enough_bikes_on_board():
    need = create_need(StopAction.DROPOFF, 5)
    assert can_serve_need(need, 4, TRUCK_CAPACITY) is False


def test_nearest_allowed_position_is_chosen():
    travel_minutes = [0, 9, 4, 6]
    assert find_nearest_position(travel_minutes, [1, 2, 3]) == 2
    assert find_nearest_position(travel_minutes, [1, 3]) == 3


def test_no_allowed_position_gives_none():
    assert find_nearest_position([0, 9, 4, 6], []) is None


def create_three_needs() -> list[StationNeed]:
    return [
        create_need(StopAction.PICKUP, 7),
        create_need(StopAction.DROPOFF, 5),
        create_need(StopAction.PICKUP, 4),
    ]


def test_empty_truck_can_only_pick_up():
    assert find_allowed_positions(create_three_needs(), set(), 0, TRUCK_CAPACITY) == [1, 3]


def test_visited_station_is_not_allowed_again():
    assert find_allowed_positions(create_three_needs(), {1}, 7, TRUCK_CAPACITY) == [2, 3]


TRAVEL_MATRIX = [
    [0, 6, 2, 9],
    [6, 0, 5, 3],
    [2, 5, 0, 4],
    [9, 3, 4, 0],
]


def build_test_route(needs: list[StationNeed], shift_minutes: int) -> list[int]:
    return build_visit_order(needs, TRAVEL_MATRIX, set(), 0, TRUCK_CAPACITY, shift_minutes)


def test_truck_goes_to_the_nearest_useful_station():
    assert build_test_route(create_three_needs(), 120) == [1, 3, 2]


def test_truck_stays_when_it_cannot_help():
    assert build_test_route([create_need(StopAction.DROPOFF, 5)], 120) == []


def test_truck_is_back_before_the_shift_ends():
    assert build_test_route(create_three_needs(), 40) == [1, 3, 2]
    assert build_test_route(create_three_needs(), 39) == [1, 3]


def test_second_truck_serves_what_the_first_one_left():
    needs = [
        create_need(StopAction.PICKUP, 7),
        create_need(StopAction.PICKUP, 5),
        create_need(StopAction.PICKUP, 4),
    ]
    assert build_visit_orders(needs, TRAVEL_MATRIX, 1, 0, TRUCK_CAPACITY, 30) == [[2, 3]]
    assert build_visit_orders(needs, TRAVEL_MATRIX, 2, 0, TRUCK_CAPACITY, 30) == [[2, 3], [1]]
