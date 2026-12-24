"""Contract every station source follows: live feed, summer replay or test fake."""

from typing import Protocol

from domain.models import Station


class StationFeed(Protocol):
    async def read_stations(self) -> tuple[Station, ...]: ...
