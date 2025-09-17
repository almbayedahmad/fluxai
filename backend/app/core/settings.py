from __future__ import annotations

from functools import lru_cache

try:
    from pydantic_settings import BaseSettings  # v2
except Exception:
    from pydantic import BaseSettings  # fallback


class Settings(BaseSettings):
    APP_NAME: str = "FLUXAI v2.1"
    DEBUG: bool = False
    CORS_ORIGINS: list[str] = ["*"]
    MAX_UPLOAD_MB: int = 20
    ENABLE_SPANS_PIPELINE: bool = False

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
