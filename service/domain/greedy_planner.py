"""Plans routes by always going to the nearest useful station."""

from collections.abc import Sequence

from domain.models import StationNeed, StopAction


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
