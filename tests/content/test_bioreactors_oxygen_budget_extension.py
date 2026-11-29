"""Bioreactors 0.7.1 oxygen-budget extension: synthetic ledger, critical radius and honest boundaries.

Every worked number below is recomputed from the distributed CSV or the stated
model, independently of the extension prose. These are agent-run structural and
arithmetic checks, not scientific, engineering or owner review.
"""
from __future__ import annotations

import csv
import json
import math
from hashlib import sha256
from pathlib import Path

import pytest

from courselab.content import ContentRepository

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/bioreactors"
CID = "bioreactors"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
READING = COURSE / "modules/02-oxygen-transfer-and-consumption.md"
RESOURCE = "labs/oxygen-budget.csv"
FLOOR = 3.0
SPHEROID_ROWS = [
    # spheroid, D (mm^2/h), uptake (mg/L/h), c_bulk (mg/L), c_min (mg/L), radius (mm)
    ("s1", 0.020, 0.012, 0.20, 0.06, 1.5),
    ("s2", 0.018, 0.024, 0.18, 0.05, 0.9),
    ("s3", 0.015, 0.030, 0.15, 0.05, 0.5),
    ("s4", 0.012, 0.012, 0.12, 0.04, 0.7),
]
SELF_CHECK_ROWS = {
    "alpha": "7.5, 6.2, 5.0 | none in 90 min | none | 0",
    "beta": "4.5, 2.4, 1.5 | 60 min | none | 0",
    "gamma": "4.5, 0.0, 0.3 | 60 min | 60 min | 0.1",
    "gamma, minute-30 sparge removed": "4.5, 0.0, 0.3 | 60 min | 60 min | 0.5",
}


def load_csv():
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def replay(rows, removed=()):
    """Recompute the extension ledger: closing stocks, firsts and total unmet."""
    stock = None
    closes = []
    first_low = None
    first_unmet = None
    unmet_total = 0.0
    for row in rows:
        key = (row["vessel"], row["start_min"])
        opening = float(row["initial_mg"]) if row["initial_mg"] else stock
        transfer = 0.0 if key in removed else float(row["transfer_mg"])
        demand = float(row["demand_mg"])
        available = opening + transfer
        delivered = min(available, demand)
        short = demand - delivered
        stock = available - delivered
        unmet_total += short
        if short > 0 and first_unmet is None:
            first_unmet = int(row["end_min"])
        if stock < FLOOR and first_low is None:
            first_low = int(row["end_min"])
        closes.append(stock)
        assert opening + transfer == pytest.approx(delivered + stock, abs=1e-9), key
    return closes, first_low, first_unmet, unmet_total


def test_oxygen_budget_resource_fixture_and_course_links():
    assert MANIFEST["version"] == "0.7.1"
    assert RESOURCE in MANIFEST["learner_resources"]
    payload = (COURSE / RESOURCE).read_bytes()
    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == payload

    markdown = READING.read_text(encoding="utf-8")
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in markdown
    assert sha256(payload).hexdigest() in markdown
    assert "#/course/programming/lesson/programming-8" in markdown
    assert "#/course/statistics/lesson/statistics-9" in markdown
    assert (
        "#/course/agriculture-construction-habitats/lesson/"
        "agriculture-construction-habitats-7"
    ) in markdown
    for relative in (
        "../../agriculture-construction-habitats/labs/habitat-audit-lab.md",
        "../../programming/modules/08-contracts-parsing-and-pure-functions.md",
        "../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md",
    ):
        assert (READING.parent / relative).resolve().is_file(), relative

    rows = load_csv()
    assert len(rows) == 9
    assert {(row["vessel"], row["start_min"]) for row in rows} == {
        (vessel, start)
        for vessel in ("alpha", "beta", "gamma")
        for start in ("0", "30", "60")
    }
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    unvalidated = [row for row in rows if row["probe_state"] == "unvalidated"]
    assert [(row["vessel"], row["start_min"], row["end_min"]) for row in unvalidated] == [
        ("beta", "30", "60")
    ]
    assert sorted((row["vessel"], row["start_min"]) for row in rows if row["initial_mg"]) == [
        ("alpha", "0"),
        ("beta", "0"),
        ("gamma", "0"),
    ]
    for vessel in ("alpha", "beta", "gamma"):
        ordered = [row for row in rows if row["vessel"] == vessel]
        assert [int(row["start_min"]) for row in ordered] == [0, 30, 60]
        assert [int(row["end_min"]) for row in ordered] == [30, 60, 90]


@pytest.mark.parametrize(
    ("vessel", "removed", "closes", "first_low", "first_unmet", "total_unmet"),
    [
        ("alpha", (), (7.5, 6.2, 5.0), None, None, 0.0),
        ("beta", (), (4.5, 2.4, 1.5), 60, None, 0.0),
        ("gamma", (), (4.5, 0.0, 0.3), 60, 60, 0.1),
        ("gamma", (("gamma", "30"),), (4.5, 0.0, 0.3), 60, 60, 0.5),
    ],
)
def test_oxygen_budget_self_check(vessel, removed, closes, first_low, first_unmet, total_unmet):
    rows = [row for row in load_csv() if row["vessel"] == vessel]
    observed = replay(rows, removed)
    assert observed[0] == pytest.approx(closes, abs=1e-9)
    assert observed[1] == first_low
    assert observed[2] == first_unmet
    assert observed[3] == pytest.approx(total_unmet, abs=1e-9)


def test_extension_self_check_table_matches_replay():
    markdown = READING.read_text(encoding="utf-8")
    for label, cells in SELF_CHECK_ROWS.items():
        row = f"| {label} | {cells} |"
        assert row in markdown, row


def test_critical_radius_self_check():
    markdown = READING.read_text(encoding="utf-8")
    expected = {}
    for name, diffusivity, uptake, bulk, floor, radius in SPHEROID_ROWS:
        critical = math.sqrt(6 * diffusivity * (bulk - floor) / uptake)
        assert critical > 0
        expected[name] = (critical, radius > critical)
        assert f"| {name} |" in markdown
        assert f"{critical:.3f}" in markdown, name
    above_floor = [name for name, (_, below_floor) in expected.items() if not below_floor]
    assert above_floor == ["s3"]
    correct = (
        "Only s3 has a radius below its critical radius (0.5 < 0.548), "
        "so only s3's center stays above its modeled floor"
    )
    reversed_statement = "only s3's center falls below its modeled floor"
    assert correct in markdown
    assert reversed_statement not in markdown


def test_extension_states_honest_boundaries():
    markdown = READING.read_text(encoding="utf-8")
    assert "invented" in markdown
    assert (
        "not a control interlock, a validated process limit "
        "or a claim about any real culture"
    ) in markdown
    assert "no data crosses between them" in markdown
    assert "does not establish that any real spheroid is oxygenated or necrotic" in markdown
    assert "never a measured zero" in markdown