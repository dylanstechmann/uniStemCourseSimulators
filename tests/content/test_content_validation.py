#!/usr/bin/env python3
"""Authoring adversaries: a valid inventory must not become a fabricated full course."""

from __future__ import annotations

import csv
import json
import math
import re
import shutil
from copy import deepcopy
from pathlib import Path
from urllib.error import HTTPError

import pytest

from tools import validate_content as content_validator
from tools.validate_content import validate_repository

ROOT = Path(__file__).resolve().parents[2]


def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


REQUIRED_CURRICULUM_TOPICS = {
    "calculus-1",
    "calculus-2",
    "calculus-3",
    "linear-algebra",
    "differential-equations",
    "statistics",
    "numerical-methods",
    "physics-mechanics",
    "physics-em",
    "statics",
    "dynamics",
    "mechanics-of-materials",
    "thermodynamics",
    "fluid-mechanics",
    "heat-mass-transfer",
    "materials-science",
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
}


def _build_synthetic_registry(target: Path, curriculum: dict) -> None:
    source_ids = {
        source
        for path in (target / "content/courses").glob("*/course.json")
        for module in read(path)["modules"]
        for source in module["source_ids"]
    }
    source_ids |= {
        source_id
        for item in curriculum["pathways"] + curriculum["alignment_maps"]
        for source_id in item["source_ids"]
    }
    for track in curriculum.get("degree_tracks", []):
        for project in track.get("hands_on_projects", []):
            source_ids.update(project.get("source_ids", []))
    source_ids |= {
        source_id
        for path in (target / "content/courses").glob("*/source-map.json")
        for module in read(path)["modules"]
        for source_id in module["source_ids"]
    }
    registry = {
        "schema_version": "1.0",
        "sources": [
            {
                "id": source_id,
                "title": "Synthetic source registry test fixture",
                "institution": "Test fixture",
                "url": f"https://example.edu/{source_id}",
                "accessed_at": "2026-10-05",
                "license": "fixture-only",
                "reuse_mode": "link-only-comparator",
                "permissions": {
                    "linking": True,
                    "quotation": False,
                    "adaptation": False,
                    "redistribution": False,
                },
                "attribution_requirements": [
                    "This is a synthetic validator fixture, not a real source."
                ],
                "third_party_notes": "No material is imported in this synthetic fixture.",
                "mapped_courses": [],
                "version": None,
                "checksum": None,
                "imported_assets": [],
            }
            for source_id in sorted(source_ids)
        ],
    }
    registry_path = target / "content/sources/registry.json"
    registry_path.parent.mkdir(parents=True, exist_ok=True)
    write(registry_path, registry)


def minimal_repository(
    target: Path,
    course_ids: tuple[str, ...] = ("cell-biology", "genetics", "calculus-1"),
) -> Path:
    """Create an isolated 2-4 course repository with transitive prerequisite closure."""
    shutil.copytree(ROOT / "content/schemas", target / "content/schemas")
    courses_root = ROOT / "content/courses"
    included: set[str] = set()
    stack = list(course_ids)
    while stack:
        cid = stack.pop()
        if cid in included:
            continue
        included.add(cid)
        prereqs = read(courses_root / cid / "course.json")["prerequisites"]
        for field in ("course_ids", "recommended_course_ids", "concurrent_course_ids"):
            stack.extend(prereqs.get(field, []))

    for cid in sorted(included):
        shutil.copytree(courses_root / cid, target / "content/courses" / cid)

    curriculum = read(ROOT / "content/curriculum-map.json")
    referenced_nodes = set(REQUIRED_CURRICULUM_TOPICS)
    for pathway in curriculum.get("pathways", []):
        referenced_nodes.update(pathway.get("course_ids", []))
    for alignment in curriculum.get("alignment_maps", []):
        referenced_nodes.update(alignment.get("foundational_nodes", []))
        referenced_nodes.update(alignment.get("advanced_nodes", []))
    for track in curriculum.get("degree_tracks", []):
        referenced_nodes.update(track.get("foundation_course_ids", []))
        referenced_nodes.update(track.get("core_course_ids", []))
        referenced_nodes.update(track.get("advanced_or_queued_course_ids", []))
        for project in track.get("hands_on_projects", []):
            referenced_nodes.update(project.get("course_ids", []))

    existing_catalog = {node["id"]: node for node in curriculum.get("catalog_only", [])}
    curriculum["catalog_only"] = [
        existing_catalog[nid]
        if nid in existing_catalog
        else {
            "id": nid,
            "title": f"Catalog Stub {nid}",
            "domain": "STEM",
            "level": "Foundation",
            "maturity": "catalog-only",
            "description": (
                f"Synthetic catalog stub for omitted course package {nid} used exclusively in "
                "isolated validator mutation tests without duplicating other descriptions."
            ),
            "prerequisites": {
                "course_ids": [],
                "recommended_course_ids": [],
                "concurrent_course_ids": [],
                "knowledge": [],
                "statement": f"Synthetic prerequisite statement for omitted catalog stub {nid}.",
            },
            "related_package_ids": [],
            "relation_note": None,
        }
        for nid in sorted(referenced_nodes - included)
    ]
    write(target / "content/curriculum-map.json", curriculum)
    _build_synthetic_registry(target, curriculum)
    return target


@pytest.fixture
def repository(tmp_path: Path):
    return minimal_repository(tmp_path / "repo")


@pytest.fixture
def statistics_repository(tmp_path: Path):
    return minimal_repository(tmp_path / "repo", ("statistics",))


@pytest.fixture
def physiology_repository(tmp_path: Path):
    return minimal_repository(tmp_path / "repo", ("physiology",))


@pytest.fixture(scope="module")
def full_repository(tmp_path_factory: pytest.TempPathFactory):
    target = tmp_path_factory.mktemp("full-repo")
    for name in ("courses", "schemas"):
        shutil.copytree(ROOT / "content" / name, target / "content" / name)
    shutil.copy2(ROOT / "content/curriculum-map.json", target / "content/curriculum-map.json")
    curriculum = read(target / "content/curriculum-map.json")
    _build_synthetic_registry(target, curriculum)
    return target


@pytest.fixture(scope="module")
def full_validation_report():
    return validate_repository(ROOT)


@pytest.fixture
def course(repository):
    path = repository / "content/courses/cell-biology/course.json"
    return path, read(path)


def codes(report):
    return {error["code"] for error in report.errors}


def independent_inventory(repository: Path) -> dict[str, int]:
    """Count the public package files directly, without the validator."""
    totals = {"courses": 0, "lessons": 0, "questions": 0, "cards": 0, "cases": 0}
    for manifest_path in sorted((repository / "content/courses").glob("*/course.json")):
        manifest = read(manifest_path)
        banks = manifest_path.parent / "question-banks"
        totals["courses"] += 1
        totals["lessons"] += sum(len(module["lessons"]) for module in manifest["modules"])
        totals["questions"] += len(read(banks / "practice.json")["questions"])
        totals["cards"] += len(read(banks / "retrieval-cards.json")["cards"])
        # Count every authored Case studio prompt; one rubric file can hold several self-check cases.
        totals["cases"] += len(read(manifest_path.parent / manifest["case_rubrics"])["cases"])
    return totals


def install_private_homework(repository: Path, manifest_path: Path, private_root: Path) -> None:
    manifest = read(manifest_path)
    objective_id = manifest["lesson_objectives"][0]["id"]
    lesson_id = manifest["modules"][0]["lessons"][0]["id"]
    question = {
        "id": "cell-biology-private-hw2-q1",
        "type": "single_choice",
        "prompt": "Which concentration series best supports initial-rate estimation before substantial substrate depletion?",
        "options": [
            "A single endpoint after most substrate is consumed.",
            "Several early time points across multiple substrate concentrations.",
        ],
        "points": 2,
        "objective_ids": [objective_id],
        "solution_spec": {"answer": 1},
        "feedback": {
            "hint": "Compare how both time and initial substrate concentration are sampled.",
            "solution": "Multiple early time points support initial-rate estimates before depletion dominates.",
            "lesson_ids": [lesson_id],
        },
        "visibility": "restricted-server-assessment",
    }
    key_path = private_root / "courses/cell-biology/assignments/homework-02.json"
    key_path.parent.mkdir(parents=True)
    write(key_path, {
        "schema_version": "1.0",
        "course_id": "cell-biology",
        "license": "Private test fixture only",
        "questions": [question],
    })
    manifest["grading_policy"]["mode"] = "graded-course"
    manifest["grading_policy"]["categories"] = [
        {"id": "homework", "title": "Homework", "weight": 1.0}
    ]
    manifest["assessments"].append({
        "id": "homework-2-private-fixture",
        "type": "homework",
        "mode": "graded",
        "title": "Private test homework",
        "path": "private://assignments/homework-02.json",
        "objective_ids": [objective_id],
        "question_ids": [question["id"]],
        "points": 2,
        "category_id": "homework",
        "week": 4,
        "attempt_scoring": "highest",
    })
    write(manifest_path, manifest)


def test_preserved_inventory_is_honest_partial(full_validation_report):
    result = full_validation_report
    assert result.ok, result.errors
    assert result.inventory == independent_inventory(ROOT)
    # 114 authored partial courses, with 6 cases per standard 14-week package
    # (1 integrative + 5 project milestones, 6 E&M milestones, 8 cell-culture-practice cases,
    # 7 biomaterials cases, and 7 capstone cases) totaling 689 self-assessment cases.
    assert result.inventory["courses"] == 115 and result.inventory["cases"] == 697
    assert sum(warning["code"] == "legacy-depth" for warning in result.warnings) == 0
    # Assessments list the course outcomes their items assess, so no package has an unmapped outcome.
    assert not [warning for warning in result.warnings if warning["code"] == "objective-coverage"]
    assert all(
        read(path)["maturity"] == "partial"
        and read(path)["review"]["status"] == "unreviewed"
        for path in (ROOT / "content/courses").glob("*/course.json")
    )


def test_link_check_distinguishes_access_denial_from_missing_destination(
    full_repository, monkeypatch
):
    sources = read(full_repository / "content/sources/registry.json")["sources"]
    denied_url, missing_url = (source["url"] for source in sources[:2])

    class Response:
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return None

    def fake_urlopen(request, timeout):
        assert timeout == 12
        if request.full_url == denied_url:
            raise HTTPError(denied_url, 403, "Forbidden", None, None)
        if request.full_url == missing_url:
            raise HTTPError(missing_url, 404, "Not Found", None, None)
        return Response()

    monkeypatch.setattr(content_validator, "urlopen", fake_urlopen)
    report = validate_repository(full_repository, check_links=True)

    broken_links = [
        error for error in report.errors if error["code"] == "broken-link"
    ]
    access_warnings = [
        warning
        for warning in report.warnings
        if warning["code"] == "link-access-denied"
    ]
    assert broken_links == [
        {
            "code": "broken-link",
            "path": missing_url,
            "message": "HTTP 404: Not Found",
        }
    ]
    assert access_warnings == [
        {
            "code": "link-access-denied",
            "path": denied_url,
            "message": "HTTP 403: Forbidden",
        }
    ]


def test_link_check_probes_and_deduplicates_public_markdown_links(
    full_repository, monkeypatch
):
    markdown_path = (
        full_repository
        / "content/courses/cell-biology/modules/01-molecular-structure-and-noncovalent-forces.md"
    )
    assert markdown_path.is_file()
    destination = "https://markdown.example.edu/course-reading"
    original_markdown = markdown_path.read_text(encoding="utf-8")
    seen = []

    class Response:
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return None

    def fake_urlopen(request, timeout):
        assert timeout == 12
        seen.append(request.full_url)
        if request.full_url == destination:
            raise HTTPError(destination, 404, "Not Found", None, None)
        return Response()

    monkeypatch.setattr(content_validator, "urlopen", fake_urlopen)
    try:
        markdown_path.write_text(
            original_markdown + f"\n[Reference A]({destination})\n[Reference B]({destination})\n",
            encoding="utf-8",
        )
        report = validate_repository(full_repository, check_links=True)
    finally:
        markdown_path.write_text(original_markdown, encoding="utf-8")

    markdown_errors = [
        error
        for error in report.errors
        if error["code"] == "broken-link" and destination in error["path"]
    ]
    assert seen.count(destination) == 1
    assert len(markdown_errors) == 1
    assert markdown_errors[0]["path"].startswith(
        "content/courses/cell-biology/modules/01-molecular-structure-and-noncovalent-forces.md:"
    )
    assert markdown_errors[0]["path"].endswith(f" -> {destination}")
    assert markdown_errors[0]["message"] == "HTTP 404: Not Found"


def test_assessment_outcomes_are_exactly_those_their_own_items_assess():
    for manifest_path in sorted((ROOT / "content/courses").glob("*/course.json")):
        manifest = read(manifest_path)
        bank = {
            item["id"]: item
            for item in read(manifest_path.parent / "question-banks/practice.json")["questions"]
        }
        links = {item["id"]: set(item.get("course_outcome_ids", [])) for item in manifest["lesson_objectives"]}
        outcomes = {item["id"] for item in manifest["outcomes"]}
        listed = set()
        for assessment in manifest["assessments"]:
            assessed = {
                outcome_id
                for question_id in assessment["question_ids"]
                for objective_id in bank[question_id]["objective_ids"]
                for outcome_id in links.get(objective_id, set())
            }
            claimed = set(assessment["objective_ids"]) & outcomes
            assert claimed == assessed, (manifest["id"], assessment["id"])
            listed |= claimed
        assert listed == outcomes, manifest["id"]


def test_assessment_cannot_claim_an_outcome_its_items_do_not_assess(repository):
    manifest_path = repository / "content/courses/genetics/course.json"
    manifest = read(manifest_path)
    prototype = next(item for item in manifest["assessments"] if item["id"] == "genetics-1-practice")
    outcomes = {item["id"] for item in manifest["outcomes"]}
    unsupported = sorted(outcomes - set(prototype["objective_ids"]))
    assert unsupported
    prototype["objective_ids"].append(unsupported[0])
    write(manifest_path, manifest)
    assert "unsupported-outcome-mapping" in codes(validate_repository(repository))


def test_rubric_only_case_cannot_claim_an_outcome(repository):
    manifest_path = repository / "content/courses/genetics/course.json"
    manifest = read(manifest_path)
    case = next(item for item in manifest["assessments"] if item["type"] == "case")
    case["objective_ids"] = ["genetics-outcome-3"]
    write(manifest_path, manifest)
    assert "unsupported-outcome-mapping" in codes(validate_repository(repository))


def test_syllabus_must_state_the_manifest_version(repository):
    manifest = read(repository / "content/courses/genetics/course.json")
    syllabus = repository / "content/courses/genetics/syllabus.md"
    text = syllabus.read_text(encoding="utf-8")
    syllabus.write_text(text.replace(f"Version: {manifest['version']}.", "Version: 0.1.0."), encoding="utf-8")
    assert "syllabus-version" in codes(validate_repository(repository))


def test_syllabi_list_every_lesson_and_drop_the_prototype_unit_description():
    for manifest_path in sorted((ROOT / "content/courses").glob("*/course.json")):
        manifest = read(manifest_path)
        if manifest["id"] == "cell-biology":  # hand-authored week table; its weeks are tested separately
            continue
        text = (manifest_path.parent / manifest["syllabus"]).read_text(encoding="utf-8")
        assert f"Version: {manifest['version']}." in text
        # Syllabi use grouped theme/block tables, so require a row for every scheduled week
        # rather than verbatim lesson titles; the reader takes titles from the manifest.
        for week in manifest["duration"]["weeks"]:
            if week["lesson_ids"]:
                assert f"| {week['week']} |" in text, (manifest["id"], week["week"])
        assert "Each unit includes one public formative check and two retrieval cards" not in text


def test_curriculum_map_has_eleven_pathways_and_separated_engineering_subjects(full_validation_report):
    result = full_validation_report
    assert result.ok, result.errors
    curriculum = read(ROOT / "content/curriculum-map.json")
    assert len(curriculum["pathways"]) >= 11
    assert curriculum["catalog_only"] == []
    authored_ids = {p.parent.name for p in (ROOT / "content/courses").glob("*/course.json")}
    assert len(authored_ids) == 115
    for node_id in (
        "thermodynamics",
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
    ):
        assert node_id in authored_ids
        manifest = read(ROOT / f"content/courses/{node_id}/course.json")
        assert manifest["maturity"] == "partial"


def _synthetic_catalog_node(node_id: str, course_ids: list[str]) -> dict:
    return {
        "id": node_id,
        "title": "Synthetic Catalog Planning Node",
        "domain": "Engineering",
        "level": "Foundation",
        "maturity": "catalog-only",
        "description": (
            "Synthetic catalog planning node used solely to test cross-graph cycle and "
            "unknown-prerequisite validation rules in an isolated repository copy."
        ),
        "prerequisites": {
            "course_ids": course_ids,
            "recommended_course_ids": [],
            "concurrent_course_ids": [],
            "knowledge": [],
            "statement": (
                "Synthetic prerequisite statement for isolated curriculum-map graph "
                "validation testing."
            ),
        },
        "related_package_ids": [],
        "relation_note": None,
    }


def test_curriculum_graph_rejects_cycles_across_packages_and_catalog(repository):
    curriculum_path = repository / "content/curriculum-map.json"
    curriculum = read(curriculum_path)
    curriculum["catalog_only"].append(_synthetic_catalog_node("synthetic-catalog-node", ["calculus-1"]))
    write(curriculum_path, curriculum)

    course_path = repository / "content/courses/calculus-1/course.json"
    course = read(course_path)
    course["prerequisites"]["course_ids"] = ["synthetic-catalog-node"]
    write(course_path, course)

    assert "curriculum-prerequisite-cycle" in codes(validate_repository(repository))


def test_unknown_catalog_prerequisite_is_rejected(repository):
    curriculum_path = repository / "content/curriculum-map.json"
    curriculum = read(curriculum_path)
    curriculum["catalog_only"].append(_synthetic_catalog_node("synthetic-catalog-node", ["unlisted-subject"]))
    write(curriculum_path, curriculum)

    assert "reference" in codes(validate_repository(repository))


@pytest.mark.parametrize("maturity", ["complete", "externally reviewed"])
def test_unreviewed_course_cannot_be_promoted(repository, course, maturity):
    path, manifest = course
    manifest["maturity"] = maturity
    write(path, manifest)
    result = validate_repository(repository)
    assert not result.ok
    assert "complete-gate" in codes(result)
    assert any(
        "review" in error["message"].lower()
        for error in result.errors
        if error["code"] == "complete-gate"
    )


def test_missing_or_invalid_maturity_fails_schema(repository, course):
    path, manifest = course
    manifest["maturity"] = "semester-equivalent"
    write(path, manifest)
    assert "schema" in codes(validate_repository(repository))


def test_new_short_material_cannot_claim_legacy_exception(repository, course):
    path, manifest = course
    manifest["content_origin"]["kind"] = "original"
    reading = path.parent / manifest["modules"][0]["lessons"][0]["reading"]
    reading.write_text("# Original but inadequate reading\n\nA short sentence about cells.\n", encoding="utf-8")
    write(path, manifest)
    assert "depth" in codes(validate_repository(repository))


def test_changed_legacy_reading_must_meet_new_depth(repository, course):
    path, manifest = course
    reading = path.parent / manifest["modules"][0]["lessons"][0]["reading"]
    reading.write_text(
        "# A replacement reading\n\nA short sentence about cells.\n", encoding="utf-8"
    )
    assert "depth" in codes(validate_repository(repository))


@pytest.mark.parametrize(
    "text,code",
    [
        ("# Heading only\n", "empty-content"),
        ("# Reading\n\nTODO write a substantial lesson.", "placeholder"),
        ("# Reading\n\n" + "cells molecules energy " * 120, "repetitive-content"),
    ],
)
def test_empty_placeholder_and_repeated_filler_fail(repository, course, text, code):
    path, manifest = course
    reading = path.parent / manifest["modules"][0]["lessons"][0]["reading"]
    reading.write_text(text, encoding="utf-8")
    assert code in codes(validate_repository(repository))


def test_duplicate_readings_are_not_more_depth(repository, course):
    path, manifest = course
    first = path.parent / manifest["modules"][0]["lessons"][0]["reading"]
    second = path.parent / manifest["modules"][1]["lessons"][0]["reading"]
    second.write_text(first.read_text(encoding="utf-8"), encoding="utf-8")
    assert "duplicate-reading" in codes(validate_repository(repository))


def test_duplicate_question_prompts_fail(repository, course):
    path, _ = course
    bank_path = path.parent / "question-banks/practice.json"
    bank = read(bank_path)
    bank["questions"][1]["prompt"] = bank["questions"][0]["prompt"]
    write(bank_path, bank)
    assert "duplicate-question" in codes(validate_repository(repository))


def test_duplicate_question_ids_fail(repository, course):
    path, _ = course
    bank_path = path.parent / "question-banks/practice.json"
    bank = read(bank_path)
    bank["questions"][1]["id"] = bank["questions"][0]["id"]
    write(bank_path, bank)
    assert "duplicate-id" in codes(validate_repository(repository))


def test_duplicate_variant_ids_fail(repository):
    path = repository / "content/courses/cell-biology/question-banks/practice.json"
    bank = read(path)
    variants = bank["questions"][0]["randomization"]["variants"]
    variants[1]["id"] = variants[0]["id"]
    write(path, bank)
    assert "variant-id" in codes(validate_repository(repository))


def test_variant_override_must_be_a_valid_standalone_question(repository):
    path = repository / "content/courses/cell-biology/question-banks/practice.json"
    bank = read(path)
    bank["questions"][0]["randomization"]["variants"][0]["solution_spec"]["answer"] = 99
    write(path, bank)
    result = validate_repository(repository)
    assert not result.ok
    assert "answer-spec" in codes(result)


@pytest.mark.parametrize(
    "change", ["missing-answer", "negative-tolerance", "out-of-range-choice"]
)
def test_incomplete_or_invalid_answer_specifications_fail(repository, course, change):
    path, _ = course
    bank_path = path.parent / "question-banks/practice.json"
    bank = read(bank_path)
    if change == "missing-answer":
        del bank["questions"][2]["solution_spec"]["answer"]
    elif change == "negative-tolerance":
        bank["questions"][2]["solution_spec"]["tolerance"] = -1
    else:
        bank["questions"][0]["solution_spec"]["answer"] = 999
    write(bank_path, bank)
    assert codes(validate_repository(repository)) & {"schema", "answer-spec"}


def test_significant_figure_policy_is_bounded_by_schema(repository, course):
    path, _ = course
    bank_path = path.parent / "question-banks/practice.json"
    bank = read(bank_path)
    numeric = next(question for question in bank["questions"] if question["type"] == "numeric")
    numeric["solution_spec"]["significant_figures"] = 13
    write(bank_path, bank)
    assert "schema" in codes(validate_repository(repository))


def test_structured_rubric_item_is_counted_while_course_remains_partial(repository, course):
    result = validate_repository(repository)
    assert result.ok, result.errors
    manifest = read(course[0])
    assert manifest["version"] == manifest["history"][-1]["version"]
    assert manifest["maturity"] == "partial"
    assert result.inventory["questions"] == independent_inventory(repository)["questions"]
    question = next(
        item
        for item in read(course[0].parent / "question-banks/practice.json")["questions"]
        if item["type"] == "structured"
    )
    assert len(question["solution_spec"]["rubric"]) == 4
    assert all(field["points"] == 1 for field in question["response_fields"])


def test_learner_resource_references_must_be_safe_and_resolve(repository, course):
    manifest_path, manifest = course
    resources = manifest["learner_resources"]
    # 0.62.1 adds the week-11 and week-14 lab datasets that their readings already linked.
    assert len(resources) == 14
    assert resources.count("labs/image-counts.csv") == 1
    assert {"labs/signaling-timecourse.csv", "labs/lineage-timecourse.csv"} <= set(resources)
    assert all(reference.endswith(".csv") for reference in resources)
    assert all((manifest_path.parent / reference).is_file() for reference in resources)
    manifest["learner_resources"] = ["../outside.md"]
    write(manifest_path, manifest)
    assert "learner-resource" in codes(validate_repository(repository))


def test_graph_plot_item_is_counted_while_statistics_course_remains_partial(statistics_repository):
    result = validate_repository(statistics_repository)
    assert result.ok, result.errors
    course_path = statistics_repository / "content/courses/statistics/course.json"
    manifest = read(course_path)
    bank = read(course_path.parent / "question-banks/practice.json")
    graph = next(item for item in bank["questions"] if item["type"] == "graph")
    assert manifest["version"] == manifest["history"][-1]["version"]
    assert manifest["maturity"] == "partial"
    assert graph["id"] == "statistics-5:concentration-graph"
    assert len(graph["graph_spec"]["points"]) == 3
    assert result.inventory["questions"] == independent_inventory(statistics_repository)["questions"]


def test_cell_biology_information_flow_items_match_their_objectives():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    manifest = read(course_root / "course.json")
    assessments = {item["id"]: item for item in manifest["assessments"]}

    control_item = questions["cell-biology-4:check"]
    assert control_item["objective_ids"] == ["cell-biology-4-objective-2"]

    objective_id = "cell-biology-4-objective-1"
    sequence_item = questions["cell-biology-4:template-transcription-translation"]
    stop_item = questions["cell-biology-4:premature-stop-consequence"]
    assert sequence_item["objective_ids"] == [objective_id]
    assert sequence_item["options"][sequence_item["solution_spec"]["answer"]] == (
        "5′-AUG CCU AAA-3′; Met–Pro–Lys"
    )
    assert stop_item["objective_ids"] == [objective_id]
    assert "only the initiating methionine" in stop_item["options"][stop_item["solution_spec"]["answer"]]

    topical = assessments["cell-biology-4-practice"]
    cumulative = assessments["cell-biology-week8-cumulative-practice"]
    for item_id in (sequence_item["id"], stop_item["id"]):
        assert item_id in topical["question_ids"]
        assert item_id in cumulative["question_ids"]
    assert topical["points"] == 12
    assert cumulative["points"] == 44


def test_cell_biology_quantitative_objectives_have_complementary_practice():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    manifest = read(course_root / "course.json")
    assessments = {item["id"]: item for item in manifest["assessments"]}

    cases = [
        (
            "cell-biology-5:protonation-direction",
            "cell-biology-5-objective-1",
            "cell-biology-1-practice",
        ),
        (
            "cell-biology-6:matched-variant-measurements",
            "cell-biology-6-objective-2",
            "cell-biology-2-practice",
        ),
        (
            "cell-biology-9:rate-at-twice-km",
            "cell-biology-9-objective-2",
            "cell-biology-3-practice",
        ),
    ]
    cumulative = assessments["cell-biology-week8-cumulative-practice"]
    for question_id, objective_id, topical_id in cases:
        question = questions[question_id]
        assert question["objective_ids"] == [objective_id]
        assert question_id in assessments[topical_id]["question_ids"]
        assert question_id in cumulative["question_ids"]

    rate = questions["cell-biology-9:rate-at-twice-km"]["solution_spec"]
    assert rate["answer"] == 53.3333
    assert rate["unit"] == "nM/s"
    assert rate["unit_required"] is True
    assert assessments["cell-biology-1-practice"]["points"] == 9
    assert assessments["cell-biology-2-practice"]["points"] == 9
    assert assessments["cell-biology-3-practice"]["points"] == 13
    assert len(cumulative["question_ids"]) == 25
    assert cumulative["points"] == 44


def test_cell_biology_later_week_practice_distinguishes_response_and_junctions():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    manifest = read(course_root / "course.json")
    assessments = {item["id"]: item for item in manifest["assessments"]}
    cases = [
        (
            "cell-biology-21:occupancy-response-distinction",
            "cell-biology-21-objective-1",
            "cell-biology-week11-practice",
        ),
        (
            "cell-biology-21:gpcr-rtk-relay-comparison",
            "cell-biology-21-objective-2",
            "cell-biology-week11-practice",
        ),
        (
            "cell-biology-23:desmosome-versus-focal-adhesion",
            "cell-biology-23-objective-2",
            "cell-biology-week12-practice",
        ),
    ]
    cumulative = assessments["cell-biology-week8-cumulative-practice"]
    for item_id, objective_id, topical_id in cases:
        item = questions[item_id]
        correct = item["options"][item["solution_spec"]["answer"]]
        assert item["objective_ids"] == [objective_id]
        assert item_id in assessments[topical_id]["question_ids"]
        assert item_id not in cumulative["question_ids"]
        assert correct

    assert "occupancy alone does not require the same cellular response" in questions[
        cases[0][0]
    ]["options"][0]
    assert "Many GPCRs signal through heterotrimeric G proteins" in questions[cases[1][0]][
        "options"
    ][0]
    assert "Desmosomes connect selected cell–cell contacts" in questions[cases[2][0]][
        "options"
    ][0]
    assert len(assessments["cell-biology-week11-practice"]["question_ids"]) == 9
    assert assessments["cell-biology-week11-practice"]["points"] == 15
    assert len(assessments["cell-biology-week12-practice"]["question_ids"]) == 9
    assert assessments["cell-biology-week12-practice"]["points"] == 15


def test_cell_biology_structured_association_and_regenerative_items():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    manifest = read(course_root / "course.json")
    assessments = {item["id"]: item for item in manifest["assessments"]}
    cases = [
        (
            "cell-biology-19:association-evidence-structured",
            "cell-biology-19-objective-3",
            "cell-biology-week10-practice",
            "a haplotype or region",
            10,
            18,
        ),
        (
            "cell-biology-28:regenerative-evidence-structured",
            "cell-biology-28-objective-3",
            "cell-biology-week14-practice",
            "not by itself durable identity",
            9,
            17,
        ),
    ]
    cumulative = assessments["cell-biology-week8-cumulative-practice"]
    for question_id, objective_id, assessment_id, expected_text, expected_items, expected_points in cases:
        question = questions[question_id]
        assert question["type"] == "structured"
        assert question["objective_ids"] == [objective_id]
        assert len(question["response_fields"]) == 3
        assert len(question["solution_spec"]["rubric"]) == 3
        assert question_id in assessments[assessment_id]["question_ids"]
        assert question_id not in cumulative["question_ids"]
        correct = question["response_fields"][0]["options"][question["solution_spec"]["field_specs"][0]["answer"]]
        assert expected_text in correct
        assert len(assessments[assessment_id]["question_ids"]) == expected_items
        assert assessments[assessment_id]["points"] == expected_points
    assert len(cumulative["question_ids"]) == 25
    assert cumulative["points"] == 44


def test_cell_biology_final_single_item_objectives_have_complementary_practice():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    manifest = read(course_root / "course.json")
    assessments = {item["id"]: item for item in manifest["assessments"]}
    cumulative = assessments["cell-biology-week8-cumulative-practice"]
    cases = [
        (
            "cell-biology-23:filament-perturbation-pattern",
            "cell-biology-23-objective-1",
            "cell-biology-week12-practice",
            "distinct common contributions",
            False,
        ),
        (
            "cell-biology-25:cdk-model-versus-measurement",
            "cell-biology-25-objective-1",
            "cell-biology-week13-practice",
            "does not directly measure kinase activity",
            False,
        ),
        (
            "cell-biology-28:marker-function-boundary",
            "cell-biology-28-objective-3",
            "cell-biology-week14-practice",
            "not functional tissue replacement",
            False,
        ),
    ]
    for question_id, objective_id, topical_id, expected_text, in_cumulative in cases:
        question = questions[question_id]
        correct = question["options"][question["solution_spec"]["answer"]]
        assert question["objective_ids"] == [objective_id]
        assert question_id in assessments[topical_id]["question_ids"]
        assert (question_id in cumulative["question_ids"]) is in_cumulative
        assert expected_text in correct
    assert len(assessments["cell-biology-week12-practice"]["question_ids"]) == 9
    assert assessments["cell-biology-week12-practice"]["points"] == 15
    assert len(assessments["cell-biology-week13-practice"]["question_ids"]) == 8
    assert assessments["cell-biology-week13-practice"]["points"] == 14
    assert len(assessments["cell-biology-week14-practice"]["question_ids"]) == 9
    assert assessments["cell-biology-week14-practice"]["points"] == 17
    assert len(cumulative["question_ids"]) == 25
    assert cumulative["points"] == 44


def test_cell_biology_chromatin_rna_and_linkage_practice():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    manifest = read(course_root / "course.json")
    assessments = {item["id"]: item for item in manifest["assessments"]}
    cases = [
        (
            "cell-biology-15:replication-unit",
            "cell-biology-15-objective-2",
            "cell-biology-week7-practice",
            "four independent culture batches per state as biological units",
            True,
        ),
        (
            "cell-biology-17:processing-role-map",
            "cell-biology-17-objective-1",
            "cell-biology-week9-practice",
            "the spliceosome removes introns and joins selected exons",
            False,
        ),
        (
            "cell-biology-19:linked-variant-inference",
            "cell-biology-19-objective-3",
            "cell-biology-week10-practice",
            "does not identify the causal nucleotide",
            False,
        ),
    ]
    cumulative = assessments["cell-biology-week8-cumulative-practice"]
    for question_id, objective_id, topical_id, expected_text, in_cumulative in cases:
        question = questions[question_id]
        correct = question["options"][question["solution_spec"]["answer"]]
        assert question["objective_ids"] == [objective_id]
        assert question_id in assessments[topical_id]["question_ids"]
        assert (question_id in cumulative["question_ids"]) is in_cumulative
        assert expected_text in correct
    assert len(assessments["cell-biology-week7-practice"]["question_ids"]) == 9
    assert assessments["cell-biology-week7-practice"]["points"] == 17
    assert len(cumulative["question_ids"]) == 25
    assert cumulative["points"] == 44



def test_cell_biology_display_equations_have_plain_language_alternatives():
    course_root = ROOT / "content/courses/cell-biology"
    manifest = read(course_root / "course.json")
    expected_counts = {
        "01b-water-ph-and-interactions.md": 1,
        "02-membranes-transport-and-compartmentalization.md": 1,
        "04a-enzyme-catalysis-and-free-energy.md": 4,
        "05a-cell-imaging-resolution-and-quantification.md": 1,
        "05b-cell-fractionation-enrichment-and-recovery.md": 1,
        "07b-transcription-occupancy-and-reporter-evidence.md": 1,
        "08a-rna-processing-and-isoform-evidence.md": 1,
        "08b-translation-and-protein-turnover.md": 1,
        "09a-inheritance-penetrance-and-pedigree-evidence.md": 1,
        "10a-receptor-signaling-and-network-logic.md": 1,
        "11b-matrix-mechanics-and-mechanotransduction.md": 3,
    }
    assert sum(expected_counts.values()) == 16
    for filename, count in expected_counts.items():
        reading = (course_root / "modules" / filename).read_text(encoding="utf-8")
        assert reading.count("**In words:**") == count
    assert manifest["accessibility"]["review_status"] == "unreviewed"
    assert any("screen-reader pronunciation" in issue for issue in manifest["accessibility"]["known_issues"])


def test_explanation_objectives_have_structured_practice():
    course_root = ROOT / "content/courses/cell-biology"
    manifest = read(course_root / "course.json")
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    assessments = {item["id"]: item for item in manifest["assessments"]}
    cases = [
        ("cell-biology-13", "cell-biology-13-objective-1", "cell-biology-week6-practice", "cell-biology-13:fork-explanation-structured"),
        ("cell-biology-15", "cell-biology-15-objective-1", "cell-biology-week7-practice", "cell-biology-15:chromatin-organization-structured"),
        ("cell-biology-17", "cell-biology-17-objective-1", "cell-biology-week9-practice", "cell-biology-17:processing-roles-structured"),
    ]
    correct_positions = []

    assert manifest["version"] == manifest["history"][-1]["version"]
    assert manifest["maturity"] == "partial"
    assert manifest["grading_policy"]["mode"] == "formative-only"
    for lesson_id, objective_id, assessment_id, question_id in cases:
        question = questions[question_id]
        lesson = next(lesson for module in manifest["modules"] for lesson in module["lessons"] if lesson["id"] == lesson_id)
        assessment = assessments[assessment_id]
        fields = question["response_fields"]
        field_ids = {field["id"] for field in fields}
        spec_ids = {spec["id"] for spec in question["solution_spec"]["field_specs"]}
        rubric_ids = {criterion["id"] for criterion in question["solution_spec"]["rubric"]}

        assert question["type"] == "structured"
        assert question["objective_ids"] == [objective_id]
        assert question_id in lesson["question_ids"]
        assert question_id in assessment["question_ids"]
        assert field_ids == spec_ids == rubric_ids
        assert question["points"] == sum(field["points"] for field in fields) == 3
        assert all(field["type"] == "single_choice" for field in fields)
        correct_positions.extend(spec["answer"] for spec in question["solution_spec"]["field_specs"])
        assert sum(questions[item]["points"] for item in assessment["question_ids"]) == assessment["points"]
    assert set(correct_positions) == {0, 1, 2, 3}


def test_matrix_mechanics_design_practice_is_ungraded_and_self_assessed():
    course_root = ROOT / "content/courses/cell-biology"
    manifest = read(course_root / "course.json")
    exercise_path = course_root / "modules/11c-matrix-mechanics-design-practice.md"
    exercise = exercise_path.read_text(encoding="utf-8")
    syllabus = (course_root / "syllabus.md").read_text(encoding="utf-8")

    assert manifest["version"] == manifest["history"][-1]["version"]
    assert manifest["maturity"] == "partial"
    assert manifest["grading_policy"]["mode"] == "formative-only"
    assert "[ungraded written-design exercise](modules/11c-matrix-mechanics-design-practice.md)" in syllabus
    assert "## Design prompt" in exercise
    assert "## Self-check" in exercise
    assert "accessible ligand" in exercise
    assert "stress-relaxation" in exercise
    assert "independent culture batches" in exercise
    assert "target engagement" in exercise
    assert "No response is collected or scored" in exercise


def test_week14_lineage_to_function_design_brief_is_ungraded():
    course_root = ROOT / "content/courses/cell-biology"
    manifest = read(course_root / "course.json")
    exercise_path = course_root / "modules/13c-lineage-to-function-design-practice.md"
    exercise = exercise_path.read_text(encoding="utf-8")
    syllabus = (course_root / "syllabus.md").read_text(encoding="utf-8")
    crosswalk = (course_root / "assessment-crosswalk.md").read_text(encoding="utf-8")

    assert manifest["version"] == manifest["history"][-1]["version"]
    assert manifest["maturity"] == "partial"
    assert manifest["grading_policy"]["mode"] == "formative-only"
    assert "[ungraded written-design studio](modules/13c-lineage-to-function-design-practice.md)" in syllabus
    assert "[ungraded written-design studio](modules/13c-lineage-to-function-design-practice.md)" in crosswalk
    assert "## Design prompt" in exercise
    assert "## Self-check" in exercise
    assert "independent differentiation batch" in exercise
    assert "accessible ligand" in exercise
    assert "defined function assay" in exercise
    assert "clinical readiness" in exercise
    assert "No points or grade are assigned" in exercise


def test_cell_biology_early_objectives_have_complementary_bounded_practice():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    manifest = read(course_root / "course.json")
    assessments = {item["id"]: item for item in manifest["assessments"]}
    cases = [
        (
            "cell-biology-1:surface-hydrophobic-assembly",
            "cell-biology-1-objective-2",
            "cell-biology-1-practice",
            "Burying nonpolar surface from water could favor association",
        ),
        (
            "cell-biology-2:carrier-mediated-passive-transport",
            "cell-biology-2-objective-2",
            "cell-biology-2-practice",
            "Facilitated diffusion",
        ),
        (
            "cell-biology-6:surface-variant-context",
            "cell-biology-6-objective-1",
            "cell-biology-2-practice",
            "Glutamate is more polar and usually negatively charged",
        ),
    ]
    cumulative = assessments["cell-biology-week8-cumulative-practice"]
    for question_id, objective_id, topical_id, expected_answer in cases:
        question = questions[question_id]
        correct = question["options"][question["solution_spec"]["answer"]]
        assert question["objective_ids"] == [objective_id]
        assert question_id in assessments[topical_id]["question_ids"]
        assert question_id in cumulative["question_ids"]
        assert expected_answer in correct
    assert len(cumulative["question_ids"]) == 25
    assert cumulative["points"] == 44


def test_cell_biology_controls_and_penetrance_practice_stay_in_topical_sets():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    manifest = read(course_root / "course.json")
    assessments = {item["id"]: item for item in manifest["assessments"]}
    cases = [
        (
            "cell-biology-7:marker-panel-localization",
            "cell-biology-7-objective-2",
            "cell-biology-7-practice",
            "co-fractionation/enrichment",
        ),
        (
            "cell-biology-17:splice-perturbation-controls",
            "cell-biology-17-objective-3",
            "cell-biology-week9-practice",
            "no-reverse-transcriptase control",
        ),
        (
            "cell-biology-19:age-specific-penetrance-design",
            "cell-biology-19-objective-2",
            "cell-biology-week10-practice",
            "genotype-first cohort",
        ),
    ]
    cumulative = assessments["cell-biology-week8-cumulative-practice"]
    for question_id, objective_id, assessment_id, expected_text in cases:
        question = questions[question_id]
        assert question["objective_ids"] == [objective_id]
        assert question_id in assessments[assessment_id]["question_ids"]
        assert question_id not in cumulative["question_ids"]
        correct = question["options"][question["solution_spec"]["answer"]]
        assert expected_text in correct
    assert len(assessments["cell-biology-7-practice"]["question_ids"]) == 3
    assert assessments["cell-biology-7-practice"]["points"] == 5
    assert len(assessments["cell-biology-week9-practice"]["question_ids"]) == 11
    assert assessments["cell-biology-week9-practice"]["points"] == 19
    assert len(assessments["cell-biology-week10-practice"]["question_ids"]) == 10
    assert assessments["cell-biology-week10-practice"]["points"] == 18
    assert len(cumulative["question_ids"]) == 25
    assert cumulative["points"] == 44


def test_cell_biology_scope_does_not_claim_unwritten_weeks():
    course_root = ROOT / "content/courses/cell-biology"
    manifest = read(course_root / "course.json")
    weeks = manifest["duration"]["weeks"]
    assert manifest["version"] == manifest["history"][-1]["version"]
    assert manifest["maturity"] == "partial"
    assert len(weeks) == 14
    assert [week["week"] for week in weeks if week["lesson_ids"]] == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
    assert len(weeks[0]["lesson_ids"]) == 2
    assert weeks[1]["lesson_ids"] == ["cell-biology-6", "cell-biology-2", "cell-biology-review-early-written"]
    assert weeks[2]["lesson_ids"] == ["cell-biology-7", "cell-biology-8", "cell-biology-hw1"]
    assert weeks[2]["assessment_ids"] == [
        "cell-biology-7-practice", "cell-biology-8-practice", "cell-biology-hw1-practice"
    ]
    homework = next(item for item in manifest["assessments"] if item["id"] == "cell-biology-hw1-practice")
    assert homework["type"] == "homework" and homework["mode"] == "practice"
    assert homework["points"] == 24 and len(homework["question_ids"]) == 5
    early_rehearsal = course_root / "modules/02c-early-chemistry-and-transport-written-practice.md"
    early_text = early_rehearsal.read_text(encoding="utf-8")
    syllabus = (course_root / "syllabus.md").read_text(encoding="utf-8")
    crosswalk = (course_root / "assessment-crosswalk.md").read_text(encoding="utf-8")
    assert "## Prompt 1: connect pH and protonation" in early_text
    assert "## Prompt 2: separate equilibrium from transport rate" in early_text
    assert "## Prompt 3: distinguish a route from a measured outcome" in early_text
    assert "no response is collected, scored, or graded" in early_text
    assert "modules/02c-early-chemistry-and-transport-written-practice.md" in syllabus
    assert "modules/02c-early-chemistry-and-transport-written-practice.md" in crosswalk
    assert manifest["grading_policy"]["mode"] == "formative-only"
    assert len(weeks[3]["lesson_ids"]) == 4  # lessons 3, 9, 10 and the Homework 2 companion
    assert weeks[4]["lesson_ids"] == ["cell-biology-11", "cell-biology-12", "cell-biology-lab-01"]
    assert weeks[4]["assessment_ids"] == ["cell-biology-week5-practice", "cell-biology-week5-image-quantification-lab"]
    week5_lab = next(item for item in manifest["assessments"] if item["id"] == "cell-biology-week5-image-quantification-lab")
    assert week5_lab["type"] == "lab" and week5_lab["mode"] == "practice"
    assert len(week5_lab["question_ids"]) == 4 and week5_lab["points"] == 13
    assert len(weeks[5]["lesson_ids"]) == 3  # lessons 13, 14 and the Homework 3 companion
    assert len(weeks[6]["lesson_ids"]) == 4  # lessons 15, 16, a prototype reading and the Homework 4 companion
    assert weeks[7]["week"] == 8
    assert weeks[7]["lesson_ids"] == ["cell-biology-review-8-quantitative", "cell-biology-review-8-experimental-evidence"]
    assert "no midterm" in weeks[7]["title"].lower()
    assert "synthesis" in weeks[7]["title"].lower()
    week8_lessons = {
        lesson["id"]: lesson
        for module in manifest["modules"]
        for lesson in module["lessons"]
        if lesson["id"] in weeks[7]["lesson_ids"]
    }
    quantitative = week8_lessons["cell-biology-review-8-quantitative"]
    evidence = week8_lessons["cell-biology-review-8-experimental-evidence"]
    quantitative_text = (course_root / quantitative["reading"]).read_text(encoding="utf-8")
    evidence_text = (course_root / evidence["reading"]).read_text(encoding="utf-8")
    syllabus = (course_root / "syllabus.md").read_text(encoding="utf-8")
    crosswalk = (course_root / "assessment-crosswalk.md").read_text(encoding="utf-8")
    assert "Km is a model parameter" in quantitative_text
    assert "a number alone does not choose among them" in quantitative_text
    # Week 8 is a compact transfer table; the full replicate framework lives in lesson 04c.
    assert "do not count assay wells as new cultures" in evidence_text
    assert "Use language no stronger than the measured quantity and the design support" in evidence_text
    framework = (course_root / "modules/04c-expression-controls-and-replicate-reasoning.md").read_text(encoding="utf-8")
    assert "Technical wells improve measurement within each culture but do not create additional cultures" in framework
    # The week-8 syllabus row describes both synthesis readings; the crosswalk links them.
    assert "| 8 | Quantitative model assumptions, controls, replicates, bounded claims" in syllabus
    assert "Two original ungraded synthesis readings" in syllabus
    assert "modules/07c-quantitative-models-and-assumptions.md" in crosswalk
    assert "modules/07d-controls-replicates-and-bounded-claims.md" in crosswalk
    assert not quantitative["question_ids"] and not evidence["question_ids"]
    assert weeks[7]["assessment_ids"] == ["cell-biology-week8-cumulative-practice"]
    practice_set = next(
        item for item in manifest["assessments"]
        if item["id"] == "cell-biology-week8-cumulative-practice"
    )
    assert practice_set["mode"] == "practice"
    assert len(practice_set["question_ids"]) == 25
    assert practice_set["points"] == 44
    assert weeks[8]["lesson_ids"] == ["cell-biology-17", "cell-biology-18", "cell-biology-hw5"]
    assert weeks[8]["assessment_ids"] == ["cell-biology-week9-practice", "cell-biology-hw5-practice"]
    week9_practice = next(item for item in manifest["assessments"] if item["id"] == weeks[8]["assessment_ids"][0])
    assert week9_practice["mode"] == "practice"
    assert len(week9_practice["question_ids"]) == 11
    assert week9_practice["points"] == 19
    assert weeks[9]["lesson_ids"] == ["cell-biology-19", "cell-biology-20", "cell-biology-hw6", "cell-biology-project-guide"]
    assert weeks[9]["assessment_ids"] == [
        "cell-biology-week10-practice", "cell-biology-hw6-practice", "cell-biology-project-rehearsal-practice"
    ]
    rehearsal = next(item for item in manifest["assessments"] if item["id"] == "cell-biology-project-rehearsal-practice")
    assert rehearsal["type"] == "data-analysis" and rehearsal["mode"] == "practice"
    assert len(rehearsal["question_ids"]) == 4 and rehearsal["points"] == 18
    week10_practice = next(item for item in manifest["assessments"] if item["id"] == weeks[9]["assessment_ids"][0])
    assert week10_practice["mode"] == "practice"
    assert len(week10_practice["question_ids"]) == 10
    assert week10_practice["points"] == 18
    assert weeks[10]["lesson_ids"] == ["cell-biology-21", "cell-biology-22", "cell-biology-lab-02"]
    assert weeks[10]["assessment_ids"] == ["cell-biology-week11-practice", "cell-biology-week11-signaling-lab"]
    week11_practice = next(item for item in manifest["assessments"] if item["id"] == weeks[10]["assessment_ids"][0])
    assert week11_practice["mode"] == "practice"
    assert len(week11_practice["question_ids"]) == 9
    assert week11_practice["points"] == 15
    assert weeks[11]["lesson_ids"] == ["cell-biology-23", "cell-biology-24", "cell-biology-hw7"]
    assert weeks[11]["assessment_ids"] == ["cell-biology-week12-practice", "cell-biology-hw7-practice"]
    week12_practice = next(item for item in manifest["assessments"] if item["id"] == weeks[11]["assessment_ids"][0])
    assert week12_practice["mode"] == "practice"
    assert len(week12_practice["question_ids"]) == 9
    assert week12_practice["points"] == 15
    assert weeks[12]["lesson_ids"] == ["cell-biology-25", "cell-biology-26", "cell-biology-hw8"]
    assert weeks[12]["assessment_ids"] == ["cell-biology-week13-practice", "cell-biology-hw8-practice"]
    week13_practice = next(item for item in manifest["assessments"] if item["id"] == weeks[12]["assessment_ids"][0])
    assert week13_practice["mode"] == "practice"
    assert len(week13_practice["question_ids"]) == 8
    assert week13_practice["points"] == 14
    assert weeks[13]["lesson_ids"] == [
        "cell-biology-27", "cell-biology-28", "cell-biology-lab-03", "cell-biology-review-design-studio",
        "cell-biology-review-14-synthesis",
    ]
    assert weeks[13]["assessment_ids"] == [
        "cell-biology-week14-practice", "cell-biology-week14-lineage-lab",
        "cell-biology-week14-final-review-practice", "cell-biology-integrative-project",
    ]
    final_review = next(item for item in manifest["assessments"] if item["id"] == "cell-biology-week14-final-review-practice")
    assert final_review["mode"] == "practice" and "not a final exam" in final_review["title"]
    assert len(final_review["question_ids"]) == 25 and final_review["points"] == 53
    project = next(item for item in manifest["assessments"] if item["id"] == "cell-biology-integrative-project")
    assert project["mode"] == "self-assessment" and project["points"] == 0 and not project["question_ids"]
    week14_practice = next(item for item in manifest["assessments"] if item["id"] == weeks[13]["assessment_ids"][0])
    assert week14_practice["mode"] == "practice"
    assert len(week14_practice["question_ids"]) == 9
    assert week14_practice["points"] == 17
    assert all(not week["lesson_ids"] for week in weeks[14:])
    assert all(not week["assessment_ids"] for week in weeks[14:])
    assert manifest["grading_policy"]["mode"] == "formative-only"

    source_map = read(course_root / "source-map.json")
    mapped_ids = [item["module_id"] for item in source_map["modules"]]
    assert len(mapped_ids) == len(set(mapped_ids)) == len(manifest["modules"])
    assert "weeks 1–7" in (course_root / "syllabus.md").read_text(encoding="utf-8").lower()
    crosswalk = (course_root / "assessment-crosswalk.md").read_text(encoding="utf-8")
    assert "not a midterm" in crosswalk
    assert "Inactive exam drafts" in crosswalk
    assert "accepted human components" in crosswalk

    for lesson_id in (
        "cell-biology-1",
        "cell-biology-2",
        "cell-biology-5",
        "cell-biology-6",
        "cell-biology-7",
        "cell-biology-8",
        "cell-biology-9",
        "cell-biology-10",
        "cell-biology-11",
        "cell-biology-12",
        "cell-biology-13",
        "cell-biology-14",
        "cell-biology-15",
        "cell-biology-16",
        "cell-biology-17",
        "cell-biology-18",
        "cell-biology-19",
        "cell-biology-20",
        "cell-biology-21",
        "cell-biology-22",
        "cell-biology-23",
        "cell-biology-24",
        "cell-biology-25",
        "cell-biology-26",
        "cell-biology-27",
        "cell-biology-28",
    ):
        lesson = next(
            lesson
            for module in manifest["modules"]
            for lesson in module["lessons"]
            if lesson["id"] == lesson_id
        )
        reading = (course_root / lesson["reading"]).read_text(encoding="utf-8")
        assert len(reading.split()) >= 450


def test_syllabus_and_crosswalk_weekly_assessment_totals_match_manifest():
    course_root = ROOT / "content/courses/cell-biology"
    manifest = read(course_root / "course.json")
    assessments = {item["id"]: item for item in manifest["assessments"]}
    syllabus_rows = {
        int(match.group(1)): line
        for line in (course_root / "syllabus.md").read_text(encoding="utf-8").splitlines()
        if (match := re.match(r"^\|\s*(\d+)\s*\|", line))
    }
    crosswalk = (course_root / "assessment-crosswalk.md").read_text(encoding="utf-8")

    for week in range(8, 15):
        assessment_id = (
            "cell-biology-week8-cumulative-practice"
            if week == 8
            else f"cell-biology-week{week}-practice"
        )
        assessment = assessments[assessment_id]
        total = f"{len(assessment['question_ids'])} questions / {assessment['points']} points"
        assert total in syllabus_rows[week]
        if week >= 9:
            assert f"week {week}: {total}" in crosswalk


def test_week4_enzyme_numeric_keys_are_independently_recalculated():
    bank = read(
        ROOT / "content/courses/cell-biology/question-banks/practice.json"
    )
    questions = {item["id"]: item for item in bank["questions"]}
    assert questions["cell-biology-9:coupling-energy"]["solution_spec"]["answer"] == (
        12.0 - 21.0
    )
    assert questions["cell-biology-9:rate-at-km"]["solution_spec"]["answer"] == (
        (4 * 20) / 2
    )
    assert questions["cell-biology-10:rate-prediction"]["solution_spec"]["answer"] == (
        120 * 40 / (20 + 40)
    )


def test_week7_chip_percent_input_is_independently_recalculated():
    bank = read(
        ROOT / "content/courses/cell-biology/question-banks/practice.json"
    )
    question = next(
        item for item in bank["questions"] if item["id"] == "cell-biology-16:chip-percent-input"
    )
    # Percent input = 100 × input aliquot fraction × 2^(Cq_input − Cq_IP).
    independent_value = 100 * 0.01 * (2 ** (25 - 22))
    assert independent_value == 8
    assert question["solution_spec"]["answer"] == independent_value
    assert question["solution_spec"]["unit"] == "%"


def test_graph_expected_mean_is_recalculated_from_source_replicates(statistics_repository):
    bank_path = statistics_repository / "content/courses/statistics/question-banks/practice.json"
    bank = read(bank_path)
    graph = next(item for item in bank["questions"] if item["type"] == "graph")
    graph["solution_spec"]["points"][0]["y"] = 5.1
    write(bank_path, bank)
    assert "numerical-recalculation" in codes(validate_repository(statistics_repository))


def test_graph_coordinate_criteria_must_map_one_to_one(statistics_repository):
    bank_path = statistics_repository / "content/courses/statistics/question-banks/practice.json"
    bank = read(bank_path)
    graph = next(item for item in bank["questions"] if item["type"] == "graph")
    graph["solution_spec"]["rubric"][0]["id"] = "unknown-coordinate"
    write(bank_path, bank)
    assert "answer-spec" in codes(validate_repository(statistics_repository))


def test_graph_coordinate_criteria_cannot_be_whitespace(statistics_repository):
    bank_path = statistics_repository / "content/courses/statistics/question-banks/practice.json"
    bank = read(bank_path)
    graph = next(item for item in bank["questions"] if item["type"] == "graph")
    graph["solution_spec"]["rubric"][0]["criterion"] = "          "
    write(bank_path, bank)
    assert "answer-spec" in codes(validate_repository(statistics_repository))


def test_graph_source_coordinates_must_fit_authored_axes(statistics_repository):
    bank_path = statistics_repository / "content/courses/statistics/question-banks/practice.json"
    bank = read(bank_path)
    graph = next(item for item in bank["questions"] if item["type"] == "graph")
    graph["graph_spec"]["observations"][0]["x"] = 9
    write(bank_path, bank)
    assert "numerical-recalculation" in codes(validate_repository(statistics_repository))


def test_data_interpretation_field_precision_must_match_the_answer_spec(physiology_repository):
    bank_path = physiology_repository / "content/courses/physiology/question-banks/practice.json"
    bank = read(bank_path)
    question = next(
        item for item in bank["questions"] if item["id"] == "physiology-26:clamp-fidelity"
    )
    numeric_field = next(field for field in question["response_fields"] if field["type"] == "numeric")
    numeric_field["significant_figures"] = 2
    write(bank_path, bank)
    assert "answer-spec" in codes(validate_repository(physiology_repository))


def test_data_interpretation_field_precision_may_be_omitted_or_match(physiology_repository):
    bank_path = physiology_repository / "content/courses/physiology/question-banks/practice.json"
    bank = read(bank_path)
    question = next(
        item for item in bank["questions"] if item["id"] == "physiology-26:clamp-fidelity"
    )
    numeric_field = next(field for field in question["response_fields"] if field["type"] == "numeric")
    numeric_field.pop("significant_figures")
    write(bank_path, bank)
    assert "answer-spec" not in codes(validate_repository(physiology_repository))
    numeric_field["significant_figures"] = 3
    write(bank_path, bank)
    assert "answer-spec" not in codes(validate_repository(physiology_repository))


def test_data_interpretation_field_unit_must_match_the_answer_spec(physiology_repository):
    bank_path = physiology_repository / "content/courses/physiology/question-banks/practice.json"
    bank = read(bank_path)
    question = next(
        item for item in bank["questions"] if item["id"] == "physiology-26:clamp-fidelity"
    )
    numeric_field = next(field for field in question["response_fields"] if field["type"] == "numeric")
    numeric_field["unit"] = "s"
    write(bank_path, bank)
    errors = validate_repository(physiology_repository).errors
    assert any(
        error["code"] == "answer-spec"
        and "must declare the answer-spec unit" in error["message"]
        for error in errors
    )


def test_data_interpretation_required_unit_must_be_nonempty(physiology_repository):
    bank_path = physiology_repository / "content/courses/physiology/question-banks/practice.json"
    bank = read(bank_path)
    question = next(
        item for item in bank["questions"] if item["id"] == "physiology-26:clamp-fidelity"
    )
    numeric_field = next(field for field in question["response_fields"] if field["type"] == "numeric")
    spec = next(
        field for field in question["solution_spec"]["field_specs"] if field["id"] == numeric_field["id"]
    )
    numeric_field["unit"] = ""
    spec["unit"] = ""
    spec["unit_required"] = True
    write(bank_path, bank)
    errors = validate_repository(physiology_repository).errors
    assert any(
        error["code"] == "answer-spec" and "requires a nonempty unit" in error["message"]
        for error in errors
    )


@pytest.mark.parametrize("value", [3, None])
def test_data_interpretation_choice_field_cannot_declare_precision(physiology_repository, value):
    bank_path = physiology_repository / "content/courses/physiology/question-banks/practice.json"
    bank = read(bank_path)
    question = next(
        item for item in bank["questions"] if item["id"] == "physiology-lab1:control-rate"
    )
    choice_field = next(field for field in question["response_fields"] if field["type"] == "single_choice")
    choice_field["significant_figures"] = value
    write(bank_path, bank)
    assert "answer-spec" in codes(validate_repository(physiology_repository))


def test_structured_rubric_ids_must_map_one_to_one_to_response_fields(repository, course):
    bank_path = course[0].parent / "question-banks/practice.json"
    bank = read(bank_path)
    question = next(item for item in bank["questions"] if item["type"] == "structured")
    question["solution_spec"]["rubric"][0]["id"] = "unknown-criterion"
    write(bank_path, bank)
    assert "answer-spec" in codes(validate_repository(repository))


def test_structured_rubric_points_must_match_its_response_field(repository, course):
    bank_path = course[0].parent / "question-banks/practice.json"
    bank = read(bank_path)
    question = next(item for item in bank["questions"] if item["type"] == "structured")
    question["solution_spec"]["rubric"][0]["points"] = 0.5
    write(bank_path, bank)
    assert "answer-spec" in codes(validate_repository(repository))


def test_symbolic_assumptions_must_reference_declared_variables(repository, course):
    path, _ = course
    bank_path = path.parent / "question-banks/practice.json"
    bank = read(bank_path)
    bank["questions"][0]["type"] = "symbolic"
    bank["questions"][0]["solution_spec"] = {
        "expression": "x + 1",
        "variables": ["x"],
        "assumptions": {"y": {"real": True}},
    }
    write(bank_path, bank)
    assert "answer-spec" in codes(validate_repository(repository))


def test_restricted_production_answer_key_cannot_enter_public_package(
    repository, course
):
    path, _ = course
    bank_path = path.parent / "question-banks/practice.json"
    bank = read(bank_path)
    bank["questions"][0]["visibility"] = "restricted-server-assessment"
    write(bank_path, bank)
    assert "restricted-key" in codes(validate_repository(repository))


@pytest.mark.parametrize(
    "reference",
    [
        "../outside.md",
        "../../../outside.md",
        "/etc/passwd",
        "C:/Windows/system.ini",
        "..\\outside.md",
    ],
)
def test_content_paths_cannot_escape_course(repository, course, reference):
    path, manifest = course
    manifest["modules"][0]["lessons"][0]["reading"] = reference
    write(path, manifest)
    assert "path" in codes(validate_repository(repository))


def test_symlink_cannot_expose_host_file(repository, course):
    path, manifest = course
    outside = repository / "outside.md"
    outside.write_text(
        "Host-only file that a reading must not expose.", encoding="utf-8"
    )
    link = path.parent / "modules/escape.md"
    try:
        link.symlink_to(outside)
    except (OSError, NotImplementedError):
        pytest.skip(
            "Symlinks unsupported on this host; Docker dev exercises this check."
        )
    manifest["modules"][0]["lessons"][0]["reading"] = "modules/escape.md"
    write(path, manifest)
    assert "path" in codes(validate_repository(repository))


def test_unknown_prerequisite_fails(repository, course):
    path, manifest = course
    manifest["prerequisites"]["course_ids"] = ["invented-course"]
    write(path, manifest)
    assert "reference" in codes(validate_repository(repository))


def test_dependency_cycle_fails(repository, course):
    path, manifest = course
    manifest["prerequisites"]["course_ids"] = ["genetics"]
    write(path, manifest)
    assert "prerequisite-cycle" in codes(validate_repository(repository))


def test_unknown_objective_and_source_refs_fail(repository, course):
    path, manifest = course
    manifest["modules"][0]["lessons"][0]["objectives"] = ["invented-objective"]
    manifest["modules"][0]["source_ids"] = ["invented-source"]
    write(path, manifest)
    result = validate_repository(repository)
    assert "reference" in codes(result)
    assert any("invented-objective" in error["message"] for error in result.errors)
    assert any("invented-source" in error["message"] for error in result.errors)


def test_week_schedule_references_existing_content(repository, course):
    path, manifest = course
    manifest["duration"]["weeks"] = [
        {
            "week": 1,
            "title": "Experimental reasoning",
            "lesson_ids": ["not-authored"],
            "assessment_ids": ["not-authored"],
        }
    ]
    write(path, manifest)
    assert "reference" in codes(validate_repository(repository))


def test_week_schedule_numbers_must_be_in_increasing_order(repository, course):
    path, manifest = course
    weeks = manifest["duration"]["weeks"]
    manifest["duration"]["weeks"] = [weeks[1], weeks[0], *weeks[2:]]
    write(path, manifest)

    assert "week-order" in codes(validate_repository(repository))


@pytest.mark.parametrize("reference_type", ["lesson_ids", "assessment_ids"])
def test_week_schedule_rejects_repeated_references(repository, course, reference_type):
    path, manifest = course
    references = manifest["duration"]["weeks"][0][reference_type]
    manifest["duration"]["weeks"][0][reference_type] = [references[0], references[0]]
    write(path, manifest)

    assert "schema" in codes(validate_repository(repository))


def test_week_schedule_numbers_cannot_exceed_api_limit(repository, course):
    path, manifest = course
    manifest["duration"]["weeks"][0]["week"] = 53
    write(path, manifest)

    assert "schema" in codes(validate_repository(repository))


def test_manifest_defined_practice_question_bank_is_validated(repository, course):
    course_path, manifest = course
    baseline_count = validate_repository(repository).inventory["questions"]
    original_bank = read(course_path.parent / "question-banks/practice.json")
    custom_bank_path = course_path.parent / "question-banks/custom-practice.json"
    custom_question = deepcopy(original_bank["questions"][0])
    custom_question["id"] = "custom-practice-bank-probe"
    custom_question["prompt"] = (
        "In this validator fixture, which synthetic dye confirms the custom bank was selected?"
    )
    custom_question.pop("randomization", None)
    custom_bank = {**original_bank, "questions": [custom_question]}
    write(custom_bank_path, custom_bank)
    manifest["practice_question_bank"] = "question-banks/custom-practice.json"
    write(course_path, manifest)

    report = validate_repository(repository)

    assert report.ok, report.errors
    assert report.inventory["questions"] == baseline_count + 1


def test_manifest_defined_practice_question_bank_rejects_course_escape(repository, course):
    course_path, manifest = course
    manifest["practice_question_bank"] = "../../outside.json"
    write(course_path, manifest)

    report = validate_repository(repository)

    assert "path" in codes(report)


def test_manifest_defined_practice_question_bank_must_be_a_path(repository, course):
    course_path, manifest = course
    manifest["practice_question_bank"] = 42
    write(course_path, manifest)

    report = validate_repository(repository)

    assert "schema" in codes(report)


def test_formative_manifest_cannot_silently_include_a_graded_assignment(repository, course):
    path, manifest = course
    manifest["assessments"][0]["mode"] = "graded"
    write(path, manifest)
    assert "assessment-policy" in codes(validate_repository(repository))


def test_public_validation_discloses_unmounted_private_assessment_without_faking_keys(repository, course, tmp_path):
    manifest_path, _ = course
    private_root = tmp_path / "operator-private-assessments"
    install_private_homework(repository, manifest_path, private_root)

    result = validate_repository(repository)

    assert result.ok, result.errors
    assert result.inventory["questions"] == independent_inventory(repository)["questions"]
    assert any(item["code"] == "private-assessment-unchecked" for item in result.warnings)


def test_private_assessment_validator_loads_and_validates_key_only_from_separate_root(repository, course, tmp_path):
    manifest_path, _ = course
    private_root = tmp_path / "operator-private-assessments"
    install_private_homework(repository, manifest_path, private_root)

    result = validate_repository(repository, private_assessments_root=private_root)

    assert result.ok, result.errors
    # The mounted private key adds its one restricted question to the public count.
    assert result.inventory["questions"] == independent_inventory(repository)["questions"] + 1
    assert "restricted-key" not in codes(result)
    assert "private-assessment-unchecked" not in {item["code"] for item in result.warnings}


def test_private_assessment_validator_rejects_public_root_overlap(repository, course, tmp_path):
    manifest_path, manifest = course
    manifest["grading_policy"]["mode"] = "graded-course"
    manifest["grading_policy"]["categories"] = [
        {"id": "homework", "title": "Homework", "weight": 1.0}
    ]
    manifest["assessments"].append({
        "id": "private-homework-overlap-test",
        "type": "homework",
        "mode": "graded",
        "title": "Invalid private source",
        "path": "private://assignments/overlap.json",
        "objective_ids": [manifest["lesson_objectives"][0]["id"]],
        "question_ids": ["unknown-private-question"],
        "points": 1,
        "category_id": "homework",
        "week": 4,
    })
    write(manifest_path, manifest)

    result = validate_repository(repository, private_assessments_root=repository / "content")

    assert "private-assessment-root" in codes(result)


def test_private_assessment_validator_rejects_course_directory_symlink_escape(repository, course, tmp_path):
    manifest_path, _ = course
    private_root = tmp_path / "operator-private-assessments"
    install_private_homework(repository, manifest_path, private_root)
    private_course = private_root / "courses/cell-biology"
    outside_course = tmp_path / "outside-course"
    private_course.rename(outside_course)
    try:
        private_course.symlink_to(outside_course, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("Directory symlink creation is unavailable on this Windows host")

    result = validate_repository(repository, private_assessments_root=private_root)

    assert "path" in codes(result)
    assert "missing-private-assessment" not in codes(result)


def test_assessment_due_time_cannot_precede_release(repository, course):
    path, manifest = course
    manifest["assessments"][0]["release_at"] = "2026-10-08T00:00:00Z"
    manifest["assessments"][0]["due_at"] = "2026-10-07T00:00:00Z"
    write(path, manifest)
    assert "assessment-policy" in codes(validate_repository(repository))


def test_source_license_is_required(repository):
    registry_path = repository / "content/sources/registry.json"
    registry = read(registry_path)
    del registry["sources"][0]["license"]
    write(registry_path, registry)
    assert "schema" in codes(validate_repository(repository))


def test_comparator_cannot_claim_adaptation_permissions(repository):
    registry_path = repository / "content/sources/registry.json"
    registry = read(registry_path)
    registry["sources"][0]["permissions"]["adaptation"] = True
    write(registry_path, registry)
    assert "source-permissions" in codes(validate_repository(repository))


def test_link_only_research_reference_cannot_claim_reuse_permissions(repository):
    registry_path = repository / "content/sources/registry.json"
    registry = read(registry_path)
    reference = deepcopy(registry["sources"][0])
    reference.update(
        {
            "id": "synthetic-primary-reference",
            "title": "Synthetic primary research reference",
            "institution": "Synthetic journal citation",
            "license": "No reuse license asserted; citation and link only",
            "reuse_mode": "link-only-reference",
            "mapped_courses": [],
            "mapped_modules": [],
        }
    )
    registry["sources"].append(reference)
    write(registry_path, registry)
    assert validate_repository(repository).ok

    registry["sources"][-1]["permissions"]["quotation"] = True
    write(registry_path, registry)
    assert "source-permissions" in codes(validate_repository(repository))


def test_review_record_requires_real_evidence_file(repository, course):
    path, manifest = course
    # Synthetic adversary deliberately references no real approval document.
    manifest["review"] = {
        "status": "external",
        "reviewed_version": manifest["version"],
        "reviewers": [
            {
                "name": "Synthetic test name",
                "qualification": "Synthetic test qualification",
                "reviewed_at": "2026-10-05",
                "evidence": "review/nonexistent-approval.md",
            }
        ],
    }
    write(path, manifest)
    assert "missing-file" in codes(validate_repository(repository))


def test_malformed_manifest_returns_errors_instead_of_crashing(repository, course):
    path, _ = course
    path.write_text('{"id":', encoding="utf-8")
    assert "json" in codes(validate_repository(repository))


def test_nonfinite_numbers_are_not_valid_json_answer_keys(repository, course):
    path, _ = course
    bank_path = path.parent / "question-banks/practice.json"
    bank = read(bank_path)
    bank["questions"][2]["solution_spec"]["answer"] = float("nan")
    write(bank_path, bank)
    assert "json" in codes(validate_repository(repository))


def test_csv_numeric_outputs_are_independently_recalculated(repository, course):
    path, _ = course
    bank_path = path.parent / "question-banks/practice.json"
    bank = read(bank_path)
    upload = next(
        item for item in bank["questions"] if item["type"] == "file_upload"
    )
    mean = next(
        item
        for item in upload["solution_spec"]["validation_spec"]["checks"]
        if item["id"] == "vehicle-mean-signal"
    )
    mean["answer"] = 12.5
    write(bank_path, bank)
    assert "numerical-recalculation" in codes(validate_repository(repository))


def test_week3_open_homework_answers_match_the_synthetic_dataset():
    course_root = ROOT / "content/courses/cell-biology"
    manifest = read(course_root / "course.json")
    assessment = next(
        item for item in manifest["assessments"] if item["id"] == "cell-biology-hw1-practice"
    )
    bank = read(course_root / assessment["path"])
    questions = {item["id"]: item for item in bank["questions"]}
    upload = questions["cell-biology-hw1:sorting-summary"]
    with (course_root / "assignments/homework-01-m6p-sorting.csv").open(
        newline="", encoding="utf-8"
    ) as source:
        rows = list(csv.DictReader(source))
    grouped = {
        condition: [row for row in rows if row["condition"] == condition]
        for condition in ("wt", "tail_mutant", "motif_repaired")
    }
    assert all(len(batch) == 4 for batch in grouped.values())
    columns = {
        "batch_count": None,
        "mean_lysosomal_delivery_pct": "lysosomal_delivery_pct",
        "mean_conditioned_medium_pct": "conditioned_medium_pct",
    }
    for check in upload["solution_spec"]["validation_spec"]["checks"]:
        batch = grouped[check["row_id"]]
        if check["column"] == "batch_count":
            observed = len(batch)
            source_values = [float(row["lysosomal_delivery_pct"]) for row in batch]
            assert check["calculation"] == {"operation": "count", "values": source_values}
        else:
            source_values = [float(row[columns[check["column"]]]) for row in batch]
            observed = math.fsum(source_values) / len(source_values)
            assert check["calculation"] == {"operation": "mean", "values": source_values}
        assert math.isclose(check["answer"], observed, rel_tol=0, abs_tol=1e-12)
    assert assessment["mode"] == "practice" and assessment["type"] == "homework"
    assert sum(questions[item]["points"] for item in assessment["question_ids"]) == 24
    assert all(
        questions[item]["visibility"] == "public-practice-authoring"
        for item in assessment["question_ids"]
    )
    assert manifest["grading_policy"]["mode"] == "formative-only"



def test_week11_signaling_lab_matches_synthetic_dataset_and_remains_formative():
    course_root = ROOT / "content/courses/cell-biology"
    manifest = read(course_root / "course.json")
    assessment = next(item for item in manifest["assessments"] if item["id"] == "cell-biology-week11-signaling-lab")
    bank = read(course_root / assessment["path"])
    questions = {item["id"]: item for item in bank["questions"]}
    lab_ids = ["cell-biology-lab2:summary-table", "cell-biology-lab2:trajectory-plot", "cell-biology-lab2:inhibitor-contrast", "cell-biology-lab2:rescue-interpretation"]
    with (course_root / "labs/signaling-timecourse.csv").open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    assert len(rows) == 120
    assert {row["condition"] for row in rows} == {"vehicle", "ligand_pulse", "ligand_continuous", "continuous_meki", "ligand_egfri", "egfri_active_mek"}
    assert {int(row["time_min"]) for row in rows} == {0, 2, 10, 30, 60}
    means = {}
    for condition in {row["condition"] for row in rows}:
        for time_min in (0, 2, 10, 30, 60):
            group = [float(row["perk_totalerk_relative"]) for row in rows if row["condition"] == condition and int(row["time_min"]) == time_min]
            assert len(group) == 4
            means[(condition, time_min)] = math.fsum(group) / len(group)
    assert means[("ligand_pulse", 2)] == 4.8
    assert means[("ligand_continuous", 2)] == 4.9
    assert means[("continuous_meki", 2)] == 1.15
    assert means[("ligand_pulse", 60)] == 1.1
    assert means[("ligand_continuous", 60)] == 3.2
    assert assessment["type"] == "lab" and assessment["mode"] == "practice"
    assert assessment["points"] == 20 and sum(questions[qid]["points"] for qid in lab_ids) == 20
    assert all(questions[qid]["visibility"] == "public-practice-authoring" for qid in lab_ids)
    upload = questions[lab_ids[0]]
    assert len(upload["solution_spec"]["validation_spec"]["checks"]) == 24
    for check in upload["solution_spec"]["validation_spec"]["checks"]:
        condition, time_text = check["row_id"].rsplit("_", 1)
        values = [float(row["perk_totalerk_relative"]) for row in rows if row["condition"] == condition and int(row["time_min"]) == int(time_text)]
        expected = len(values) if check["calculation"]["operation"] == "count" else math.fsum(values) / len(values)
        assert check["calculation"]["values"] == values
        assert math.isclose(check["answer"], expected, rel_tol=0, abs_tol=1e-12)
    contrast = questions[lab_ids[2]]["solution_spec"]["field_specs"][0]
    recalculated = 100 * (1 - (means[("continuous_meki", 2)] - means[("vehicle", 2)]) / (means[("ligand_continuous", 2)] - means[("vehicle", 2)]))
    assert math.isclose(contrast["answer"], recalculated, rel_tol=0, abs_tol=contrast["tolerance"])
    assert manifest["maturity"] == "partial" and manifest["grading_policy"]["mode"] == "formative-only"


def test_malformed_retrieval_records_return_errors(repository, course):
    path, _ = course
    cards_path = path.parent / "question-banks/retrieval-cards.json"
    cards = read(cards_path)
    cards["cards"][0] = "not a card object"
    write(cards_path, cards)
    assert {"id", "cards"} <= codes(validate_repository(repository))


def test_duplicate_module_source_maps_fail(repository, course):
    path, _ = course
    source_path = path.parent / "source-map.json"
    mapping = read(source_path)
    mapping["modules"].append(mapping["modules"][0])
    write(source_path, mapping)
    assert "source-map" in codes(validate_repository(repository))


def test_migration_corrections_are_recorded():
    calc = ROOT / "content/courses/calculus-2/course.json"
    manifest = read(calc)
    calculus_example = manifest["modules"][1]["lessons"][0]["worked_example"]
    assert "omitted tail is 0.01" in calculus_example
    assert "Lagrange error" in calculus_example
    assert manifest["content_origin"]["modifications"]
    organic = read(
        ROOT / "content/courses/organic-chemistry/question-banks/practice.json"
    )
    assert organic["questions"][2]["options"][0].startswith("Anti-periplanar")
    scaffold = read(
        ROOT / "content/courses/biomaterials/question-banks/practice.json"
    )
    assert "remaining mass" in scaffold["questions"][1]["prompt"]


def test_week5_imaging_and_fractionation_answers_are_independently_recalculated():
    bank = read(ROOT / "content/courses/cell-biology/question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    assert questions["cell-biology-11:resolution-estimate"]["solution_spec"]["answer"] == round(0.61 * 520 / 1.30, 2)
    assert questions["cell-biology-12:er-marker-recovery"]["solution_spec"]["answer"] == sum((4, 18, 68, 5))


def test_week6_semiconservative_hybrid_fraction_is_independently_recalculated():
    bank = read(ROOT / "content/courses/cell-biology/question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    # Each hybrid daughter produces one hybrid and one light molecule on the
    # second semiconservative round: 100 * (1 / 2) = 50 percent.
    expected_percent = 100 * (1 / 2)
    question = questions["cell-biology-13:hybrid-fraction"]
    assert question["solution_spec"]["answer"] == expected_percent
    assert question["solution_spec"]["unit"] == "%"
    assert question["solution_spec"]["tolerance"] == 0.5


def test_week9_isoform_fraction_and_protein_half_life_are_recalculated():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}

    isoform_answer = round(100 * 60 / (60 + 30), 1)
    isoform = questions["cell-biology-17:isoform-fraction"]
    assert isoform_answer == 66.7
    assert isoform["solution_spec"]["answer"] == isoform_answer
    assert isoform["solution_spec"]["unit"] == "%"
    assert isoform["solution_spec"]["significant_figures"] == 3

    # The synthetic labeled signal falls exactly by one half over four hours.
    estimated_k_deg = -math.log(40 / 80) / 4
    half_life = math.log(2) / estimated_k_deg
    turnover = questions["cell-biology-18:protein-half-life"]
    assert half_life == 4
    assert turnover["solution_spec"]["answer"] == half_life
    assert turnover["solution_spec"]["unit"] == "h"
    assert turnover["solution_spec"]["dimensions"] == {"time": 1}


def test_week9_schedule_objectives_and_practice_are_mapped():
    course_root = ROOT / "content/courses/cell-biology"
    manifest = read(course_root / "course.json")
    week9 = next(item for item in manifest["duration"]["weeks"] if item["week"] == 9)
    assessment = next(item for item in manifest["assessments"] if item["id"] == "cell-biology-week9-practice")
    bank = read(course_root / assessment["path"])
    questions = {item["id"]: item for item in bank["questions"]}

    assert manifest["maturity"] == "partial"
    assert manifest["version"] == manifest["history"][-1]["version"]
    assert week9["lesson_ids"] == ["cell-biology-17", "cell-biology-18", "cell-biology-hw5"]
    assert week9["assessment_ids"] == [assessment["id"], "cell-biology-hw5-practice"]
    assert sum(questions[item]["points"] for item in assessment["question_ids"]) == assessment["points"] == 19
    lesson_objectives = {item["id"]: item for item in manifest["lesson_objectives"]}
    outcomes = {item["id"] for item in manifest["outcomes"]}
    listed_objectives = [item for item in assessment["objective_ids"] if item in lesson_objectives]
    listed_outcomes = [item for item in assessment["objective_ids"] if item in outcomes]
    assert len(listed_objectives) + len(listed_outcomes) == len(assessment["objective_ids"])
    assert listed_outcomes
    assert all(
        any(objective_id in questions[item]["objective_ids"] for item in assessment["question_ids"])
        for objective_id in listed_objectives
    )
    assert all(
        any(outcome_id in lesson_objectives[objective_id].get("course_outcome_ids", [])
            for item in assessment["question_ids"] for objective_id in questions[item]["objective_ids"])
        for outcome_id in listed_outcomes
    )
    assert all(questions[item]["visibility"] == "public-practice-authoring" for item in assessment["question_ids"])


def test_week10_inheritance_probability_and_isogenic_ratio_are_recalculated():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}

    expected_risk = 100 * (1 / 2) * 0.80
    risk = questions["cell-biology-19:affected-child-risk"]
    assert expected_risk == 40.0
    assert risk["solution_spec"]["answer"] == expected_risk
    assert risk["solution_spec"]["unit"] == "%"

    specific_activity_ratio = 54 / 55
    lesson = (course_root / "modules/09b-variant-mechanism-and-isogenic-evidence.md").read_text(encoding="utf-8")
    assert round(specific_activity_ratio, 2) == 0.98
    assert "54/55 ≈ 0.98" in lesson



def test_week11_occupancy_and_relative_response_are_recalculated():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}

    occupancy = 1 / (4 + 1)
    assert occupancy == 0.2
    assert questions["cell-biology-21:occupancy-model"]["solution_spec"]["answer"] == occupancy

    fold_ratio = 36 / 4
    assert fold_ratio == 9
    assert questions["cell-biology-21:relative-response"]["solution_spec"]["answer"] == fold_ratio
    lesson = (course_root / "modules/10b-signaling-dynamics-feedback-and-perturbations.md").read_text(encoding="utf-8")
    assert "5.8 ± 0.7" in lesson and "3.4 ± 0.5" in lesson



def test_week12_stress_and_relative_yap_change_are_recalculated():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}

    stress_pa = (12e-6) / (3e-9)
    assert stress_pa == 4000
    assert questions["cell-biology-24:uniform-stress"]["solution_spec"]["answer"] == stress_pa
    assert questions["cell-biology-24:uniform-stress"]["solution_spec"]["unit"] == "Pa"

    relative_increase = 100 * (0.76 - 0.28) / 0.28
    assert round(relative_increase, 1) == 171.4
    assert round(questions["cell-biology-24:yap-relative-increase"]["solution_spec"]["answer"], 1) == 171.4
    lesson = (course_root / "modules/11b-matrix-mechanics-and-mechanotransduction.md").read_text(encoding="utf-8")
    assert "0.28 ± 0.07" in lesson and "0.76 ± 0.06" in lesson


def test_week13_phase_fraction_and_relative_edu_change_are_recalculated():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}

    labeled_fraction = 100 * 60 / 240
    assert labeled_fraction == 25
    phase = questions["cell-biology-25:phase-snapshot"]
    assert phase["solution_spec"]["answer"] == labeled_fraction
    assert phase["solution_spec"]["unit"] == "%"

    relative_decrease = 100 * (27 - 11) / 27
    assert round(relative_decrease, 1) == 59.3
    change = questions["cell-biology-25:edu-relative-reduction"]
    assert round(change["solution_spec"]["answer"], 1) == 59.3
    assert change["solution_spec"]["unit"] == "%"

    cycle = (course_root / "modules/12a-cell-cycle-checkpoints-and-mitosis.md").read_text(encoding="utf-8")
    state = (course_root / "modules/12b-senescence-apoptosis-and-cell-fate.md").read_text(encoding="utf-8")
    assert "27 ± 2" in cycle and "11 ± 2" in cycle
    assert "61 ± 8" in state and "57 ± 7" in state


def test_week14_construct_fraction_and_factorial_contrast_are_recalculated():
    course_root = ROOT / "content/courses/cell-biology"
    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}

    functional_fraction = 100 * 18 / 80
    assert functional_fraction == 22.5
    function_item = questions["cell-biology-27:functional-fraction"]
    assert function_item["solution_spec"]["answer"] == functional_fraction
    assert function_item["solution_spec"]["unit"] == "%"

    cue_at_soft = 38 - 12
    cue_at_stiff = 63 - 24
    descriptive_contrast = cue_at_stiff - cue_at_soft
    assert descriptive_contrast == 13
    assert questions["cell-biology-28:interaction-contrast"]["solution_spec"]["answer"] == 1

    potency = (course_root / "modules/13a-developmental-potency-and-lineage-evidence.md").read_text(encoding="utf-8")
    design = (course_root / "modules/13b-integrative-regenerative-study-design.md").read_text(encoding="utf-8")
    assert "18 / 80 × 100% = 22.5%" in potency
    assert "39 percentage points" in design and "13 percentage points" in design


def test_virtual_imaging_lab_summary_plot_and_contrast_match_synthetic_csv():
    course_root = ROOT / "content/courses/cell-biology"
    with (course_root / "labs/image-counts.csv").open(encoding="utf-8", newline="") as source:
        observations = list(csv.DictReader(source))
    assert len(observations) == 8
    values = {"vehicle": [], "cue": []}
    for row in observations:
        values[row["condition"]].append(
            100 * int(row["marker_positive_nuclei"]) / int(row["viable_nuclei"])
        )
        assert int(row["exposure_ms"]) == 40
        assert int(row["saturated_fields"]) == 0
    means = {
        condition: sum(batch_values) / len(batch_values)
        for condition, batch_values in values.items()
    }
    assert means == {"vehicle": 13, "cue": 22}

    bank = read(course_root / "question-banks/practice.json")
    questions = {item["id"]: item for item in bank["questions"]}
    summary = questions["cell-biology-11:image-quantification-summary"]["solution_spec"]["validation_spec"]["checks"]
    assert {check["id"]: check["answer"] for check in summary} == {
        "vehicle-batch-count": 4,
        "vehicle-marker-mean": means["vehicle"],
        "cue-batch-count": 4,
        "cue-marker-mean": means["cue"],
    }
    plot = questions["cell-biology-11:image-quantification-plot"]
    assert [item["values"] for item in plot["graph_spec"]["observations"]] == [
        values["vehicle"],
        values["cue"],
    ]
    assert [item["y"] for item in plot["solution_spec"]["points"]] == [
        means["vehicle"],
        means["cue"],
    ]
    contrast = questions["cell-biology-12:image-quantification-contrast"]
    assert contrast["solution_spec"]["unit"] == "pp"
    assert "Enter 9 pp" in contrast["prompt"]
    assert (
        contrast["solution_spec"]["answer"]
        == means["cue"] - means["vehicle"]
        == 9
    )


def test_geroscience_original_lessons_are_mapped_synthetic_and_recalculated():
    course_root = ROOT / "content/courses/geroscience"
    manifest = read(course_root / "course.json")
    bank = {item["id"]: item for item in read(course_root / "question-banks/practice.json")["questions"]}
    assert manifest["version"] == manifest["history"][-1]["version"]
    assert manifest["maturity"] == "partial"
    assert manifest["review"]["status"] == "unreviewed"
    outcomes = {item["id"] for item in manifest["outcomes"]}
    for objective in manifest["lesson_objectives"]:
        assert objective["course_outcome_ids"], objective["id"]
        assert set(objective["course_outcome_ids"]) <= outcomes
    new_lessons = [
        lesson
        for module in manifest["modules"]
        for lesson in module["lessons"]
        if lesson["id"] in {"geroscience-5", "geroscience-6", "geroscience-7", "geroscience-8"}
    ]
    assert len(new_lessons) == 4
    for lesson in new_lessons:
        reading = (course_root / lesson["reading"]).read_text(encoding="utf-8")
        assert "synthetic teaching data" in reading
        assert "## Limits of this lesson" in reading
        for question_id in lesson["question_ids"]:
            assert set(bank[question_id]["objective_ids"]) <= set(lesson["objectives"])
            assert bank[question_id]["provenance"]["kind"] == "original"

    # Independent recalculation of every new numerical key from the values stated in the
    # lesson tables and prompts.
    def key(question_id, field_id=None):
        spec = bank[question_id]["solution_spec"]
        if field_id is None:
            return spec["answer"], spec["tolerance"]
        field = next(item for item in spec["field_specs"] if item["id"] == field_id)
        return field["answer"], field["tolerance"]

    expected = {
        ("geroscience-5:interval-death-probability", None): (38 - 24) / 38,
        ("geroscience-5:doubling-time", None): math.log(2) / (math.log(0.12 / 0.015) / (39 - 24)),
        ("geroscience-5:survivor-function", "difference"): 0.92 - 1.00,
        ("geroscience-6:itt-versus-survivors", "itt_difference"): 100 * (24 / 50 - 20 / 50),
        ("geroscience-7:vaf-clone-size", None): 2 * 120 / 1000,
        ("geroscience-7:assay-specificity", "ms_difference"): 4.3 - 4.1,
        ("geroscience-8:age-acceleration", None): 64 - (6 + 0.88 * 70),
        ("geroscience-8:reprogramming-window", "clock_change"): 30 - 52,
    }
    for (question_id, field_id), value in expected.items():
        answer, tolerance = key(question_id, field_id)
        assert abs(answer - value) <= tolerance, (question_id, answer, value)


def test_schema_validators_cache_by_content_and_skip_invalid_schemas(tmp_path: Path):
    repo_a = tmp_path / "repo_a"
    repo_b = tmp_path / "repo_b"
    shutil.copytree(ROOT / "content/schemas", repo_a / "content/schemas")
    shutil.copytree(ROOT / "content/schemas", repo_b / "content/schemas")

    report_a = content_validator.Report()
    report_b = content_validator.Report()
    validators_a = content_validator.schema_validators(repo_a, report_a)
    validators_b = content_validator.schema_validators(repo_b, report_b)
    assert report_a.ok and report_b.ok
    assert validators_a is validators_b

    broken = repo_b / "content/schemas/course.schema.json"
    broken.write_text('{"$id": "urn:broken", "type": "not-a-valid-type"}', encoding="utf-8")

    report_broken_1 = content_validator.Report()
    report_broken_2 = content_validator.Report()
    content_validator.schema_validators(repo_b, report_broken_1)
    content_validator.schema_validators(repo_b, report_broken_2)
    assert any(err["code"] == "invalid-schema" for err in report_broken_1.errors)
    assert any(err["code"] == "invalid-schema" for err in report_broken_2.errors)
