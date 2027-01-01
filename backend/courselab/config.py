"""Configuration contains no checked-in database or provider credentials."""

import os
import secrets
from dataclasses import dataclass, field
from pathlib import Path

from sqlalchemy import URL

_PLACEHOLDER_SECRET_MARKERS = (
    "replace-with-",
    "changeme",
    "change-me",
    "example-secret",
    "your-secret",
)
_DB_POOL_BOUNDS: dict[str, tuple[int, int]] = {
    "db_pool_size": (1, 200),
    "db_max_overflow": (0, 200),
    "db_pool_recycle": (1, 86400),
    "db_pool_timeout": (1, 300),
    "db_connect_timeout": (1, 300),
}


def _parse_bool_env(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    normalized = raw.strip().lower()
    if normalized == "true":
        return True
    if normalized == "false":
        return False
    raise ValueError(f"{name} must be 'true' or 'false'")


def _parse_int_env(
    name: str, default: int, *, minimum: int, maximum: int
) -> int:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        value = int(raw.strip())
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer") from exc
    if not minimum <= value <= maximum:
        raise ValueError(f"{name} must be between {minimum} and {maximum}")
    return value


def _validate_variant_token_secret(value: str) -> bytes:
    lowered = value.strip().lower()
    if any(marker in lowered for marker in _PLACEHOLDER_SECRET_MARKERS):
        raise ValueError(
            "VARIANT_TOKEN_SECRET must not use a placeholder value; generate a random secret"
        )
    encoded = value.encode("utf-8")
    if len(encoded) < 32:
        raise ValueError("VARIANT_TOKEN_SECRET must contain at least 32 bytes")
    return encoded


@dataclass(frozen=True)
class Settings:
    database_url: str = field(repr=False)
    content_root: Path
    private_assessments_root: Path | None = None
    # course (default) defers to each course's grading_policy.assessment_protection; protected or open
    # forces that mode for every course on this deployment.
    assessment_protection: str = "course"
    allowed_origins: tuple[str, ...] = ("http://localhost:8080", "http://127.0.0.1:8080")
    cookie_secure: bool = True
    session_hours: int = 168
    guest_hours: int = 720
    body_limit: int = 65536
    rate_limit: int = 120
    auth_rate_limit: int = 30
    db_pool_size: int = 10
    db_max_overflow: int = 20
    db_pool_recycle: int = 1800
    db_pool_timeout: int = 5
    db_connect_timeout: int = 5
    # An ephemeral default is sufficient for local development. Deployments can
    # set VARIANT_TOKEN_SECRET to keep active practice variants valid on restart.
    variant_token_secret: bytes = field(default_factory=lambda: secrets.token_bytes(32), repr=False)

    def __post_init__(self) -> None:
        for name, (minimum, maximum) in _DB_POOL_BOUNDS.items():
            value = getattr(self, name)
            if (
                isinstance(value, bool)
                or not isinstance(value, int)
                or not minimum <= value <= maximum
            ):
                raise ValueError(
                    f"{name} must be an integer between {minimum} and {maximum}"
                )

    @classmethod
    def from_environment(cls) -> "Settings":
        database_url = os.getenv("DATABASE_URL")
        password_file = os.getenv("DATABASE_PASSWORD_FILE")
        if not database_url and password_file:
            password = Path(password_file).read_text(encoding="utf-8").strip()
            if not password:
                raise ValueError("Database password file is empty")
            database_url = URL.create(
                "postgresql+psycopg", username=os.getenv("DB_USER", "courselab"), password=password,
                host=os.getenv("DB_HOST", "db"), port=int(os.getenv("DB_PORT", "5432")),
                database=os.getenv("DB_NAME", "courselab"),
            ).render_as_string(hide_password=False)
        variant_secret = os.getenv("VARIANT_TOKEN_SECRET") or None
        variant_secret_bytes = (
            _validate_variant_token_secret(variant_secret)
            if variant_secret is not None
            else secrets.token_bytes(32)
        )
        private_assessments_root = os.getenv("PRIVATE_ASSESSMENTS_ROOT") or None
        assessment_protection = (os.getenv("ASSESSMENT_PROTECTION") or "course").strip().lower()
        if assessment_protection not in {"course", "protected", "open"}:
            raise ValueError("ASSESSMENT_PROTECTION must be course, protected or open")
        def _pool_env(field_name: str, env_name: str, default: int) -> int:
            minimum, maximum = _DB_POOL_BOUNDS[field_name]
            return _parse_int_env(env_name, default, minimum=minimum, maximum=maximum)

        return cls(
            database_url=database_url or "sqlite:///./courselab-development.db",
            content_root=Path(os.getenv("CONTENT_ROOT", "../content")).resolve(),
            private_assessments_root=(
                Path(private_assessments_root).resolve() if private_assessments_root else None
            ),
            assessment_protection=assessment_protection,
            allowed_origins=tuple(
                origin.strip() for origin in os.getenv(
                    "ALLOWED_ORIGINS", "http://localhost:8080,http://127.0.0.1:8080"
                ).split(",") if origin.strip()
            ),
            rate_limit=int(os.getenv("RATE_LIMIT", "120")),
            auth_rate_limit=int(os.getenv("AUTH_RATE_LIMIT", "30")),
            db_pool_size=_pool_env("db_pool_size", "DB_POOL_SIZE", 10),
            db_max_overflow=_pool_env("db_max_overflow", "DB_MAX_OVERFLOW", 20),
            db_pool_recycle=_pool_env("db_pool_recycle", "DB_POOL_RECYCLE", 1800),
            db_pool_timeout=_pool_env("db_pool_timeout", "DB_POOL_TIMEOUT", 5),
            db_connect_timeout=_pool_env("db_connect_timeout", "DB_CONNECT_TIMEOUT", 5),
            cookie_secure=_parse_bool_env("COOKIE_SECURE", True),
            variant_token_secret=variant_secret_bytes,
        )
