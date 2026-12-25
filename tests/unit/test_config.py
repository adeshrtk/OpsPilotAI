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
