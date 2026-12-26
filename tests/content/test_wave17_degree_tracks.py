"""Wave 17B-specific structural, coverage, disclaimer, and documentation regression tests.

Global live catalog totals (22 tracks / 98 courses / 75 tools / 41 benches),
prerequisite DAG acyclicity, track stage monotonicity, global non-credential disclaimers,
raw exponent/float scans, and global version citations are consolidated in
tests/content/test_wave18_degree_tracks.py.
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
    "track-materials-manufacturing-open-hardware",
    "track-energy-systems-electrochemistry-thermal",
    "track-synthetic-biology-biomanufacturing",
)

WAVE17_NEW_DISCIPLINE_TRACK_IDS = (
    "track-semiconductors-photonics-microsystems",
    "track-water-environmental-regenerative-infrastructure",
)

EXPECTED_WAVE17_ORDERED_TRACK_IDS = (
    MISSION_TRACK_IDS + PRIOR_DISCIPLINE_TRACK_IDS + WAVE17_NEW_DISCIPLINE_TRACK_IDS
)

WAVE17_NEW_COURSES = {
    "semiconductor-devices-photonics-microfabrication",
    "protein-engineering-structural-bioinformatics",
    "computer-vision-perception-autonomous-robotics",
    "water-resources-closed-loop-environmental-engineering",
}

WAVE17_EXPECTED_PROJECT_IDS = {
    "track-semiconductors-photonics-microsystems": {
        "open-photodiode-tia-snr-characterization",
        "low-cost-cmos-led-spectrometer-rig",
        "silicon-mems-microfluidic-yield-ledger",
    },
    "track-water-environmental-regenerative-infrastructure": {
        "open-type1-ro-di-uv-water-cost-ledger",
        "coupled-rainwater-greywater-fouling-replay",
        "closed-loop-water-energy-thermal-balance",
    },
}


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _track_course_set(track: dict) -> set[str]:
    return set(
        track["foundation_course_ids"]
        + track["core_course_ids"]
        + track["advanced_or_queued_course_ids"]
    )


def test_wave17_tracks_and_course_membership():
    curriculum = _read_json(CURRICULUM_PATH)
    tracks = curriculum.get("degree_tracks", [])
    assert len(tracks) >= 20
    track_ids = tuple(track["id"] for track in tracks)
    assert track_ids[:20] == EXPECTED_WAVE17_ORDERED_TRACK_IDS

    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    bench_protocols = list((ROOT / "content/bench/protocols").glob("*.json"))
    assert len(course_ids) >= 94
    assert len(bench_protocols) >= 39
    assert WAVE17_NEW_COURSES <= course_ids
    assert curriculum["catalog_only"] == []

    tracks_by_id = {track["id"]: track for track in tracks}
    membership = Counter()
    for track in tracks:
        for cid in _track_course_set(track):
            membership[cid] += 1

    for new_course in WAVE17_NEW_COURSES:
        assert membership[new_course] >= 4, (new_course, membership[new_course])

    expected_memberships = {
        "semiconductor-devices-photonics-microfabrication": (
            "track-electrical-computer-engineering",
            "track-physics-optics-applied-biophysics",
            "track-materials-manufacturing-open-hardware",
            "track-lab-facilities-energy-nuclear-materials",
            "track-semiconductors-photonics-microsystems",
        ),
        "protein-engineering-structural-bioinformatics": (
            "track-regenerative-medicine-bioengineering",
            "track-molecular-drug-discovery-pharmacology",
            "track-synthetic-biology-biomanufacturing",
            "track-biomedical-engineering",
            "track-chemistry-analytical-materials-science",
        ),
        "computer-vision-perception-autonomous-robotics": (
            "track-autonomous-labs-robotics",
            "track-computer-science-scientific-ai-labs",
            "track-electrical-computer-engineering",
            "track-mechanical-thermal-materials-engineering",
            "track-biomedical-engineering",
        ),
        "water-resources-closed-loop-environmental-engineering": (
            "track-lab-facilities-energy-nuclear-materials",
            "track-civil-structural-closed-loop-habitats",
            "track-chemical-bioprocess-materials-engineering",
            "track-energy-systems-electrochemistry-thermal",
            "track-water-environmental-regenerative-infrastructure",
        ),
    }
    for course_id, required_tracks in expected_memberships.items():
        for track_id in required_tracks:
            assert course_id in _track_course_set(tracks_by_id[track_id]), (course_id, track_id)

    pathway_courses = {cid for pathway in curriculum["pathways"] for cid in pathway["course_ids"]}
    assert WAVE17_NEW_COURSES <= pathway_courses


def test_wave17_discipline_tracks_projects_and_safety_disclaimers():
    curriculum = _read_json(CURRICULUM_PATH)
    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}

    for track_id in WAVE17_NEW_DISCIPLINE_TRACK_IDS:
        track = tracks_by_id[track_id]
        assert track.get("track_group") == "discipline"
        track_courses = _track_course_set(track)
        projects = track["hands_on_projects"]
        assert len(projects) == 3, track_id
        assert {p["id"] for p in projects} == WAVE17_EXPECTED_PROJECT_IDS[track_id], track_id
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

    semi_text = tracks_by_id["track-semiconductors-photonics-microsystems"]["non_credential_disclaimer"].casefold()
    for phrase in ("hf", "chemical-safety", "foundry tape-out", "laser-operation", "iso-14644"):
        assert phrase in semi_text, phrase

    water_text = tracks_by_id["track-water-environmental-regenerative-infrastructure"][
        "non_credential_disclaimer"
    ].casefold()
    for phrase in ("potable-water", "municipal permit", "pe ", "wfi"):
        assert phrase in water_text, phrase


def test_degree_tracks_markdown_includes_wave17_sections():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")

    for expected in (
        "### 3.15 `track-semiconductors-photonics-microsystems`",
        "### 3.16 `track-water-environmental-regenerative-infrastructure`",
    ):
        assert expected in doc, f"Missing expected content in docs/DEGREE_TRACKS.md: {expected}"

    for track_id in EXPECTED_WAVE17_ORDERED_TRACK_IDS:
        assert track_id in doc, track_id

    for new_course in WAVE17_NEW_COURSES:
        assert new_course in doc, new_course
