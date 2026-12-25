"""Wave 15B-specific structural, coverage, disclaimer, and documentation regression tests.

Global live catalog totals, prerequisite DAG acyclicity, track stage monotonicity,
global non-credential disclaimers, and global version citations are consolidated in
tests/content/test_wave17_degree_tracks.py.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CURRICULUM_PATH = ROOT / "content/curriculum-map.json"
REGISTRY_PATH = ROOT / "content/sources/registry.json"
DEGREE_TRACKS_DOC_PATH = ROOT / "docs/DEGREE_TRACKS.md"

MISSION_TRACK_IDS = {
    "track-foundational-stem-engineering-core",
    "track-regenerative-medicine-bioengineering",
    "track-autonomous-labs-robotics",
    "track-lab-facilities-energy-nuclear-materials",
}

EXISTING_DISCIPLINE_TRACK_IDS = {
    "track-nuclear-engineering-radiation-systems",
    "track-electrical-computer-engineering",
    "track-mechanical-thermal-materials-engineering",
    "track-chemical-bioprocess-materials-engineering",
    "track-molecular-drug-discovery-pharmacology",
    "track-civil-structural-closed-loop-habitats",
}

WAVE15_NEW_DISCIPLINE_TRACK_IDS = {
    "track-biomedical-engineering",
    "track-computer-science-scientific-ai-labs",
    "track-physics-optics-applied-biophysics",
    "track-chemistry-analytical-materials-science",
    "track-applied-mathematics-quantitative-modeling",
}

ALL_DISCIPLINE_TRACK_IDS = EXISTING_DISCIPLINE_TRACK_IDS | WAVE15_NEW_DISCIPLINE_TRACK_IDS
ALL_TRACK_IDS = MISSION_TRACK_IDS | ALL_DISCIPLINE_TRACK_IDS

WAVE15_NEW_COURSES = {
    "optics-photonics-microscopy",
    "microfluidics-lab-on-a-chip",
    "computational-biology-bioinformatics",
    "machine-learning-autonomous-science",
}


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_wave15_tracks_and_course_membership():
    curriculum = _read_json(CURRICULUM_PATH)
    tracks = curriculum.get("degree_tracks", [])
    track_ids = {track["id"] for track in tracks}
    assert ALL_TRACK_IDS <= track_ids

    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    assert WAVE15_NEW_COURSES <= course_ids

    membership = Counter()
    for track in tracks:
        for cid in (
            track["foundation_course_ids"]
            + track["core_course_ids"]
            + track["advanced_or_queued_course_ids"]
        ):
            membership[cid] += 1

    for new_course in WAVE15_NEW_COURSES:
        assert membership[new_course] >= 3, (new_course, membership[new_course])


def test_wave15_discipline_tracks_projects_and_disclaimers():
    curriculum = _read_json(CURRICULUM_PATH)
    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}

    for track_id in WAVE15_NEW_DISCIPLINE_TRACK_IDS:
        track = tracks_by_id[track_id]
        track_courses = set(
            track["foundation_course_ids"]
            + track["core_course_ids"]
            + track["advanced_or_queued_course_ids"]
        )
        projects = track["hands_on_projects"]
        assert len(projects) >= 3, track_id
        for project in projects:
            assert len(project["cost_and_sourcing_focus"]) >= 30, project["id"]
            assert set(project["course_ids"]) <= course_ids, project["id"]
            assert set(project.get("source_ids", [])) <= registry_ids, project["id"]
            assert set(project["course_ids"]) <= track_courses, (
                track_id,
                project["id"],
                set(project["course_ids"]) - track_courses,
            )

    # Verify domain-specific safety/scope disclaimers on the 5 new Wave 15 discipline degrees
    bme_text = (
        tracks_by_id["track-biomedical-engineering"]["non_credential_disclaimer"]
        + " "
        + " ".join(p["summary"] for p in tracks_by_id["track-biomedical-engineering"]["hands_on_projects"])
    ).casefold()
    assert "non-clinical" in bme_text and "non-gmp" in bme_text and "medical-device" in bme_text

    cs_text = (
        tracks_by_id["track-computer-science-scientific-ai-labs"]["non_credential_disclaimer"]
        + " "
        + " ".join(p["summary"] for p in tracks_by_id["track-computer-science-scientific-ai-labs"]["hands_on_projects"])
    ).casefold()
    assert "physical-actuator" in cs_text and "clinical decision support" in cs_text

    phys_text = (
        tracks_by_id["track-physics-optics-applied-biophysics"]["non_credential_disclaimer"]
        + " "
        + " ".join(p["summary"] for p in tracks_by_id["track-physics-optics-applied-biophysics"]["hands_on_projects"])
    ).casefold()
    assert "laser-operation" in phys_text and "radiological licensing" in phys_text

    chem_text = (
        tracks_by_id["track-chemistry-analytical-materials-science"]["non_credential_disclaimer"]
        + " "
        + " ".join(p["summary"] for p in tracks_by_id["track-chemistry-analytical-materials-science"]["hands_on_projects"])
    ).casefold()
    assert "non-clinical" in chem_text and "non-gmp" in chem_text

    math_text = (
        tracks_by_id["track-applied-mathematics-quantitative-modeling"]["non_credential_disclaimer"]
        + " "
        + " ".join(p["summary"] for p in tracks_by_id["track-applied-mathematics-quantitative-modeling"]["hands_on_projects"])
    ).casefold()
    assert "synthetic" in math_text and "educational" in math_text


def test_degree_tracks_markdown_includes_wave15_sections():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")

    for expected in (
        "### 3.7 `track-biomedical-engineering`",
        "### 3.8 `track-computer-science-scientific-ai-labs`",
        "### 3.9 `track-physics-optics-applied-biophysics`",
        "### 3.10 `track-chemistry-analytical-materials-science`",
        "### 3.11 `track-applied-mathematics-quantitative-modeling`",
    ):
        assert expected in doc, f"Missing expected content in docs/DEGREE_TRACKS.md: {expected}"

    for track_id in ALL_TRACK_IDS:
        assert track_id in doc, track_id

    for new_course in WAVE15_NEW_COURSES:
        assert new_course in doc, new_course
