"""Wave 17B canonical structural, coverage, prerequisite, safety, and documentation tests for 20 goal-driven degree tracks."""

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
    "track-materials-manufacturing-open-hardware",
    "track-energy-systems-electrochemistry-thermal",
    "track-synthetic-biology-biomanufacturing",
)

WAVE17_NEW_DISCIPLINE_TRACK_IDS = (
    "track-semiconductors-photonics-microsystems",
    "track-water-environmental-regenerative-infrastructure",
)

EXPECTED_ORDERED_TRACK_IDS = (
    MISSION_TRACK_IDS + PRIOR_DISCIPLINE_TRACK_IDS + WAVE17_NEW_DISCIPLINE_TRACK_IDS
)
ALL_DISCIPLINE_TRACK_IDS = set(PRIOR_DISCIPLINE_TRACK_IDS) | set(WAVE17_NEW_DISCIPLINE_TRACK_IDS)

WAVE17_NEW_COURSES = {
    "semiconductor-devices-photonics-microfabrication",
    "protein-engineering-structural-bioinformatics",
    "computer-vision-perception-autonomous-robotics",
    "water-resources-closed-loop-environmental-engineering",
}

WAVE17D_BUMPED_VERSIONS = {
    "statics": "0.3.0",
    "precalculus": "0.3.0",
    "embedded-systems": "0.3.0",
    "computer-architecture-embedded-systems": "0.3.0",
    "construction-engineering": "0.3.0",
    "autonomous-labs-automation": "0.3.0",
    "medicinal-chemistry": "0.3.0",
    "regenerative-medicine": "0.3.0",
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


def test_wave17_twenty_degree_tracks_schema_order_and_track_group_partition():
    curriculum = _read_json(CURRICULUM_PATH)
    schema = _read_json(SCHEMA_PATH)
    jsonschema.Draft202012Validator(schema).validate(curriculum)

    tracks = curriculum.get("degree_tracks", [])
    assert len(tracks) == 20
    track_ids = tuple(track["id"] for track in tracks)
    assert track_ids == EXPECTED_ORDERED_TRACK_IDS

    mission_set = set(MISSION_TRACK_IDS)
    missions = [t for t in tracks if t.get("track_group") == "mission"]
    disciplines = [t for t in tracks if t.get("track_group") == "discipline"]
    assert len(missions) == 4
    assert len(disciplines) == 16
    assert {t["id"] for t in missions} == mission_set
    assert {t["id"] for t in disciplines} == ALL_DISCIPLINE_TRACK_IDS


def test_all_94_authored_courses_covered_zero_catalog_only_and_wave17_placement():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()
    bench_protocols = list((ROOT / "content/bench/protocols").glob("*.json"))

    assert len(courses) == 94
    assert len(bench_protocols) == 39
    assert WAVE17_NEW_COURSES <= set(courses)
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


def test_wave17_stage_monotonicity_and_global_acyclic_prerequisites():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()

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


def test_wave17_non_credential_disclaimers_safety_scope_and_projects():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}

    seen_project_ids: set[str] = set()
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}
    new_track_ids = set(WAVE17_NEW_DISCIPLINE_TRACK_IDS)

    for track in curriculum["degree_tracks"]:
        disclaimer = track["non_credential_disclaimer"].casefold()
        assert re.search(r"\b(?:hr degree )?certificates?\b", disclaimer), track["id"]
        assert re.search(r"\b(?:academic )?credit\b", disclaimer), track["id"]
        assert re.search(r"\baccreditation\b", disclaimer), track["id"]
        assert any(neg in disclaimer for neg in ("no ", "not ", "neither ", "without ")), track["id"]
        assert "self-study" in disclaimer or "open-source" in disclaimer, track["id"]

        track_courses = _track_course_set(track)
        projects = track["hands_on_projects"]
        if track["id"] in new_track_ids:
            assert len(projects) == 3, track["id"]
            assert {p["id"] for p in projects} == WAVE17_EXPECTED_PROJECT_IDS[track["id"]], track["id"]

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

    semi_text = tracks_by_id["track-semiconductors-photonics-microsystems"]["non_credential_disclaimer"].casefold()
    for phrase in ("hf", "chemical-safety", "foundry tape-out", "laser-operation", "iso-14644"):
        assert phrase in semi_text, phrase

    water_text = tracks_by_id["track-water-environmental-regenerative-infrastructure"][
        "non_credential_disclaimer"
    ].casefold()
    for phrase in ("potable-water", "municipal permit", "pe ", "wfi"):
        assert phrase in water_text, phrase


def test_wave17_curriculum_map_has_no_raw_e_notation_or_float_artifacts():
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


def test_degree_tracks_markdown_matches_wave17_counts_tracks_and_all_versions():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()

    for expected in (
        "94 authored partial course packages",
        "20 goal-driven degree tracks",
        "4 Interdisciplinary Mission Tracks",
        "16 Focused Discipline Degrees",
        "**71** deterministic Study Tools",
        "**39** stateful Bench Practice simulations",
        "94/94",
        "(94 Total)",
        "### 3.15 `track-semiconductors-photonics-microsystems`",
        "### 3.16 `track-water-environmental-regenerative-infrastructure`",
    ):
        assert expected in doc, f"Missing expected content in docs/DEGREE_TRACKS.md: {expected}"

    for track_id in EXPECTED_ORDERED_TRACK_IDS:
        assert track_id in doc, track_id

    for new_course in WAVE17_NEW_COURSES:
        assert new_course in doc, new_course

    cited_versions: dict[str, set[str]] = {}
    mismatches = []
    for match in re.finditer(r"`([a-z0-9-]+)`\s*\(`([0-9]+\.[0-9]+\.[0-9]+)`\)", doc):
        cid, ver = match.group(1), match.group(2)
        cited_versions.setdefault(cid, set()).add(ver)
        if cid in courses and courses[cid]["version"] != ver:
            mismatches.append((cid, ver, courses[cid]["version"]))
    assert not mismatches, f"Stale course version citations in docs/DEGREE_TRACKS.md: {mismatches}"

    for cid, expected_ver in WAVE17D_BUMPED_VERSIONS.items():
        assert courses[cid]["version"] == expected_ver
        assert cited_versions.get(cid) == {expected_ver}, (cid, cited_versions.get(cid), expected_ver)

    for cid in WAVE17_NEW_COURSES:
        assert courses[cid]["version"] == "0.2.0"
        assert cited_versions.get(cid) == {"0.2.0"}, (cid, cited_versions.get(cid))

    # Confirm all 20 track sections in docs/DEGREE_TRACKS.md match curriculum-map.json staged course counts
    for track in curriculum["degree_tracks"]:
        expected_total = len(_track_course_set(track))
        table_match = re.search(
            rf"\|\s*`{re.escape(track['id'])}`.*?\|\s*(\d+)\s+authored packages",
            doc,
        )
        assert table_match and int(table_match.group(1)) == expected_total, (
            track["id"],
            table_match.group(1) if table_match else None,
            expected_total,
        )
        section_match = re.search(
            rf"### \d+\.\d+ `{re.escape(track['id'])}`.*?\*\*Staged Progression \((\d+) Authored Packages\):\*\*",
            doc,
            re.DOTALL,
        )
        assert section_match and int(section_match.group(1)) == expected_total, (
            track["id"],
            section_match.group(1) if section_match else None,
            expected_total,
        )
