"""Ensure the external Agriculture/habitat review target matches its public archive."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_agriculture_construction_habitats_review_snapshot_matches_public_package():
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/course_package_digest.py"),
            "--course-id",
            "agriculture-construction-habitats",
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    actual = json.loads(result.stdout)
    current_bytes = (
        ROOT / "docs/AGRICULTURE_CONSTRUCTION_HABITATS_REVIEW_SNAPSHOT.md"
    ).read_bytes()
    archive_bytes = (
        ROOT / "docs/AGRICULTURE_CONSTRUCTION_HABITATS_REVIEW_SNAPSHOT-0.16.0.md"
    ).read_bytes()

    assert current_bytes == archive_bytes
    assert hashlib.sha256(current_bytes).digest() == hashlib.sha256(
        archive_bytes
    ).digest()
    for snapshot_bytes in (current_bytes, archive_bytes):
        snapshot = snapshot_bytes.decode("utf-8")
        assert actual["course_id"] == "agriculture-construction-habitats"
        assert actual["content_version"] == "0.16.0"
        assert re.search(
            r"Public package archive SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot
        ).group(1) == actual["package_sha256"]
        assert re.search(
            r"Manifest SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot
        ).group(1) == actual["manifest_sha256"]
        assert re.search(
            r"Archive inventory:\*\*\s*(\d+) files, ([\d,]+) bytes", snapshot
        ).groups() == (str(actual["file_count"]), f"{actual['archive_bytes']:,}")
