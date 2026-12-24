"""Checks the MCP entry point: tool list, read-only access and the same limits as REST."""

import pytest

MCP_HEADERS = {"Accept": "application/json, text/event-stream"}


def call_mcp(client, method: str, params: dict) -> dict:
    request = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    response = client.post("/mcp", json=request, headers=MCP_HEADERS)
    assert response.status_code == 200, response.text
    return response.json()["result"]


def call_plan_tool(client, parameters: dict) -> dict:
    arguments = {"parameters": parameters}
    return call_mcp(client, "tools/call", {"name": "plan_rebalancing", "arguments": arguments})


def test_every_tool_is_read_only(client):
    tools = call_mcp(client, "tools/list", {})["tools"]
    assert [tool["name"] for tool in tools] == ["plan_rebalancing"]
    assert all(tool["annotations"]["readOnlyHint"] for tool in tools)


def test_plan_matches_rest_plan(client):
    mcp_plan = call_plan_tool(client, {})["structuredContent"]["plan"]
    rest_plan = client.post("/api/v1/plans", json={}).json()
    assert mcp_plan["metrics"] == rest_plan["metrics"]


@pytest.mark.parametrize("parameters", [{"truck_count": 5}, {"time_limit_seconds": 60}])
def test_limits_apply_through_mcp(client, parameters):
    assert call_plan_tool(client, parameters)["isError"]
