"""Ensure the Physics E&M review target matches its public archive.

The archived 0.7.0 snapshot is checked byte-for-byte by digest, and the current
0.8.0 snapshot is re-pinned against the live package digest.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "docs/PHYSICS_EM_REVIEW_SNAPSHOT-0.7.0.md"
CURRENT = ROOT / "docs/PHYSICS_EM_REVIEW_SNAPSHOT.md"
ARCHIVE_SHA256 = "cee8164fc07f7a76a670e2e70c72ec43218a25f6ce9977eb97b16442cf7adc0f"


def digest() -> dict:
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/course_package_digest.py"),
            "--course-id",
            "physics-em",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return json.loads(result.stdout)


def test_archived_snapshot_is_preserved_verbatim():
    archived = ARCHIVE.read_bytes()
    assert hashlib.sha256(archived).hexdigest() == ARCHIVE_SHA256
    text = archived.decode("utf-8")
    assert "`physics-em` 0.7.0" in text
    assert "516fb6656179e3801ee70410d5f6e1873146d45dd68dbef35c7b6b51eda1ed0d" in text
    assert "7a386d826aa18f147bf2f46415f70f7e2415e2643c42ca797ade27de65e1c20b" in text
    assert "37 files, 621,815 bytes" in text


def test_current_snapshot_matches_the_live_package_digest():
    actual = digest()
    snapshot = CURRENT.read_text(encoding="utf-8")

    assert actual["course_id"] == "physics-em"
    assert actual["content_version"] == "0.8.0"
    assert re.search(
        r"Public package archive SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot
    ).group(1) == actual["package_sha256"]
    assert re.search(r"Manifest SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot).group(
        1
    ) == actual["manifest_sha256"]
    assert re.search(
        r"Archive inventory:\*\*\s*(\d+) files, ([\d,]+) bytes", snapshot
    ).groups() == (str(actual["file_count"]), f"{actual['archive_bytes']:,}")
