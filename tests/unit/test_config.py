import pytest
from pydantic import ValidationError

from opspilot.core.config import Settings


def test_default_settings() -> None:
    settings = Settings(_env_file=None)

    assert settings.app_name == "OpsPilot AI"
    assert settings.environment == "development"
    assert settings.log_level == "INFO"
    assert settings.log_format == "console"


def test_environment_variable_overrides_default(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("OPSPILOT_ENVIRONMENT", "testing")
    monkeypatch.setenv("OPSPILOT_LOG_LEVEL", "DEBUG")

    settings = Settings(_env_file=None)

    assert settings.environment == "testing"
    assert settings.log_level == "DEBUG"


def test_log_level_is_normalized() -> None:
    settings = Settings(_env_file=None, log_level="warning")

    assert settings.log_level == "WARNING"


def test_invalid_log_level_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, log_level="INVALID")


def test_invalid_environment_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, environment="invalid")  # type: ignore[arg-type]


def test_api_key_is_masked() -> None:
    settings = Settings(
        _env_file=None,
        openai_api_key="test-secret-key",
    )

    assert settings.openai_api_key is not None
    assert "test-secret-key" not in str(settings.openai_api_key)


def test_default_model_configuration() -> None:
    settings = Settings(_env_file=None)

    assert settings.default_model_provider == "openai"
    assert settings.default_model_temperature == 0.0
    assert settings.model_timeout_seconds == 60.0
    assert settings.model_max_retries == 2
    assert settings.openai_model == "gpt-4.1-mini"
    assert settings.ollama_model == "llama3.1"


def test_model_configuration_from_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("OPSPILOT_DEFAULT_MODEL_PROVIDER", "ollama")
    monkeypatch.setenv("OPSPILOT_MODEL_TIMEOUT_SECONDS", "90")
    monkeypatch.setenv("OPSPILOT_MODEL_MAX_RETRIES", "3")

    settings = Settings(_env_file=None)

    assert settings.default_model_provider == "ollama"
    assert settings.model_timeout_seconds == 90.0
    assert settings.model_max_retries == 3


def test_agent_model_overrides() -> None:
    settings = Settings(
        _env_file=None,
        agent_model_overrides={
            "supervisor": "gpt-4.1-mini",
            "monitoring": "llama3.1",
        },
        agent_provider_overrides={
            "supervisor": "openai",
            "monitoring": "ollama",
        },
    )

    assert settings.agent_model_overrides["supervisor"] == "gpt-4.1-mini"
    assert settings.agent_provider_overrides["monitoring"] == "ollama"


def test_invalid_temperature_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, default_model_temperature=3.0)


def test_negative_timeout_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, model_timeout_seconds=-1)


def test_invalid_provider_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            default_model_provider="invalid",  # type: ignore[arg-type]
        )
