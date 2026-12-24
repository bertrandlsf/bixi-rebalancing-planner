"""Prépare un service de test branché sur une fausse source de stations."""

from collections.abc import Iterator

import pytest
from fake_station_feed import FakeStationFeed
from fastapi.testclient import TestClient

from application.plan_parameters import Scenario
from domain.models import Station
from main import create_app
from settings import Settings

CONSOLE_ORIGIN = "https://console.example"
TEST_STATIONS = tuple(
    Station(f"Station {position}", 45.5, -73.5, capacity=20, bike_count=10)
    for position in range(1, 7)
)


@pytest.fixture
def client() -> Iterator[TestClient]:
    feed = FakeStationFeed(TEST_STATIONS)
    service = create_app(
        Settings(allowed_origin=CONSOLE_ORIGIN), {scenario: feed for scenario in Scenario}
    )
    with TestClient(service, base_url="https://service.example") as test_client:
        yield test_client
