"""REST addresses of the service, under /api/v1."""

from collections.abc import Mapping

from fastapi import APIRouter

from api.schemas import HealthResponse, PlanResponse
from application.plan_parameters import PlanParameters, Scenario
from application.plan_rebalancing import plan_rebalancing
from application.station_feed import StationFeed
from version import SERVICE_VERSION


def create_router(station_feeds: Mapping[Scenario, StationFeed]) -> APIRouter:
    router = APIRouter(prefix="/api/v1")

    @router.get("/health")
    async def read_health() -> HealthResponse:
        return HealthResponse(status="ok", version=SERVICE_VERSION)

    @router.post("/plans")
    async def create_plan(parameters: PlanParameters) -> PlanResponse:
        return PlanResponse.from_result(await plan_rebalancing(parameters, station_feeds))

    return router
