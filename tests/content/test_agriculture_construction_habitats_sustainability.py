"""Agriculture/habitat 0.6.1 sustainability replay: coupled reserves, floors and honest boundaries.

Every served, unserved, storage, reserve and floor value below is recomputed from the
distributed CSV and the documented model, independently of the lesson and lab prose.
These are agent-run structural and arithmetic checks, not sustainability, engineering,
life-support or owner review.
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
REGISTRY = {
    item["id"]: item
    for item in json.loads(
        (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
    )["sources"]
}
OBJECTIVES = {item["id"]: item for item in MANIFEST["lesson_objectives"]}
RESOURCE = "labs/sustainability-replay.csv"
LAB = COURSE / "labs/sustainability-replay.md"
MODULE = COURSE / "modules/07-closed-loop-sustainability-and-resource-reserves.md"
CSV_SHA256 = "01271bb09c08b8beb99b8e8d2cde0d7f178f28d741cdcaec19f3405b2f0b9be3"

COEFFICIENTS = {"water": 0.10, "food": 1.00, "spares": 1.00}
PRIORITY = ("water", "food", "spares")
INITIAL = {
    "S01": {"energy": 12.0, "water": 60.0, "food": 20.0, "spares": 8.0},
    "S02": {"energy": 6.0, "water": 50.0, "food": 15.0, "spares": 6.0},
    "S03": {"energy": 8.0, "water": 40.0, "food": 10.0, "spares": 4.0},
}
FLOORS = {
    "S01": {"energy": 4.0, "water": 20.0, "food": 8.0, "spares": 3.0},
    "S02": {"energy": 3.0, "water": 15.0, "food": 6.0, "spares": 2.0},
    "S03": {"energy": 2.0, "water": 12.0, "food": 4.0, "spares": 1.0},
}
EXPECTED = {
    ("S01", 1): {"served": {"water": 15.0, "food": 4.0, "spares": 2.0}, "unserved": {"water": 0.0, "food": 0.0, "spares": 0.0}, "energy": 14.5, "water": 65.0, "food": 21.0, "spares": 8.0, "floors": []},
    ("S01", 2): {"served": {"water": 25.0, "food": 6.0, "spares": 2.0}, "unserved": {"water": 0.0, "food": 0.0, "spares": 0.0}, "energy": 12.0, "water": 50.0, "food": 18.0, "spares": 7.0, "floors": []},
    ("S01", 3): {"served": {"water": 20.0, "food": 5.0, "spares": 2.0}, "unserved": {"water": 0.0, "food": 0.0, "spares": 0.0}, "energy": 9.0, "water": 35.0, "food": 15.0, "spares": 6.0, "floors": []},
    ("S02", 1): {"served": {"water": 20.0, "food": 5.0, "spares": 2.0}, "unserved": {"water": 0.0, "food": 0.0, "spares": 0.0}, "energy": 1.0, "water": 38.0, "food": 12.0, "spares": 5.0, "floors": ["energy"]},
    ("S02", 2): {"served": {"water": 20.0, "food": 2.0, "spares": 0.0}, "unserved": {"water": 0.0, "food": 2.0, "spares": 2.0}, "energy": 0.0, "water": 23.0, "food": 12.0, "spares": 6.0, "floors": ["energy"]},
    ("S02", 3): {"served": {"water": 20.0, "food": 3.0, "spares": 0.0}, "unserved": {"water": 0.0, "food": 0.0, "spares": 1.0}, "energy": 0.0, "water": 9.0, "food": 12.0, "spares": 8.0, "floors": ["energy", "water"]},
    ("S03", 1): {"served": {"water": 15.0, "food": 3.0, "spares": 2.0}, "unserved": {"water": 0.0, "food": 0.0, "spares": 0.0}, "energy": 7.5, "water": 35.0, "food": 10.0, "spares": 3.0, "floors": []},
    ("S03", 2): {"served": {"water": 15.0, "food": 2.0, "spares": 2.0}, "unserved": {"water": 0.0, "food": 0.0, "spares": 0.0}, "energy": 7.0, "water": 28.0, "food": 10.0, "spares": 2.0, "floors": []},
    ("S03", 3): {"served": {"water": 15.0, "food": 3.0, "spares": 2.0}, "unserved": {"water": 0.0, "food": 0.0, "spares": 0.0}, "energy": 5.5, "water": 19.0, "food": 9.0, "spares": 1.0, "floors": []},
}


def load_csv():
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def replay(rows):
    reserves = {scenario: dict(values) for scenario, values in INITIAL.items()}
    results = {}
    for row in rows:
        scenario = row["scenario"]
        interval = int(row["interval"])
        state = reserves[scenario]
        available = state["energy"] + float(row["generation_kwh"])
        served = {}
        unserved = {}
        for category, request_key in (("water", "water_request_l"), ("food", "food_request_kg"), ("spares", "spares_request_units")):
            request = float(row[request_key])
            amount = min(request, available / COEFFICIENTS[category])
            served[category] = amount
            unserved[category] = request - amount
            available -= amount * COEFFICIENTS[category]
        state["energy"] = available
        state["water"] += float(row["water_in_l"]) - served["water"]
        state["food"] += float(row["food_in_kg"]) - served["food"]
        state["spares"] += float(row["spares_in_units"]) - served["spares"]
        crossed = [
            name
            for name in ("energy", "water", "food", "spares")
            if state[name] < FLOORS[scenario][name]
        ]
        results[(scenario, interval)] = {
            "served": served,
            "unserved": unserved,
            "energy": state["energy"],
            "water": state["water"],
            "food": state["food"],
            "spares": state["spares"],
            "floors": crossed,
        }
    return results


def test_manifest_version_history_lessons_and_assessments():
    assert MANIFEST["version"] == "0.16.1"
    assert MANIFEST["history"][-1]["version"] == "0.16.1"
    assert "twenty-three-route" in MANIFEST["description"]
    assert "twenty-three-route" in MANIFEST["limitations"][0]
    history_by_version = {entry["version"]: entry for entry in MANIFEST["history"]}
    assert "sustainability" in history_by_version["0.4.0"]["summary"].lower()
    assert RESOURCE in MANIFEST["learner_resources"]
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    for lesson_id, reading in (
        (f"{CID}-10", "modules/07-closed-loop-sustainability-and-resource-reserves.md"),
        (f"{CID}-11", "labs/sustainability-replay.md"),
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
        assessment = next(item for item in MANIFEST["assessments"] if item["id"] == f"{lesson_id}-practice")
        assert assessment["mode"] == "practice" and assessment["points"] == 7
        assert set(assessment["question_ids"]) == set(lesson["question_ids"])

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 9)
    assert set(week["lesson_ids"]) == {f"{CID}-10", f"{CID}-11", f"{CID}-12", f"{CID}-13"}
    assert set(week["assessment_ids"]) == {f"{CID}-10-practice", f"{CID}-11-practice", f"{CID}-12-practice", f"{CID}-13-practice"}

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "twenty-three lesson routes in sixteen thematic blocks" in syllabus
    assert "group the twenty-three routes" in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "sustainability" in syllabus.lower()


def test_csv_shape_and_every_interval_recomputed():
    rows = load_csv()
    assert len(rows) == 9
    assert list(rows[0]) == [
        "scenario", "interval", "generation_kwh", "water_in_l", "food_in_kg",
        "spares_in_units", "water_request_l", "food_request_kg",
        "spares_request_units", "energy_floor_kwh", "water_floor_l",
        "food_floor_kg", "spares_floor_units", "data_status",
    ]
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    assert {row["scenario"] for row in rows} == set(INITIAL)
    results = replay(rows)
    assert set(results) == set(EXPECTED)
    for key, expected in EXPECTED.items():
        observed = results[key]
        for category in ("water", "food", "spares"):
            assert observed["served"][category] == pytest.approx(expected["served"][category], abs=1e-9), (key, category)
            assert observed["unserved"][category] == pytest.approx(expected["unserved"][category], abs=1e-9), (key, category)
        for field in ("energy", "water", "food", "spares"):
            assert observed[field] == pytest.approx(expected[field], abs=1e-9), (key, field)
        assert observed["floors"] == expected["floors"], key

    # S02 is the only scenario that crosses a floor. Weight each unserved request by its
    # declared coefficient before summing; its total is 5.0 kWh-equivalent.
    s02_unserved = sum(
        sum(COEFFICIENTS[category] * amount for category, amount in values["unserved"].items())
        for (scenario, _), values in results.items()
        if scenario == "S02"
    )
    assert s02_unserved == pytest.approx(5.0)
    assert all(not values["floors"] for (scenario, _), values in results.items() if scenario in {"S01", "S03"})
    assert results[("S02", 1)]["floors"] == ["energy"]
    assert results[("S02", 3)]["floors"] == ["energy", "water"]
    assert results[("S03", 3)]["spares"] == FLOORS["S03"]["spares"]


def test_lesson_and_lab_show_recomputed_values_and_boundaries():
    module = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    for text in ("2.0 kg", "5.0", "9 L", "15 L", "3.0 kWh", "0 kWh"):
        assert text in module or text in lab, text
    assert "4.0 kWh" in module
    assert "2.0 kg" in module and "2.0 kg" in lab
    assert "5.0" in module and "5.0" in lab
    assert "9 L" in lab and "15 L" in lab
    assert "S02" in lab and "S01" in lab and "S03" in lab
    assert "sustainability" in lab.lower() and "not sustainability evidence" in lab.lower()
    assert "not independent" in lab.lower() or "not independent replicates" in lab.lower()
    assert "descriptive" in lab.lower()
    assert "synthetic" in lab.lower() and "unreviewed" in lab.lower()
    assert "not a sustainability assessment" in lab.lower()
    assert len(module.split()) >= 700 and len(lab.split()) >= 700
    assert "#/course/programming/lesson/programming-8" in module
    assert "#/course/statistics/lesson/statistics-9" in module
    for relative in (
        "../../programming/modules/08-contracts-parsing-and-pure-functions.md",
        "../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md",
    ):
        assert (MODULE.parent / relative).resolve().is_file(), relative


def test_resource_is_served_byte_for_byte_and_source_map_is_link_only():
    payload = (COURSE / RESOURCE).read_bytes()
    assert sha256(payload).hexdigest() == CSV_SHA256
    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == payload
    lab = repository.lesson(CID, f"{CID}-11").markdown
    module = repository.lesson(CID, f"{CID}-10").markdown
    assert "sustainability" in module.lower()
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in lab
    raw_lab = LAB.read_text(encoding="utf-8")
    raw_module = MODULE.read_text(encoding="utf-8")
    assert "../modules/07-closed-loop-sustainability-and-resource-reserves.md" in raw_lab
    assert "../labs/sustainability-replay.md" in raw_module
    assert "#/tools/storage-vs-generation-dispatch" in raw_lab
    assert "#/tools/workspace-overlap" in raw_lab
    assert "../../robotics/labs/humanoid-workspace.md" in raw_lab
    assert (LAB.parent / "../../robotics/labs/humanoid-workspace.md").resolve().is_file()
    assert "acquire → release → human review" in raw_lab
    assert "zero physical actuation" in raw_lab.lower()

    source = REGISTRY["owner-habitat-resource-sandbox"]
    assert source["reuse_mode"] == "link-only-reference"
    assert source["permissions"] == {
        "linking": True,
        "quotation": False,
        "adaptation": False,
        "redistribution": False,
    }
    assert CID in source["mapped_courses"] and "robotics" in source["mapped_courses"]
    assert source["imported_assets"] == []
    assert "agriculture-construction-habitats-module-7" in source["mapped_modules"]
    editing = REGISTRY["owner-base-editing-evidence"]
    assert editing["url"] == "https://github.com/dylanstechmann/base-editing-evidence"
    assert CID in editing["mapped_courses"] and editing["imported_assets"] == []
    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 16
    entry = next(item for item in mapping["modules"] if item["module_id"] == f"{CID}-module-7")
    assert entry["original_content"] is True
    assert entry["source_ids"] == ["mit-ocw-1-040-spring-2004", "nasa-eclss", "owner-habitat-resource-sandbox", "owner-open-construction-equipment", "owner-follow-me-drone-agent", "owner-humanoid-robotics", "owner-aerial-workload-study"]
    aerial = REGISTRY["owner-aerial-workload-study"]
    assert aerial["url"] == "https://github.com/dylanstechmann/aerial-workload-study"
    assert aerial["reuse_mode"] == "link-only-reference" and aerial["imported_assets"] == []
    assert aerial["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
    assert aerial["mapped_courses"] == [CID] and aerial["mapped_modules"] == [f"{CID}-module-7", f"{CID}-module-12", f"{CID}-module-13", f"{CID}-module-14", f"{CID}-module-15", f"{CID}-module-16"]
    assert any("no source prose" in text for text in entry["modifications"])
    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "version 0.16.1" in crosswalk
    assert "Coupled sustainability and resource reserves" in crosswalk
    assert "Passing ledgers are not sustainability evidence" in crosswalk
    assert "twenty-three-route" in crosswalk
    assert "aerial-workload-study" in crosswalk
    cross_lab = (COURSE / "labs/cross-ledger-reconciliation.md").read_text(encoding="utf-8")
    assert "gap-cluster-01" in cross_lab and "gap-spread-01" in cross_lab
    assert "eligible_inert_custody_receipt" in cross_lab and "acknowledged_in_simulation" in cross_lab
    assert len([lesson for module in MANIFEST["modules"] for lesson in module["lessons"]]) == 23
    assert len(BANK) == 138 and sum(q["points"] for q in BANK.values()) == 161 and len(CARDS) == 69
    assert sum(1 for q in BANK.values() if q["type"] == "numeric") == 80


def test_objectives_cards_and_grader_keys_are_consistent():
    lesson_ids = {f"{CID}-10", f"{CID}-11"}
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
