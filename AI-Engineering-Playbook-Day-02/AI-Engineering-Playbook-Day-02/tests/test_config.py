import pytest
from ai_engineering_playbook.config import Settings


def test_valid_settings():
    result = Settings.from_mapping({"APP_ENV": "production", "LOG_LEVEL": "warning",
                                    "REQUEST_TIMEOUT_SECONDS": "2.5"})
    assert (result.app_env, result.log_level, result.request_timeout_seconds) == (
        "production", "WARNING", 2.5)


@pytest.mark.parametrize("value", ["0", "-1", "not-a-number"])
def test_invalid_timeout(value):
    with pytest.raises(ValueError):
        Settings.from_mapping({"REQUEST_TIMEOUT_SECONDS": value})


def test_invalid_environment():
    with pytest.raises(ValueError, match="Unsupported APP_ENV"):
        Settings.from_mapping({"APP_ENV": "qa"})
