"""Contrat que toute source de stations respecte : flux en direct, reprise d'été ou faux de test."""

from typing import Protocol

from domain.models import Station


class StationFeed(Protocol):
    async def read_stations(self) -> tuple[Station, ...]: ...
