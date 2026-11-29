"""Genetics 0.10.1 outcome-coverage audit extension: synthetic domain tallies, full denominators, honest boundaries.

Every worked number below is recomputed from the distributed CSV, independently
of the extension prose. These are agent-run structural and arithmetic checks, not
scientific, statistical or owner review.
"""
from __future__ import annotations

import csv
import json
from hashlib import sha256
from pathlib import Path

import pytest

from courselab.content import ContentRepository

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/genetics"
CID = "genetics"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
READING = COURSE / "modules/04-genomics-association-and-variant-interpretation.md"
RESOURCE = "labs/outcome-coverage.csv"
DOMAINS = ("metabolic", "neurodevelopmental", "hematologic")
EXPECTED = {
    # domain: (studies, recorded, fully cataloged, catalog gaps, explicit absences)
    "metabolic": (4, 4, 3, 1, 0),
    "neurodevelopmental": (4, 2, 1, 1, 2),
    "hematologic": (4, 3, 2, 1, 1),
}
CATALOG_GAPS = ("G-004", "G-006", "G-011")
ABSENCES = ("G-007", "G-008", "G-012")


def load_csv():
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def tallies(rows, repaired=False):
    """Recompute the audit tallies: recorded, fully cataloged, gaps and absences."""
    recorded = sum(1 for row in rows if row["recorded_outcome"])
    gaps = [
        row["study_id"]
        for row in rows
        if row["recorded_outcome"] and not repaired and row["catalog_row_present"] == "no"
    ]
    cataloged = sum(
        1
        for row in rows
        if row["recorded_outcome"] and (repaired or row["catalog_row_present"] == "yes")
    )
    absences = [row["study_id"] for row in rows if row["source_reports_absence"] == "yes"]
    return len(rows), recorded, cataloged, gaps, absences


def test_outcome_coverage_resource_fixture_and_course_links():
    assert MANIFEST["version"] == "0.10.1"
    assert RESOURCE in MANIFEST["learner_resources"]
    payload = (COURSE / RESOURCE).read_bytes()
    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == payload

    markdown = READING.read_text(encoding="utf-8")
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in markdown
    assert sha256(payload).hexdigest() in markdown
    assert "#/course/statistics/lesson/statistics-9" in markdown
    assert "#/course/programming/lesson/programming-8" in markdown
    for relative in (
        "../labs/01-association-study-and-population-structure.md",
        "../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md",
        "../../programming/modules/08-contracts-parsing-and-pure-functions.md",
    ):
        assert (READING.parent / relative).resolve().is_file(), relative

    rows = load_csv()
    assert len(rows) == 12
    assert len({row["study_id"] for row in rows}) == 12
    assert {row["domain"] for row in rows} == set(DOMAINS)
    assert all(len([r for r in rows if r["domain"] == d]) == 4 for d in DOMAINS)
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    assert sorted(row["study_id"] for row in rows if row["recorded_outcome"] == "") == sorted(ABSENCES)
    assert all(row["source_reports_absence"] == "yes" for row in rows if row["recorded_outcome"] == "")
    assert sorted(row["study_id"] for row in rows if row["catalog_row_present"] == "no") == sorted(CATALOG_GAPS)
    assert all(row["recorded_outcome"] for row in rows if row["catalog_row_present"] == "no")
    assert all(row["source_reports_absence"] == "no" for row in rows if row["recorded_outcome"])


@pytest.mark.parametrize("domain", DOMAINS)
def test_outcome_coverage_tallies(domain):
    studies, recorded, cataloged, gap_count, absence_count = EXPECTED[domain]
    rows = [row for row in load_csv() if row["domain"] == domain]
    observed = tallies(rows)
    assert observed[0] == studies
    assert observed[1] == recorded
    assert observed[2] == cataloged
    assert len(observed[3]) == gap_count
    assert len(observed[4]) == absence_count

    markdown = READING.read_text(encoding="utf-8")
    share = f"{cataloged}/{studies}"
    assert share in markdown, share


def test_overall_tallies_use_full_denominators():
    rows = load_csv()
    studies, recorded, cataloged, gaps, absences = tallies(rows)
    assert (studies, recorded, cataloged, len(gaps), len(absences)) == (12, 9, 6, 3, 3)

    markdown = READING.read_text(encoding="utf-8")
    assert "6/12 (50%)" in markdown
    assert "6/9" in markdown
    assert "overstate coverage" in markdown


def test_repaired_catalog_controlled_change():
    rows = load_csv()
    studies, recorded, cataloged, gaps, absences = tallies(rows, repaired=True)
    assert (studies, recorded, cataloged, gaps, len(absences)) == (12, 9, 9, [], 3)

    markdown = READING.read_text(encoding="utf-8")
    assert "9/12 overall" in markdown
    for share in ("4/4", "2/4", "3/4"):
        assert share in markdown, share
    assert "never move" in markdown
    assert "not an uncovered finding" in markdown


def test_extension_states_honest_boundaries():
    markdown = READING.read_text(encoding="utf-8")
    assert "invented" in markdown
    assert "no odds ratios, p-values, population inference or clinical interpretation" in markdown
    assert "no data crosses between them" in markdown
    assert "An empty token is not an explicit negative" in markdown