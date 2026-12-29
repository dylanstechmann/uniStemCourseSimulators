"""Structured, PII-free logging setup for the ``courselab`` namespace."""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import sys
import time
import urllib.parse

DEFAULT_LOG_LEVEL = "INFO"
_VALID_LEVELS = frozenset({"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"})
_CONTROL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f-\x9f\u2028\u2029]+")


class _UtcFormatter(logging.Formatter):
    converter = time.gmtime


def _root_has_external_stream_handler(resolved_level: int) -> bool:
    root = logging.getLogger()
    return any(
        isinstance(handler, logging.StreamHandler)
        and not isinstance(handler, logging.FileHandler)
        and type(handler).__name__ != "LogCaptureHandler"
        and getattr(handler, "stream", None) in (sys.stderr, sys.stdout)
        and handler.level <= resolved_level
        for handler in root.handlers
    )


def configure_logging(level: str | None = None) -> logging.Logger:
    """Configure the ``courselab`` logger idempotently without disturbing root handlers."""
    raw = (level if level is not None else os.getenv("LOG_LEVEL", DEFAULT_LOG_LEVEL)).strip().upper()
    resolved_level = getattr(logging, raw) if raw in _VALID_LEVELS else logging.INFO
    logger = logging.getLogger("courselab")
    logger.disabled = False
    logger.propagate = True
    logger.setLevel(resolved_level)
    for name, candidate in list(logging.root.manager.loggerDict.items()):
        if (name == "courselab" or name.startswith("courselab.")) and isinstance(
            candidate, logging.Logger
        ):
            candidate.disabled = False
    if _root_has_external_stream_handler(resolved_level):
        for handler in list(logger.handlers):
            if getattr(handler, "_courselab_handler", False):
                logger.removeHandler(handler)
    elif not any(getattr(handler, "_courselab_handler", False) for handler in logger.handlers):
        handler = logging.StreamHandler(sys.stderr)
        handler.setFormatter(
            _UtcFormatter(
                fmt="%(asctime)s level=%(levelname)s logger=%(name)s %(message)s",
                datefmt="%Y-%m-%dT%H:%M:%SZ",
            )
        )
        handler._courselab_handler = True  # type: ignore[attr-defined]
        logger.addHandler(handler)
    return logger


def sanitize_log_path(path: str) -> str:
    """Percent-encode whitespace and control characters and cap path length for logs."""
    return urllib.parse.quote(str(path), safe="/-_.~")[:256]


def sanitize_log_value(value: object, max_len: int = 160) -> str:
    """Strip CR/LF and control characters, truncate, and quote a logfmt field value."""
    cleaned = _CONTROL_CHARS_RE.sub(" ", str(value)).strip()[:max_len]
    return json.dumps(cleaned)


def user_audit_ref(user_id: str) -> str:
    """Return a short, non-reversible identifier for PII-free audit logs."""
    return hashlib.sha256(user_id.encode("utf-8")).hexdigest()[:16]
