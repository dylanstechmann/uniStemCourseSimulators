"""Agriculture/habitat 0.10.0 settlement-002 multi-site bottlenecks extension: CSV replay and boundaries.

Every net resource balance, status classification, site summary rollup, diagnostic
module-scaling ceiling and numeric practice answer below is recomputed independently
from the two vendored synthetic settlement-002 balance CSVs
(`labs/settlement-002-site-summary.csv` and `labs/settlement-002-multisite-balance.csv`).
All nine prior course CSV pins (including `labs/settlement-001-balance.csv`) are checked
unchanged. These are agent-run structural and arithmetic checks, not scientific,
engineering, agronomic, life-support or owner review.
"""

from __future__ import annotations

import csv
import json
import math
from decimal import Decimal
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

SUMMARY_RESOURCE = "labs/settlement-002-site-summary.csv"
BALANCE_RESOURCE = "labs/settlement-002-multisite-balance.csv"
MODULE = COURSE / "modules/12-multi-site-settlement-bottlenecks.md"
LAB = COURSE / "labs/settlement-002-multisite-balance.md"

SUMMARY_CSV_BYTES = 945
SUMMARY_CSV_SHA256 = "69d83fcdc2fd104a902ecb43b885813c4e6a98acb0128f0215e8840536a3f9e5"
BALANCE_CSV_BYTES = 6556
BALANCE_CSV_SHA256 = "69cc79ec72242a33ae59ce1be3ca4ec757ac9fb83f8facecf94d3d624debc133"
SCENARIO_V2_SHA256 = "6ea84242c01b3dfdb44ce62723e6de99651c0ccab531f7f120cfd0ea1b35e9ea"
HUB_COMMIT = "2feab69d06a23e8ac1e15c232879393cad516d17"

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
}

EXPECTED_SITES = [
    "earth-subsurface",
    "moon-subsurface",
    "mars-subsurface",
    "earth-underwater",
    "orbital-station",
    "satellite-platform",
    "sky-island",
]
CREWED_SITES = [s for s in EXPECTED_SITES if s != "satellite-platform"]

SUMMARY_COLUMNS = [
    "site_id",
    "site_tier",
    "applicable_repos",
    "limited_repos",
    "not_applicable_repos",
    "deficit_count",
    "surplus_count",
    "unassessed_resource_count",
    "electricity_net",
    "water_net",
    "crew_hours_net",
    "robot_hours_net",
    "drone_minutes_net",
    "food_kcal_net",
]
BALANCE_COLUMNS = [
    "site_id",
    "site_tier",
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


def load_csv(rel_path: str) -> list[dict[str, str]]:
    with (COURSE / rel_path).open(encoding="utf-8", newline="") as handle:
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


def modules_needed(supply: Decimal, demand: Decimal) -> int | None:
    if demand <= 0:
        return 0
    if supply <= 0:
        return None
    return int(math.ceil(float(demand / supply)))


def fmt_modules(val: int | None) -> str:
    return "n/a" if val is None else str(val)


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
    assert "multi-site settlement bottlenecks" in history_by_version["0.10.0"]["summary"].lower()
    assert "sustainability" in history_by_version["0.10.0"]["summary"].lower()
    assert SUMMARY_RESOURCE in MANIFEST["learner_resources"]
    assert BALANCE_RESOURCE in MANIFEST["learner_resources"]
    assert len(MANIFEST["learner_resources"]) == 28
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-17"
    )
    assert (
        lesson["title"]
        == "Multi-site settlement bottlenecks: Earth, Moon, Mars, underwater, and orbital tradeoffs"
    )
    assert lesson["reading"] == "modules/12-multi-site-settlement-bottlenecks.md"
    assert lesson["objectives"] == [
        f"{CID}-17-objective-1",
        f"{CID}-17-objective-2",
        f"{CID}-17-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-17-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-6"]
    assert OBJECTIVES[f"{CID}-17-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-7"]
    assert OBJECTIVES[f"{CID}-17-objective-3"]["course_outcome_ids"] == [
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    ]

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == f"{CID}-17-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    }

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 13)
    assert week["lesson_ids"] == [f"{CID}-17"]
    assert week["assessment_ids"] == [f"{CID}-17-practice"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "multi-site settlement bottlenecks" in syllabus.lower()


def test_both_csv_pins_all_9_prior_csv_pins_and_every_row_recomputed() -> None:
    summary_bytes = (COURSE / SUMMARY_RESOURCE).read_bytes()
    assert len(summary_bytes) == SUMMARY_CSV_BYTES
    assert sha256(summary_bytes).hexdigest() == SUMMARY_CSV_SHA256

    balance_bytes = (COURSE / BALANCE_RESOURCE).read_bytes()
    assert len(balance_bytes) == BALANCE_CSV_BYTES
    assert sha256(balance_bytes).hexdigest() == BALANCE_CSV_SHA256

    assert len(PRIOR_CSV_PINS) == 9
    for rel_path, expected_sha in PRIOR_CSV_PINS.items():
        assert sha256((COURSE / rel_path).read_bytes()).hexdigest() == expected_sha, rel_path

    summary_rows = load_csv(SUMMARY_RESOURCE)
    balance_rows = load_csv(BALANCE_RESOURCE)
    assert len(summary_rows) == 7
    assert len(balance_rows) == 63
    assert list(summary_rows[0]) == SUMMARY_COLUMNS
    assert list(balance_rows[0]) == BALANCE_COLUMNS
    assert [row["site_id"] for row in summary_rows] == EXPECTED_SITES

    by_site_res: dict[tuple[str, str], dict[str, str]] = {}
    per_site_counts: dict[str, dict[str, int]] = {
        sid: {"deficit": 0, "surplus_or_balanced": 0, "no_assessed_values": 0}
        for sid in EXPECTED_SITES
    }
    for row in balance_rows:
        net, status = classify_row(row)
        assert Decimal(row["net"]) == net, (row["site_id"], row["resource"])
        assert row["status"] == status, (row["site_id"], row["resource"])
        not_assessed = int(row["not_assessed_count"])
        assert row["has_unassessed_gaps"] == ("true" if not_assessed > 0 else "false")
        per_site_counts[row["site_id"]][status] += 1
        by_site_res[(row["site_id"], row["resource"])] = row

    # Cross-check summary rows against the 63 detail rows.
    for srow in summary_rows:
        sid = srow["site_id"]
        app_sum = (
            int(srow["applicable_repos"])
            + int(srow["limited_repos"])
            + int(srow["not_applicable_repos"])
        )
        assert app_sum == 14, sid
        counts = per_site_counts[sid]
        assert int(srow["deficit_count"]) == counts["deficit"], sid
        assert int(srow["surplus_count"]) == counts["surplus_or_balanced"], sid
        assert int(srow["unassessed_resource_count"]) == counts["no_assessed_values"], sid
        assert counts["deficit"] + counts["surplus_or_balanced"] + counts["no_assessed_values"] == 9
        for col, res in (
            ("electricity_net", "electricity_kwh_per_day"),
            ("water_net", "water_l_per_day"),
            ("crew_hours_net", "crew_hours_per_day"),
            ("robot_hours_net", "robot_hours_per_day"),
            ("drone_minutes_net", "drone_flight_minutes_per_day"),
            ("food_kcal_net", "food_kcal_per_day"),
        ):
            assert Decimal(srow[col]) == Decimal(by_site_res[(sid, res)]["net"]), (sid, col)

    # Crew hours flip to surplus on all 6 crewed sites (144 supply) and 0 on satellite-platform.
    for sid in CREWED_SITES:
        crew_row = by_site_res[(sid, "crew_hours_per_day")]
        assert Decimal(crew_row["supply_total"]) == Decimal("144"), sid
        assert Decimal(crew_row["net"]) > 0, sid
        assert crew_row["status"] == "surplus_or_balanced", sid
    sat_crew = by_site_res[("satellite-platform", "crew_hours_per_day")]
    assert Decimal(sat_crew["supply_total"]) == Decimal(0)
    assert Decimal(sat_crew["demand_total"]) == Decimal(0)
    assert Decimal(sat_crew["net"]) == Decimal(0)

    # Oxygen sign flip: Earth (+0.61999) and Moon (+0.199995) surplus -> Mars (-0.030005) deficit;
    # satellite-platform is no_assessed_values (14 not_assessed).
    assert Decimal(by_site_res[("earth-subsurface", "oxygen_kg_per_day")]["net"]) == Decimal("0.61999")
    assert by_site_res[("earth-subsurface", "oxygen_kg_per_day")]["status"] == "surplus_or_balanced"
    assert Decimal(by_site_res[("moon-subsurface", "oxygen_kg_per_day")]["net"]) == Decimal("0.199995")
    assert by_site_res[("moon-subsurface", "oxygen_kg_per_day")]["status"] == "surplus_or_balanced"
    assert Decimal(by_site_res[("mars-subsurface", "oxygen_kg_per_day")]["net"]) == Decimal("-0.030005")
    assert by_site_res[("mars-subsurface", "oxygen_kg_per_day")]["status"] == "deficit"
    sat_o2 = by_site_res[("satellite-platform", "oxygen_kg_per_day")]
    assert sat_o2["status"] == "no_assessed_values"
    assert int(sat_o2["not_assessed_count"]) == 14

    # Environment-driven applicability counts.
    summary_by_site = {r["site_id"]: r for r in summary_rows}
    assert int(summary_by_site["earth-subsurface"]["applicable_repos"]) == 14
    assert int(summary_by_site["moon-subsurface"]["not_applicable_repos"]) == 2
    assert int(summary_by_site["earth-underwater"]["not_applicable_repos"]) == 2
    assert int(summary_by_site["satellite-platform"]["not_applicable_repos"]) == 11

    # Diagnostic module scaling ceilings.
    expected_scaling = {
        "earth-subsurface": (7, 5, 93),
        "moon-subsurface": (8, 5, 49),
        "mars-subsurface": (8, 5, 52),
        "earth-underwater": (5, 2, None),
        "orbital-station": (4, 2, None),
        "satellite-platform": (2, 4, 0),
        "sky-island": (6, 2, None),
    }
    for sid, expected_triple in expected_scaling.items():
        actual = tuple(
            modules_needed(
                Decimal(by_site_res[(sid, res)]["supply_total"]),
                Decimal(by_site_res[(sid, res)]["demand_total"]),
            )
            for res in ("electricity_kwh_per_day", "water_l_per_day", "floor_area_m2")
        )
        assert actual == expected_triple, sid


def test_module_and_lab_show_recomputed_values_and_boundaries() -> None:
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    summary_rows = load_csv(SUMMARY_RESOURCE)
    balance_rows = load_csv(BALANCE_RESOURCE)
    by_site_res = {(r["site_id"], r["resource"]): r for r in balance_rows}

    for srow in summary_rows:
        sid = srow["site_id"]
        app_str = f"{srow['applicable_repos']} / {srow['limited_repos']} / {srow['not_applicable_repos']}"
        def_str = f"{srow['deficit_count']} / {srow['surplus_count']} / {srow['unassessed_resource_count']}"
        md_summary_row = (
            f"| `{sid}` | `{srow['site_tier']}` | {app_str} | {def_str} | "
            f"{srow['electricity_net']} | {srow['water_net']} | {srow['crew_hours_net']} | "
            f"{srow['robot_hours_net']} | {srow['drone_minutes_net']} | {srow['food_kcal_net']} |"
        )
        assert md_summary_row in markdown, md_summary_row

        o2 = by_site_res[(sid, "oxygen_kg_per_day")]
        elec_m = fmt_modules(
            modules_needed(
                Decimal(by_site_res[(sid, "electricity_kwh_per_day")]["supply_total"]),
                Decimal(by_site_res[(sid, "electricity_kwh_per_day")]["demand_total"]),
            )
        )
        water_m = fmt_modules(
            modules_needed(
                Decimal(by_site_res[(sid, "water_l_per_day")]["supply_total"]),
                Decimal(by_site_res[(sid, "water_l_per_day")]["demand_total"]),
            )
        )
        floor_m = fmt_modules(
            modules_needed(
                Decimal(by_site_res[(sid, "floor_area_m2")]["supply_total"]),
                Decimal(by_site_res[(sid, "floor_area_m2")]["demand_total"]),
            )
        )
        md_o2_row = (
            f"| `{sid}` | {o2['supply_total']} | {o2['demand_total']} | {o2['net']} | "
            f"`{o2['status']}` | {elec_m} | {water_m} | {floor_m} |"
        )
        assert md_o2_row in markdown, md_o2_row

        lab_row = (
            f"| `{sid}` | {app_str} | {def_str} | {srow['crew_hours_net']} | "
            f"{o2['net']} | `{o2['status']}` | {elec_m} | {water_m} | {floor_m} |"
        )
        assert lab_row in lab, lab_row

    assert len(markdown.split()) >= 400 and len(lab.split()) >= 300
    for doc in (markdown, lab):
        assert "synthetic" in doc.lower()
        assert "unreviewed" in doc and "formative-only" in doc
        assert "BG-001..015" in doc and "UNRESOLVED" in doc
        assert "deep-space-ship" in doc and "deferred" in doc
        assert "not_assessed" in doc
        assert "not independent replicates" in doc
        assert SUMMARY_CSV_SHA256 in doc
        assert BALANCE_CSV_SHA256 in doc
        assert SCENARIO_V2_SHA256 in doc
        assert HUB_COMMIT in doc


def test_resources_are_served_byte_for_byte_and_links_resolve() -> None:
    repository = ContentRepository(ROOT / "content")
    for rel_path in (SUMMARY_RESOURCE, BALANCE_RESOURCE):
        payload = (COURSE / rel_path).read_bytes()
        assert repository.learner_resource(CID, rel_path) == payload

    lesson = repository.lesson(CID, f"{CID}-17").markdown
    assert f"/api/v1/courses/{CID}/resources/{SUMMARY_RESOURCE}" in lesson
    assert f"/api/v1/courses/{CID}/resources/{BALANCE_RESOURCE}" in lesson
    assert f"#/course/{CID}/lesson/{CID}-16" in lesson
    assert f"#/course/{CID}/lesson/{CID}-15" in lesson

    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "version 0.16.1" in crosswalk
    assert "Multi-site settlement bottlenecks" in crosswalk
    assert "deep-space-ship" in crosswalk


def test_source_map_and_registry_module_11_link_only() -> None:
    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 16
    entry = next(item for item in mapping["modules"] if item["module_id"] == f"{CID}-module-11")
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
        assert f"{CID}-module-11" in source["mapped_modules"]


def test_new_objectives_have_questions_cards_and_assessment_links() -> None:
    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-17"
    )
    for oid in lesson["objectives"]:
        assert any(oid in item["objective_ids"] for item in BANK.values()), oid
        assert any(oid in card["objective_ids"] for card in CARDS), oid
    for question_id in lesson["question_ids"]:
        assert question_id in BANK
        assert BANK[question_id]["provenance"]["kind"] == "original"
        assert "synthetic" in BANK[question_id]["provenance"]["modifications"][0]
        assert (
            "no external problem, code or dataset imported"
            in BANK[question_id]["provenance"]["modifications"][0]
        )
    for card_id in lesson["card_ids"]:
        card = next(item for item in CARDS if item["id"] == card_id)
        assert card["lesson_id"] == f"{CID}-17"
        assert card["license"] == "CC-BY-4.0"


def test_grader_accepts_recomputed_numeric_answers_and_rejects_perturbations() -> None:
    summary_by_site = {r["site_id"]: r for r in load_csv(SUMMARY_RESOURCE)}
    by_site_res = {(r["site_id"], r["resource"]): r for r in load_csv(BALANCE_RESOURCE)}

    mars_o2_net, _ = classify_row(by_site_res[("mars-subsurface", "oxygen_kg_per_day")])
    earth_crew_net, _ = classify_row(by_site_res[("earth-subsurface", "crew_hours_per_day")])
    mars_elec_row = by_site_res[("mars-subsurface", "electricity_kwh_per_day")]
    mars_elec_mods = modules_needed(
        Decimal(mars_elec_row["supply_total"]),
        Decimal(mars_elec_row["demand_total"]),
    )
    sat_na_repos = int(summary_by_site["satellite-platform"]["not_applicable_repos"])

    numeric = {
        f"{CID}-17:mars-oxygen-net": (float(mars_o2_net), 0.01),
        f"{CID}-17:earth-crew-hours-net": (float(earth_crew_net), 0.5),
        f"{CID}-17:mars-electricity-modules": (float(mars_elec_mods or 0), -1.0),
        f"{CID}-17:satellite-not-applicable-repos": (float(sat_na_repos), 1.0),
    }

    for question_id, (expected, delta) in numeric.items():
        item = BANK[question_id]
        assert item["solution_spec"]["answer"] == pytest.approx(expected, abs=1e-9), question_id
        assert item["prompt"].endswith("Enter the number only.")
        assert grade(item, AttemptRequest(response=str(expected))).correct, question_id
        assert not grade(item, AttemptRequest(response=str(expected + delta))).correct, question_id

    for item in BANK.values():
        if item["id"].startswith(f"{CID}-17:") and item["type"] == "single_choice":
            accepted = [
                index
                for index in range(len(item["options"]))
                if grade(item, AttemptRequest(response=str(index))).correct
            ]
            assert accepted == [item["solution_spec"]["answer"]], item["id"]
        elif item["id"].startswith(f"{CID}-17:") and item["type"] == "multiple_select":
            key = item["solution_spec"]["answer"]
            wrong = next(index for index in range(len(item["options"])) if index not in key)
            assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2)
            assert grade(item, AttemptRequest(response=[*key, wrong])).score < 2
            assert grade(item, AttemptRequest(response=[wrong])).score == 0
