# BIXI Rebalancing Planner

[Lire en français](README.fr.md)

Forecasts which BIXI stations will run empty or full and plans the truck routes that fix it, for bike-share teams.

**Try it:** [console](https://bixi-rebalancing-planner.pages.dev) · [API documentation](https://bixi-rebalancing-api.vercel.app/docs)<br>
**Status:** a first route planner works and is tested, for one or several trucks; the online demo still shows a made-up plan while the solver is being built<br>
**Built with:** Python, FastAPI, MCP, React, TypeScript, Leaflet

![The console: a map of Montréal with one truck's route, and the list of its stops. The plan shown is made up.](docs/images/console.png)

## A full station is as useless as an empty one

At an empty station, riders find no bike. At a full one, they find no free dock to return theirs. Bikes pile up in some places while others run out, so the team moving them has to decide where to send each truck, and in what order.

## The closest station is not always the first stop

Here is one of the project's tests. A truck that holds 20 bikes leaves the depot empty. Each stop takes 3 minutes, plus 1 minute per bike.

| Station | Minutes from the depot | Need |
|---|---|---|
| 1 | 6 | take 7 bikes |
| 2 | 2 | leave 5 bikes |
| 3 | 9 | take 4 bikes |

Station 2 is the closest, but it needs bikes and the truck has none. The planner picks the nearest station the truck can help:

| Stop | Arrival | Bikes on board after |
|---|---|---|
| Station 1 | minute 6 | 7 |
| Station 3 | minute 19 | 11 |
| Station 2 | minute 30 | 6 |

The truck is back at the depot at minute 40. If the shift lasts only 39 minutes, the planner drops station 2, because the truck would return too late.

## People and AI assistants go through the same door

![The console calls the REST API and AI assistants call the MCP tool; both go through the application layer, which uses the planning rules and the station data.](docs/images/architecture.svg)

The web console calls the REST API, AI assistants call the MCP tool, and both reach the planner through `application/`.

| Folder | Role |
|---|---|
| `service/api/` | REST addresses, responses and error messages |
| `service/mcp_tools/` | Read-only tool for AI assistants |
| `service/application/` | One function per action, with the limits on every input |
| `service/domain/` | Station needs, travel times and truck routes, with no network or file access |
| `service/adapters/` | Where the station data comes from |
| `console/` | Web page with the map and the list of stops |
| `pipeline/` | Trip processing and forecast, run offline; its steps are still to be written |

## Every choice has a price

- **One shared application layer** instead of letting the API and the MCP tool call the planner directly: a limit, such as 4 trucks at most, can't be skipped through one of the two. It adds one more layer to read.
- **A truck serves a station's whole need or skips it**, instead of moving part of the bikes: the coming solver will follow the same rule, so the two can be compared fairly. Some bikes that could have moved stay where they are.
- **An MCP server that keeps no session in memory** instead of one that remembers each client: any copy of the service can answer any request. Each request has to carry everything it needs.

## Run it

You need [Git](https://git-scm.com/), [uv](https://docs.astral.sh/uv/) (it installs Python 3.12 if needed) and [Node](https://nodejs.org/) 22.12 or later.

Get the project:

```bash
git clone https://github.com/bertrandlsf/bixi-rebalancing-planner
cd bixi-rebalancing-planner
```

Start the service, in a first terminal:

```bash
cd service
uv run uvicorn main:app --reload
```

Start the console, in a second terminal opened in the project folder:

```bash
cd console
echo "VITE_API_BASE_URL=http://localhost:8000" > .env.development
npm install
npm run dev
```

Open http://localhost:5173: a map of Montréal shows a route with four made-up stations, and the list of stops is below. The interface is in French for now.

## Settings

These two addresses are not secret. Write them without a final slash.

| Variable | Where | Purpose |
|---|---|---|
| `ALLOWED_ORIGIN` | Service | Address of the console allowed to call the API, `http://localhost:5173` by default |
| `VITE_API_BASE_URL` | Console | Address of the API, required to build the online version |

## API

| Method | Path | Role |
|---|---|---|
| GET | `/api/v1/health` | Says if the service is running, and its version |
| POST | `/api/v1/plans` | Returns a plan: routes, stops, bikes moved and distance |
| MCP | `/mcp` | Tool `plan_rebalancing`, with the same inputs and limits as `/api/v1/plans` |

To try every input, open http://localhost:8000/docs while the service is running. To connect an AI assistant that accepts MCP servers over HTTP, give it the address http://localhost:8000/mcp.

## Test it

The service, from the project folder:

```bash
cd service
uv run pytest
```

The console, from the project folder:

```bash
cd console
npm test
```

There are 51 tests for the service and 2 for the console. Each pull request also runs the style checks, a search for known vulnerabilities and leaked secrets, and a build of the Docker image.

## Where it stands

**Works today:** bikes needed at each station, travel times, routes for one or several trucks within a shift, and the console, REST API and MCP tool, online with a made-up plan.

**Next:** the optimized solver, live BIXI station data, then a forecast built from several years of public trips.

## Credits

Made by [Bertrand Li Sui Fong](https://github.com/bertrandlsf). Independent student project, not affiliated with BIXI Montréal. Data: BIXI Montréal (CC-BY 4.0). Map: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Code under the [MIT license](LICENSE).
