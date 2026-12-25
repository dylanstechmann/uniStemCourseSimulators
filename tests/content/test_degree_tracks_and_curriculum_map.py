"""Validation and structural tests for goal-driven degree tracks, catalog nodes, and authoring plan."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

import jsonschema
import pytest

from tests.content.test_content_validation import minimal_repository
from tools.validate_content import validate_repository

ROOT = Path(__file__).resolve().parents[2]
CURRICULUM_PATH = ROOT / "content/curriculum-map.json"
CURRICULUM_SCHEMA_PATH = ROOT / "content/schemas/curriculum-map.schema.json"

EXPECTED_TRACK_IDS = {
    "track-foundational-stem-engineering-core",
    "track-regenerative-medicine-bioengineering",
    "track-autonomous-labs-robotics",
    "track-lab-facilities-energy-nuclear-materials",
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
}

WAVE3_PROMOTED_AND_NEW_IDS = {
    "precalculus",
    "numerical-methods",
    "statics",
    "dynamics",
    "mechanics-of-materials",
    "fluid-mechanics",
    "heat-mass-transfer",
    "circuits-1",
    "circuits-2",
    "analog-electronics",
    "digital-electronics",
    "signals-and-systems",
    "feedback-control",
    "instrumentation-and-sensors",
    "embedded-systems",
    "mechanical-design",
    "robotics-mechatronics",
    "engineering-design-experimental-methods",
    "physical-chemistry",
    "developmental-biology",
    "microbiology",
    "gene-therapy",
    "bioethics",
    "tissue-engineered-drug-discovery",
    "biotherapeutic-manufacturing",
    "cell-culture-stem-cell-lab",
    "medicinal-chemistry",
    "pharmacology",
    "drug-discovery-translation",
    "biomedical-engineering-design",
    "nuclear-thermal-hydraulics-materials",
    "statistical-quantum-physics",
    "structural-design-site-systems",
}

PROMOTED_NEW_NODE_IDS = {
    "organic-chemistry-2",
    "nuclear-engineering",
    "power-systems-lab-energy",
    "construction-engineering",
    "autonomous-labs-automation",
    "computer-architecture-embedded-systems",
} | WAVE3_PROMOTED_AND_NEW_IDS

REQUESTED_DISCIPLINES = (
    "Nuclear engineering",
    "Construction engineering",
    "Biology",
    "Biochemistry",
    "Chemistry",
    "Organic chemistry",
    "Physics",
    "Electronics",
    "Materials science",
    "Mechanics",
    "Thermodynamics",
    "Chemical engineering",
    "Biomedical engineering",
    "Electrical engineering",
    "Computer engineering",
    "Autonomous labs & robotics",
)


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


@pytest.fixture
def isolated_repo(tmp_path: Path) -> Path:
    return minimal_repository(tmp_path / "repo")


def test_degree_tracks_and_new_catalog_nodes_validate_and_stay_acyclic():
    curriculum = read_json(CURRICULUM_PATH)
    schema = read_json(CURRICULUM_SCHEMA_PATH)
    jsonschema.Draft202012Validator(schema).validate(curriculum)

    tracks = curriculum.get("degree_tracks", [])
    assert {t["id"] for t in tracks} == EXPECTED_TRACK_IDS
    assert len(tracks) == 20
    assert all(t.get("track_group") in {"mission", "discipline"} for t in tracks)

    catalog_nodes = {node["id"]: node for node in curriculum["catalog_only"]}
    assert len(catalog_nodes) == 0

    # Authored packages must never also reside in catalog_only, and all 94 courses must be authored and tracked.
    authored_ids = {p.parent.name for p in (ROOT / "content/courses").glob("*/course.json")}
    assert len(authored_ids) == 94
    assert ({"biophysics", "nanomedicine", "biomaterials", "materials-science"} | PROMOTED_NEW_NODE_IDS) <= authored_ids
    assert not (authored_ids & set(catalog_nodes))
    tracked_ids = {
        cid
        for track in tracks
        for cid in (
            track["foundation_course_ids"]
            + track["core_course_ids"]
            + track["advanced_or_queued_course_ids"]
        )
    }
    assert authored_ids <= tracked_ids

    registry_ids = {s["id"] for s in read_json(ROOT / "content/sources/registry.json")["sources"]}
    all_nodes = {p.parent.name: read_json(p) for p in (ROOT / "content/courses").glob("*/course.json")}
    all_nodes.update(catalog_nodes)

    for track in tracks:
        staged = (
            track["foundation_course_ids"]
            + track["core_course_ids"]
            + track["advanced_or_queued_course_ids"]
        )
        assert len(staged) == len(set(staged)), track["id"]
        assert set(staged) <= set(all_nodes), track["id"]
        disclaimer = track["non_credential_disclaimer"].casefold()
        assert any(w in disclaimer for w in ("certificate", "credit", "accreditation", "degree"))
        assert any(neg in disclaimer for neg in ("no ", "not ", "neither ", "without "))
        assert "self-study" in disclaimer or "open-source" in disclaimer
        assert len(track["hands_on_projects"]) >= 1
        for project in track["hands_on_projects"]:
            assert len(project["cost_and_sourcing_focus"]) >= 30
            assert set(project["course_ids"]) <= set(all_nodes)
            assert set(project.get("source_ids", [])) <= registry_ids

    # Check combined prerequisite graph (course_ids, recommended_course_ids, concurrent_course_ids) is acyclic.
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node_id: str) -> None:
        assert node_id not in visiting, f"Cycle detected at {node_id}"
        if node_id in visited:
            return
        visiting.add(node_id)
        prereqs = all_nodes[node_id]["prerequisites"]
        for field in ("course_ids", "recommended_course_ids", "concurrent_course_ids"):
            for pred in prereqs.get(field, []):
                assert pred in all_nodes, (node_id, pred)
                visit(pred)
        visiting.remove(node_id)
        visited.add(node_id)

    for nid in all_nodes:
        visit(nid)


def test_all_16_disciplines_and_parallel_plan_docs_are_documented():
    plan_text = (ROOT / "docs/PARALLEL_AUTHORING_PLAN.md").read_text(encoding="utf-8")
    tracks_text = (ROOT / "docs/DEGREE_TRACKS.md").read_text(encoding="utf-8")

    for keyword in (
        "worktree",
        "general-chemistry-2",
        "mapped_courses",
        "--source-registry",
        "duplicate-curriculum-node",
        "COURSE_ZONE_MAPPING",
    ):
        assert keyword in plan_text, keyword

    assert "non-credential" in tracks_text.casefold() or "hr" in tracks_text.casefold()
    for track_id in EXPECTED_TRACK_IDS:
        assert track_id in tracks_text
    for node_id in PROMOTED_NEW_NODE_IDS:
        assert node_id in tracks_text and node_id in plan_text

    combined_lower = (plan_text + "\n" + tracks_text).casefold()
    for discipline in REQUESTED_DISCIPLINES:
        assert discipline.casefold() in combined_lower, discipline


@pytest.mark.parametrize(
    ("mutation", "expected_code"),
    [
        ("duplicate-track-id", "duplicate-id"),
        ("duplicate-course-in-track", "duplicate-track-course"),
        ("missing-disclaimer-negation", "degree-track-disclaimer"),
        ("unknown-track-node", "reference"),
        ("unknown-project-source", "reference"),
    ],
)
def test_degree_track_validator_rejects_invalid_track_mutations(isolated_repo: Path, mutation: str, expected_code: str):
    cm_path = isolated_repo / "content/curriculum-map.json"
    cm = read_json(cm_path)
    tracks = deepcopy(cm["degree_tracks"])
    if mutation == "duplicate-track-id":
        tracks[1]["id"] = tracks[0]["id"]
    elif mutation == "duplicate-course-in-track":
        tracks[0]["core_course_ids"].append(tracks[0]["foundation_course_ids"][0])
    elif mutation == "missing-disclaimer-negation":
        tracks[0]["non_credential_disclaimer"] = (
            "Designed for genuine self-study, practical execution, and open-source hardware building across engineering tracks."
        )
    elif mutation == "unknown-track-node":
        tracks[0]["advanced_or_queued_course_ids"].append("nonexistent-queued-discipline")
    elif mutation == "unknown-project-source":
        tracks[0]["hands_on_projects"][0]["source_ids"] = ["nonexistent-open-source-repo"]
    cm["degree_tracks"] = tracks
    cm_path.write_text(json.dumps(cm, indent=2) + "\n", encoding="utf-8")

    report = validate_repository(isolated_repo)
    assert not report.ok
    assert expected_code in {err["code"] for err in report.errors}


def test_degree_track_project_source_ids_is_optional(isolated_repo: Path):
    cm_path = isolated_repo / "content/curriculum-map.json"
    cm = read_json(cm_path)
    for track in cm["degree_tracks"]:
        for project in track["hands_on_projects"]:
            project.pop("source_ids", None)
    cm_path.write_text(json.dumps(cm, indent=2) + "\n", encoding="utf-8")

    report = validate_repository(isolated_repo)
    assert report.ok, report.errors
