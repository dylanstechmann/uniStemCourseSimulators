"""README package inventory parity with authored course packages.

These are agent-run repository structure checks, not instructional or owner review.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
COURSES = ROOT / "content/courses"
CATALOG_HEADING = "## Package inventory"
ROW_LINK = re.compile(
    r"^\|\s*\[([^\]]+)\]\(content/courses/([^/)\s]+)/course\.json\)"
)
SEPARATOR = re.compile(r"^\|\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|$")


def _catalog_rows() -> list[tuple[str, str]]:
    """Return (link label, package slug) for each README inventory row."""
    text = README.read_text(encoding="utf-8")
    start = text.find(CATALOG_HEADING)
    assert start != -1, f"README has no {CATALOG_HEADING!r} section"
    section = text[start:]
    next_heading = section.find("\n## ", len(CATALOG_HEADING))
    if next_heading != -1:
        section = section[:next_heading]
    table_rows = [line for line in section.splitlines() if line.startswith("|")]
    assert len(table_rows) >= 3, (
        f"README {CATALOG_HEADING!r} section has no Markdown table with a header and rows"
    )
    _header, separator, *data_rows = table_rows
    assert _header.split("|")[1].strip() == "Course", (
        f"README {CATALOG_HEADING!r} table header does not start with 'Course': {_header!r}"
    )
    assert SEPARATOR.match(separator), (
        f"README {CATALOG_HEADING!r} table second line is not a Markdown separator: {separator!r}"
    )
    rows: list[tuple[str, str]] = []
    for line in data_rows:
        match = ROW_LINK.match(line)
        assert match, (
            f"README {CATALOG_HEADING!r} table row does not begin with a course link: {line!r}"
        )
        rows.append((match.group(1), match.group(2)))
    assert rows, f"README {CATALOG_HEADING!r} table has no course.json links"
    return rows


def test_readme_catalog_matches_course_packages():
    rows = _catalog_rows()
    packages = {path.parent.name: path for path in COURSES.glob("*/course.json")}
    counts = Counter(slug for _, slug in rows)

    missing = sorted(set(packages) - set(counts))
    assert not missing, f"README catalog is missing course packages: {missing}"

    duplicates = sorted(slug for slug, count in counts.items() if count > 1)
    assert not duplicates, f"README catalog lists course packages more than once: {duplicates}"

    extra = sorted(set(counts) - set(packages))
    assert not extra, f"README catalog links to nonexistent course packages: {extra}"

    mismatches = []
    for label, slug in rows:
        manifest = json.loads(packages[slug].read_text(encoding="utf-8"))
        title = manifest.get("title")
        if not isinstance(title, str) or not title.strip():
            mismatches.append(f"{slug}: manifest has no usable title")
        elif " ".join(label.split()) != " ".join(title.split()):
            mismatches.append(f"{slug}: README {label!r} != manifest {title!r}")
    assert not mismatches, (
        "README catalog link labels differ from manifest titles:\n" + "\n".join(mismatches)
    )
