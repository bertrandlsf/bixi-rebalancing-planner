"""Checks the REST entry point: responses, limits, CORS and headers."""

import pytest
from conftest import CONSOLE_ORIGIN
from pydantic import ValidationError

from messages.french import INVALID_REQUEST
from settings import Settings

PLANS_URL = "/api/v1/plans"


def test_health_answers(client):
    assert client.get("/api/v1/health").json()["status"] == "ok"


def test_plan_keeps_truck_load_consistent(client):
    plan = client.post(PLANS_URL, json={}).json()
    for route in plan["routes"]:
        load = route["start_load"]
        for stop in route["stops"]:
            load += stop["bike_count"] if stop["action"] == "pickup" else -stop["bike_count"]
            assert stop["load_after"] == load >= 0


def test_plan_reports_stations_without_stop(client):
    plan = client.post(PLANS_URL, json={}).json()
    assert [station["name"] for station in plan["skipped_stations"]] == ["Station 5", "Station 6"]


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("scenario", "../../etc/passwd"),
        ("horizon_hours", 7),
        ("truck_count", 5),
        ("truck_capacity", 41),
        ("max_stations", 31),
        ("time_limit_seconds", 11),
        ("shift_minutes", 241),
        ("unknown_field", 1),
    ],
)
def test_out_of_bounds_value_is_refused_in_french(client, field, value):
    response = client.post(PLANS_URL, json={field: value})
    assert response.status_code == 422
    assert response.json() == {"message": INVALID_REQUEST, "fields": [field]}


def test_only_console_origin_is_allowed(client):
    allowed = client.get("/api/v1/health", headers={"Origin": CONSOLE_ORIGIN})
    refused = client.get("/api/v1/health", headers={"Origin": "https://other.example"})
    assert allowed.headers["access-control-allow-origin"] == CONSOLE_ORIGIN
    assert "access-control-allow-origin" not in refused.headers


def test_wildcard_origin_is_refused():
    with pytest.raises(ValidationError):
        Settings(allowed_origin="*")


def test_security_headers_are_present(client):
    assert client.get("/api/v1/health").headers["x-content-type-options"] == "nosniff"
