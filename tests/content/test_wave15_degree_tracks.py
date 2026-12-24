"""Wave 15B structural, coverage, prerequisite, and formatting regression tests (compatible with Wave 16)."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[2]
CURRICULUM_PATH = ROOT / "content/curriculum-map.json"
SCHEMA_PATH = ROOT / "content/schemas/curriculum-map.schema.json"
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

RAW_EXPONENT = re.compile(r"(?<![\w.`])\d(?:\.\d+)?e[-+]?\d+\b")
LONG_DECIMAL = re.compile(r"\d+\.\d{9,}")
SKIP_NUMBER_KEYS = {"id", "schema_version"}


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_courses() -> dict[str, dict]:
    return {
        path.parent.name: _read_json(path)
        for path in sorted((ROOT / "content/courses").glob("*/course.json"))
    }


def test_wave15_fifteen_degree_tracks_schema_and_partition():
    curriculum = _read_json(CURRICULUM_PATH)
    schema = _read_json(SCHEMA_PATH)
    jsonschema.Draft202012Validator(schema).validate(curriculum)

    tracks = curriculum.get("degree_tracks", [])
    assert len(tracks) >= 15
    track_ids = [track["id"] for track in tracks]
    assert len(track_ids) == len(set(track_ids))
    assert ALL_TRACK_IDS <= set(track_ids)

    missions = [t for t in tracks if t["id"] in MISSION_TRACK_IDS]
    disciplines = [t for t in tracks if t["id"] in ALL_DISCIPLINE_TRACK_IDS]
    assert len(missions) == 4
    assert len(disciplines) == 11


def test_all_86_authored_courses_covered_zero_catalog_only_and_multi_track_membership():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()

    assert len(courses) >= 86
    assert WAVE15_NEW_COURSES <= set(courses)
    assert curriculum["catalog_only"] == []

    membership = Counter()
    for track in curriculum["degree_tracks"]:
        foundation = track["foundation_course_ids"]
        core = track["core_course_ids"]
        advanced = track["advanced_or_queued_course_ids"]
        staged = foundation + core + advanced
        # Pairwise disjoint stages and no duplicate IDs within any track
        assert set(foundation).isdisjoint(core), track["id"]
        assert set(foundation).isdisjoint(advanced), track["id"]
        assert set(core).isdisjoint(advanced), track["id"]
        assert len(staged) == len(set(staged)), track["id"]
        assert set(staged) <= set(courses), track["id"]
        for course_id in staged:
            membership[course_id] += 1

    assert set(membership) == set(courses)
    under_covered = {cid: count for cid, count in membership.items() if count < 2}
    assert not under_covered, f"Courses belonging to fewer than 2 tracks: {under_covered}"
    for new_course in WAVE15_NEW_COURSES:
        assert membership[new_course] >= 3, (new_course, membership[new_course])


def test_track_stage_ordering_and_global_acyclic_prerequisites():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()

    # Global prerequisite DAG acyclicity across all 86 courses
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(course_id: str) -> None:
        assert course_id not in visiting, f"Cycle detected at {course_id}"
        if course_id in visited:
            return
        visiting.add(course_id)
        prereqs = courses[course_id]["prerequisites"]
        for field in ("course_ids", "recommended_course_ids", "concurrent_course_ids"):
            for pred in prereqs.get(field, []):
                assert pred in courses, (course_id, pred)
                visit(pred)
        visiting.remove(course_id)
        visited.add(course_id)

    for cid in courses:
        visit(cid)

    # Stage monotonicity: within every track, any required prerequisite present in the track
    # must appear in the same or an earlier stage.
    for track in curriculum["degree_tracks"]:
        stage_of: dict[str, int] = {}
        for cid in track["foundation_course_ids"]:
            stage_of[cid] = 0
        for cid in track["core_course_ids"]:
            stage_of[cid] = 1
        for cid in track["advanced_or_queued_course_ids"]:
            stage_of[cid] = 2

        for cid, stage in stage_of.items():
            for req in courses[cid]["prerequisites"]["course_ids"]:
                if req in stage_of:
                    assert stage_of[req] <= stage, (
                        f"{track['id']}: {cid} (stage {stage}) precedes prerequisite {req} (stage {stage_of[req]})"
                    )


def test_non_credential_disclaimers_and_wave15_hands_on_projects():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}

    seen_project_ids: set[str] = set()
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}

    for track in curriculum["degree_tracks"]:
        disclaimer = track["non_credential_disclaimer"].casefold()
        assert "hr degree certificate" in disclaimer or "certificate" in disclaimer, track["id"]
        assert "academic credit" in disclaimer or "credit" in disclaimer, track["id"]
        assert "accreditation" in disclaimer, track["id"]
        assert any(neg in disclaimer for neg in ("no ", "not ", "neither ", "without ")), track["id"]

        track_courses = set(
            track["foundation_course_ids"]
            + track["core_course_ids"]
            + track["advanced_or_queued_course_ids"]
        )
        projects = track["hands_on_projects"]
        if track["id"] in WAVE15_NEW_DISCIPLINE_TRACK_IDS:
            assert len(projects) >= 3, track["id"]

        for project in projects:
            assert project["id"] not in seen_project_ids, project["id"]
            seen_project_ids.add(project["id"])
            assert len(project["cost_and_sourcing_focus"]) >= 30
            assert set(project["course_ids"]) <= set(courses), project["id"]
            assert set(project.get("source_ids", [])) <= registry_ids, project["id"]
            if track["id"] in WAVE15_NEW_DISCIPLINE_TRACK_IDS:
                assert set(project["course_ids"]) <= track_courses, (
                    track["id"],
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


def test_curriculum_map_has_no_raw_e_notation_or_float_artifacts():
    curriculum = _read_json(CURRICULUM_PATH)
    found: list[tuple[str, str]] = []

    def walk(value, where: str) -> None:
        if isinstance(value, str):
            for rx in (RAW_EXPONENT, LONG_DECIMAL):
                for match in rx.finditer(value):
                    found.append((where, match.group(0)))
        elif isinstance(value, list):
            for idx, item in enumerate(value):
                walk(item, f"{where}[{idx}]")
        elif isinstance(value, dict):
            for key, item in value.items():
                if key not in SKIP_NUMBER_KEYS:
                    walk(item, f"{where}.{key}")

    walk(curriculum, "curriculum-map.json")
    assert not found, f"Raw exponent or float artifacts found in curriculum-map.json: {found}"


def test_degree_tracks_markdown_matches_wave15_counts_tracks_and_versions():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")
    courses = _load_courses()

    for expected in (
        "90 authored partial course packages",
        "18 goal-driven degree tracks",
        "4 Interdisciplinary Mission Tracks",
        "14 Focused Discipline Degrees",
        "67",
        "37",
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

    # Every `course-id` (`x.y.z`) version citation in docs/DEGREE_TRACKS.md must match course.json
    mismatches = []
    for match in re.finditer(r"`([a-z0-9-]+)`\s*\(`([0-9]+\.[0-9]+\.[0-9]+)`\)", doc):
        cid, ver = match.group(1), match.group(2)
        if cid in courses and courses[cid]["version"] != ver:
            mismatches.append((cid, ver, courses[cid]["version"]))
    assert not mismatches, f"Stale course version citations in docs/DEGREE_TRACKS.md: {mismatches}"
