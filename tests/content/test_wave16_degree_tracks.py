"""Wave 16B structural, coverage, prerequisite, safety, and documentation tests for 18 goal-driven degree tracks."""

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

MISSION_TRACK_IDS = (
    "track-foundational-stem-engineering-core",
    "track-regenerative-medicine-bioengineering",
    "track-autonomous-labs-robotics",
    "track-lab-facilities-energy-nuclear-materials",
)

PRIOR_DISCIPLINE_TRACK_IDS = (
    "track-nuclear-engineering-radiation-systems",
    "track-electrical-computer-engineering",
    "track-mechanical-thermal-materials-engineering",
    "track-chemical-bioprocess-materials-engineering",
    "track-molecular-drug-discovery-pharmacology",
    "track-civil-structural-closed-loop-habitats",
    "track-biomedical-engineering",
    "track-computer-science-scientific-ai-labs",
    "track-physics-optics-applied-biophysics",
    "track-chemistry-analytical-materials-science",
    "track-applied-mathematics-quantitative-modeling",
)

WAVE16_NEW_DISCIPLINE_TRACK_IDS = (
    "track-materials-manufacturing-open-hardware",
    "track-energy-systems-electrochemistry-thermal",
    "track-synthetic-biology-biomanufacturing",
)

EXPECTED_ORDERED_TRACK_IDS = (
    MISSION_TRACK_IDS + PRIOR_DISCIPLINE_TRACK_IDS + WAVE16_NEW_DISCIPLINE_TRACK_IDS
)
ALL_DISCIPLINE_TRACK_IDS = set(PRIOR_DISCIPLINE_TRACK_IDS) | set(WAVE16_NEW_DISCIPLINE_TRACK_IDS)

WAVE16_NEW_COURSES = {
    "electrochemistry-batteries-energy-storage",
    "precision-manufacturing-open-hardware-fabrication",
    "synthetic-biology-genetic-circuits",
    "hvac-cleanrooms-environmental-control",
}

WAVE16D_BUMPED_VERSIONS = {
    "materials-science": "0.4.0",
    "materials-engineering-fabrication": "0.5.0",
    "mechanical-design": "0.3.0",
    "chemical-process-design-scale-up": "0.4.0",
    "circuits-2": "0.3.0",
    "digital-electronics": "0.3.0",
    "instrumentation-and-sensors": "0.3.0",
    "biotherapeutic-manufacturing": "0.3.0",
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


def _track_course_set(track: dict) -> set[str]:
    return set(
        track["foundation_course_ids"]
        + track["core_course_ids"]
        + track["advanced_or_queued_course_ids"]
    )


def test_wave16_eighteen_degree_tracks_schema_order_and_partition():
    curriculum = _read_json(CURRICULUM_PATH)
    schema = _read_json(SCHEMA_PATH)
    jsonschema.Draft202012Validator(schema).validate(curriculum)

    tracks = curriculum.get("degree_tracks", [])
    assert len(tracks) == 18
    track_ids = tuple(track["id"] for track in tracks)
    assert track_ids == EXPECTED_ORDERED_TRACK_IDS

    missions = [t for t in tracks if t["id"] in set(MISSION_TRACK_IDS)]
    disciplines = [t for t in tracks if t["id"] in ALL_DISCIPLINE_TRACK_IDS]
    assert len(missions) == 4
    assert len(disciplines) == 14


def test_all_90_authored_courses_covered_zero_catalog_only_and_wave16_placement():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()
    bench_protocols = list((ROOT / "content/bench/protocols").glob("*.json"))

    assert len(courses) == 90
    assert len(bench_protocols) == 37
    assert WAVE16_NEW_COURSES <= set(courses)
    assert curriculum["catalog_only"] == []

    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}
    membership = Counter()
    for track in curriculum["degree_tracks"]:
        foundation = track["foundation_course_ids"]
        core = track["core_course_ids"]
        advanced = track["advanced_or_queued_course_ids"]
        staged = foundation + core + advanced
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
    for new_course in WAVE16_NEW_COURSES:
        assert membership[new_course] >= 3, (new_course, membership[new_course])

    # Verify required cross-track placement for all 4 Wave 16 courses
    for track_id in (
        "track-lab-facilities-energy-nuclear-materials",
        "track-chemical-bioprocess-materials-engineering",
        "track-materials-manufacturing-open-hardware",
        "track-energy-systems-electrochemistry-thermal",
    ):
        assert "electrochemistry-batteries-energy-storage" in _track_course_set(tracks_by_id[track_id]), track_id
    assert (
        "electrochemistry-batteries-energy-storage"
        in _track_course_set(tracks_by_id["track-electrical-computer-engineering"])
        or "electrochemistry-batteries-energy-storage"
        in _track_course_set(tracks_by_id["track-chemistry-analytical-materials-science"])
    )

    for track_id in (
        "track-autonomous-labs-robotics",
        "track-mechanical-thermal-materials-engineering",
        "track-lab-facilities-energy-nuclear-materials",
        "track-materials-manufacturing-open-hardware",
    ):
        assert "precision-manufacturing-open-hardware-fabrication" in _track_course_set(tracks_by_id[track_id]), track_id

    for track_id in (
        "track-regenerative-medicine-bioengineering",
        "track-molecular-drug-discovery-pharmacology",
        "track-biomedical-engineering",
        "track-synthetic-biology-biomanufacturing",
    ):
        assert "synthetic-biology-genetic-circuits" in _track_course_set(tracks_by_id[track_id]), track_id

    for track_id in (
        "track-lab-facilities-energy-nuclear-materials",
        "track-civil-structural-closed-loop-habitats",
        "track-mechanical-thermal-materials-engineering",
        "track-energy-systems-electrochemistry-thermal",
    ):
        assert "hvac-cleanrooms-environmental-control" in _track_course_set(tracks_by_id[track_id]), track_id

    # Verify all 4 Wave 16 courses are integrated into curriculum pathways cleanly
    pathway_courses = {cid for pathway in curriculum["pathways"] for cid in pathway["course_ids"]}
    assert WAVE16_NEW_COURSES <= pathway_courses


def test_wave16_stage_monotonicity_and_global_acyclic_prerequisites():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()

    # Global prerequisite DAG acyclicity across all 90 courses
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

    # Zero stage inversions across all 18 tracks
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


def test_wave16_non_credential_disclaimers_safety_scope_and_projects():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}

    seen_project_ids: set[str] = set()
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}
    new_track_ids = set(WAVE16_NEW_DISCIPLINE_TRACK_IDS)

    for track in curriculum["degree_tracks"]:
        disclaimer = track["non_credential_disclaimer"].casefold()
        assert "hr degree certificate" in disclaimer or "certificate" in disclaimer, track["id"]
        assert "academic credit" in disclaimer or "credit" in disclaimer, track["id"]
        assert "accreditation" in disclaimer, track["id"]
        assert any(neg in disclaimer for neg in ("no ", "not ", "neither ", "without ")), track["id"]
        assert "self-study" in disclaimer or "open-source" in disclaimer, track["id"]

        track_courses = _track_course_set(track)
        projects = track["hands_on_projects"]
        if track["id"] in new_track_ids:
            assert len(projects) >= 3, track["id"]

        for project in projects:
            assert project["id"] not in seen_project_ids, project["id"]
            seen_project_ids.add(project["id"])
            assert len(project["cost_and_sourcing_focus"]) >= 30
            assert set(project["course_ids"]) <= set(courses), project["id"]
            assert set(project.get("source_ids", [])) <= registry_ids, project["id"]
            if track["id"] in new_track_ids:
                assert project.get("source_ids"), (track["id"], project["id"])
                assert set(project["course_ids"]) <= track_courses, (
                    track["id"],
                    project["id"],
                    set(project["course_ids"]) - track_courses,
                )

    # Verify domain-specific non-operational/safety scope disclaimers on the 3 new Wave 16 tracks
    mfg_text = tracks_by_id["track-materials-manufacturing-open-hardware"]["non_credential_disclaimer"].casefold()
    for phrase in ("machine-shop", "cnc", "supplier qualification", "production release"):
        assert phrase in mfg_text, phrase

    energy_text = tracks_by_id["track-energy-systems-electrochemistry-thermal"]["non_credential_disclaimer"].casefold()
    for phrase in ("ul", "grid-interconnection", "radiological licensing", "pe ", "iso-14644"):
        assert phrase in energy_text, phrase

    synbio_text = tracks_by_id["track-synthetic-biology-biomanufacturing"]["non_credential_disclaimer"].casefold()
    for phrase in ("benign", "clinical", "human-dosing", "gmp", "pathogen"):
        assert phrase in synbio_text, phrase


def test_wave16_curriculum_map_has_no_raw_e_notation_or_float_artifacts():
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


def test_degree_tracks_markdown_matches_wave16_counts_tracks_and_all_versions():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")
    courses = _load_courses()

    for expected in (
        "90 authored partial course packages",
        "18 goal-driven degree tracks",
        "4 Interdisciplinary Mission Tracks",
        "14 Focused Discipline Degrees",
        "67",
        "37",
        "(90 Total)",
        "### 3.12 `track-materials-manufacturing-open-hardware`",
        "### 3.13 `track-energy-systems-electrochemistry-thermal`",
        "### 3.14 `track-synthetic-biology-biomanufacturing`",
    ):
        assert expected in doc, f"Missing expected content in docs/DEGREE_TRACKS.md: {expected}"

    for track_id in EXPECTED_ORDERED_TRACK_IDS:
        assert track_id in doc, track_id

    for new_course in WAVE16_NEW_COURSES:
        assert new_course in doc, new_course

    # Verify every `course-id` (`x.y.z`) version citation in docs/DEGREE_TRACKS.md matches course.json
    cited_versions: dict[str, set[str]] = {}
    mismatches = []
    for match in re.finditer(r"`([a-z0-9-]+)`\s*\(`([0-9]+\.[0-9]+\.[0-9]+)`\)", doc):
        cid, ver = match.group(1), match.group(2)
        cited_versions.setdefault(cid, set()).add(ver)
        if cid in courses and courses[cid]["version"] != ver:
            mismatches.append((cid, ver, courses[cid]["version"]))
    assert not mismatches, f"Stale course version citations in docs/DEGREE_TRACKS.md: {mismatches}"

    for cid, expected_ver in WAVE16D_BUMPED_VERSIONS.items():
        assert courses[cid]["version"] == expected_ver
        assert cited_versions.get(cid) == {expected_ver}, (cid, cited_versions.get(cid), expected_ver)
