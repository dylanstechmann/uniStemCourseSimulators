"""Verify the live Biomaterials snapshot, the archived 0.7.2 snapshot, and the
numerical-check inventory limitation against the base question bank.

The live snapshot must match the package digest, the archived 0.7.2 snapshot
must stay byte-identical as a published record, and the manifest's numerical-check
inventory disclosure must agree with the base question bank. These are agent-run
repository integrity checks, not scientific or owner review.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COURSE = "biomaterials"
MANIFEST = ROOT / "content/courses" / COURSE / "course.json"
QUESTIONS = ROOT / "content/courses" / COURSE / "question-banks/practice.json"
SNAPSHOT = ROOT / "docs/BIOMATERIALS_REVIEW_SNAPSHOT.md"
ARCHIVED_SNAPSHOT = ROOT / "docs/BIOMATERIALS_REVIEW_SNAPSHOT-0.7.2.md"

ARCHIVED_VERSION = "0.7.2"
ARCHIVED_PACKAGE_SHA256 = (
    "c9c630f52268c2bfdc1a275ea3b4436cf25cc313bbc81a2b65cde9af44d10f92"
)
ARCHIVED_MANIFEST_SHA256 = (
    "84ec7d5067122f65c3b4f55f440b4bd767c61365ee438d4547fed41c755e921f"
)
ARCHIVED_INVENTORY = ("38", "732,307")
ARCHIVED_FILE_SHA256 = (
    "201934a77141b57a80b3f71c75b614e74bbb0e6f66a90578dfd0cb026b03b069"
)


def test_biomaterials_review_snapshot_matches_public_package():
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/course_package_digest.py"),
            "--course-id",
            COURSE,
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    actual = json.loads(result.stdout)
    snapshot = SNAPSHOT.read_text(encoding="utf-8")

    assert actual["course_id"] == COURSE
    assert actual["content_version"] == "0.7.3"
    snapshot_versions = re.findall(
        r"Course package:\*\*\s*`biomaterials`\s*([0-9]+\.[0-9]+\.[0-9]+)", snapshot
    )
    assert snapshot_versions, "snapshot has no 'Course package:' version line"
    assert snapshot_versions == [actual["content_version"]]
    assert re.search(
        r"Public package archive SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot
    ).group(1) == actual["package_sha256"]
    assert re.search(r"Manifest SHA-256:\*\*\s*`([0-9a-f]{64})`", snapshot).group(1) == actual[
        "manifest_sha256"
    ]
    assert re.search(
        r"Archive inventory:\*\*\s*(\d+) files, ([\d,]+) bytes", snapshot
    ).groups() == (
        str(actual["file_count"]),
        f"{actual['archive_bytes']:,}",
    )


def test_biomaterials_archived_072_snapshot_is_preserved_and_linked():
    assert ARCHIVED_SNAPSHOT.is_file(), f"missing archived snapshot: {ARCHIVED_SNAPSHOT}"
    assert (
        hashlib.sha256(ARCHIVED_SNAPSHOT.read_bytes()).hexdigest()
        == ARCHIVED_FILE_SHA256
    )
    archived = ARCHIVED_SNAPSHOT.read_text(encoding="utf-8")

    assert f"`{COURSE}` {ARCHIVED_VERSION}" in archived
    assert re.search(
        r"Public package archive SHA-256:\*\*\s*`([0-9a-f]{64})`", archived
    ).group(1) == ARCHIVED_PACKAGE_SHA256
    assert re.search(r"Manifest SHA-256:\*\*\s*`([0-9a-f]{64})`", archived).group(1) == (
        ARCHIVED_MANIFEST_SHA256
    )
    assert re.search(
        r"Archive inventory:\*\*\s*(\d+) files, ([\d,]+) bytes", archived
    ).groups() == ARCHIVED_INVENTORY

    live = SNAPSHOT.read_text(encoding="utf-8")
    assert "BIOMATERIALS_REVIEW_SNAPSHOT-0.7.2.md" in live


def test_biomaterials_numerical_check_inventory_matches_question_bank():
    """Count the limitation's numerical-answer inventory over the base question bank.

    Scope: every base ``numeric`` item plus every numeric ``data_interpretation``
    field spec. Deliberately excluded are the seeded ``authored-variants-v1``
    alternates (28 alternative renderings of the same base prompts, not additional
    learner-visible answers) and the one ``file_upload`` item's 20 ``validation_spec``
    checks (non-answer checks of cells in an uploaded CSV table). Changing this
    scope changes the learner-facing count, so it must not drift silently.
    """
    questions = json.loads(QUESTIONS.read_text(encoding="utf-8"))["questions"]
    specs = []
    for item in questions:
        spec = item["solution_spec"]
        if item["type"] == "numeric":
            specs.append(spec)
        elif item["type"] == "data_interpretation":
            specs.extend(
                field for field in spec.get("field_specs", []) if field.get("type") == "numeric"
            )
    significant = sum(bool(spec.get("significant_figures")) for spec in specs)
    units = sum(bool(spec.get("unit_required")) for spec in specs)
    dimensions = sum(bool(spec.get("dimensions")) for spec in specs)
    expected = (
        f"Of the {len(specs)} numerical answers, {units} require units, "
        f"{significant} check significant figures and {dimensions} check dimensions."
    )
    assert (len(specs), units, significant, dimensions) == (156, 35, 88, 0)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert any(expected in limitation for limitation in manifest["limitations"])
    inventory = (
        f"({len(specs)} numerical answers, {units} requiring units, "
        f"{significant} checking significant figures, {dimensions} checking dimensions)"
    )
    assert any(
        "Added limitation disclosures about comparator breadth, deferred mechanisms"
        in modification
        and inventory in modification
        for modification in manifest["content_origin"]["modifications"]
    ), "content_origin.modifications does not record the computed numerical-check inventory"


def test_biomaterials_073_limitation_disclosures_present():
    """The 0.7.3 limitation disclosures for comparator breadth and deferred mechanisms."""
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert any(
        "does not cover the breadth of metals, ceramics, polymers" in limitation
        for limitation in manifest["limitations"]
    )
    assert any(
        "Real coating chemistry, corrosion" in limitation
        for limitation in manifest["limitations"]
    )
