"""Wave 20B canonical structural, coverage, prerequisite, safety, validator, and documentation tests for 26 goal-driven degree tracks."""

from __future__ import annotations

import json
import re
from collections import Counter
from copy import deepcopy
from pathlib import Path

import jsonschema

from tests.content.test_content_validation import minimal_repository
from tools.validate_content import validate_repository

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
    "track-semiconductors-photonics-microsystems",
    "track-water-environmental-regenerative-infrastructure",
    "track-biomedical-imaging-quantitative-diagnostics",
    "track-geroscience-epigenetics-longevity-systems",
    "track-bioanalytical-proteomics-cryopreservation",
    "track-plasma-fusion-vacuum-cryogenic-engineering",
)

WAVE20_NEW_DISCIPLINE_TRACK_IDS = (
    "track-neuroscience-neural-engineering-brain-longevity",
    "track-computational-engineering-rf-multiphysics-simulation",
)

EXPECTED_ORDERED_TRACK_IDS = (
    MISSION_TRACK_IDS + PRIOR_DISCIPLINE_TRACK_IDS + WAVE20_NEW_DISCIPLINE_TRACK_IDS
)
ALL_DISCIPLINE_TRACK_IDS = set(PRIOR_DISCIPLINE_TRACK_IDS) | set(WAVE20_NEW_DISCIPLINE_TRACK_IDS)

WAVE20_NEW_COURSES = {
    "quantitative-neuroscience-neural-engineering",
    "algorithms-data-structures-scientific-software",
    "rf-microwave-electromagnetics-antennas",
    "computational-mechanics-fem-cfd-multiphysics",
}

WAVE20D_BUMPED_VERSIONS = {
    "chemical-engineering-foundations": "0.5.0",
    "chemical-process-design-scale-up": "0.5.0",
    "developmental-biology": "0.4.0",
    "digital-electronics": "0.4.0",
    "gene-therapy": "0.4.0",
    "materials-science": "0.5.0",
    "mechanics-of-materials": "0.4.0",
    "medicinal-chemistry": "0.4.0",
    "pharmacology": "0.4.0",
    "physical-chemistry": "0.4.0",
    "signals-and-systems": "0.4.0",
    "statistical-quantum-physics": "0.4.0",
}

WAVE20_EXPECTED_PROJECT_IDS = {
    "track-neuroscience-neural-engineering-brain-longevity": {
        "open-biosignal-eeg-afe-noise-and-impedance-audit",
        "synthetic-cable-hodgkin-huxley-spike-sorting-workbench",
        "synthetic-bbb-glymphatic-proteostasis-aging-simulator",
    },
    "track-computational-engineering-rf-multiphysics-simulation": {
        "open-fea-cfd-mesh-gci-thermoelastic-benchmark-suite",
        "open-nanovna-s11-matching-and-emi-shielding-audit",
        "deterministic-sparse-pde-and-dag-pipeline-profiler",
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


def test_wave20_twenty_six_degree_tracks_schema_order_and_track_group_partition():
    curriculum = _read_json(CURRICULUM_PATH)
    schema = _read_json(SCHEMA_PATH)
    jsonschema.Draft202012Validator(schema).validate(curriculum)

    tracks = curriculum.get("degree_tracks", [])
    assert len(tracks) == 26
    track_ids = tuple(track["id"] for track in tracks)
    assert track_ids == EXPECTED_ORDERED_TRACK_IDS

    mission_set = set(MISSION_TRACK_IDS)
    missions = [t for t in tracks if t.get("track_group") == "mission"]
    disciplines = [t for t in tracks if t.get("track_group") == "discipline"]
    assert len(missions) == 4
    assert len(disciplines) == 22
    assert {t["id"] for t in missions} == mission_set
    assert {t["id"] for t in disciplines} == ALL_DISCIPLINE_TRACK_IDS

    mission_projects = sum(len(t["hands_on_projects"]) for t in missions)
    discipline_projects = sum(len(t["hands_on_projects"]) for t in disciplines)
    assert mission_projects == 11
    assert discipline_projects == 66
    assert mission_projects + discipline_projects == 77


def test_all_106_authored_courses_covered_zero_catalog_only_and_wave20_placement():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()
    bench_protocols = list((ROOT / "content/bench/protocols").glob("*.json"))

    assert len(courses) == 106
    assert len(bench_protocols) == 47
    assert WAVE20_NEW_COURSES <= set(courses)
    assert all(courses[cid]["maturity"] == "partial" for cid in courses)
    assert curriculum["catalog_only"] == []

    for cid in WAVE20_NEW_COURSES:
        assert courses[cid]["version"] == "0.2.0", (cid, courses[cid]["version"])
    for cid, expected_ver in WAVE20D_BUMPED_VERSIONS.items():
        assert courses[cid]["version"] == expected_ver, (cid, courses[cid]["version"], expected_ver)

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
    for new_course in WAVE20_NEW_COURSES:
        assert membership[new_course] >= 5, (new_course, membership[new_course])

    expected_memberships = {
        "quantitative-neuroscience-neural-engineering": (
            "track-neuroscience-neural-engineering-brain-longevity",
            "track-regenerative-medicine-bioengineering",
            "track-biomedical-engineering",
            "track-physics-optics-applied-biophysics",
            "track-biomedical-imaging-quantitative-diagnostics",
            "track-geroscience-epigenetics-longevity-systems",
        ),
        "algorithms-data-structures-scientific-software": (
            "track-computational-engineering-rf-multiphysics-simulation",
            "track-computer-science-scientific-ai-labs",
            "track-applied-mathematics-quantitative-modeling",
            "track-autonomous-labs-robotics",
            "track-electrical-computer-engineering",
        ),
        "rf-microwave-electromagnetics-antennas": (
            "track-computational-engineering-rf-multiphysics-simulation",
            "track-electrical-computer-engineering",
            "track-physics-optics-applied-biophysics",
            "track-semiconductors-photonics-microsystems",
            "track-biomedical-imaging-quantitative-diagnostics",
            "track-plasma-fusion-vacuum-cryogenic-engineering",
        ),
        "computational-mechanics-fem-cfd-multiphysics": (
            "track-computational-engineering-rf-multiphysics-simulation",
            "track-mechanical-thermal-materials-engineering",
            "track-civil-structural-closed-loop-habitats",
            "track-applied-mathematics-quantitative-modeling",
            "track-materials-manufacturing-open-hardware",
            "track-nuclear-engineering-radiation-systems",
            "track-plasma-fusion-vacuum-cryogenic-engineering",
        ),
    }
    for course_id, required_tracks in expected_memberships.items():
        for track_id in required_tracks:
            assert course_id in _track_course_set(tracks_by_id[track_id]), (course_id, track_id)

    assert len(curriculum["pathways"]) == 11
    pathways_by_id = {p["id"]: p for p in curriculum["pathways"]}
    pathway_courses = {cid for pathway in curriculum["pathways"] for cid in pathway["course_ids"]}
    assert WAVE20_NEW_COURSES <= pathway_courses

    # Verify preserved pathways were not altered verbatim
    assert pathways_by_id["chemical-process-engineering"]["course_ids"] == [
        "calculus-1",
        "calculus-2",
        "general-chemistry-1",
        "general-chemistry-2",
        "statistics",
        "transport",
        "lab-measurement",
        "chemical-engineering-foundations",
        "chemical-process-design-scale-up",
    ]
    assert pathways_by_id["jhu-regenerative-stem-cell-prerequisites"]["course_ids"] == [
        "organic-chemistry",
        "biochemistry",
        "molecular-biology",
        "cell-biology",
        "developmental-biology",
        "gene-therapy",
        "regenerative-medicine",
        "bioethics",
        "stem-cell-biology",
        "tissue-engineered-drug-discovery",
        "biotherapeutic-manufacturing",
        "cell-culture-stem-cell-lab",
    ]


def test_wave20_stage_monotonicity_and_global_acyclic_prerequisites():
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


def test_wave20_validator_detects_degree_track_stage_inversion(tmp_path: Path):
    repo = minimal_repository(tmp_path / "repo", ("cell-biology", "genetics", "calculus-1"))
    baseline = validate_repository(repo)
    assert baseline.ok, baseline.errors

    cm_path = repo / "content/curriculum-map.json"
    cm = _read_json(cm_path)
    tracks = deepcopy(cm["degree_tracks"])
    target = next(t for t in tracks if t["id"] == "track-neuroscience-neural-engineering-brain-longevity")
    for key in ("foundation_course_ids", "core_course_ids", "advanced_or_queued_course_ids"):
        target[key] = [cid for cid in target[key] if cid not in {"cell-biology", "genetics"}]
    target["foundation_course_ids"].append("genetics")
    target["advanced_or_queued_course_ids"].append("cell-biology")
    cm["degree_tracks"] = tracks
    cm_path.write_text(json.dumps(cm, indent=2) + "\n", encoding="utf-8")

    report = validate_repository(repo)
    assert not report.ok
    inversion_errors = [err for err in report.errors if err["code"] == "degree-track-stage-inversion"]
    assert inversion_errors, report.errors
    assert any(
        "track-neuroscience-neural-engineering-brain-longevity" in err["message"]
        and "genetics" in err["message"]
        and "cell-biology" in err["message"]
        for err in inversion_errors
    ), inversion_errors


def test_wave20_non_credential_disclaimers_safety_scope_and_projects():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}

    seen_project_ids: set[str] = set()
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}
    new_track_ids = set(WAVE20_NEW_DISCIPLINE_TRACK_IDS)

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
            assert {p["id"] for p in projects} == WAVE20_EXPECTED_PROJECT_IDS[track["id"]], track["id"]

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

    assert len(seen_project_ids) == 77

    neuro_text = tracks_by_id["track-neuroscience-neural-engineering-brain-longevity"][
        "non_credential_disclaimer"
    ].casefold()
    for phrase in (
        "synthetic",
        "non-clinical",
        "non-diagnostic",
        "non-therapeutic",
        "diagnostic eeg",
        "neuromodulation therapy",
        "human neural-implant",
        "fda medical device",
    ):
        assert phrase in neuro_text, phrase

    comp_rf_text = tracks_by_id["track-computational-engineering-rf-multiphysics-simulation"][
        "non_credential_disclaimer"
    ].casefold()
    for phrase in (
        "synthetic",
        "pe structural stamping",
        "asme bpvc",
        "fcc/itu",
        "iec 60601-2-33",
        "do-178c/iec 62304",
    ):
        assert phrase in comp_rf_text, phrase


def test_wave20_curriculum_map_has_no_raw_e_notation_or_float_artifacts():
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


def test_degree_tracks_markdown_matches_wave20_counts_tracks_and_all_versions():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()

    for expected in (
        "106 authored partial course packages",
        "26 goal-driven degree tracks",
        "4 Interdisciplinary Mission Tracks",
        "22 Focused Discipline Degrees",
        "**77** open-source cost-reducing hands-on projects",
        "**83** deterministic Study Tools",
        "**47** stateful Bench Practice simulations",
        "106/106",
        "(106 Total)",
        "### 3.21 `track-neuroscience-neural-engineering-brain-longevity`",
        "### 3.22 `track-computational-engineering-rf-multiphysics-simulation`",
    ):
        assert expected in doc, f"Missing expected content in docs/DEGREE_TRACKS.md: {expected}"

    for track_id in EXPECTED_ORDERED_TRACK_IDS:
        assert track_id in doc, track_id

    for new_course in WAVE20_NEW_COURSES:
        assert new_course in doc, new_course

    cited_versions: dict[str, set[str]] = {}
    mismatches = []
    for match in re.finditer(r"`([a-z0-9-]+)`\s*\(`([0-9]+\.[0-9]+\.[0-9]+)`\)", doc):
        cid, ver = match.group(1), match.group(2)
        cited_versions.setdefault(cid, set()).add(ver)
        if cid in courses and courses[cid]["version"] != ver:
            mismatches.append((cid, ver, courses[cid]["version"]))
    assert not mismatches, f"Stale course version citations in docs/DEGREE_TRACKS.md: {mismatches}"

    for cid, expected_ver in WAVE20D_BUMPED_VERSIONS.items():
        assert courses[cid]["version"] == expected_ver
        assert cited_versions.get(cid) == {expected_ver}, (cid, cited_versions.get(cid), expected_ver)

    for cid in WAVE20_NEW_COURSES:
        assert courses[cid]["version"] == "0.2.0"
        assert cited_versions.get(cid) == {"0.2.0"}, (cid, cited_versions.get(cid))

    # Confirm all 26 track sections in docs/DEGREE_TRACKS.md match curriculum-map.json staged course counts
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
