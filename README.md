# BIXI Rebalancing Planner

A system that forecasts which BIXI bike-share stations will run empty or full, then plans truck routes to fix it.

**Status:** skeleton. The plan shown is made up; the real solver comes in the next step.

## Run the project

You need [uv](https://docs.astral.sh/uv/) and Node 22.12 or later.

Service, in a first terminal:

```bash
cd service
uv run uvicorn main:app --reload
```

Console, in a second terminal:

```bash
cd console
echo "VITE_API_BASE_URL=http://localhost:8000" > .env.development
npm install
npm run dev
```

The console opens at http://localhost:5173 and the API documentation at http://localhost:8000/docs.

## Test

```bash
cd service && uv run pytest
cd console && npm test
```

## Structure

| Folder | Purpose |
|---|---|
| `service/` | REST API and MCP tools (Python, FastAPI) |
| `console/` | Web interface (React, TypeScript) |
| `pipeline/` | Trip processing and forecast, offline |

## Credits

Independent student project, not affiliated with BIXI Montréal. Data: BIXI Montréal (CC-BY 4.0). Code under the MIT license.
