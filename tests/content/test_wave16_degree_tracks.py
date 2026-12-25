"""Wave 16B-specific structural, coverage, disclaimer, and documentation regression tests.

Global live catalog totals (20 tracks / 94 courses / 71 tools / 39 benches),
prerequisite DAG acyclicity, track stage monotonicity, global non-credential disclaimers,
raw exponent/float scans, and global version citations are consolidated in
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

EXPECTED_WAVE16_ORDERED_TRACK_IDS = (
    MISSION_TRACK_IDS + PRIOR_DISCIPLINE_TRACK_IDS + WAVE16_NEW_DISCIPLINE_TRACK_IDS
)

WAVE16_NEW_COURSES = {
    "electrochemistry-batteries-energy-storage",
    "precision-manufacturing-open-hardware-fabrication",
    "synthetic-biology-genetic-circuits",
    "hvac-cleanrooms-environmental-control",
}


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _track_course_set(track: dict) -> set[str]:
    return set(
        track["foundation_course_ids"]
        + track["core_course_ids"]
        + track["advanced_or_queued_course_ids"]
    )


def test_wave16_tracks_and_course_membership():
    curriculum = _read_json(CURRICULUM_PATH)
    tracks = curriculum.get("degree_tracks", [])
    assert len(tracks) >= 18
    track_ids = tuple(track["id"] for track in tracks)
    assert track_ids[:18] == EXPECTED_WAVE16_ORDERED_TRACK_IDS

    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    bench_protocols = list((ROOT / "content/bench/protocols").glob("*.json"))
    assert len(course_ids) >= 90
    assert len(bench_protocols) >= 37
    assert WAVE16_NEW_COURSES <= course_ids
    assert curriculum["catalog_only"] == []

    tracks_by_id = {track["id"]: track for track in tracks}
    membership = Counter()
    for track in tracks:
        for cid in _track_course_set(track):
            membership[cid] += 1

    for new_course in WAVE16_NEW_COURSES:
        assert membership[new_course] >= 3, (new_course, membership[new_course])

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

    pathway_courses = {cid for pathway in curriculum["pathways"] for cid in pathway["course_ids"]}
    assert WAVE16_NEW_COURSES <= pathway_courses


def test_wave16_discipline_tracks_projects_and_safety_disclaimers():
    curriculum = _read_json(CURRICULUM_PATH)
    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}

    for track_id in WAVE16_NEW_DISCIPLINE_TRACK_IDS:
        track = tracks_by_id[track_id]
        track_courses = _track_course_set(track)
        projects = track["hands_on_projects"]
        assert len(projects) >= 3, track_id
        for project in projects:
            assert len(project["cost_and_sourcing_focus"]) >= 30, project["id"]
            assert project.get("source_ids"), (track_id, project["id"])
            assert set(project["course_ids"]) <= course_ids, project["id"]
            assert set(project["source_ids"]) <= registry_ids, project["id"]
            assert set(project["course_ids"]) <= track_courses, (
                track_id,
                project["id"],
                set(project["course_ids"]) - track_courses,
            )

    mfg_text = tracks_by_id["track-materials-manufacturing-open-hardware"]["non_credential_disclaimer"].casefold()
    for phrase in ("machine-shop", "cnc", "supplier qualification", "production release"):
        assert phrase in mfg_text, phrase

    energy_text = tracks_by_id["track-energy-systems-electrochemistry-thermal"]["non_credential_disclaimer"].casefold()
    for phrase in ("ul", "grid-interconnection", "radiological licensing", "pe ", "iso-14644"):
        assert phrase in energy_text, phrase

    synbio_text = tracks_by_id["track-synthetic-biology-biomanufacturing"]["non_credential_disclaimer"].casefold()
    for phrase in ("benign", "clinical", "human-dosing", "gmp", "pathogen"):
        assert phrase in synbio_text, phrase


def test_degree_tracks_markdown_includes_wave16_sections():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")

    for expected in (
        "### 3.12 `track-materials-manufacturing-open-hardware`",
        "### 3.13 `track-energy-systems-electrochemistry-thermal`",
        "### 3.14 `track-synthetic-biology-biomanufacturing`",
    ):
        assert expected in doc, f"Missing expected content in docs/DEGREE_TRACKS.md: {expected}"

    for track_id in EXPECTED_WAVE16_ORDERED_TRACK_IDS:
        assert track_id in doc, track_id

    for new_course in WAVE16_NEW_COURSES:
        assert new_course in doc, new_course
