"""Wave 18B-specific structural, coverage, disclaimer, validator, and documentation regression tests.

Global live catalog totals (24 tracks / 102 courses / 79 tools / 44 benches),
prerequisite DAG acyclicity, track stage monotonicity, global non-credential disclaimers,
raw exponent/float scans, and global version citations are consolidated in
tests/content/test_wave19_degree_tracks.py.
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
)

WAVE18_NEW_DISCIPLINE_TRACK_IDS = (
    "track-biomedical-imaging-quantitative-diagnostics",
    "track-geroscience-epigenetics-longevity-systems",
)

EXPECTED_WAVE18_ORDERED_TRACK_IDS = (
    MISSION_TRACK_IDS + PRIOR_DISCIPLINE_TRACK_IDS + WAVE18_NEW_DISCIPLINE_TRACK_IDS
)

WAVE18_NEW_COURSES = {
    "biomedical-imaging-medical-physics-diagnostics",
    "power-electronics-motor-drives-actuation",
    "chemical-reaction-engineering-catalysis-separations",
    "epigenetics-multiomics-aging-biomarkers",
}

WAVE18_EXPECTED_PROJECT_IDS = {
    "track-biomedical-imaging-quantitative-diagnostics": {
        "synthetic-fbp-ct-phantom-mtf-dqe-audit",
        "low-field-halbach-mri-snr-shim-budget",
        "open-phased-array-ultrasound-phantom-calibration",
    },
    "track-geroscience-epigenetics-longevity-systems": {
        "synthetic-cpg-clock-deconvolution-confounding-audit",
        "longitudinal-gompertz-cox-biomarker-power-simulator",
        "low-cost-targeted-amplicon-methylation-qc-bom",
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


def test_wave18_tracks_and_course_membership():
    curriculum = _read_json(CURRICULUM_PATH)
    tracks = curriculum.get("degree_tracks", [])
    assert len(tracks) >= 22
    track_ids = tuple(track["id"] for track in tracks)
    assert track_ids[:22] == EXPECTED_WAVE18_ORDERED_TRACK_IDS

    missions = [t for t in tracks if t.get("track_group") == "mission"]
    disciplines = [t for t in tracks if t.get("track_group") == "discipline"]
    assert len(missions) >= 4
    assert len(disciplines) >= 18
    assert set(WAVE18_NEW_DISCIPLINE_TRACK_IDS) <= {t["id"] for t in disciplines}

    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    bench_protocols = list((ROOT / "content/bench/protocols").glob("*.json"))
    assert len(course_ids) >= 98
    assert len(bench_protocols) >= 41
    assert WAVE18_NEW_COURSES <= course_ids
    assert curriculum["catalog_only"] == []

    tracks_by_id = {track["id"]: track for track in tracks}
    membership = Counter()
    for track in tracks:
        for cid in _track_course_set(track):
            membership[cid] += 1

    for new_course in WAVE18_NEW_COURSES:
        assert membership[new_course] >= 5, (new_course, membership[new_course])

    expected_memberships = {
        "biomedical-imaging-medical-physics-diagnostics": (
            "track-biomedical-imaging-quantitative-diagnostics",
            "track-biomedical-engineering",
            "track-physics-optics-applied-biophysics",
            "track-electrical-computer-engineering",
            "track-nuclear-engineering-radiation-systems",
            "track-semiconductors-photonics-microsystems",
        ),
        "power-electronics-motor-drives-actuation": (
            "track-electrical-computer-engineering",
            "track-autonomous-labs-robotics",
            "track-energy-systems-electrochemistry-thermal",
            "track-mechanical-thermal-materials-engineering",
            "track-lab-facilities-energy-nuclear-materials",
            "track-semiconductors-photonics-microsystems",
        ),
        "chemical-reaction-engineering-catalysis-separations": (
            "track-chemical-bioprocess-materials-engineering",
            "track-lab-facilities-energy-nuclear-materials",
            "track-energy-systems-electrochemistry-thermal",
            "track-chemistry-analytical-materials-science",
            "track-water-environmental-regenerative-infrastructure",
            "track-synthetic-biology-biomanufacturing",
        ),
        "epigenetics-multiomics-aging-biomarkers": (
            "track-geroscience-epigenetics-longevity-systems",
            "track-regenerative-medicine-bioengineering",
            "track-molecular-drug-discovery-pharmacology",
            "track-synthetic-biology-biomanufacturing",
            "track-computer-science-scientific-ai-labs",
            "track-applied-mathematics-quantitative-modeling",
        ),
    }
    for course_id, required_tracks in expected_memberships.items():
        for track_id in required_tracks:
            assert course_id in _track_course_set(tracks_by_id[track_id]), (course_id, track_id)

    pathway_courses = {cid for pathway in curriculum["pathways"] for cid in pathway["course_ids"]}
    assert WAVE18_NEW_COURSES <= pathway_courses


def test_wave18_validator_detects_degree_track_stage_inversion(tmp_path: Path):
    repo = minimal_repository(tmp_path / "repo", ("cell-biology", "genetics", "calculus-1"))
    baseline = validate_repository(repo)
    assert baseline.ok, baseline.errors

    cm_path = repo / "content/curriculum-map.json"
    cm = _read_json(cm_path)
    tracks = deepcopy(cm["degree_tracks"])
    # Create an explicit stage inversion: genetics requires cell-biology, so placing genetics
    # in foundation (stage 0) while cell-biology is in advanced (stage 2) must fail validation.
    target = next(t for t in tracks if t["id"] == "track-geroscience-epigenetics-longevity-systems")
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
        "track-geroscience-epigenetics-longevity-systems" in err["message"]
        and "genetics" in err["message"]
        and "cell-biology" in err["message"]
        for err in inversion_errors
    ), inversion_errors


def test_wave18_discipline_tracks_projects_and_safety_disclaimers():
    curriculum = _read_json(CURRICULUM_PATH)
    course_ids = {path.parent.name for path in (ROOT / "content/courses").glob("*/course.json")}
    registry_ids = {s["id"] for s in _read_json(REGISTRY_PATH)["sources"]}
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}

    total_projects = sum(len(t["hands_on_projects"]) for t in curriculum["degree_tracks"])
    assert total_projects >= 65

    for track_id in WAVE18_NEW_DISCIPLINE_TRACK_IDS:
        track = tracks_by_id[track_id]
        assert track.get("track_group") == "discipline"
        track_courses = _track_course_set(track)
        projects = track["hands_on_projects"]
        assert len(projects) == 3, track_id
        assert {p["id"] for p in projects} == WAVE18_EXPECTED_PROJECT_IDS[track_id], track_id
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

    imaging_text = tracks_by_id["track-biomedical-imaging-quantitative-diagnostics"][
        "non_credential_disclaimer"
    ].casefold()
    for phrase in ("synthetic", "non-clinical", "non-diagnostic", "human imaging", "fda 510(k)"):
        assert phrase in imaging_text, phrase

    aging_text = tracks_by_id["track-geroscience-epigenetics-longevity-systems"][
        "non_credential_disclaimer"
    ].casefold()
    for phrase in ("synthetic", "non-clinical", "non-dosing", "non-diagnostic", "longevity", "wet-lab"):
        assert phrase in aging_text, phrase


def test_degree_tracks_markdown_includes_wave18_sections():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")

    for expected in (
        "MIT HST.582J / 22.51 / 20.309",
        "MIT 7.31 / 20.440 / 2.787J",
        "### 3.17 `track-biomedical-imaging-quantitative-diagnostics`",
        "### 3.18 `track-geroscience-epigenetics-longevity-systems`",
    ):
        assert expected in doc, f"Missing expected content in docs/DEGREE_TRACKS.md: {expected}"

    for track_id in EXPECTED_WAVE18_ORDERED_TRACK_IDS:
        assert track_id in doc, track_id

    for new_course in WAVE18_NEW_COURSES:
        assert new_course in doc, new_course
