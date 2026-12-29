"""Agriculture/habitat 0.9.0 settlement-001 resource balance extension: CSV replay and boundaries.

Every net resource balance, status classification, not_assessed decomposition and
numeric practice answer below is recomputed independently from the vendored
synthetic settlement-001 balance CSV (`labs/settlement-001-balance.csv`). All prior
course CSV pins are checked unchanged. These are agent-run structural and arithmetic
checks, not scientific, engineering, agronomic, life-support or owner review.
"""

from __future__ import annotations

import csv
from decimal import Decimal
from hashlib import sha256
import json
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

RESOURCE = "labs/settlement-001-balance.csv"
MODULE = COURSE / "modules/11-settlement-resource-balance-and-cross-zone-dependencies.md"
LAB = COURSE / "labs/settlement-001-balance.md"
BALANCE_CSV_BYTES = 690
BALANCE_CSV_SHA256 = "1f316d2cb7da83cb782042406801cd2b065cad6a9f2cc16baf88fc4cb5bbc594"
SCENARIO_SHA256 = "7f0afd3e4553a3ba2560fba8256aba6ba68c4c8fb0c75b495e51cb2317f73e00"

PRIOR_CSV_PINS = {
    "labs/habitat-audit.csv": "2036d8c11714e6abc1af7809166e57a896eb09d856bbd7780cb6546c2ef14837",
    "assignments/habitat-project-rehearsal.csv": "37941052e0466ec5abe4a5785480f75e2ecc1f376342459f555535f1495c4e09",
    "labs/site-comparison.csv": "ec984419617fc72127f8889967b484be6713ad871fa2a2be1d29d64f276fa6f1",
    "labs/habitat-outage-budget.csv": "8bc3a0834d2859bc9ab4c627e5ea5314e23a8f6b9db13f9e90c4c112c9858e20",
    "labs/sustainability-replay.csv": "01271bb09c08b8beb99b8e8d2cde0d7f178f28d741cdcaec19f3405b2f0b9be3",
    "labs/cross-ledger-reconciliation.csv": "aadce82df65b1be696c14072d2da99b8805f1c62572c2cac213c29c3af3c61de",
    "labs/farm-dispatch-recovery.csv": "8e6c84239471431f1bbe546919bf672d4e7019fbd05f9ce642ea93d23b756db7",
    "labs/construction-gate-sequence.csv": "0b15b11201548603a568446a0689a4139cf3422fbeda71101766e5b2f3a3f421",
}

CSV_COLUMNS = [
    "resource",
    "supply_total",
    "demand_total",
    "net",
    "derived_count",
    "declared_assumption_count",
    "not_assessed_count",
    "status",
    "has_unassessed_gaps",
]

EVIDENCE_ONLY_REPOS = (
    "artificial-womb-models",
    "base-editing-evidence",
    "iris-color-without-contacts",
)
OPERATIONAL_REPOS = (
    "aerial-workload-study",
    "bioprinting-workbench",
    "follow-me-drone-agent",
    "habitat-resource-sandbox",
    "humanoid-robotics",
    "open-construction-equipment",
    "organoid-oxygen-lab",
    "organoid-phenotyping",
    "regen-workbench",
    "rural-florida-agriculture",
    "uniStemCourseSimulators",
)


def load_csv() -> list[dict[str, str]]:
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def classify_row(row: dict[str, str]) -> tuple[Decimal, str]:
    supply = Decimal(row["supply_total"])
    demand = Decimal(row["demand_total"])
    net = supply - demand
    assessed = int(row["derived_count"]) + int(row["declared_assumption_count"])
    if assessed == 0:
        status = "no_assessed_values"
    elif net < 0:
        status = "deficit"
    else:
        status = "surplus_or_balanced"
    return net, status


def test_manifest_version_history_lesson_and_assessment() -> None:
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
    assert "settlement resource balance" in history_by_version["0.9.0"]["summary"].lower()
    assert "sustainability" in history_by_version["0.9.0"]["summary"].lower()
    assert RESOURCE in MANIFEST["learner_resources"]
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-16"
    )
    assert lesson["title"] == "Settlement resource balance and cross-zone dependencies"
    assert lesson["reading"] == "modules/11-settlement-resource-balance-and-cross-zone-dependencies.md"
    assert lesson["objectives"] == [
        f"{CID}-16-objective-1",
        f"{CID}-16-objective-2",
        f"{CID}-16-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-16-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-6"]
    assert OBJECTIVES[f"{CID}-16-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-7"]
    assert OBJECTIVES[f"{CID}-16-objective-3"]["course_outcome_ids"] == [
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    ]

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == f"{CID}-16-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    }

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 12)
    assert week["lesson_ids"] == [f"{CID}-16"]
    assert week["assessment_ids"] == [f"{CID}-16-practice"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "settlement resource balance and cross-zone dependencies" in syllabus.lower()


def test_balance_csv_pin_prior_csv_pins_and_every_row_recomputed() -> None:
    payload = (COURSE / RESOURCE).read_bytes()
    assert len(payload) == BALANCE_CSV_BYTES
    assert sha256(payload).hexdigest() == BALANCE_CSV_SHA256

    for rel_path, expected_sha in PRIOR_CSV_PINS.items():
        assert sha256((COURSE / rel_path).read_bytes()).hexdigest() == expected_sha, rel_path

    rows = load_csv()
    assert len(rows) == 9
    assert list(rows[0]) == CSV_COLUMNS

    status_counts = {"deficit": 0, "surplus_or_balanced": 0, "no_assessed_values": 0}
    total_not_assessed = 0
    total_operational_not_assessed = 0

    for row in rows:
        net, status = classify_row(row)
        assert Decimal(row["net"]) == net, row["resource"]
        assert row["status"] == status, row["resource"]
        not_assessed = int(row["not_assessed_count"])
        assert row["has_unassessed_gaps"] == ("true" if not_assessed > 0 else "false")
        assert not_assessed >= len(EVIDENCE_ONLY_REPOS)
        status_counts[status] += 1
        total_not_assessed += not_assessed
        total_operational_not_assessed += not_assessed - len(EVIDENCE_ONLY_REPOS)

    assert status_counts == {"deficit": 6, "surplus_or_balanced": 2, "no_assessed_values": 1}
    assert total_not_assessed == 91
    assert total_operational_not_assessed == 91 - 9 * len(EVIDENCE_ONLY_REPOS) == 64

    by_res = {row["resource"]: row for row in rows}
    assert by_res["food_kcal_per_day"]["status"] == "no_assessed_values"
    assert int(by_res["food_kcal_per_day"]["not_assessed_count"]) == 14
    assert Decimal(by_res["food_kcal_per_day"]["supply_total"]) == Decimal(0)
    assert Decimal(by_res["food_kcal_per_day"]["demand_total"]) == Decimal(0)
    assert Decimal(by_res["food_kcal_per_day"]["net"]) == Decimal(0)
    assert by_res["robot_hours_per_day"]["status"] == "surplus_or_balanced"
    assert by_res["oxygen_kg_per_day"]["status"] == "surplus_or_balanced"
    assert int(by_res["electricity_kwh_per_day"]["not_assessed_count"]) - len(EVIDENCE_ONLY_REPOS) == 1


def test_module_and_lab_show_recomputed_values_and_boundaries() -> None:
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    rows = load_csv()

    for row in rows:
        md_row = (
            f"| `{row['resource']}` | {row['supply_total']} | {row['demand_total']} | "
            f"{row['net']} | {row['derived_count']} | {row['declared_assumption_count']} | "
            f"{row['not_assessed_count']} | `{row['status']}` |"
        )
        assert md_row in markdown, md_row
        assessed = int(row["derived_count"]) + int(row["declared_assumption_count"])
        op_gap = int(row["not_assessed_count"]) - len(EVIDENCE_ONLY_REPOS)
        lab_row = (
            f"| `{row['resource']}` | {row['supply_total']} | {row['demand_total']} | "
            f"{row['net']} | {assessed} | {row['not_assessed_count']} | {op_gap} | `{row['status']}` |"
        )
        assert lab_row in lab, lab_row

    assert len(markdown.split()) >= 400 and len(lab.split()) >= 300
    for doc in (markdown, lab):
        assert "synthetic" in doc.lower()
        assert "unreviewed" in doc and "formative-only" in doc
        assert "BG-001..015" in doc and "UNRESOLVED" in doc
        assert "not_assessed" in doc and "never imputed" in doc.lower()
        assert "not independent replicates" in doc
        assert BALANCE_CSV_SHA256 in doc
        assert SCENARIO_SHA256 in doc
        for repo in EVIDENCE_ONLY_REPOS:
            assert repo in doc, repo

    for repo in OPERATIONAL_REPOS:
        assert repo in markdown, repo
    assert "evidence_or_dimensionless_only" in markdown
    assert "6 deficits" in markdown and "2 surpluses" in markdown


def test_resource_is_served_byte_for_byte_and_links_resolve() -> None:
    payload = (COURSE / RESOURCE).read_bytes()
    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == payload

    lesson = repository.lesson(CID, f"{CID}-16").markdown
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in lesson
    assert f"#/course/{CID}/lesson/{CID}-13" in lesson
    assert f"#/course/{CID}/lesson/{CID}-15" in lesson

    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "version 0.16.1" in crosswalk
    assert "Settlement resource balance and cross-zone dependencies" in crosswalk
    assert "food_kcal_per_day" in crosswalk


def test_source_map_and_registry_module_10_link_only() -> None:
    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 16
    entry = next(item for item in mapping["modules"] if item["module_id"] == f"{CID}-module-10")
    assert entry["original_content"] is True
    assert entry["relationship"] == "original-instruction-with-link-only-references-and-comparators"
    assert entry["source_ids"] == [
        "mit-ocw-1-040-spring-2004",
        "mit-ocw-1-74-fall-2020",
        "nasa-eclss",
        "owner-habitat-resource-sandbox",
        "owner-rural-florida-agriculture",
        "owner-open-construction-equipment",
        "owner-base-editing-evidence",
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
        assert f"{CID}-module-10" in source["mapped_modules"]


def test_new_objectives_have_questions_cards_and_assessment_links() -> None:
    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-16"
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
        assert card["lesson_id"] == f"{CID}-16"
        assert card["license"] == "CC-BY-4.0"


def test_grader_accepts_recomputed_numeric_answers_and_rejects_perturbations() -> None:
    rows = load_csv()
    by_res = {row["resource"]: row for row in rows}
    elec_net, _ = classify_row(by_res["electricity_kwh_per_day"])
    water_net, _ = classify_row(by_res["water_l_per_day"])
    deficit_count = sum(1 for row in rows if classify_row(row)[1] == "deficit")
    op_not_assessed_elec = int(by_res["electricity_kwh_per_day"]["not_assessed_count"]) - len(
        EVIDENCE_ONLY_REPOS
    )

    numeric = {
        f"{CID}-16:electricity-net-deficit": float(elec_net),
        f"{CID}-16:deficit-resource-count": float(deficit_count),
        f"{CID}-16:water-net-balance": float(water_net),
        f"{CID}-16:operational-not-assessed-electricity": float(op_not_assessed_elec),
    }

    for question_id, expected in numeric.items():
        item = BANK[question_id]
        assert item["solution_spec"]["answer"] == pytest.approx(expected, abs=1e-9), question_id
        assert item["prompt"].endswith("Enter the number only.")
        assert grade(item, AttemptRequest(response=str(expected))).correct, question_id
        assert not grade(item, AttemptRequest(response=str(expected + 0.5))).correct, question_id

    for item in BANK.values():
        if item["id"].startswith(f"{CID}-16:") and item["type"] == "single_choice":
            accepted = [
                index
                for index in range(len(item["options"]))
                if grade(item, AttemptRequest(response=str(index))).correct
            ]
            assert accepted == [item["solution_spec"]["answer"]], item["id"]
        elif item["id"].startswith(f"{CID}-16:") and item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(index for index in range(len(item["options"])) if index not in key)
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
            assert grade(item, AttemptRequest(response=[wrong])).score == 0
