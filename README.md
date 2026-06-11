# Laptop Shopping Agent

Multi-agent laptop shopping advisor for university students. The repository currently contains the project skeleton and infrastructure; recommendation behavior will be implemented in later milestones.

## Stack

- Python 3.13 and uv
- LangGraph and LangChain Core
- FastAPI and Streamlit
- PostgreSQL and Qdrant
- pytest, Ruff, and mypy

## Setup

```powershell
Copy-Item .env.example .env
$env:UV_CACHE_DIR = ".uv-cache"
uv sync
docker compose up -d
```

## Run

Start the API:

```powershell
$env:UV_CACHE_DIR = ".uv-cache"
uv run uvicorn laptop_shopping_agent.api.app:app --reload
```

Open the prototype UI in another terminal:

```powershell
$env:UV_CACHE_DIR = ".uv-cache"
uv run streamlit run src/laptop_shopping_agent/ui/streamlit_app.py
```

The API health endpoint is available at `http://127.0.0.1:8000/health`.

## Quality checks

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\check.ps1
```

Or run checks individually:

```powershell
uv run ruff check .
uv run mypy src
uv run pytest -q
docker compose config --quiet
```

## Project layout

```text
src/laptop_shopping_agent/
  api/          FastAPI application and routes
  models/       Domain data models
  services/     Model, product, and retrieval boundaries
  ui/           Streamlit prototype
  workflows/    LangGraph state and graphs
tests/          Unit and workflow tests
docs/           Approved designs and implementation plans
```

See the approved design in `docs/superpowers/specs/2026-06-11-ai-laptop-shopping-agent-design.md`.
