"""Agriculture/habitat 0.7.0 farm dispatch and recovery extension: synthetic CSV replay and boundaries.

Every delivered, unserved, closing, spill, shortfall and overflow value below is recomputed
from the distributed CSV inputs and the documented interval model, independently of the
lesson prose. These are agent-run structural and arithmetic checks, not agricultural,
machinery, efficiency, reliability or owner review.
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
RESOURCE = "labs/farm-dispatch-recovery.csv"
MODULE = COURSE / "modules/09-farm-dispatch-and-recovery-accounting.md"
CSV_SHA256 = "8e6c84239471431f1bbe546919bf672d4e7019fbd05f9ce642ea93d23b756db7"

# Independently declared inputs and outputs. Display strings follow the module self-check table.
ROWS = {
    "F01": {
        "energy": (2.0, 6.0, 0.5, 5.0, 8.0),
        "water": (12.0, 4.0, 6.0, 18.0, 12.0),
        "outputs": (5.0, 0.0, 3.5, 0.0, 18.0, 0.0, 4.0, 0.0),
        "display": ("5.0", "0", "3.5", "0", "18", "0", "4", "0"),
    },
    "F02": {
        "energy": (3.5, 0.0, 2.0, 6.0, 8.0),
        "water": (4.0, 2.0, 1.0, 9.0, 12.0),
        "outputs": (5.5, 0.5, 0.0, 0.0, 7.0, 2.0, 0.0, 0.0),
        "display": ("5.5", "0.5", "0", "0", "7", "2", "0", "0"),
    },
    "F03": {
        "energy": (6.0, 5.0, 0.0, 1.0, 8.0),
        "water": (0.0, 5.0, 2.0, 3.0, 12.0),
        "outputs": (1.0, 0.0, 8.0, 2.0, 3.0, 0.0, 4.0, 0.0),
        "display": ("1.0", "0", "8.0", "2.0", "3", "0", "4", "0"),
    },
    "F04": {
        "energy": (8.0, 0.0, 1.0, 9.5, 8.0),
        "water": (4.0, 1.0, 8.0, 4.0, 12.0),
        "outputs": (9.0, 0.5, 0.0, 0.0, 4.0, 0.0, 9.0, 0.0),
        "display": ("9.0", "0.5", "0", "0", "4", "0", "9", "0"),
    },
    "F05": {
        "energy": (0.0, 0.0, 0.0, 1.0, 8.0),
        "water": (9.0, 0.0, 6.0, 6.0, 12.0),
        "outputs": (0.0, 1.0, 0.0, 0.0, 6.0, 0.0, 9.0, 0.0),
        "display": ("0", "1.0", "0", "0", "6", "0", "9", "0"),
    },
    "F06": {
        "energy": (4.0, 3.0, 1.5, 4.0, 8.0),
        "water": (11.0, 4.0, 1.0, 2.0, 12.0),
        "outputs": (4.0, 0.0, 4.5, 0.0, 2.0, 0.0, 12.0, 2.0),
        "display": ("4.0", "0", "4.5", "0", "2", "0", "12", "2.0"),
    },
}

CSV_COLUMNS = [
    "interval_id",
    "scenario",
    "opening_energy_kwh",
    "charge_kwh",
    "recovered_energy_kwh",
    "dispatch_request_kwh",
    "energy_capacity_kwh",
    "opening_water_l",
    "local_supply_l",
    "recovered_water_l",
    "water_request_l",
    "water_capacity_l",
    "data_status",
]


def load_csv():
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def dispatch(opening, charge, recovered, request, capacity):
    available = opening + charge + recovered
    delivered = min(available, request)
    return delivered, request - delivered, min(capacity, available - delivered), max(0.0, available - delivered - capacity)


def water(opening, supply, recovered, request, capacity):
    available = opening + supply + recovered
    delivered = min(available, request)
    return delivered, request - delivered, min(capacity, available - delivered), max(0.0, available - delivered - capacity)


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
    history_by_version = {entry["version"]: entry for entry in MANIFEST["history"]}
    assert "farm dispatch" in history_by_version["0.7.0"]["summary"].lower()
    assert RESOURCE in MANIFEST["learner_resources"]
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-14"
    )
    assert lesson["reading"] == "modules/09-farm-dispatch-and-recovery-accounting.md"
    assert lesson["objectives"] == [
        f"{CID}-14-objective-1",
        f"{CID}-14-objective-2",
        f"{CID}-14-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-14-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-6"]
    assert OBJECTIVES[f"{CID}-14-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-3"]
    assert OBJECTIVES[f"{CID}-14-objective-3"]["course_outcome_ids"] == [
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    ]
    assessment = next(
        item
        for item in MANIFEST["assessments"]
        if item["id"] == f"{CID}-14-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-3",
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    }
    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 10)
    assert f"{CID}-14" in week["lesson_ids"]
    assert f"{CID}-14-practice" in week["assessment_ids"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "farm dispatch and recovery accounting" in syllabus.lower()


def test_csv_shape_and_every_interval_recomputed():
    rows = load_csv()
    assert len(rows) == 6
    assert {row["interval_id"] for row in rows} == set(ROWS)
    assert list(rows[0]) == CSV_COLUMNS
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    for row in rows:
        expected = ROWS[row["interval_id"]]
        energy_inputs = tuple(float(row[key]) for key in (
            "opening_energy_kwh", "charge_kwh", "recovered_energy_kwh",
            "dispatch_request_kwh", "energy_capacity_kwh",
        ))
        water_inputs = tuple(float(row[key]) for key in (
            "opening_water_l", "local_supply_l", "recovered_water_l",
            "water_request_l", "water_capacity_l",
        ))
        assert energy_inputs == pytest.approx(expected["energy"], abs=1e-9)
        assert water_inputs == pytest.approx(expected["water"], abs=1e-9)
        observed = dispatch(*energy_inputs) + water(*water_inputs)
        assert observed == pytest.approx(expected["outputs"], abs=1e-9), row["interval_id"]

    # F03 spills only because the declared capacity bounds the closing store.
    f03 = ROWS["F03"]["energy"]
    assert f03[0] + f03[1] + f03[2] - f03[3] > f03[4] and ROWS["F03"]["outputs"][3] > 0
    # F05 dispatches from an empty store and serves nothing.
    f05 = ROWS["F05"]["energy"]
    assert f05[0] == 0 and f05[1] == 0 and f05[2] == 0 and ROWS["F05"]["outputs"][1] > 0
    # F06 recovers water until the declared capacity overflows.
    f06 = ROWS["F06"]["water"]
    assert f06[0] + f06[1] + f06[2] - f06[3] > f06[4] and ROWS["F06"]["outputs"][7] > 0
    # F02 records a water shortfall although recovered water is present.
    f02 = ROWS["F02"]["water"]
    assert ROWS["F02"]["outputs"][5] > 0 and f02[2] > 0


def test_module_self_check_table_and_honest_boundaries():
    markdown = MODULE.read_text(encoding="utf-8")
    for row in load_csv():
        input_row = "| " + " | ".join(
            [row["interval_id"], row["scenario"]]
            + [row[column] for column in CSV_COLUMNS[2:-1]]
        ) + " |"
        assert input_row in markdown, input_row
    for interval, expected in ROWS.items():
        check_row = f"| {interval} | {' | '.join(expected['display'])} |"
        assert check_row in markdown, check_row
    assert len(markdown.split()) >= 400
    assert "synthetic" in markdown.lower()
    assert "unreviewed" in markdown and "formative-only" in markdown
    assert "not independent replicates" in markdown
    assert "not new generation" in markdown.lower()
    assert "never counted twice" in markdown.lower()
    assert "no losses" in markdown.lower()
    assert "spills" in markdown.lower() and "overflows" in markdown.lower()
    assert "reliability" in markdown.lower()
    assert "sustainability" in markdown.lower()
    assert "#/tools/storage-vs-generation-dispatch" in markdown
    assert "#/tools/water-storage-interval" in markdown


def test_resource_is_served_byte_for_byte_and_links_resolve():
    payload = (COURSE / RESOURCE).read_bytes()
    assert sha256(payload).hexdigest() == CSV_SHA256
    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == payload

    lesson = repository.lesson(CID, f"{CID}-14").markdown
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in lesson
    assert "#/tools/storage-vs-generation-dispatch" in lesson
    assert "#/tools/water-storage-interval" in lesson
    assert f"#/course/{CID}/lesson/{CID}-13" in lesson

    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "version 0.16.1" in crosswalk
    assert "Farm dispatch and recovery accounting" in crosswalk
    assert "Real machinery duty cycles" in crosswalk


def test_source_map_and_registry_module_8_link_only():
    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 16
    entry = next(item for item in mapping["modules"] if item["module_id"] == f"{CID}-module-8")
    assert entry["original_content"] is True
    assert entry["relationship"] == "original-instruction-with-link-only-references-and-comparators"
    assert entry["source_ids"] == [
        "owner-rural-florida-agriculture",
        "owner-open-construction-equipment",
        "mit-ocw-1-74-fall-2020",
    ]
    assert any("no source prose" in text for text in entry["modifications"])

    registry = {
        item["id"]: item
        for item in json.loads(
            (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
        )["sources"]
    }
    for source_id in entry["source_ids"]:
        source = registry[source_id]
        assert source["reuse_mode"] == "link-only-reference"
        assert source["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert source["imported_assets"] == []
        assert f"{CID}-module-8" in source["mapped_modules"]


def test_new_objectives_have_questions_cards_and_assessment_links():
    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-14"
    )
    for oid in lesson["objectives"]:
        assert any(oid in item["objective_ids"] for item in BANK.values()), oid
        assert any(oid in card["objective_ids"] for card in CARDS), oid
    for question_id in lesson["question_ids"]:
        assert question_id in BANK
        assert BANK[question_id]["provenance"]["kind"] == "original"
        assert "synthetic" in BANK[question_id]["provenance"]["modifications"][0]
        assert "no external problem, code or dataset imported" in BANK[question_id]["provenance"]["modifications"][0]
    for card_id in lesson["card_ids"]:
        card = next(item for item in CARDS if item["id"] == card_id)
        assert card["lesson_id"] == f"{CID}-14"
        assert card["license"] == "CC-BY-4.0"


def test_grader_accepts_recomputed_numeric_answers_and_rejects_perturbations():
    numeric = {
        f"{CID}-14:dispatch-delivered": ("F02", 0),
        f"{CID}-14:dispatch-spill": ("F03", 3),
        f"{CID}-14:water-shortfall": ("F02", 5),
        f"{CID}-14:water-closing": ("F04", 6),
    }
    for question_id, (interval, output_index) in numeric.items():
        item = BANK[question_id]
        energy_inputs = ROWS[interval]["energy"]
        water_inputs = ROWS[interval]["water"]
        expected = (dispatch(*energy_inputs) + water(*water_inputs))[output_index]
        assert item["solution_spec"]["answer"] == pytest.approx(expected, abs=1e-9)
        assert item["prompt"].endswith("Enter the number only.")
        assert grade(item, AttemptRequest(response=str(expected))).correct
        assert not grade(item, AttemptRequest(response=str(expected + 0.1))).correct

    for item in BANK.values():
        if item["id"].startswith(f"{CID}-14:") and item["type"] == "single_choice":
            accepted = [
                index
                for index in range(len(item["options"]))
                if grade(item, AttemptRequest(response=str(index))).correct
            ]
            assert accepted == [item["solution_spec"]["answer"]], item["id"]
        elif item["id"].startswith(f"{CID}-14:") and item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(
                index for index in range(len(item["options"])) if index not in key
            )
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
            assert grade(item, AttemptRequest(response=[wrong])).score == 0
