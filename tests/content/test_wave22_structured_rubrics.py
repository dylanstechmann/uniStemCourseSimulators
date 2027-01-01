"""Wave 22D closes the last 11 unpinned courses that had no structured analytic-rubric items.

Each entry names the course, the lesson the item is wired into, and the item itself. The checks
prove the item exists, grades full/partial/zero/malformed as a structured rubric, and that every
objective, lesson and practice-assessment reference resolves back to the package manifest.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from tests.content._symbolic_graph_helpers import assert_structured_rubric_items

ROOT = Path(__file__).resolve().parents[2]
COURSES = ROOT / "content/courses"

WAVE22_ITEMS = {
    "instrumentation-and-sensors": (
        "instrumentation-and-sensors-13",
        "instrumentation-and-sensors-13:bridge-rtd-noise-adc-trace-audit-structured",
    ),
    "lab-biosafety": (
        "lab-biosafety-4",
        "lab-biosafety-4:decontamination-log-reduction-audit-structured",
    ),
    "lab-measurement": (
        "lab-measurement-6",
        "lab-measurement-6:spectrophotometry-standard-curve-audit-structured",
    ),
    "materials-engineering-fabrication": (
        "materials-engineering-fabrication-7",
        "materials-engineering-fabrication-7:fabrication-evidence-acceptance-audit-structured",
    ),
    "mechanical-design": (
        "mechanical-design-13",
        "mechanical-design-13:fatigue-preload-bearing-audit-structured",
    ),
    "microbiology": (
        "microbiology-13",
        "microbiology-13:chemostat-thermal-phage-audit-structured",
    ),
    "numerical-methods": (
        "numerical-methods-13",
        "numerical-methods-13:convergence-stability-conditioning-audit-structured",
    ),
    "precalculus": (
        "precalculus-13",
        "precalculus-13:envelope-period-signal-audit-structured",
    ),
    "statics": (
        "statics-13",
        "statics-13:capstan-truss-beam-audit-structured",
    ),
    "structural-design-site-systems": (
        "structural-design-site-systems-13",
        "structural-design-site-systems-13:bearing-dissipation-drainage-audit-structured",
    ),
    "tissue-engineered-drug-discovery": (
        "tissue-engineered-drug-discovery-13",
        "tissue-engineered-drug-discovery-13:sorption-teer-zprime-audit-structured",
    ),
}

# The catalogue-wide arithmetic audit patch-pinned 0.3.1 minors; a new item class takes the next minor.
EXPECTED_VERSIONS = {
    "instrumentation-and-sensors": "0.4.0",
    "lab-biosafety": "0.5.0",
    "lab-measurement": "0.4.0",
    "materials-engineering-fabrication": "0.6.0",
    "mechanical-design": "0.4.0",
    "microbiology": "0.4.0",
    "numerical-methods": "0.4.0",
    "precalculus": "0.4.0",
    "statics": "0.4.0",
    "structural-design-site-systems": "0.4.0",
    "tissue-engineered-drug-discovery": "0.4.0",
}


def package(course_id: str) -> tuple[dict, list[dict], dict[str, dict]]:
    base = COURSES / course_id
    manifest = json.loads((base / "course.json").read_text(encoding="utf-8"))
    reference = manifest.get("practice_question_bank", "question-banks/practice.json")
    bank = json.loads((base / reference).read_text(encoding="utf-8"))
    return manifest, bank["questions"], {question["id"]: question for question in bank["questions"]}


def lessons(manifest: dict) -> list[dict]:
    return [lesson for module in manifest["modules"] for lesson in module["lessons"]]


@pytest.mark.parametrize("course_id", sorted(WAVE22_ITEMS))
def test_course_has_a_structured_item_and_the_new_item_is_present(course_id: str):
    _lesson_id, qid = WAVE22_ITEMS[course_id]
    manifest, questions, by_id = package(course_id)
    structured = [question["id"] for question in questions if question["type"] == "structured"]
    assert structured, course_id
    assert qid in structured
    assert manifest["version"] == EXPECTED_VERSIONS[course_id]
    assert manifest["history"][-1]["version"] == manifest["version"]
    assert any("Wave 22D" in entry["summary"] for entry in manifest["history"])


@pytest.mark.parametrize("course_id", sorted(WAVE22_ITEMS))
def test_new_structured_item_grades_as_a_rubric(course_id: str):
    lesson_id, qid = WAVE22_ITEMS[course_id]
    _manifest, _questions, by_id = package(course_id)
    assert_structured_rubric_items(by_id, [qid])
    item = by_id[qid]
    assert item["visibility"] == "public-practice-authoring"
    assert item["provenance"]["kind"] == "original"
    assert any("Wave 22D" in note for note in item["provenance"]["modifications"])
    assert item["feedback"]["lesson_ids"] == [lesson_id]
    assert len(item["response_fields"]) >= 3
    assert item["points"] == sum(field["points"] for field in item["response_fields"])


@pytest.mark.parametrize("course_id", sorted(WAVE22_ITEMS))
def test_new_structured_item_is_wired_to_its_lesson_and_practice(course_id: str):
    lesson_id, qid = WAVE22_ITEMS[course_id]
    manifest, questions, by_id = package(course_id)
    objective_ids = {objective["id"] for objective in manifest["lesson_objectives"]}

    wired = [lesson for lesson in lessons(manifest) if qid in lesson["question_ids"]]
    assert [lesson["id"] for lesson in wired] == [lesson_id], course_id
    lesson = wired[0]
    assert set(by_id[qid]["objective_ids"]) <= set(lesson["objectives"])
    assert all(objective in objective_ids for objective in by_id[qid]["objective_ids"])

    points = {question["id"]: question["points"] for question in questions}
    assessments = [a for a in manifest["assessments"] if qid in a["question_ids"]]
    assert assessments, course_id
    for assessment in assessments:
        assert assessment["type"] in {"practice", "lab", "data-analysis"}, course_id
        assert assessment["points"] == sum(points[question_id] for question_id in assessment["question_ids"])

    weeks = manifest["duration"]["weeks"]
    assert lesson_id in {week_id for week in weeks for week_id in week["lesson_ids"]}
    scheduled = {aid for week in weeks for aid in week["assessment_ids"]}
    assert any(assessment["id"] in scheduled for assessment in assessments)


def test_wave22_item_ids_are_unique_and_course_scoped():
    qids = [qid for _lesson, qid in WAVE22_ITEMS.values()]
    assert len(qids) == len(set(qids)) == 11
    for course_id, (lesson_id, qid) in WAVE22_ITEMS.items():
        assert qid.startswith(f"{lesson_id}:")
        assert lesson_id.startswith(f"{course_id}-")
        # The item must live in the lesson's own question bank, never in a sibling lesson's.
        _manifest, _questions, by_id = package(course_id)
        assert by_id[qid]["feedback"]["lesson_ids"] == [lesson_id]


def test_content_repository_resolves_the_new_items():
    sys.path.insert(0, str(ROOT / "backend"))
    from courselab.content import ContentRepository

    repository = ContentRepository(ROOT / "content")
    for course_id, (lesson_id, qid) in WAVE22_ITEMS.items():
        _module, lesson = repository.lesson_record(course_id, lesson_id)
        assert qid in lesson["question_ids"]
        assert repository.question(course_id, qid)["type"] == "structured"
