"""Stations inventées du squelette, remplacées par le flux BIXI en direct à la section S1."""

from domain.models import Station

SAMPLE_STATIONS = (
    Station("Station fictive A", 45.5230, -73.5817, 20, 19),
    Station("Station fictive B", 45.5168, -73.5695, 23, 21),
    Station("Station fictive C", 45.5088, -73.5610, 19, 1),
    Station("Station fictive D", 45.5017, -73.5673, 27, 2),
)


class SampleStationFeed:
    async def read_stations(self) -> tuple[Station, ...]:
        return SAMPLE_STATIONS
