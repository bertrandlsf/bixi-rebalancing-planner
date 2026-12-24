"""Assemble le service : réglages, sources de stations, porte REST et porte MCP."""

from collections.abc import Mapping

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from adapters.sample_station_feed import SampleStationFeed
from api.error_handlers import register_error_handlers
from api.routes import create_router
from api.security_headers import add_security_headers
from application.plan_parameters import Scenario
from application.station_feed import StationFeed
from mcp_tools.server import create_mcp_app
from settings import Settings
from version import SERVICE_VERSION


def create_app(settings: Settings, station_feeds: Mapping[Scenario, StationFeed]) -> FastAPI:
    # 1. Préparer : la porte MCP fournit le cycle de vie dont FastAPI a besoin
    mcp_app = create_mcp_app(station_feeds)
    service = FastAPI(
        title="BIXI Rebalancing Planner", version=SERVICE_VERSION, lifespan=mcp_app.lifespan
    )

    # 2. Protéger : seule la console peut lire les réponses depuis un navigateur
    service.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.allowed_origin],
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )
    service.middleware("http")(add_security_headers)
    register_error_handlers(service)

    # 3. Brancher : MCP en dernier, car sa racine capte toutes les adresses restantes
    service.include_router(create_router(station_feeds))
    service.mount("/", mcp_app)
    return service


sample_feed = SampleStationFeed()
app = create_app(Settings(), {scenario: sample_feed for scenario in Scenario})
