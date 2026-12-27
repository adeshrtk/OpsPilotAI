
from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

ModelProvider = Literal["openai", "ollama"]


class Settings(BaseSettings):
    """Central application configuration loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_prefix="OPSPILOT_",
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        validate_default=True,
    )

    # Application
    app_name: str = "OpsPilot AI"
    app_version: str = "0.1.0"
    environment: Literal[
        "development", "testing", "staging", "production"
    ] = "development"

    # Logging
    log_level: str = "INFO"
    log_format: Literal["console", "json"] = "console"

    # Database
    database_url: str = "sqlite+aiosqlite:///./data/opspilot.db"

    # Default model configuration
    default_model_provider: ModelProvider = "openai"
    default_model_temperature: float = Field(default=0.0, ge=0.0, le=2.0)
    model_timeout_seconds: float = Field(default=60.0, gt=0.0)
    model_max_retries: int = Field(default=2, ge=0, le=10)

    # OpenAI
    openai_api_key: SecretStr | None = None
    openai_model: str = "gpt-4.1-mini"

    # Ollama
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.1"

    # Per-agent configuration overrides
    # Keys are agent identifiers, e.g. "supervisor" or "root_cause".
    agent_model_overrides: dict[str, str] = Field(default_factory=dict)
    agent_provider_overrides: dict[str, ModelProvider] = Field(
        default_factory=dict
    )

    # LangSmith
    langsmith_tracing: bool = False
    langsmith_api_key: SecretStr | None = None
    langsmith_project: str = "opspilot-ai-dev"

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, value: str) -> str:
        normalized = value.upper()
        allowed = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}

        if normalized not in allowed:
            raise ValueError(
                f"Invalid log level '{value}'. Allowed values: {sorted(allowed)}"
            )

        return normalized


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the cached application settings instance."""

    return Settings()
