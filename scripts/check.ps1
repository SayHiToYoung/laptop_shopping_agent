$ErrorActionPreference = "Stop"
$env:UV_CACHE_DIR = Join-Path $PSScriptRoot "..\.uv-cache"
$env:DOCKER_CONFIG = Join-Path $PSScriptRoot "..\.docker-config"
New-Item -ItemType Directory -Force -Path $env:DOCKER_CONFIG | Out-Null

uv run ruff check .
uv run mypy src
uv run pytest -q
docker compose config --quiet
