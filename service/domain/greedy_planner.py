"""Plans routes by always going to the nearest useful station."""

from collections.abc import Sequence

from domain.models import StationNeed, StopAction
from domain.travel import compute_route_minutes


def can_serve_need(need: StationNeed, load: int, truck_capacity: int) -> bool:
    if need.action == StopAction.PICKUP:
        return load + need.bike_count <= truck_capacity

    return need.bike_count <= load


def find_nearest_position(
    travel_minutes: Sequence[float], allowed_positions: Sequence[int]
) -> int | None:
    nearest_position = None
    for position in allowed_positions:
        if nearest_position is None or travel_minutes[position] < travel_minutes[nearest_position]:
            nearest_position = position
    return nearest_position


def find_allowed_positions(
    needs: Sequence[StationNeed], visited_positions: set[int], load: int, truck_capacity: int
) -> list[int]:
    allowed_positions = []
    for position, need in enumerate(needs, start=1):
        if position not in visited_positions and can_serve_need(need, load, truck_capacity):
            allowed_positions.append(position)
    return allowed_positions


def compute_load_after(need: StationNeed, load: int) -> int:
    if need.action == StopAction.PICKUP:
        return load + need.bike_count

    return load - need.bike_count


def find_positions_on_time(
    allowed_positions: Sequence[int],
    visit_order: list[int],
    needs: Sequence[StationNeed],
    travel_matrix: Sequence[Sequence[float]],
    shift_minutes: int,
) -> list[int]:
    positions_on_time = []
    for position in allowed_positions:
        possible_route = visit_order + [position]
        route_minutes = compute_route_minutes(possible_route, needs, travel_matrix)
        if route_minutes <= shift_minutes:
            positions_on_time.append(position)
    return positions_on_time


def build_visit_order(
    needs: Sequence[StationNeed],
    travel_matrix: Sequence[Sequence[float]],
    served_positions: set[int],
    load: int,
    truck_capacity: int,
    shift_minutes: int,
) -> list[int]:
    visit_order = []
    current_position = 0
    while True:
        # 1. Choose: the nearest station the truck can help and still be back on time
        unavailable_positions = served_positions | set(visit_order)
        allowed_positions = find_allowed_positions(
            needs, unavailable_positions, load, truck_capacity
        )
        positions_on_time = find_positions_on_time(
            allowed_positions, visit_order, needs, travel_matrix, shift_minutes
        )
        nearest_position = find_nearest_position(travel_matrix[current_position], positions_on_time)
        if nearest_position is None:
            return visit_order

        # 2. Move: the truck changes place and load
        visit_order.append(nearest_position)
        current_position = nearest_position
        load = compute_load_after(needs[nearest_position - 1], load)


def build_visit_orders(
    needs: Sequence[StationNeed],
    travel_matrix: Sequence[Sequence[float]],
    truck_count: int,
    load: int,
    truck_capacity: int,
    shift_minutes: int,
) -> list[list[int]]:
    visit_orders = []
    served_positions = set()
    while len(visit_orders) < truck_count:
        visit_order = build_visit_order(
            needs, travel_matrix, served_positions, load, truck_capacity, shift_minutes
        )
        visit_orders.append(visit_order)
        served_positions.update(visit_order)
    return visit_orders
