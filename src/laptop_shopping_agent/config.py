from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Laptop Shopping Agent"
    environment: Literal["development", "test", "production"] = "development"
    debug: bool = False
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/laptop_agent"
    qdrant_url: str = "http://localhost:6333"
    model_provider: str = "local"
    model_name: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()

