"""Robotics 0.7.0 survey-replay extension: synthetic fixes, displacement vs path, aggregate-only receipt.

Every worked number below is recomputed from the distributed CSV, independently
of the extension prose. These are agent-run structural and arithmetic checks,
not engineering, navigation or owner review.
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
COURSE = ROOT / "content/courses/robotics"
CID = "robotics"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
READING = COURSE / "modules/07-frames-calibration-and-position-uncertainty.md"
RESOURCE = "labs/survey-replay.csv"


def load_csv():
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def replay(rows):
    """Recompute elapsed time, intervals, displacement and path length."""
    times = [int(row["t_sec"]) for row in rows]
    elapsed = times[-1] - times[0]
    intervals = [later - earlier for earlier, later in zip(times, times[1:])]
    displacement = math.hypot(
        float(rows[-1]["x_m"]) - float(rows[0]["x_m"]),
        float(rows[-1]["y_m"]) - float(rows[0]["y_m"]),
    )
    path = sum(
        math.hypot(
            float(later["x_m"]) - float(earlier["x_m"]),
            float(later["y_m"]) - float(earlier["y_m"]),
        )
        for earlier, later in zip(rows, rows[1:])
    )
    return elapsed, intervals, displacement, path


def test_survey_replay_resource_fixture_and_course_links():
    assert MANIFEST["version"] == "0.8.1"
    assert RESOURCE in MANIFEST["learner_resources"]
    payload = (COURSE / RESOURCE).read_bytes()
    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == payload

    markdown = READING.read_text(encoding="utf-8")
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in markdown
    assert sha256(payload).hexdigest() in markdown
    assert "#/course/programming/lesson/programming-8" in markdown
    assert "#/course/statistics/lesson/statistics-9" in markdown
    for relative in (
        "../../programming/modules/08-contracts-parsing-and-pure-functions.md",
        "../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md",
    ):
        assert (READING.parent / relative).resolve().is_file(), relative

    rows = load_csv()
    assert len(rows) == 8
    assert len({row["fix_id"] for row in rows}) == 8
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    low = [row for row in rows if row["fix_state"] == "low-confidence"]
    assert len(low) == 1 and low[0]["fix_id"] == "fix-04"
    times = [int(row["t_sec"]) for row in rows]
    assert times == [0, 10, 20, 30, 55, 65, 75, 85]
    intervals = [later - earlier for earlier, later in zip(times, times[1:])]
    assert intervals.count(25) == 1 and intervals.count(10) == 6


def test_survey_replay_self_check():
    rows = load_csv()
    elapsed, intervals, displacement, path = replay(rows)
    assert sum(intervals) == elapsed == 85
    assert 10 * (len(rows) - 1) == 70
    assert 70 != elapsed
    assert displacement == pytest.approx(math.sqrt(10.5**2 + 0.9**2))
    assert displacement == pytest.approx(10.5385, abs=1e-4)
    assert path == pytest.approx(10.6936, abs=1e-4)
    assert path - displacement == pytest.approx(0.1551, abs=1e-4)
    assert path / elapsed == pytest.approx(0.126, abs=5e-4)
    assert displacement / elapsed == pytest.approx(0.124, abs=5e-4)

    markdown = READING.read_text(encoding="utf-8")
    for text in ("10.5385 m", "10.6936 m", "0.1551 m", "70 s", "0.126 m/s", "0.124 m/s"):
        assert text in markdown, text


def test_aggregate_only_receipt_rule():
    markdown = READING.read_text(encoding="utf-8")
    assert "counts, totals and timestamps only" in markdown
    assert "never removes or re-weights a row" in markdown
    assert "republishes no per-fix coordinates" in markdown
    assert "redistribution of raw data" in markdown

    receipt = markdown.split("### Aggregate-only receipt")[1].split("### Self-check")[0]
    assert "(" not in receipt


def test_extension_states_honest_boundaries():
    markdown = READING.read_text(encoding="utf-8")
    assert "invented" in markdown
    assert (
        "establishes no navigation performance, safety envelope, "
        "localization accuracy or field-robot claim"
    ) in markdown
    assert "no data crosses between them" in markdown