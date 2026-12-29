"""Computes how many bikes each station must receive or give."""

from collections.abc import Sequence

from domain.models import Station, StationNeed, StopAction

FULL_THRESHOLD = 0.80
EMPTY_THRESHOLD = 0.20
REFILL_TARGET = 0.35
UNLOAD_TARGET = 0.65


def compute_station_need(station: Station, net_flow: float = 0) -> StationNeed | None:
    expected_count = station.bike_count + round(net_flow)
    projected_count = max(0, min(expected_count, station.capacity))

    refill_target_count = round(station.capacity * REFILL_TARGET)
    unload_target_count = round(station.capacity * UNLOAD_TARGET)

    if projected_count < station.capacity * EMPTY_THRESHOLD:
        return StationNeed(station, StopAction.DROPOFF, refill_target_count - projected_count)

    elif projected_count > station.capacity * FULL_THRESHOLD:
        return StationNeed(station, StopAction.PICKUP, projected_count - unload_target_count)

    else:
        return None


def compute_station_needs(stations: Sequence[Station]) -> list[StationNeed]:
    needs = []
    for station in stations:
        need = compute_station_need(station)
        if need is not None:
            needs.append(need)
    return needs


def get_need_size(need: StationNeed) -> int:
    return need.bike_count


def select_largest_needs(needs: Sequence[StationNeed], max_stations: int) -> list[StationNeed]:
    largest_first = sorted(needs, key=get_need_size, reverse=True)
    return largest_first[:max_stations]
