"""Robotics 0.8.1 humanoid operations and shared-workspace audit: independent schedule arithmetic and boundaries.

Every conflict, overlap, idle minute, utilization value and release gate below is
recomputed from the distributed synthetic CSV, independently of the lesson and lab
prose. These are agent-run structural and arithmetic checks, not human factors,
robotics, safety or owner review.
"""
from __future__ import annotations

import csv
import json
from hashlib import sha256
from pathlib import Path

import pytest

from courselab.content import ContentRepository
from courselab.grading import grade
from courselab.schemas import AttemptRequest

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/robotics"
CID = "robotics"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    item["id"]: item
    for item in json.loads(
        (COURSE / "question-banks/practice.json").read_text(encoding="utf-8")
    )["questions"]
}
CARDS = json.loads(
    (COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8")
)["cards"]
REGISTRY = {
    item["id"]: item
    for item in json.loads(
        (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
    )["sources"]
}
OBJECTIVES = {item["id"]: item for item in MANIFEST["lesson_objectives"]}
RESOURCE = "labs/humanoid-workspace.csv"
LAB = COURSE / "labs/humanoid-workspace.md"
MODULE = COURSE / "modules/22-humanoid-robot-operations-and-shared-workspace-safety.md"
CSV_SHA256 = "e0349973267b5f41c481525ddca15c889ddc170ff7e5e64e5733ea72c0a7a5af"


def load_csv():
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def intervals(rows):
    return [
        (
            row["task_id"],
            int(row["start_min"]),
            int(row["start_min"]) + int(row["duration_min"]),
            row["zone"],
            row["operator_class"],
            row["clearance_check"],
            row["estop_check"],
            row["evidence_status"],
        )
        for row in rows
    ]


def audit(rows):
    tasks = intervals(rows)
    conflicts = []
    for index, first in enumerate(tasks):
        for second in tasks[index + 1 :]:
            if first[3] != second[3]:
                continue
            overlap = min(first[2], second[2]) - max(first[1], second[1])
            if overlap > 0:
                conflicts.append((first[0], second[0], overlap))
    occupied = set()
    for task in tasks:
        occupied.update(range(task[1], task[2]))
    idle = 480 - len(occupied)
    robot_minutes = sum(task[2] - task[1] for task in tasks if task[4] == "humanoid-concept")
    fully_gated = [
        task[0]
        for task in tasks
        if task[5] == "PASS" and task[6] == "PASS" and task[7] == "complete"
    ]
    blocked = [
        task[0]
        for task in tasks
        if not (task[5] == "PASS" and task[6] == "PASS" and task[7] == "complete")
    ]
    return conflicts, idle, robot_minutes, fully_gated, blocked


def test_manifest_version_history_lessons_and_assessments():
    assert MANIFEST["version"] == "0.9.1"
    assert MANIFEST["history"][-1]["version"] == "0.9.1"
    assert any(
        entry["version"] == "0.8.1" and "humanoid" in entry["summary"].lower()
        for entry in MANIFEST["history"]
    )
    assert RESOURCE in MANIFEST["learner_resources"]
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    for lesson_id, reading in (
        (f"{CID}-22", "modules/22-humanoid-robot-operations-and-shared-workspace-safety.md"),
        (f"{CID}-lab-02", "labs/humanoid-workspace.md"),
    ):
        lesson = next(
            item
            for module in MANIFEST["modules"]
            for item in module["lessons"]
            if item["id"] == lesson_id
        )
        assert lesson["reading"] == reading
        assert len(lesson["objectives"]) == 3
        assert len(lesson["question_ids"]) == 6
        assert len(lesson["card_ids"]) == 3
        assert all(OBJECTIVES[oid]["course_outcome_ids"] == [f"{CID}-outcome-5"] for oid in lesson["objectives"])
        assessment = next(item for item in MANIFEST["assessments"] if item["id"] == f"{lesson_id}-practice")
        assert assessment["mode"] == "practice" and assessment["points"] == 7
        assert set(assessment["question_ids"]) == set(lesson["question_ids"])
        assert f"{CID}-outcome-5" in assessment["objective_ids"]

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 15)
    assert set(week["lesson_ids"]) == {f"{CID}-22", f"{CID}-lab-02"}
    assert set(week["assessment_ids"]) == {f"{CID}-22-practice", f"{CID}-lab-02-practice"}
    assert MANIFEST["duration"]["instructional_weeks"] == 15

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.9.1." in syllabus
    assert "25 lesson/activity routes, 148 public practice items, 87 retrieval cards" in syllabus
    assert "humanoid" in syllabus.lower()


def test_assessment_points_match_question_bank_item_sums():
    assessments = [a for a in MANIFEST["assessments"] if a.get("question_ids")]
    assert assessments
    for assessment in assessments:
        assert assessment["points"] == sum(
            BANK[qid]["points"] for qid in assessment["question_ids"]
        ), assessment["id"]


def test_csv_shape_and_independent_schedule_audit():
    rows = load_csv()
    assert len(rows) == 8
    assert list(rows[0]) == [
        "task_id", "start_min", "duration_min", "zone", "operator_class",
        "task_type", "clearance_check", "estop_check", "evidence_status", "data_status",
    ]
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    assert {row["task_id"] for row in rows} == {f"T{number:02d}" for number in range(1, 9)}
    assert {row["operator_class"] for row in rows} == {"human", "humanoid-concept"}

    conflicts, idle, robot_minutes, fully_gated, blocked = audit(rows)
    assert conflicts == [
        ("T01", "T02", 15),
        ("T03", "T04", 15),
        ("T05", "T06", 15),
        ("T07", "T08", 15),
    ]
    assert len(conflicts) == 4
    assert sum(overlap for _, _, overlap in conflicts) == 60
    assert idle == 60
    assert robot_minutes == 240
    assert pytest.approx(robot_minutes / 480 * 100) == 50
    assert fully_gated == ["T01", "T03", "T06", "T07", "T08"]
    assert blocked == ["T02", "T04", "T05"]
    assert len(fully_gated) == 5 and len(blocked) == 3


def test_lab_and_module_show_the_recomputed_values_and_boundaries():
    lab = LAB.read_text(encoding="utf-8")
    module = MODULE.read_text(encoding="utf-8")
    for text in ("four conflict pairs", "60 minutes", "60 idle minutes", "50%", "T02", "T04", "T05"):
        assert text in lab or text in module, text
    assert "four conflict pairs" in lab
    assert "60 minutes" in lab
    assert "Idle minutes" in lab and "60" in lab
    assert "50%" in lab
    assert "Five rows are fully gated" in lab
    assert "T02 is blocked by incomplete evidence" in lab
    assert "T05 by a failed e-stop check and incomplete evidence" in lab
    assert "starts at 105 does not overlap" in module
    assert "T05 has a failed e-stop check and incomplete evidence" in module
    assert "RI-001 through RI-022; work packages BW-001 through BW-022" in module
    assert "synthetic" in lab.lower() and "unreviewed" in lab.lower()
    assert "not safety certification" in lab.lower()
    assert "not construction authorization" in lab.lower()
    assert "simulation-only autonomy" in lab.lower()
    assert "not independent" in lab.lower()
    assert "humanoid" in module.lower() and "wheeled" in module.lower() and "tracked" in module.lower()
    assert "balance" in module.lower() and "e-stop" in module.lower()
    assert "BG-001 through BG-015" in module
    assert "22 rows" in module
    assert "no hardware" in module.lower()
    assert "manufacturing release" in module.lower()
    assert len(module.split()) >= 700 and len(lab.split()) >= 700


def test_resource_is_served_byte_for_byte_and_links_resolve():
    payload = (COURSE / RESOURCE).read_bytes()
    assert sha256(payload).hexdigest() == CSV_SHA256
    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == payload
    lab = repository.lesson(CID, f"{CID}-lab-02").markdown
    module = repository.lesson(CID, f"{CID}-22").markdown
    assert "humanoid" in module.lower()
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in lab
    assert f"#/course/{CID}/lesson/{CID}-lab-02" not in lab
    raw_lab = LAB.read_text(encoding="utf-8")
    raw_module = MODULE.read_text(encoding="utf-8")
    assert "../modules/22-humanoid-robot-operations-and-shared-workspace-safety.md" in raw_lab
    assert "../labs/humanoid-workspace.md" in raw_module
    assert "#/course/programming/lesson/programming-8" in lab
    assert "#/course/statistics/lesson/statistics-9" in lab
    for relative in (
        "../../programming/modules/08-contracts-parsing-and-pure-functions.md",
        "../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md",
    ):
        assert (LAB.parent / relative).resolve().is_file(), relative


def test_scope_crosswalk_records_present_concepts_and_absent_evidence():
    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "Version: 0.9.1" in crosswalk or "version 0.9.1" in crosswalk
    assert "Present as concepts" in crosswalk
    assert "inspection carry" in crosswalk.lower()
    assert "tool handoff" in crosswalk.lower()
    assert "valve operation" in crosswalk.lower()
    assert "Real humanoid hardware" in crosswalk
    assert "balance" in crosswalk.lower() and "contact" in crosswalk.lower()
    assert "safety certification" in crosswalk.lower()
    assert "construction authorization" in crosswalk.lower()
    assert "BG-001 through BG-015" in crosswalk
    assert "RI-001 through RI-022; work packages BW-001 through BW-022" in crosswalk
    assert "four same-zone overlap pairs" not in BANK["robotics-22:conflict-pairs"]["prompt"]
    assert "five rows have" not in BANK["robotics-lab-02:fully-gated-rows"]["prompt"]


def test_registry_and_source_map_are_link_only_and_owner_mapped():
    expected = {
        "owner-open-construction-equipment",
        "owner-habitat-resource-sandbox",
        "owner-machine-cad-agent",
    }
    for sid in expected:
        source = REGISTRY[sid]
        assert source["reuse_mode"] == "link-only-reference"
        assert source["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert CID in source["mapped_courses"]
        assert source["imported_assets"] == []
        assert {"robotics-module-22", "robotics-module-lab-02"} <= set(source["mapped_modules"])
    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 25
    for module_id in ("robotics-module-22", "robotics-module-lab-02"):
        entry = next(item for item in mapping["modules"] if item["module_id"] == module_id)
        assert entry["original_content"] is True
        assert set(entry["source_ids"]) == expected
        assert any("no code, CAD" in text for text in entry["modifications"])


def test_objectives_cards_and_grader_keys_are_consistent():
    lesson_ids = {f"{CID}-22", f"{CID}-lab-02"}
    for lesson_id in lesson_ids:
        lesson = next(
            item
            for module in MANIFEST["modules"]
            for item in module["lessons"]
            if item["id"] == lesson_id
        )
        for oid in lesson["objectives"]:
            assert any(oid in item["objective_ids"] for item in BANK.values()), oid
            assert any(oid in card["objective_ids"] for card in CARDS), oid
        for question_id in lesson["question_ids"]:
            item = BANK[question_id]
            assert item["provenance"]["kind"] == "original"
            assert "synthetic" in item["provenance"]["modifications"][0]
            assert "no external problem, code or dataset imported" in item["provenance"]["modifications"][0]
            if item["type"] == "numeric":
                assert item["prompt"].endswith("Enter the number only.")
                assert grade(item, AttemptRequest(response=str(item["solution_spec"]["answer"]))).correct
                assert not grade(item, AttemptRequest(response=str(item["solution_spec"]["answer"] + 1))).correct
            elif item["type"] == "single_choice":
                accepted = [
                    index
                    for index in range(len(item["options"]))
                    if grade(item, AttemptRequest(response=str(index))).correct
                ]
                assert accepted == [item["solution_spec"]["answer"]], question_id
            elif item["type"] == "multiple_select":
                key = item["solution_spec"]["answer"]
                wrong = next(index for index in range(len(item["options"])) if index not in key)
                assert item["points"] == 2
                assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
                assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
                assert grade(item, AttemptRequest(response=[wrong])).score == 0
        for card_id in lesson["card_ids"]:
            card = next(item for item in CARDS if item["id"] == card_id)
            assert card["lesson_id"] == lesson_id
            assert card["license"] == "CC-BY-4.0"
