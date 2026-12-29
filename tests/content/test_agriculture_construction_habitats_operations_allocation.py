"""Agriculture/habitat 0.11.0 settlement-003 operations allocation extension: CSV replay and boundaries.

Every weekly demand total, performer-class rollup, safety-class gate (S0-S3),
humanoid skill-gap ranking, multi-skill overlap calculation, settlement-002
crosscheck surplus comparison, base numeric answer and authored alternate-1
variant below is recomputed independently from the three vendored synthetic
settlement-003 allocation CSVs (`labs/settlement-003-site-summary.csv`,
`labs/settlement-003-humanoid-gaps.csv` and
`labs/settlement-003-task-assignments.csv`). All eleven prior course CSV pins
and frozen settlement-001/002/003 snapshots are checked unchanged. These are
agent-run structural and arithmetic checks, not scientific, engineering,
robotic, agronomic, life-support or owner review.
"""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

import pytest
from courselab.content import ContentRepository
from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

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

SITE_SUMMARY_RESOURCE = "labs/settlement-003-site-summary.csv"
HUMANOID_GAPS_RESOURCE = "labs/settlement-003-humanoid-gaps.csv"
TASK_ASSIGNMENTS_RESOURCE = "labs/settlement-003-task-assignments.csv"
MODULE = COURSE / "modules/13-operations-allocation-and-humanoid-gaps.md"
LAB = COURSE / "labs/settlement-003-operations-allocation.md"

SITE_SUMMARY_BYTES = 1371
SITE_SUMMARY_SHA256 = (
    "5d8506448738a1e22b480001dc7b0a85fac595ae87d881731caa9fc5fa060d74"
)
HUMANOID_GAPS_BYTES = 2770
HUMANOID_GAPS_SHA256 = (
    "da9fdaae2195b0ce57226c4e484b043a212aa7acfdc6830b1498e79aae0b6605"
)
TASK_ASSIGNMENTS_BYTES = 58040
TASK_ASSIGNMENTS_SHA256 = (
    "0e73d982f5144aea876083c8b609c3e941a16a8ce5a08a9a8041407f1d7d1d12"
)
SCENARIO_V3_SHA256 = (
    "c5ec0463af9f6ed752ff8cb39713ca837bd8c80b98f7d0114fa46f3c4c8219c6"
)
HUB_ALLOC_COMMIT = "00508c63"

PRIOR_CSV_PINS = {
    "labs/habitat-audit.csv": "2036d8c11714e6abc1af7809166e57a896eb09d856bbd7780cb6546c2ef14837",
    "assignments/habitat-project-rehearsal.csv": "37941052e0466ec5abe4a5785480f75e2ecc1f376342459f555535f1495c4e09",
    "labs/site-comparison.csv": "ec984419617fc72127f8889967b484be6713ad871fa2a2be1d29d64f276fa6f1",
    "labs/habitat-outage-budget.csv": "8bc3a0834d2859bc9ab4c627e5ea5314e23a8f6b9db13f9e90c4c112c9858e20",
    "labs/sustainability-replay.csv": "01271bb09c08b8beb99b8e8d2cde0d7f178f28d741cdcaec19f3405b2f0b9be3",
    "labs/cross-ledger-reconciliation.csv": "aadce82df65b1be696c14072d2da99b8805f1c62572c2cac213c29c3af3c61de",
    "labs/farm-dispatch-recovery.csv": "8e6c84239471431f1bbe546919bf672d4e7019fbd05f9ce642ea93d23b756db7",
    "labs/construction-gate-sequence.csv": "0b15b11201548603a568446a0689a4139cf3422fbeda71101766e5b2f3a3f421",
    "labs/settlement-001-balance.csv": "1f316d2cb7da83cb782042406801cd2b065cad6a9f2cc16baf88fc4cb5bbc594",
    "labs/settlement-002-site-summary.csv": "69d83fcdc2fd104a902ecb43b885813c4e6a98acb0128f0215e8840536a3f9e5",
    "labs/settlement-002-multisite-balance.csv": "69cc79ec72242a33ae59ce1be3ca4ec757ac9fb83f8facecf94d3d624debc133",
}

EXPECTED_SITES = [
    "earth-subsurface",
    "moon-subsurface",
    "mars-subsurface",
    "earth-underwater",
    "orbital-station",
    "satellite-platform",
    "sky-island",
    "earth-surface-rural-florida",
    "deep-space-ship",
]


def load_csv(rel_path: str) -> list[dict[str, str]]:
    with (COURSE / rel_path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_manifest_version_history_lesson_18_and_assessment() -> None:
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
    assert "operations allocation" in history_by_version["0.11.0"]["summary"].lower()
    assert "sustainability" in history_by_version["0.11.0"]["summary"].lower()
    for rel_path in (
        SITE_SUMMARY_RESOURCE,
        HUMANOID_GAPS_RESOURCE,
        TASK_ASSIGNMENTS_RESOURCE,
    ):
        assert rel_path in MANIFEST["learner_resources"]
    assert len(MANIFEST["learner_resources"]) == 28
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-18"
    )
    assert (
        lesson["title"]
        == "Who does the work? Allocating tasks across crew, humanoids, drones and construction equipment"
    )
    assert lesson["reading"] == "modules/13-operations-allocation-and-humanoid-gaps.md"
    assert lesson["objectives"] == [
        f"{CID}-18-objective-1",
        f"{CID}-18-objective-2",
        f"{CID}-18-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-18-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-6"]
    assert OBJECTIVES[f"{CID}-18-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-7"]
    assert OBJECTIVES[f"{CID}-18-objective-3"]["course_outcome_ids"] == [
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    ]

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == f"{CID}-18-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    }

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 14)
    assert week["lesson_ids"] == [f"{CID}-18"]
    assert week["assessment_ids"] == [f"{CID}-18-practice"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "operations allocation and humanoid skill-gap" in syllabus.lower()


def test_vendored_csv_sha256_pins_prior_pins_and_full_arithmetic_replay() -> None:
    expected_pins = [
        (SITE_SUMMARY_RESOURCE, SITE_SUMMARY_BYTES, SITE_SUMMARY_SHA256),
        (HUMANOID_GAPS_RESOURCE, HUMANOID_GAPS_BYTES, HUMANOID_GAPS_SHA256),
        (TASK_ASSIGNMENTS_RESOURCE, TASK_ASSIGNMENTS_BYTES, TASK_ASSIGNMENTS_SHA256),
    ]
    for rel_path, expected_bytes, expected_sha in expected_pins:
        raw = (COURSE / rel_path).read_bytes()
        assert len(raw) == expected_bytes, rel_path
        assert sha256(raw).hexdigest() == expected_sha, rel_path
        assert b"\r" not in raw, rel_path

    assert len(PRIOR_CSV_PINS) == 11
    for rel_path, expected_sha in PRIOR_CSV_PINS.items():
        assert sha256((COURSE / rel_path).read_bytes()).hexdigest() == expected_sha, rel_path

    site_rows = load_csv(SITE_SUMMARY_RESOURCE)
    gap_rows = load_csv(HUMANOID_GAPS_RESOURCE)
    task_rows = load_csv(TASK_ASSIGNMENTS_RESOURCE)

    assert len(site_rows) == 9
    assert [row["site_id"] for row in site_rows] == EXPECTED_SITES
    assert len(gap_rows) == 6
    assert len(task_rows) == 235

    # Recompute every task-assignment row and aggregate per site and safety class.
    by_site_units: dict[str, int] = defaultdict(int)
    by_site_demand: dict[str, Decimal] = defaultdict(Decimal)
    by_site_auto: dict[str, Decimal] = defaultdict(Decimal)
    by_site_crew: dict[str, Decimal] = defaultdict(Decimal)
    by_safety: dict[str, list[Decimal]] = defaultdict(
        lambda: [Decimal(0), Decimal(0), Decimal(0), Decimal(0)]
    )
    unique_s2_crew_hours = Decimal(0)
    unique_s2_crew_units = 0

    for row in task_rows:
        demand = Decimal(row["demand_hours"])
        auto = Decimal(row["automated_hours"])
        crew = Decimal(row["crew_hours"])
        unalloc = Decimal(row["unallocated_hours"])
        assert demand == auto + crew + unalloc
        assert unalloc == Decimal(0)

        sc = row["safety_class"]
        if sc == "S3_crew_judgement_only":
            assert auto == Decimal(0)
            assert crew == demand
        elif crew + unalloc > 0:
            unique_s2_crew_hours += crew + unalloc
            unique_s2_crew_units += 1

        sid = row["site_id"]
        by_site_units[sid] += 1
        by_site_demand[sid] += demand
        by_site_auto[sid] += auto
        by_site_crew[sid] += crew

        by_safety[sc][0] += 1
        by_safety[sc][1] += demand
        by_safety[sc][2] += auto
        by_safety[sc][3] += crew

    assert by_safety["S0_software_only"] == [Decimal(56), Decimal(106), Decimal(106), Decimal(0)]
    assert by_safety["S1_supervised_low_risk"] == [
        Decimal(52),
        Decimal("229.501"),
        Decimal("99.3135"),
        Decimal("130.1875"),
    ]
    assert by_safety["S2_human_in_loop"] == [
        Decimal(78),
        Decimal("287.5"),
        Decimal("87.5"),
        Decimal(200),
    ]
    assert by_safety["S3_crew_judgement_only"] == [
        Decimal(49),
        Decimal("117.5"),
        Decimal(0),
        Decimal("117.5"),
    ]
    assert unique_s2_crew_units == 71
    assert unique_s2_crew_hours == Decimal("330.1875")

    # Cross-check site-summary rows against rolled-up task assignments and performer classes.
    for srow in site_rows:
        sid = srow["site_id"]
        assert int(srow["task_unit_count"]) == by_site_units[sid], sid
        demand = Decimal(srow["total_demand_hours"])
        auto = Decimal(srow["automated_hours"])
        crew = Decimal(srow["crew_hours"])
        unalloc = Decimal(srow["unallocated_hours"])
        assert demand == by_site_demand[sid], sid
        assert auto == by_site_auto[sid], sid
        assert crew == by_site_crew[sid], sid
        assert unalloc == Decimal(0), sid
        assert Decimal(srow["crew_class_hours"]) == crew, sid
        performer_auto = (
            Decimal(srow["humanoid_hours"])
            + Decimal(srow["drone_hours"])
            + Decimal(srow["construction_equipment_hours"])
            + Decimal(srow["fabrication_bay_hours"])
            + Decimal(srow["software_agent_hours"])
        )
        assert performer_auto == auto, sid
        if demand > 0:
            expected_frac = round(float(auto / demand), 6)
            assert float(srow["automation_fraction"]) == pytest.approx(expected_frac, abs=1e-6)
        else:
            assert Decimal(srow["automation_fraction"]) == Decimal(0)

    by_site = {r["site_id"]: r for r in site_rows}
    assert float(by_site["earth-surface-rural-florida"]["automation_fraction"]) == pytest.approx(
        0.669617, abs=1e-6
    )
    assert Decimal(by_site["earth-surface-rural-florida"]["construction_equipment_hours"]) == Decimal(23)
    for sid in (
        "earth-subsurface",
        "moon-subsurface",
        "mars-subsurface",
        "earth-underwater",
        "orbital-station",
        "sky-island",
    ):
        frac = float(by_site[sid]["automation_fraction"])
        assert 0.313 <= frac <= 0.396, (sid, frac)
    assert int(by_site["deep-space-ship"]["task_unit_count"]) == 0
    assert by_site["deep-space-ship"]["tier"] == "exploratory_deferred"

    # Cross-check settlement-002 weekly robot surplus vs allocated humanoid hours.
    s2_summary = {r["site_id"]: r for r in load_csv("labs/settlement-002-site-summary.csv")}
    exceeding = []
    for sid, s2_row in s2_summary.items():
        robot_surplus_wk = Decimal(s2_row["robot_hours_net"]) * Decimal(7)
        alloc_humanoid = Decimal(by_site[sid]["humanoid_hours"])
        if alloc_humanoid > robot_surplus_wk:
            exceeding.append(sid)
            assert by_site[sid]["settlement_002_crosscheck_status"] == "exceeds_settlement_002_surplus"
        else:
            assert by_site[sid]["settlement_002_crosscheck_status"] == "within_settlement_002_surplus"
    assert sorted(exceeding) == ["earth-subsurface", "orbital-station"]

    # Humanoid skill-gap ranking and multi-skill overlap.
    assert [r["skill_id"] for r in gap_rows] == [
        "instrument_operation",
        "liquid_handling",
        "planting_harvesting",
        "data_review_evidence",
        "irrigation_maintenance",
        "sterile_technique",
    ]
    gap_sum = sum(Decimal(r["crew_and_unallocated_hours_per_week"]) for r in gap_rows)
    assert gap_sum == Decimal("375.1875")
    assert gap_sum - unique_s2_crew_hours == Decimal("45")


def test_reading_lab_resources_source_map_and_registry() -> None:
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 700 and len(lab.split()) >= 400
    for doc in (markdown, lab):
        for token in (
            "synthetic",
            "unreviewed",
            "formative-only",
            "S0_software_only",
            "S3_crew_judgement_only",
            "earth-surface-rural-florida",
            "66.96%",
            "instrument_operation",
            "liquid_handling",
            "planting_harvesting",
            "exceeds_settlement_002_surplus",
            "BG-001..015",
            "UNRESOLVED",
            "deep-space-ship",
            "exploratory_deferred",
            "not_assessed",
            "not independent replicates",
            SITE_SUMMARY_SHA256,
            HUMANOID_GAPS_SHA256,
            TASK_ASSIGNMENTS_SHA256,
            SCENARIO_V3_SHA256,
            HUB_ALLOC_COMMIT,
        ):
            assert token in doc, token

    repository = ContentRepository(ROOT / "content")
    for rel_path in (
        SITE_SUMMARY_RESOURCE,
        HUMANOID_GAPS_RESOURCE,
        TASK_ASSIGNMENTS_RESOURCE,
    ):
        payload = (COURSE / rel_path).read_bytes()
        assert repository.learner_resource(CID, rel_path) == payload

    rendered = repository.lesson(CID, f"{CID}-18").markdown
    for rel_path in (
        SITE_SUMMARY_RESOURCE,
        HUMANOID_GAPS_RESOURCE,
        TASK_ASSIGNMENTS_RESOURCE,
    ):
        assert f"/api/v1/courses/{CID}/resources/{rel_path}" in rendered
    assert f"#/course/{CID}/lesson/{CID}-17" in rendered
    assert f"#/course/{CID}/lesson/{CID}-15" in rendered
    assert "#/course/geroscience/lesson/geroscience-22" in rendered

    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 16
    entry = next(item for item in mapping["modules"] if item["module_id"] == f"{CID}-module-12")
    assert entry["original_content"] is True
    assert entry["relationship"] == "original-instruction-with-link-only-references-and-comparators"
    assert any("no source prose" in text for text in entry["modifications"])

    registry = {
        item["id"]: item
        for item in json.loads(
            (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
        )["sources"]
    }
    for sid in entry["source_ids"]:
        src = registry[sid]
        assert src["reuse_mode"] == "link-only-reference"
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["imported_assets"] == []
        assert f"{CID}-module-12" in src["mapped_modules"]


def test_lesson_18_questions_authored_variants_cards_and_grader() -> None:
    site_by_id = {r["site_id"]: r for r in load_csv(SITE_SUMMARY_RESOURCE)}
    s2_by_id = {r["site_id"]: r for r in load_csv("labs/settlement-002-site-summary.csv")}
    gap_by_id = {r["skill_id"]: r for r in load_csv(HUMANOID_GAPS_RESOURCE)}

    florida_pct = float(
        Decimal(site_by_id["earth-surface-rural-florida"]["automated_hours"])
        / Decimal(site_by_id["earth-surface-rural-florida"]["total_demand_hours"])
        * Decimal(100)
    )
    moon_pct = float(
        Decimal(site_by_id["moon-subsurface"]["automated_hours"])
        / Decimal(site_by_id["moon-subsurface"]["total_demand_hours"])
        * Decimal(100)
    )
    earth_excess = float(
        Decimal(site_by_id["earth-subsurface"]["humanoid_hours"])
        - Decimal(s2_by_id["earth-subsurface"]["robot_hours_net"]) * Decimal(7)
    )
    orbital_excess = float(
        Decimal(site_by_id["orbital-station"]["humanoid_hours"])
        - Decimal(s2_by_id["orbital-station"]["robot_hours_net"]) * Decimal(7)
    )
    gap_overlap = float(
        sum(Decimal(r["crew_and_unallocated_hours_per_week"]) for r in gap_by_id.values())
        - Decimal("330.1875")
    )
    s3_hours = float(
        sum(Decimal(r["crew_hours"]) for r in site_by_id.values()) - Decimal("330.1875")
    )
    top_gap = float(Decimal(gap_by_id["instrument_operation"]["crew_and_unallocated_hours_per_week"]))
    second_gap = float(Decimal(gap_by_id["liquid_handling"]["crew_and_unallocated_hours_per_week"]))

    base_and_variants = {
        f"{CID}-18:florida-automation-percent": ((florida_pct, 5.0), (moon_pct, 5.0)),
        f"{CID}-18:earth-subsurface-humanoid-excess": ((earth_excess, 1.0), (orbital_excess, 1.0)),
        f"{CID}-18:humanoid-gap-overlap-hours": ((gap_overlap, 10.0), (s3_hours, 10.0)),
        f"{CID}-18:top-humanoid-gap-hours": ((top_gap, 10.0), (second_gap, 10.0)),
    }
    for qid, ((base_exp, base_delta), (var_exp, var_delta)) in base_and_variants.items():
        item = BANK[qid]
        assert item["randomization"]["seeded"] is True
        base_item = resolve_variant(item, "base")
        assert base_item["solution_spec"]["answer"] == pytest.approx(base_exp, abs=1e-4), qid
        assert base_item["prompt"].endswith("Enter the number only.")
        assert grade(base_item, AttemptRequest(response=str(base_exp))).correct, qid
        assert not grade(base_item, AttemptRequest(response=str(base_exp + base_delta))).correct, qid

        variant_item = resolve_variant(item, "alternate-1")
        assert variant_item["solution_spec"]["answer"] == pytest.approx(var_exp, abs=1e-4), qid
        assert variant_item["prompt"].endswith("Enter the number only.")
        assert grade(variant_item, AttemptRequest(response=str(var_exp))).correct, qid
        assert not grade(variant_item, AttemptRequest(response=str(var_exp + var_delta))).correct, qid

    sc_item = BANK[f"{CID}-18:safety-gating-and-overlap"]
    assert [
        i
        for i in range(len(sc_item["options"]))
        if grade(sc_item, AttemptRequest(response=str(i))).correct
    ] == [0]

    ms_item = BANK[f"{CID}-18:crosscheck-and-r0-boundaries"]
    key = ms_item["solution_spec"]["answer"]
    wrong = next(i for i in range(len(ms_item["options"])) if i not in key)
    assert grade(ms_item, AttemptRequest(response=key)).score == pytest.approx(2)
    assert grade(ms_item, AttemptRequest(response=[*key, wrong])).score < 2
    assert grade(ms_item, AttemptRequest(response=[wrong])).score == 0

    lesson_cards = [c for c in CARDS if c["lesson_id"] == f"{CID}-18"]
    assert len(lesson_cards) == 3
    assert {oid for c in lesson_cards for oid in c["objective_ids"]} == {
        f"{CID}-18-objective-1",
        f"{CID}-18-objective-2",
        f"{CID}-18-objective-3",
    }
