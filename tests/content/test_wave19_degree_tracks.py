"""Wave 19B-specific structural, coverage, disclaimer, validator, and documentation regression tests.

Global live catalog totals (26 tracks / 106 courses / 83 tools / 47 benches),
prerequisite DAG acyclicity, track stage monotonicity, global non-credential disclaimers,
raw exponent/float scans, and global version citations are consolidated in
tests/content/test_wave20_degree_tracks.py.
"""

from __future__ import annotations

import json
from collections import Counter
from copy import deepcopy
from pathlib import Path

from tests.content.test_content_validation import minimal_repository
from tools.validate_content import validate_repository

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
    "track-semiconductors-photonics-microsystems",
    "track-water-environmental-regenerative-infrastructure",
    "track-biomedical-imaging-quantitative-diagnostics",
    "track-geroscience-epigenetics-longevity-systems",
)

WAVE19_NEW_DISCIPLINE_TRACK_IDS = (
    "track-bioanalytical-proteomics-cryopreservation",
    "track-plasma-fusion-vacuum-cryogenic-engineering",
)

EXPECTED_ORDERED_TRACK_IDS = (
    MISSION_TRACK_IDS + PRIOR_DISCIPLINE_TRACK_IDS + WAVE19_NEW_DISCIPLINE_TRACK_IDS
)
ALL_DISCIPLINE_TRACK_IDS = set(PRIOR_DISCIPLINE_TRACK_IDS) | set(WAVE19_NEW_DISCIPLINE_TRACK_IDS)

WAVE19_NEW_COURSES = {
    "cryobiology-biopreservation-low-temperature-biophysics",
    "mass-spectrometry-proteomics-bioanalytical-instrumentation",
    "optimal-control-state-estimation-robot-manipulation",
    "plasma-physics-fusion-vacuum-cryogenic-systems",
}

WAVE19_EXPECTED_PROJECT_IDS = {
    "track-bioanalytical-proteomics-cryopreservation": {
        "synthetic-tof-isotope-dilution-lcms-calibration-audit",
        "synthetic-vitrification-osmotic-nanowarming-protocol-simulator",
        "open-hardware-benchtop-vacuum-cryostorage-microfluidic-bom",
    },
    "track-plasma-fusion-vacuum-cryogenic-engineering": {
        "synthetic-tokamak-mhd-lawson-power-balance-workbench",
        "uhv-knudsen-conductance-outgassing-pumpdown-audit",
        "superconducting-magnet-quench-mli-cryoplant-bom-ledger",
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


def test_wave19_tracks_and_course_membership():
    curriculum = _read_json(CURRICULUM_PATH)
    tracks = curriculum.get("degree_tracks", [])
    assert len(tracks) >= 24
    track_ids = tuple(track["id"] for track in tracks)
    assert set(EXPECTED_ORDERED_TRACK_IDS) <= set(track_ids)

    missions = [t for t in tracks if t.get("track_group") == "mission"]
    disciplines = [t for t in tracks if t.get("track_group") == "discipline"]
    assert len(missions) >= 4
    assert len(disciplines) >= 20
    assert set(MISSION_TRACK_IDS) <= {t["id"] for t in missions}
    assert ALL_DISCIPLINE_TRACK_IDS <= {t["id"] for t in disciplines}

    mission_projects = sum(len(t["hands_on_projects"]) for t in missions)
    discipline_projects = sum(len(t["hands_on_projects"]) for t in disciplines)
    assert mission_projects >= 11
    assert discipline_projects >= 60
    assert mission_projects + discipline_projects >= 71

    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    bench_protocols = list((ROOT / "content/bench/protocols").glob("*.json"))
    assert len(course_ids) >= 102
    assert len(bench_protocols) >= 44
    assert WAVE19_NEW_COURSES <= course_ids
    assert curriculum["catalog_only"] == []

    tracks_by_id = {track["id"]: track for track in tracks}
    membership = Counter()
    for track in tracks:
        for cid in _track_course_set(track):
            membership[cid] += 1

    for new_course in WAVE19_NEW_COURSES:
        assert membership[new_course] >= 4, (new_course, membership[new_course])

    expected_memberships = {
        "cryobiology-biopreservation-low-temperature-biophysics": (
            "track-bioanalytical-proteomics-cryopreservation",
            "track-regenerative-medicine-bioengineering",
            "track-biomedical-engineering",
            "track-geroscience-epigenetics-longevity-systems",
            "track-physics-optics-applied-biophysics",
            "track-chemical-bioprocess-materials-engineering",
        ),
        "mass-spectrometry-proteomics-bioanalytical-instrumentation": (
            "track-bioanalytical-proteomics-cryopreservation",
            "track-chemistry-analytical-materials-science",
            "track-molecular-drug-discovery-pharmacology",
            "track-biomedical-engineering",
            "track-synthetic-biology-biomanufacturing",
            "track-biomedical-imaging-quantitative-diagnostics",
        ),
        "optimal-control-state-estimation-robot-manipulation": (
            "track-autonomous-labs-robotics",
            "track-electrical-computer-engineering",
            "track-mechanical-thermal-materials-engineering",
            "track-computer-science-scientific-ai-labs",
            "track-applied-mathematics-quantitative-modeling",
            "track-materials-manufacturing-open-hardware",
        ),
        "plasma-physics-fusion-vacuum-cryogenic-systems": (
            "track-plasma-fusion-vacuum-cryogenic-engineering",
            "track-nuclear-engineering-radiation-systems",
            "track-lab-facilities-energy-nuclear-materials",
            "track-energy-systems-electrochemistry-thermal",
            "track-physics-optics-applied-biophysics",
            "track-semiconductors-photonics-microsystems",
        ),
    }
    for course_id, required_tracks in expected_memberships.items():
        for track_id in required_tracks:
            assert course_id in _track_course_set(tracks_by_id[track_id]), (course_id, track_id)

    assert len(curriculum["pathways"]) >= 11
    pathways_by_id = {p["id"]: p for p in curriculum["pathways"]}
    assert "nuclear-plasma-radiation-systems" in pathways_by_id
    np_pathway = pathways_by_id["nuclear-plasma-radiation-systems"]
    assert {
        "nuclear-engineering",
        "nuclear-thermal-hydraulics-materials",
        "radiation-detection-measurement",
        "nuclear-systems-integration-capstone",
        "plasma-physics-fusion-vacuum-cryogenic-systems",
    } <= set(np_pathway["course_ids"])
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}
    assert np_pathway["source_ids"]
    assert set(np_pathway["source_ids"]) <= registry_ids

    pathway_courses = {cid for pathway in curriculum["pathways"] for cid in pathway["course_ids"]}
    assert WAVE19_NEW_COURSES <= pathway_courses


def test_wave19_validator_detects_degree_track_stage_inversion(tmp_path: Path):
    repo = minimal_repository(tmp_path / "repo", ("cell-biology", "genetics", "calculus-1"))
    baseline = validate_repository(repo)
    assert baseline.ok, baseline.errors

    cm_path = repo / "content/curriculum-map.json"
    cm = _read_json(cm_path)
    tracks = deepcopy(cm["degree_tracks"])
    target = next(t for t in tracks if t["id"] == "track-bioanalytical-proteomics-cryopreservation")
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
        "track-bioanalytical-proteomics-cryopreservation" in err["message"]
        and "genetics" in err["message"]
        and "cell-biology" in err["message"]
        for err in inversion_errors
    ), inversion_errors


def test_wave19_discipline_tracks_projects_and_safety_disclaimers():
    curriculum = _read_json(CURRICULUM_PATH)
    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}

    total_projects = sum(len(t["hands_on_projects"]) for t in curriculum["degree_tracks"])
    assert total_projects >= 71

    for track_id in WAVE19_NEW_DISCIPLINE_TRACK_IDS:
        track = tracks_by_id[track_id]
        assert track.get("track_group") == "discipline"
        track_courses = _track_course_set(track)
        projects = track["hands_on_projects"]
        assert len(projects) == 3, track_id
        assert {p["id"] for p in projects} == WAVE19_EXPECTED_PROJECT_IDS[track_id], track_id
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

    bioanalytical_text = tracks_by_id["track-bioanalytical-proteomics-cryopreservation"][
        "non_credential_disclaimer"
    ].casefold()
    for phrase in ("synthetic", "non-clinical", "non-diagnostic", "non-forensic", "human organ transplant", "fda/aatb"):
        assert phrase in bioanalytical_text, phrase

    plasma_text = tracks_by_id["track-plasma-fusion-vacuum-cryogenic-engineering"][
        "non_credential_disclaimer"
    ].casefold()
    for phrase in ("unclassified", "nrc", "tritium", "asme bpvc", "cryogen-odh", "pe stamping"):
        assert phrase in plasma_text, phrase


def test_degree_tracks_markdown_includes_wave19_sections():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")

    for expected in (
        "MIT 5.310 / 20.320 / 2.51 / 7.91J",
        "MIT 22.611J / 22.615 / 22.312",
        "### 3.19 `track-bioanalytical-proteomics-cryopreservation`",
        "### 3.20 `track-plasma-fusion-vacuum-cryogenic-engineering`",
    ):
        assert expected in doc, f"Missing expected content in docs/DEGREE_TRACKS.md: {expected}"

    for track_id in EXPECTED_ORDERED_TRACK_IDS:
        assert track_id in doc, track_id

    for new_course in WAVE19_NEW_COURSES:
        assert new_course in doc, new_course
