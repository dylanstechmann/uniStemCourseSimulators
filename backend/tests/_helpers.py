"""Shared utilities for backend tests."""

from __future__ import annotations

import os
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from sqlalchemy import event
from sqlalchemy.engine import Engine


@contextmanager
def count_sql(engine: Engine) -> Iterator[list[str]]:
    """Record every SQL statement executed on ``engine`` inside the block."""
    statements: list[str] = []

    def listener(_conn, _cursor, statement, *_args):
        statements.append(statement)

    event.listen(engine, "before_cursor_execute", listener)
    try:
        yield statements
    finally:
        event.remove(engine, "before_cursor_execute", listener)


def bump_mtime(path: Path, delta_ns: int = 1_000_000) -> None:
    """Advance a file's mtime deterministically so stat-based caches invalidate."""
    stat = path.stat()
    os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns + delta_ns))
