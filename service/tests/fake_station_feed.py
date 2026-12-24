"""Fausse source de stations, choisie par chaque test."""

from domain.models import Station


class FakeStationFeed:
    def __init__(self, stations: tuple[Station, ...]) -> None:
        self.stations = stations

    async def read_stations(self) -> tuple[Station, ...]:
        return self.stations
