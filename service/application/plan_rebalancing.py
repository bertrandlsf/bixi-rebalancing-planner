"""The "compute a plan" action, the only way into the solver for REST and MCP."""

from collections.abc import Mapping
from dataclasses import dataclass
from time import perf_counter

from application.plan_parameters import PlanParameters, Scenario
from application.station_feed import StationFeed
from domain.models import RoutePlan
from domain.sample_plan import build_sample_plan
from messages.french import DATA_CREDIT, PLAN_ASSUMPTIONS


@dataclass(frozen=True)
class PlanResult:
    plan: RoutePlan
    assumptions: tuple[str, ...]
    data_credit: str
    computed_in_ms: int


async def plan_rebalancing(
    parameters: PlanParameters, station_feeds: Mapping[Scenario, StationFeed]
) -> PlanResult:
    started_at = perf_counter()
    stations = await station_feeds[parameters.scenario].read_stations()
    plan = build_sample_plan(stations[: parameters.max_stations])
    return PlanResult(
        plan=plan,
        assumptions=PLAN_ASSUMPTIONS,
        data_credit=DATA_CREDIT,
        computed_in_ms=round((perf_counter() - started_at) * 1000),
    )
