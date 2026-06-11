.PHONY: install api ui test lint typecheck check infra-up infra-down

install:
	uv sync

api:
	uv run uvicorn laptop_shopping_agent.api.app:app --reload

ui:
	uv run streamlit run src/laptop_shopping_agent/ui/streamlit_app.py

test:
	uv run pytest -q

lint:
	uv run ruff check .

typecheck:
	uv run mypy src

check: lint typecheck test

infra-up:
	docker compose up -d

infra-down:
	docker compose down

