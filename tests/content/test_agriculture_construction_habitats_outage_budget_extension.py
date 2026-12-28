"""Agriculture/habitat 0.6.1 outage-budget extension: synthetic CSV, calculator arithmetic and boundaries.

Every demand, delivery, unserved-energy and remaining-energy value below is recomputed
from the distributed CSV inputs and the documented calculator model, independently of
the lab prose. These are agent-run structural and arithmetic checks, not scientific,
engineering, reliability or owner review.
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
COURSE = ROOT / "content/courses/agriculture-construction-habitats"
CID = "agriculture-construction-habitats"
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
OBJECTIVES = {item["id"]: item for item in MANIFEST["lesson_objectives"]}
RESOURCE = "labs/habitat-outage-budget.csv"
LAB = COURSE / "labs/habitat-outage-budget.md"
MODULE = COURSE / "modules/06-closed-loop-habitat-balances.md"
CSV_SHA256 = "8bc3a0834d2859bc9ab4c627e5ea5314e23a8f6b9db13f9e90c4c112c9858e20"

# Independently declared inputs and outputs. Display strings follow the lab table.
ROWS = {
    "O01": {
        "load": 0.40, "hours": 6.0, "power": 0.25, "energy": 3.0,
        "demand": 2.4, "delivered": 1.5, "unserved": 0.9, "remaining": 1.5,
        "display": ("2.4", "1.5", "0.9", "1.5"),
    },
    "O02": {
        "load": 0.50, "hours": 8.0, "power": 0.60, "energy": 2.0,
        "demand": 4.0, "delivered": 2.0, "unserved": 2.0, "remaining": 0.0,
        "display": ("4.0", "2.0", "2.0", "0"),
    },
    "O03": {
        "load": 0.30, "hours": 4.0, "power": 0.75, "energy": 3.0,
        "demand": 1.2, "delivered": 1.2, "unserved": 0.0, "remaining": 1.8,
        "display": ("1.2", "1.2", "0", "1.8"),
    },
    "O04": {
        "load": 0.20, "hours": 5.0, "power": 0.20, "energy": 1.0,
        "demand": 1.0, "delivered": 1.0, "unserved": 0.0, "remaining": 0.0,
        "display": ("1.0", "1.0", "0", "0"),
    },
    "O05": {
        "load": 0.60, "hours": 0.0, "power": 0.10, "energy": 0.5,
        "demand": 0.0, "delivered": 0.0, "unserved": 0.0, "remaining": 0.5,
        "display": ("0", "0", "0", "0.5"),
    },
    "O06": {
        "load": 0.00, "hours": 6.0, "power": 0.25, "energy": 3.0,
        "demand": 0.0, "delivered": 0.0, "unserved": 0.0, "remaining": 3.0,
        "display": ("0", "0", "0", "3.0"),
    },
}


def load_csv():
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def budget(load, hours, power, energy):
    demand = load * hours
    deliverable_power = min(load, power)
    delivered = min(energy, deliverable_power * hours)
    return demand, delivered, demand - delivered, energy - delivered


def test_manifest_version_history_lesson_and_assessment():
    assert MANIFEST["version"] == "0.16.1"
    assert [entry["version"] for entry in MANIFEST["history"]] == [
        "0.1.0",
        "0.2.0",
        "0.3.0",
        "0.4.0",
        "0.4.1",
        "0.5.0",
        "0.6.0",
        "0.6.1",
        "0.7.0",
        "0.8.0",
        "0.9.0",
        "0.10.0",
        "0.11.0",
        "0.12.0",
        "0.13.0",
        "0.14.0",
        "0.15.0",
        "0.16.0",
        "0.16.1",
    ]
    assert "outage-budget" in MANIFEST["history"][2]["summary"]
    assert RESOURCE in MANIFEST["learner_resources"]
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-9"
    )
    assert lesson["reading"] == "labs/habitat-outage-budget.md"
    assert lesson["objectives"] == [
        f"{CID}-9-objective-1",
        f"{CID}-9-objective-2",
        f"{CID}-9-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert all(
        OBJECTIVES[oid]["course_outcome_ids"] == [f"{CID}-outcome-6"]
        for oid in lesson["objectives"]
    )
    assessment = next(
        item
        for item in MANIFEST["assessments"]
        if item["id"] == f"{CID}-9-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-6",
    }
    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 7)
    assert f"{CID}-9" in week["lesson_ids"]
    assert f"{CID}-9-practice" in week["assessment_ids"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "outage-budget lab" in syllabus


def test_csv_shape_and_every_row_recomputed():
    rows = load_csv()
    assert len(rows) == 6
    assert {row["record_id"] for row in rows} == set(ROWS)
    assert list(rows[0]) == [
        "record_id",
        "data_status",
        "scenario",
        "load_kw",
        "duration_h",
        "backup_power_kw",
        "stored_energy_kwh",
    ]
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    for row in rows:
        expected = ROWS[row["record_id"]]
        observed = budget(
            float(row["load_kw"]),
            float(row["duration_h"]),
            float(row["backup_power_kw"]),
            float(row["stored_energy_kwh"]),
        )
        assert observed == pytest.approx(
            (
                expected["demand"],
                expected["delivered"],
                expected["unserved"],
                expected["remaining"],
            ),
            abs=1e-9,
        ), row["record_id"]

    # O01 is power-limited while stored energy remains.
    o01 = ROWS["O01"]
    assert o01["power"] < o01["load"] and o01["unserved"] > 0 and o01["remaining"] > 0
    # O02 exhausts storage before the interval ends.
    o02 = ROWS["O02"]
    assert o02["remaining"] == 0 and o02["unserved"] > 0
    assert o02["energy"] / o02["load"] == 4 < o02["hours"]
    # O03 has more backup power than load and still leaves stored energy.
    o03 = ROWS["O03"]
    assert o03["power"] > o03["load"] and o03["unserved"] == 0 and o03["remaining"] > 0


def test_lab_self_check_table_and_honest_boundaries():
    markdown = LAB.read_text(encoding="utf-8")
    for record_id, expected in ROWS.items():
        demand, delivered, unserved, remaining = expected["display"]
        row = f"| {record_id} | {demand} | {delivered} | {unserved} | {remaining} |"
        assert row in markdown, row
    assert len(markdown.split()) >= 400
    assert "synthetic" in markdown.lower()
    assert "unreviewed" in markdown and "formative-only" in markdown
    assert "not a life-support design" in markdown
    assert "stored energy exhausted after 4 h" in markdown.lower()
    assert "not independent replicates" in markdown
    assert "electricity only" in markdown.lower()
    assert "no recharge" in markdown.lower()
    assert "reliability" in markdown.lower()
    assert "sustainability" in markdown.lower()
    assert "#/tools/habitat-outage" in markdown


def test_resource_is_served_byte_for_byte_and_links_resolve():
    payload = (COURSE / RESOURCE).read_bytes()
    assert sha256(payload).hexdigest() == CSV_SHA256
    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == payload

    lab = repository.lesson(CID, f"{CID}-9").markdown
    module = repository.lesson(CID, f"{CID}-6").markdown
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in lab
    assert "#/tools/habitat-outage" in lab
    assert f"#/course/{CID}/lesson/{CID}-9" in module
    assert "#/tools/habitat-outage" in module
    assert "constant load" in module.lower()
    assert "no recharge" in module.lower()
    assert "electricity only" in module.lower()
    assert "sustainability" in module.lower()

    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "version 0.16.1" in crosswalk
    assert "outage-budget lab" in crosswalk.lower()
    assert "reliability" in crosswalk.lower()


def test_source_map_keeps_existing_link_only_ids_and_original_declaration():
    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    module = next(
        item
        for item in mapping["modules"]
        if item["module_id"] == f"{CID}-module-6"
    )
    assert module["original_content"] is True
    assert module["relationship"] == "original-instruction-with-link-only-references-and-comparators"
    assert module["source_ids"] == [
        "mit-ocw-1-040-spring-2004",
        "nasa-eclss",
        "owner-habitat-resource-sandbox",
    ]
    assert any("outage-budget" in text for text in module["modifications"])


def test_new_objectives_have_questions_cards_and_assessment_links():
    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-9"
    )
    for oid in lesson["objectives"]:
        assert any(oid in item["objective_ids"] for item in BANK.values()), oid
        assert any(oid in card["objective_ids"] for card in CARDS), oid
    for question_id in lesson["question_ids"]:
        assert question_id in BANK
        assert BANK[question_id]["provenance"]["kind"] == "original"
        assert "synthetic" in BANK[question_id]["provenance"]["modifications"][0]
    for card_id in lesson["card_ids"]:
        card = next(item for item in CARDS if item["id"] == card_id)
        assert card["lesson_id"] == f"{CID}-9"
        assert card["license"] == "CC-BY-4.0"


def test_grader_accepts_recomputed_numeric_answers_and_rejects_perturbations():
    numeric = {
        f"{CID}-9:o01-unserved-energy": (0.40, 6, 0.25, 3.0, 2),
        f"{CID}-9:o02-unserved-energy": (0.50, 8, 0.60, 2.0, 2),
        f"{CID}-9:o03-remaining-storage": (0.30, 4, 0.75, 3.0, 3),
    }
    for question_id, (load, hours, power, energy, output_index) in numeric.items():
        item = BANK[question_id]
        expected = budget(load, hours, power, energy)[output_index]
        assert item["solution_spec"]["answer"] == pytest.approx(expected, abs=1e-9)
        assert item["prompt"].endswith("Enter the number only.")
        assert grade(item, AttemptRequest(response=str(expected))).correct
        assert not grade(item, AttemptRequest(response=str(expected + 0.1))).correct

    for item in BANK.values():
        if item["id"].startswith(f"{CID}-9:") and item["type"] == "single_choice":
            accepted = [
                index
                for index in range(len(item["options"]))
                if grade(item, AttemptRequest(response=str(index))).correct
            ]
            assert accepted == [item["solution_spec"]["answer"]], item["id"]
        elif item["id"].startswith(f"{CID}-9:") and item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(
                index for index in range(len(item["options"])) if index not in key
            )
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
            assert grade(item, AttemptRequest(response=[wrong])).score == 0
