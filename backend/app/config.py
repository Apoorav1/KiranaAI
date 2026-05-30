from __future__ import annotations

import logging
import os
from functools import lru_cache

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()


class Settings(BaseModel):
    app_name: str = Field(default="KiranaAI Backend")
    environment: str = Field(default="development")
    debug: bool = Field(default=False)
    api_prefix: str = Field(default="/api")
    host: str = Field(default="0.0.0.0")
    port: int = Field(default=8000)
    database_url: str = Field(default="postgresql+asyncpg://kirana:kirana@postgres:5432/kirana")
    redis_url: str = Field(default="redis://redis:6379/0")
    qdrant_url: str = Field(default="http://qdrant:6333")
    qdrant_collection: str = Field(default="kirana_memory")
    neo4j_uri: str = Field(default="bolt://neo4j:7687")
    neo4j_username: str = Field(default="neo4j")
    neo4j_password: str = Field(default="kirana-graph")
    openai_api_key: str | None = None
    anthropic_api_key: str | None = None
    weather_api_base: str = Field(default="https://api.open-meteo.com/v1/forecast")
    default_store_id: str = Field(default="default-store")
    evaluation_threshold: float = Field(default=0.72)
    log_level: str = Field(default="INFO")

    @classmethod
    def from_env(cls) -> "Settings":
        data = {
            "app_name": os.getenv("APP_NAME", "KiranaAI Backend"),
            "environment": os.getenv("ENVIRONMENT", "development"),
            "debug": os.getenv("DEBUG", "false").lower() in {"1", "true", "yes"},
            "api_prefix": os.getenv("API_PREFIX", "/api"),
            "host": os.getenv("HOST", "0.0.0.0"),
            "port": int(os.getenv("PORT", "8000")),
            "database_url": os.getenv("DATABASE_URL", "postgresql+asyncpg://kirana:kirana@postgres:5432/kirana"),
            "redis_url": os.getenv("REDIS_URL", "redis://redis:6379/0"),
            "qdrant_url": os.getenv("QDRANT_URL", "http://qdrant:6333"),
            "qdrant_collection": os.getenv("QDRANT_COLLECTION", "kirana_memory"),
            "neo4j_uri": os.getenv("NEO4J_URI", "bolt://neo4j:7687"),
            "neo4j_username": os.getenv("NEO4J_USERNAME", "neo4j"),
            "neo4j_password": os.getenv("NEO4J_PASSWORD", "kirana-graph"),
            "openai_api_key": os.getenv("OPENAI_API_KEY"),
            "anthropic_api_key": os.getenv("ANTHROPIC_API_KEY"),
            "weather_api_base": os.getenv("WEATHER_API_BASE", "https://api.open-meteo.com/v1/forecast"),
            "default_store_id": os.getenv("DEFAULT_STORE_ID", "default-store"),
            "evaluation_threshold": float(os.getenv("EVALUATION_THRESHOLD", "0.72")),
            "log_level": os.getenv("LOG_LEVEL", "INFO"),
        }
        return cls(**data)

    def configure_logging(self) -> None:
        logging.basicConfig(
            level=getattr(logging, self.log_level.upper(), logging.INFO),
            format="%(asctime)s %(levelname)s %(name)s %(message)s",
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    settings = Settings.from_env()
    settings.configure_logging()
    return settings
