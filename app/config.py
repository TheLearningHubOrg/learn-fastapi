"""Typed settings loaded from environment variables (prefix ``APP_``)."""

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="APP_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    name: str = "Learn FastAPI Starter"
    version: str = "1.0.0"
    environment: Literal["development", "test", "production"] = "development"
    api_prefix: str = "/api/v1"
    # SecretStr keeps the key out of repr(), logs and tracebacks.
    api_key: SecretStr = SecretStr("change-me")
    cors_origins: list[str] = ["http://localhost:5173"]
    max_page_size: int = Field(default=100, ge=1, le=1000)
    seed_demo_data: bool = True


@lru_cache
def get_settings() -> Settings:
    """Build the settings once per process; later calls return the cached object."""
    return Settings()
