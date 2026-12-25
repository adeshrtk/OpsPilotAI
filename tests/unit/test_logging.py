import json

from opspilot.core.config import Settings
from opspilot.core.logging import configure_logging, get_logger


def test_console_logging(capsys) -> None:
    settings = Settings(_env_file=None, log_format="console")

    configure_logging(settings)

    logger = get_logger("test")
    logger.info("test_event", incident_id="INC-1001")

    output = capsys.readouterr().out

    assert "test_event" in output
    assert "INC-1001" in output


def test_json_logging(capsys) -> None:
    settings = Settings(_env_file=None, log_format="json")

    configure_logging(settings)

    logger = get_logger("test")
    logger.info("incident_created", incident_id="INC-1002")

    output = capsys.readouterr().out
    event = json.loads(output)

    assert event["event"] == "incident_created"
    assert event["incident_id"] == "INC-1002"
    assert event["level"] == "info"
    assert "timestamp" in event
