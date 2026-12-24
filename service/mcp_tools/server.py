"""Serveur MCP : outils en lecture seule offerts aux assistants IA."""

from collections.abc import Mapping

from fastmcp import FastMCP
from fastmcp.server.http import StarletteWithLifespan
from mcp.types import ToolAnnotations

from application.plan_parameters import PlanParameters, Scenario
from application.plan_rebalancing import PlanResult
from application.plan_rebalancing import plan_rebalancing as compute_plan
from application.station_feed import StationFeed

PLAN_TOOL_DESCRIPTION = (
    "Calcule un plan de tournées pour rééquilibrer les stations BIXI. "
    "Cet outil planifie seulement : il n'envoie aucun camion et ne modifie rien."
)


def create_mcp_server(station_feeds: Mapping[Scenario, StationFeed]) -> FastMCP:
    server = FastMCP("BIXI Rebalancing Planner", mask_error_details=True)

    @server.tool(description=PLAN_TOOL_DESCRIPTION, annotations=ToolAnnotations(readOnlyHint=True))
    async def plan_rebalancing(parameters: PlanParameters) -> PlanResult:
        return await compute_plan(parameters, station_feeds)

    return server


def create_mcp_app(station_feeds: Mapping[Scenario, StationFeed]) -> StarletteWithLifespan:
    # Sans session en mémoire : l'hébergeur peut envoyer chaque requête à une copie différente.
    return create_mcp_server(station_feeds).http_app(
        path="/mcp", stateless_http=True, json_response=True
    )
