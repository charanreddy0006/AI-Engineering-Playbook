"""Validated settings loaded from an explicit mapping or environment."""
from collections.abc import Mapping
from dataclasses import dataclass
import os


@dataclass(frozen=True, slots=True)
class Settings:
    app_env: str = "development"
    log_level: str = "INFO"
    request_timeout_seconds: float = 10.0

    @classmethod
    def from_mapping(cls, values: Mapping[str, str]) -> "Settings":
        app_env = values.get("APP_ENV", "development").strip().lower()
        log_level = values.get("LOG_LEVEL", "INFO").strip().upper()
        try:
            timeout = float(values.get("REQUEST_TIMEOUT_SECONDS", "10"))
        except ValueError as exc:
            raise ValueError("REQUEST_TIMEOUT_SECONDS must be numeric") from exc
        if app_env not in {"development", "test", "staging", "production"}:
            raise ValueError(f"Unsupported APP_ENV: {app_env!r}")
        if log_level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ValueError(f"Unsupported LOG_LEVEL: {log_level!r}")
        if timeout <= 0:
            raise ValueError("REQUEST_TIMEOUT_SECONDS must be greater than zero")
        return cls(app_env, log_level, timeout)

    @classmethod
    def from_environment(cls) -> "Settings":
        keys = ("APP_ENV", "LOG_LEVEL", "REQUEST_TIMEOUT_SECONDS")
        return cls.from_mapping({key: os.environ[key] for key in keys if key in os.environ})
