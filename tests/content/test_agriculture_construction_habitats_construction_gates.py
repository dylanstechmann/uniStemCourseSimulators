"""Agriculture/habitat 0.8.0 construction-gate extension: synthetic CSV replay and boundaries.

Every dependency level, earliest finish, chain length and gate-status count below is
recomputed from the distributed CSV inputs and the documented model, independently of the
lesson prose. These are agent-run structural and arithmetic checks, not construction,
structural, safety, scheduling or owner review.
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
RESOURCE = "labs/construction-gate-sequence.csv"
MODULE = COURSE / "modules/10-construction-gates-and-staged-build-evidence.md"
LAB = COURSE / "labs/construction-gate-sequence.md"
CSV_SHA256 = "0b15b11201548603a568446a0689a4139cf3422fbeda71101766e5b2f3a3f421"

# Independently declared inputs and expected outputs.
DURATIONS = {
    "BG-001": 2, "BG-002": 3, "BG-003": 1,
    "BG-004": 4, "BG-005": 2, "BG-006": 3,
    "BG-007": 3, "BG-008": 2, "BG-009": 1, "BG-010": 2,
    "BG-011": 4, "BG-012": 1, "BG-013": 2,
    "BG-014": 3, "BG-015": 2,
}
PREDECESSORS = {
    "BG-001": [],
    "BG-002": [],
    "BG-003": [],
    "BG-004": ["BG-001", "BG-002"],
    "BG-005": ["BG-002"],
    "BG-006": ["BG-003"],
    "BG-007": ["BG-004", "BG-005"],
    "BG-008": ["BG-007"],
    "BG-009": ["BG-008"],
    "BG-010": ["BG-008"],
    "BG-011": ["BG-009", "BG-010"],
    "BG-012": ["BG-011"],
    "BG-013": ["BG-011"],
    "BG-014": ["BG-012", "BG-013"],
    "BG-015": ["BG-014"],
}
EXPECTED_LEVELS = {
    "BG-001": 1, "BG-002": 1, "BG-003": 1,
    "BG-004": 2, "BG-005": 2, "BG-006": 2,
    "BG-007": 3, "BG-008": 4, "BG-009": 5, "BG-010": 5,
    "BG-011": 6, "BG-012": 7, "BG-013": 7,
    "BG-014": 8, "BG-015": 9,
}
EXPECTED_FINISH = {
    "BG-001": 2, "BG-002": 3, "BG-003": 1,
    "BG-004": 7, "BG-005": 5, "BG-006": 4,
    "BG-007": 10, "BG-008": 12, "BG-009": 13, "BG-010": 14,
    "BG-011": 18, "BG-012": 19, "BG-013": 20,
    "BG-014": 23, "BG-015": 25,
}
CSV_COLUMNS = [
    "gate_id",
    "gate_title",
    "predecessor_gate_ids",
    "duration_days",
    "eligible_for_fabrication",
    "gate_status",
    "evidence_kind",
    "data_status",
]


def load_csv():
    with (COURSE / RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def replay(rows):
    """Recompute levels and earliest finishes in declared row order (inputs are topologically sorted)."""
    level = {}
    finish = {}
    for row in rows:
        gate = row["gate_id"]
        predecessors = [item for item in row["predecessor_gate_ids"].split(",") if item]
        duration = int(row["duration_days"])
        if not predecessors:
            level[gate] = 1
            finish[gate] = duration
        else:
            level[gate] = 1 + max(level[item] for item in predecessors)
            finish[gate] = duration + max(finish[item] for item in predecessors)
    return level, finish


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
    assert "construction gates" in history_by_version["0.8.0"]["summary"].lower()
    assert RESOURCE in MANIFEST["learner_resources"]
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-15"
    )
    assert lesson["reading"] == "modules/10-construction-gates-and-staged-build-evidence.md"
    assert lesson["objectives"] == [
        f"{CID}-15-objective-1",
        f"{CID}-15-objective-2",
        f"{CID}-15-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-15-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-5"]
    assert OBJECTIVES[f"{CID}-15-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-5"]
    assert OBJECTIVES[f"{CID}-15-objective-3"]["course_outcome_ids"] == [
        f"{CID}-outcome-5",
        f"{CID}-outcome-7",
    ]
    assessment = next(
        item
        for item in MANIFEST["assessments"]
        if item["id"] == f"{CID}-15-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-5",
        f"{CID}-outcome-7",
    }
    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 11)
    assert f"{CID}-15" in week["lesson_ids"]
    assert f"{CID}-15-practice" in week["assessment_ids"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "construction gates and staged build evidence" in syllabus.lower()


def test_csv_shape_and_every_dependency_chain_recomputed():
    rows = load_csv()
    assert len(rows) == 15
    assert {row["gate_id"] for row in rows} == set(DURATIONS)
    assert list(rows[0]) == CSV_COLUMNS
    assert all(row["data_status"] == "synthetic-original" for row in rows)
    assert all(row["gate_status"] == "UNRESOLVED" for row in rows)
    assert all(row["eligible_for_fabrication"] == "false" for row in rows)
    for row in rows:
        gate = row["gate_id"]
        assert int(row["duration_days"]) == DURATIONS[gate]
        predecessors = [item for item in row["predecessor_gate_ids"].split(",") if item]
        assert predecessors == PREDECESSORS[gate]

    level, finish = replay(rows)
    assert level == EXPECTED_LEVELS
    assert finish == EXPECTED_FINISH
    assert finish["BG-015"] == 25
    assert level["BG-015"] == 9
    assert max(finish.values()) == 25

    # Longest chain to BG-015, recomputed independently.
    chain = ["BG-015"]
    current = "BG-015"
    while PREDECESSORS[current]:
        current = max(PREDECESSORS[current], key=lambda item: finish[item])
        chain.append(current)
    chain.reverse()
    assert chain == ["BG-002", "BG-004", "BG-007", "BG-008", "BG-010", "BG-011", "BG-013", "BG-014", "BG-015"]
    assert sum(DURATIONS[item] for item in chain) == 25
    assert len(chain) == 9

    # Gate-status counts.
    assert sum(1 for row in rows if row["gate_status"] == "UNRESOLVED") == 15
    assert sum(1 for row in rows if row["gate_status"] == "RESOLVED") == 0
    assert sum(1 for row in rows if row["eligible_for_fabrication"] == "true") == 0

    # BG-011 uses the larger predecessor finish, not the smaller one.
    assert finish["BG-010"] == 14 > finish["BG-009"] == 13
    assert finish["BG-011"] == 4 + finish["BG-010"] == 18


def test_module_and_lab_show_recomputed_values_and_boundaries():
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    for row in load_csv():
        predecessors = row["predecessor_gate_ids"].replace(",", ", ") or "—"
        gate_row = (
            f"| {row['gate_id']} | {row['gate_title']} | {predecessors} | "
            f"{row['duration_days']} | {row['gate_status']} | {row['eligible_for_fabrication']} |"
        )
        assert gate_row in markdown, gate_row
    for gate, expected_level in EXPECTED_LEVELS.items():
        check_row = f"| {gate} | {expected_level} | {EXPECTED_FINISH[gate]} | UNRESOLVED | false |"
        assert check_row in markdown, check_row
        assert check_row in lab, check_row
    for text in ("25 days", "18 days", "nine levels", "UNRESOLVED"):
        assert text in markdown, text
    assert "not independent replicates" in markdown
    assert "no member sizing" in markdown.lower() or "does not provide member sizing" in markdown.lower()
    assert "not a construction schedule" in markdown.lower() or "not a schedule" in markdown.lower()
    assert "eligible_for_fabrication: false" in markdown
    assert "humanoid-robotics" in markdown
    assert "habitat-resource-sandbox" in markdown
    assert len(markdown.split()) >= 400 and len(lab.split()) >= 300
    assert "synthetic" in markdown.lower() and "unreviewed" in markdown and "formative-only" in markdown
    assert "synthetic" in lab.lower() and "unreviewed" in lab and "formative-only" in lab
    assert "fifteen unresolved" in lab.lower()


def test_resource_is_served_byte_for_byte_and_links_resolve():
    payload = (COURSE / RESOURCE).read_bytes()
    assert sha256(payload).hexdigest() == CSV_SHA256
    repository = ContentRepository(ROOT / "content")
    assert repository.learner_resource(CID, RESOURCE) == payload

    lesson = repository.lesson(CID, f"{CID}-15").markdown
    assert f"/api/v1/courses/{CID}/resources/{RESOURCE}" in lesson
    assert f"#/course/{CID}/lesson/{CID}-5" in lesson
    assert f"#/course/{CID}/lesson/{CID}-13" in lesson
    assert f"#/course/{CID}/lesson/{CID}-14" in lesson

    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "version 0.16.1" in crosswalk
    assert "Construction gates and staged build evidence" in crosswalk
    assert "fabrication authorization" in crosswalk.lower()


def test_source_map_and_registry_module_9_link_only():
    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 16
    entry = next(item for item in mapping["modules"] if item["module_id"] == f"{CID}-module-9")
    assert entry["original_content"] is True
    assert entry["relationship"] == "original-instruction-with-link-only-references-and-comparators"
    assert entry["source_ids"] == [
        "owner-rural-florida-agriculture",
        "owner-open-construction-equipment",
        "mit-ocw-1-74-fall-2020",
        "owner-habitat-resource-sandbox",
        "owner-humanoid-robotics",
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
        assert f"{CID}-module-9" in source["mapped_modules"]


def test_new_objectives_have_questions_cards_and_assessment_links():
    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-15"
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
        assert card["lesson_id"] == f"{CID}-15"
        assert card["license"] == "CC-BY-4.0"


def test_grader_accepts_recomputed_numeric_answers_and_rejects_perturbations():
    numeric = {
        f"{CID}-15:critical-path-days": 25,
        f"{CID}-15:dependency-levels": 9,
        f"{CID}-15:bg011-earliest-finish": 18,
        f"{CID}-15:eligible-fabrication-count": 0,
    }
    rows = load_csv()
    level, finish = replay(rows)
    assert finish["BG-015"] == numeric[f"{CID}-15:critical-path-days"]
    assert max(level.values()) == numeric[f"{CID}-15:dependency-levels"]
    assert finish["BG-011"] == numeric[f"{CID}-15:bg011-earliest-finish"]
    assert (
        sum(1 for row in rows if row["eligible_for_fabrication"] == "true")
        == numeric[f"{CID}-15:eligible-fabrication-count"]
    )
    for question_id, expected in numeric.items():
        item = BANK[question_id]
        assert item["solution_spec"]["answer"] == pytest.approx(expected, abs=1e-9)
        assert item["prompt"].endswith("Enter the number only.")
        assert grade(item, AttemptRequest(response=str(expected))).correct
        assert not grade(item, AttemptRequest(response=str(expected + 0.1))).correct

    for item in BANK.values():
        if item["id"].startswith(f"{CID}-15:") and item["type"] == "single_choice":
            accepted = [
                index
                for index in range(len(item["options"]))
                if grade(item, AttemptRequest(response=str(index))).correct
            ]
            assert accepted == [item["solution_spec"]["answer"]], item["id"]
        elif item["id"].startswith(f"{CID}-15:") and item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(
                index for index in range(len(item["options"])) if index not in key
            )
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
            assert grade(item, AttemptRequest(response=[wrong])).score == 0
