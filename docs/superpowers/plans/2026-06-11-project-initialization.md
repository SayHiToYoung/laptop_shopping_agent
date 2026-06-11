# Project Initialization Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create a runnable Python project skeleton for the laptop shopping agent with dependency management, API and UI entry points, LangGraph state scaffolding, local infrastructure, and baseline quality checks.

**Architecture:** Use a `src/` package organized by domain responsibilities inside one modular monolith. FastAPI exposes the service boundary, Streamlit provides the prototype UI, LangGraph owns workflow state, and Docker Compose supplies PostgreSQL and Qdrant without implementing business behavior yet.

**Tech Stack:** Python 3.13, uv, FastAPI, LangGraph, Pydantic Settings, Streamlit, SQLAlchemy, PostgreSQL, Qdrant, pytest, Ruff, mypy, Docker Compose.

---

### Task 1: Package and configuration baseline

**Files:**
- Create: `pyproject.toml`
- Create: `.python-version`
- Create: `.env.example`
- Create: `.gitignore`
- Create: `src/laptop_shopping_agent/__init__.py`
- Create: `src/laptop_shopping_agent/config.py`
- Test: `tests/test_config.py`

- [ ] Write a test that imports settings and verifies safe development defaults.
- [ ] Run the test and confirm it fails because the package does not exist.
- [ ] Add package metadata, runtime/dev dependencies, and minimal settings implementation.
- [ ] Install dependencies with `uv sync` and confirm the test passes.

### Task 2: FastAPI application and LangGraph scaffold

**Files:**
- Create: `src/laptop_shopping_agent/api/__init__.py`
- Create: `src/laptop_shopping_agent/api/app.py`
- Create: `src/laptop_shopping_agent/api/routes/__init__.py`
- Create: `src/laptop_shopping_agent/api/routes/health.py`
- Create: `src/laptop_shopping_agent/workflows/__init__.py`
- Create: `src/laptop_shopping_agent/workflows/state.py`
- Create: `src/laptop_shopping_agent/workflows/graph.py`
- Test: `tests/api/test_health.py`
- Test: `tests/workflows/test_graph.py`

- [ ] Write failing tests for the health response and a compiled graph that preserves a user message.
- [ ] Run focused tests and confirm missing modules cause failure.
- [ ] Implement the minimal FastAPI route and single-node LangGraph scaffold.
- [ ] Run focused tests and confirm they pass.

### Task 3: Service boundaries and Streamlit shell

**Files:**
- Create: `src/laptop_shopping_agent/models/__init__.py`
- Create: `src/laptop_shopping_agent/services/__init__.py`
- Create: `src/laptop_shopping_agent/services/model_gateway.py`
- Create: `src/laptop_shopping_agent/services/product_provider.py`
- Create: `src/laptop_shopping_agent/services/retrieval.py`
- Create: `src/laptop_shopping_agent/ui/__init__.py`
- Create: `src/laptop_shopping_agent/ui/streamlit_app.py`
- Test: `tests/services/test_interfaces.py`

- [ ] Write failing tests proving the provider interfaces are importable abstract contracts.
- [ ] Implement narrow protocols for model invocation, product lookup, and retrieval.
- [ ] Add a Streamlit shell that clearly states the project is initialized but has no recommendation flow yet.
- [ ] Run service tests and confirm they pass.

### Task 4: Local infrastructure and developer commands

**Files:**
- Create: `compose.yaml`
- Create: `Makefile`
- Create: `README.md`
- Create: `scripts/check.ps1`

- [ ] Define PostgreSQL and Qdrant services with persistent named volumes and health checks.
- [ ] Document setup, environment configuration, API/UI commands, tests, and infrastructure commands.
- [ ] Add one Windows-friendly verification script running Ruff, mypy, and pytest.
- [ ] Validate Compose configuration with `docker compose config`.

### Task 5: Full verification

**Files:**
- Modify only files needed to fix verification defects.

- [ ] Run `uv run ruff check .`.
- [ ] Run `uv run mypy src`.
- [ ] Run `uv run pytest -q`.
- [ ] Run `docker compose config`.
- [ ] Review `git diff --check` and `git status --short` to confirm only initialization files changed.
