"""Agriculture/habitat 0.13.0 settlement-005 consolidation, targeted fleet-relief & energy-thermal overlay tests.

Every 14-repository nine-site weekly rollup, dual settlement-002 baseline crosscheck,
four-scenario counterfactual CAP-INC replay, targeted 3-site vs full 8-site charging
and fabrication-bay displacement comparison, rural Florida wet-season compound midday
stress calculation, 14-repo deep-space-ship Ledger 1/2/4 sensitivity delta, base numeric
answer and authored alternate-1 variant below is recomputed independently from the three
vendored synthetic settlement-005 CSVs (`labs/settlement-005-site-summary.csv`,
`labs/settlement-005-counterfactual-cap-inc.csv` and
`labs/settlement-005-energy-thermal-overlay.csv`). All seventeen prior course CSV pins
and frozen Phase-2 `examples/settlement-005/operations-contribution.json` are checked
unchanged. These are agent-run structural and arithmetic checks, not scientific,
engineering, flight, microgrid, robotic, life-support or owner review.
"""

from __future__ import annotations

import csv
import json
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

SITE_SUMMARY_RESOURCE = "labs/settlement-005-site-summary.csv"
CAP_INC_RESOURCE = "labs/settlement-005-counterfactual-cap-inc.csv"
OVERLAY_RESOURCE = "labs/settlement-005-energy-thermal-overlay.csv"
MODULE = COURSE / "modules/15-portfolio-consolidation-targeted-relief-and-microgrid-stress.md"
LAB = COURSE / "labs/settlement-005-consolidation-and-targeted-relief.md"

SITE_SUMMARY_BYTES = 1841
SITE_SUMMARY_SHA256 = (
    "e81a89b9531c046f522dccbdb310d5dde5e80d1d0f9692a23ff97f3fc81e0c98"
)
CAP_INC_BYTES = 9175
CAP_INC_SHA256 = (
    "2bdaa2ff855fbb68b980bcdedbb961bbfa1a27d60372391f6ccf218fec711ba4"
)
OVERLAY_BYTES = 4311
OVERLAY_SHA256 = (
    "ddea3d440b0652ba734f93030590a1f3311d415f5f1f3940abb4d1ea7c190df3"
)
SCENARIO_V5_SHA256 = (
    "0be359efe13d7fd471f9e825d8a384507638dda0080895e984ff94ad61611217"
)
HUB_PHASE3_COMMIT = "77cce813e8e77cc1556fadc1c169bbdbab8464cf"
PHASE2_S5_CONTRIB_BYTES = 12562
PHASE2_S5_CONTRIB_SHA256 = (
    "f5844d019219c004a1c415730a5aae2612784c18655136823074d26c43857fde"
)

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
    "labs/settlement-003-site-summary.csv": "5d8506448738a1e22b480001dc7b0a85fac595ae87d881731caa9fc5fa060d74",
    "labs/settlement-003-humanoid-gaps.csv": "da9fdaae2195b0ce57226c4e484b043a212aa7acfdc6830b1498e79aae0b6605",
    "labs/settlement-003-task-assignments.csv": "0e73d982f5144aea876083c8b609c3e941a16a8ce5a08a9a8041407f1d7d1d12",
    "labs/settlement-004-deep-space-ledgers.csv": "d74f01ba36f5a07f094bfa60ea0c5212a9f37fa6e86b2c90c53f2304d7dad22a",
    "labs/settlement-004-site-summary.csv": "14bfa63719dc28f845a0505269a60aeffb91675e274f39c168cc789db6f5aac2",
    "labs/settlement-004-counterfactual-cap-inc.csv": "dda2488f7ee05d3e9878482934e469fc5c8245400f486cda65e166008ebf0776",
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


def test_manifest_version_history_lesson_20_and_assessment() -> None:
    assert MANIFEST["version"] == "0.16.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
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
    assert "portfolio consolidation" in history_by_version["0.13.0"]["summary"].lower()
    assert "targeted 3-site" in history_by_version["0.13.0"]["summary"].lower()
    assert "sustainability" in history_by_version["0.13.0"]["summary"].lower()
    for rel_path in (SITE_SUMMARY_RESOURCE, CAP_INC_RESOURCE, OVERLAY_RESOURCE):
        assert rel_path in MANIFEST["learner_resources"]
    assert len(MANIFEST["learner_resources"]) == 28
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-20"
    )
    assert (
        lesson["title"]
        == "Portfolio consolidation (20 → 14 repos), targeted 3-site fleet relief, unified workshop spares & compound microgrid stress"
    )
    assert (
        lesson["reading"]
        == "modules/15-portfolio-consolidation-targeted-relief-and-microgrid-stress.md"
    )
    assert lesson["objectives"] == [
        f"{CID}-20-objective-1",
        f"{CID}-20-objective-2",
        f"{CID}-20-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-20-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-6"]
    assert OBJECTIVES[f"{CID}-20-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-7"]
    assert OBJECTIVES[f"{CID}-20-objective-3"]["course_outcome_ids"] == [
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    ]

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == f"{CID}-20-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    }

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 16)
    assert week["lesson_ids"] == [f"{CID}-20"]
    assert week["assessment_ids"] == [f"{CID}-20-practice"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "settlement-005-energy-thermal-overlay.csv" in syllabus


def test_vendored_csv_pins_and_independent_settlement_005_replay() -> None:
    for rel_path, expected_bytes, expected_sha in (
        (SITE_SUMMARY_RESOURCE, SITE_SUMMARY_BYTES, SITE_SUMMARY_SHA256),
        (CAP_INC_RESOURCE, CAP_INC_BYTES, CAP_INC_SHA256),
        (OVERLAY_RESOURCE, OVERLAY_BYTES, OVERLAY_SHA256),
    ):
        raw = (COURSE / rel_path).read_bytes()
        assert len(raw) == expected_bytes, rel_path
        assert sha256(raw).hexdigest() == expected_sha, rel_path
        assert b"\r" not in raw, rel_path

    assert len(PRIOR_CSV_PINS) == 17
    for rel_path, expected_sha in PRIOR_CSV_PINS.items():
        assert sha256((COURSE / rel_path).read_bytes()).hexdigest() == expected_sha, rel_path

    # Frozen Phase-2 examples/settlement-005/operations-contribution.json untouched.
    phase2_raw = (ROOT / "examples/settlement-005/operations-contribution.json").read_bytes()
    assert len(phase2_raw) == PHASE2_S5_CONTRIB_BYTES
    assert sha256(phase2_raw).hexdigest() == PHASE2_S5_CONTRIB_SHA256

    # 1. Nine-site 14-repo summary + dual settlement-002 crosscheck
    site_rows = load_csv(SITE_SUMMARY_RESOURCE)
    assert [r["site_id"] for r in site_rows] == EXPECTED_SITES
    assert sum(int(r["task_unit_count"]) for r in site_rows) == 270
    assert sum(Decimal(r["total_demand_hours"]) for r in site_rows) == Decimal("718.152354")
    assert sum(Decimal(r["automated_hours"]) for r in site_rows) == Decimal("347.652354")
    assert sum(Decimal(r["crew_hours"]) for r in site_rows) == Decimal("370.5")
    assert sum(Decimal(r["s2_or_lower_crew_and_unallocated_hours"]) for r in site_rows) == Decimal("219.5")
    assert sum(Decimal(r["s3_crew_hours"]) for r in site_rows) == Decimal("151")
    assert sum(Decimal(r["fabrication_bay_hours"]) for r in site_rows) == Decimal("48.152354")
    for r in site_rows:
        assert Decimal(r["unallocated_hours"]) == Decimal(0), r["site_id"]
        assert Decimal(r["total_demand_hours"]) == Decimal(r["automated_hours"]) + Decimal(r["crew_hours"]), r["site_id"]
        assert Decimal(r["crew_hours"]) == Decimal(r["s2_or_lower_crew_and_unallocated_hours"]) + Decimal(r["s3_crew_hours"]), r["site_id"]

    assert sorted(
        r["site_id"]
        for r in site_rows
        if r["settlement_002_frozen_crosscheck_status"] == "exceeds_settlement_002_surplus"
    ) == ["earth-subsurface", "orbital-station"]
    adj_within = [
        r["site_id"]
        for r in site_rows
        if r["settlement_002_adjusted_14_repo_status"] == "within_active_14_repo_adjusted_surplus"
    ]
    adj_no_base = [
        r["site_id"]
        for r in site_rows
        if r["settlement_002_adjusted_14_repo_status"] == "no_baseline"
    ]
    assert len(adj_within) == 7
    assert sorted(adj_no_base) == ["deep-space-ship", "earth-surface-rural-florida"]

    # 2. Four-scenario counterfactual CAP-INC replay (40 rows)
    cap_rows = load_csv(CAP_INC_RESOURCE)
    assert len(cap_rows) == 40
    for row in cap_rows:
        assert row["counterfactual_simulation_only"] == "true"
        assert row["readiness"] == "R0"
        assert row["physical_operation_authorized"] == "false"
        assert row["sterile_fluid_path"] == "false"
        assert row["gates_status"] == "BG-001..015 UNRESOLVED"
        assert Decimal(row["unallocated_hours"]) == Decimal(0)
        assert Decimal(row["total_demand_hours"]) == Decimal(row["automated_hours"]) + Decimal(row["crew_hours"])

    by_scen: dict[str, dict[str, dict[str, str]]] = {}
    for row in cap_rows:
        by_scen.setdefault(row["scenario_name"], {})[row["site_id"]] = row

    assert set(by_scen) == {
        "baseline_r0",
        "post_cap_inc_same_fleet",
        "post_cap_inc_targeted_fleet_relief",
        "post_cap_inc_full_fleet_relief",
    }
    for sc_name, sc_map in by_scen.items():
        site_only = [sc_map[sid] for sid in EXPECTED_SITES]
        pt = sc_map["PORTFOLIO_TOTAL"]
        for col in (
            "total_demand_hours",
            "automated_hours",
            "crew_hours",
            "s2_or_lower_crew_and_unallocated_hours",
            "s3_crew_hours",
            "humanoid_capacity_hours",
            "humanoid_added_capacity_hours_vs_baseline",
            "humanoid_allocated_hours",
            "fabrication_bay_allocated_hours",
            "pocket_pal_capacity_charging_kwh_per_week",
            "pocket_pal_allocated_charging_kwh_per_week",
        ):
            assert sum(Decimal(r[col]) for r in site_only) == Decimal(pt[col]), (sc_name, col)

    sat_same = [
        sid
        for sid in EXPECTED_SITES
        if by_scen["post_cap_inc_same_fleet"][sid]["humanoid_saturated"] == "true"
    ]
    sat_targeted = [
        sid
        for sid in EXPECTED_SITES
        if by_scen["post_cap_inc_targeted_fleet_relief"][sid]["humanoid_saturated"] == "true"
    ]
    assert sat_same == ["moon-subsurface", "mars-subsurface", "orbital-station"]
    assert sat_targeted == []

    pt_same = by_scen["post_cap_inc_same_fleet"]["PORTFOLIO_TOTAL"]
    pt_targ = by_scen["post_cap_inc_targeted_fleet_relief"]["PORTFOLIO_TOTAL"]
    pt_full = by_scen["post_cap_inc_full_fleet_relief"]["PORTFOLIO_TOTAL"]
    assert Decimal(pt_same["s2_or_lower_crew_and_unallocated_hours"]) == Decimal("23.819993")
    assert Decimal(pt_targ["humanoid_added_capacity_hours_vs_baseline"]) == Decimal("105")
    assert Decimal(pt_full["humanoid_added_capacity_hours_vs_baseline"]) == Decimal("294")
    assert Decimal(pt_targ["s2_or_lower_crew_and_unallocated_hours"]) == Decimal("0")
    assert Decimal(pt_targ["crew_hours"]) == Decimal("151")
    assert Decimal(pt_full["crew_hours"]) == Decimal("151")
    assert Decimal(pt_targ["crew_hours_freed_vs_baseline"]) == Decimal("219.5")
    assert Decimal(pt_full["crew_hours_freed_vs_baseline"]) == Decimal("219.5")
    assert Decimal(pt_targ["fabrication_bay_allocated_hours"]) - Decimal(pt_full["fabrication_bay_allocated_hours"]) == Decimal("48")
    assert Decimal(pt_full["pocket_pal_capacity_charging_kwh_per_week"]) - Decimal(pt_targ["pocket_pal_capacity_charging_kwh_per_week"]) == Decimal("378")
    assert Decimal(pt_full["pocket_pal_allocated_charging_kwh_per_week"]) - Decimal(pt_targ["pocket_pal_allocated_charging_kwh_per_week"]) == Decimal("96")

    # 3. Site-specific energy-thermal overlay (10 rows)
    ov_rows = load_csv(OVERLAY_RESOURCE)
    assert len(ov_rows) == 10
    ov_by_site = {r["site_id"]: r for r in ov_rows}

    fl = ov_by_site["earth-surface-rural-florida"]
    assert Decimal(fl["oce_workshop_ref_kwh_d"]) == Decimal("5.65")
    assert Decimal(fl["florida_curtailed_wet_kwh_d"]) == Decimal("78")
    assert Decimal(fl["florida_compound_midday_base_kwh_d"]) == Decimal("31.351548")
    assert Decimal(fl["florida_compound_midday_plus1_kwh_d"]) == Decimal("43.351548")
    assert Decimal(fl["pocket_pal_targeted_vs_full_cap_savings_kwh_wk"]) == Decimal("84")

    ds = ov_by_site["deep-space-ship"]
    assert Decimal(ds["deep_space_primary_heat_kw_v2"]) - Decimal(ds["deep_space_primary_heat_kw_14_repo"]) == Decimal("0.291198")
    assert Decimal(ds["deep_space_aug_heat_kw_v2"]) - Decimal(ds["deep_space_aug_heat_kw_14_repo"]) == Decimal("0.293794")
    assert Decimal(ds["deep_space_water_l_d_v2"]) - Decimal(ds["deep_space_water_l_d_14_repo"]) == Decimal("0.5192")
    assert Decimal(ds["deep_space_margin_50k_aug_kw_14_repo"]) == Decimal("-1.337461")

    pt_ov = ov_by_site["PORTFOLIO_TOTAL"]
    assert Decimal(pt_ov["pocket_pal_targeted_vs_full_cap_savings_kwh_wk"]) == Decimal("378")
    assert Decimal(pt_ov["pocket_pal_targeted_vs_full_alloc_savings_kwh_wk"]) == Decimal("96")
    for non_summable in (
        "settlement_002_elec_supply_kwh_d",
        "settlement_002_elec_demand_kwh_d",
        "oce_workshop_ref_kwh_d",
        "florida_compound_midday_base_kwh_d",
        "deep_space_primary_heat_kw_14_repo",
    ):
        assert pt_ov[non_summable] == "", non_summable


def test_reading_lab_resources_source_map_and_registry() -> None:
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 900 and len(lab.split()) >= 450
    for doc in (markdown, lab):
        for token in (
            "synthetic",
            "unreviewed",
            "formative-only",
            "718.152354",
            "151",
            "64.29%",
            "378",
            "96",
            "48",
            "within_active_14_repo_adjusted_surplus",
            "31.351548",
            "43.351548",
            "78",
            "15.360326",
            "185.9625",
            "238.095238",
            "physical_flight_ready=false",
            "habitability_assessed=false",
            "physical_operation_authorized=false",
            "sterile_fluid_path=false",
            "BG-001..015",
            "UNRESOLVED",
            "not_assessed",
            "not independent replicates",
            SITE_SUMMARY_SHA256,
            CAP_INC_SHA256,
            OVERLAY_SHA256,
            SCENARIO_V5_SHA256,
            HUB_PHASE3_COMMIT,
        ):
            assert token in doc, token
        assert "/workspace/" not in doc

    repository = ContentRepository(ROOT / "content")
    for rel_path in (SITE_SUMMARY_RESOURCE, CAP_INC_RESOURCE, OVERLAY_RESOURCE):
        payload = (COURSE / rel_path).read_bytes()
        assert repository.learner_resource(CID, rel_path) == payload

    rendered = repository.lesson(CID, f"{CID}-20").markdown
    for rel_path in (SITE_SUMMARY_RESOURCE, CAP_INC_RESOURCE, OVERLAY_RESOURCE):
        assert f"/api/v1/courses/{CID}/resources/{rel_path}" in rendered
    assert f"#/course/{CID}/lesson/{CID}-19" in rendered
    assert f"#/course/{CID}/lesson/{CID}-17" in rendered
    assert f"#/course/{CID}/lesson/{CID}-15" in rendered
    assert "#/course/geroscience/lesson/geroscience-24" in rendered

    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 16
    entry = next(item for item in mapping["modules"] if item["module_id"] == f"{CID}-module-14")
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
        assert f"{CID}-module-14" in src["mapped_modules"]


def test_lesson_20_questions_authored_variants_cards_and_grader() -> None:
    cap_pt = {
        r["scenario_name"]: r
        for r in load_csv(CAP_INC_RESOURCE)
        if r["site_id"] == "PORTFOLIO_TOTAL"
    }
    ov_by_site = {r["site_id"]: r for r in load_csv(OVERLAY_RESOURCE)}
    fl = ov_by_site["earth-surface-rural-florida"]
    ds = ov_by_site["deep-space-ship"]

    full_add_kwh = Decimal(cap_pt["post_cap_inc_full_fleet_relief"]["pocket_pal_capacity_charging_kwh_per_week"]) - Decimal(
        cap_pt["baseline_r0"]["pocket_pal_capacity_charging_kwh_per_week"]
    )
    targ_add_kwh = Decimal(cap_pt["post_cap_inc_targeted_fleet_relief"]["pocket_pal_capacity_charging_kwh_per_week"]) - Decimal(
        cap_pt["baseline_r0"]["pocket_pal_capacity_charging_kwh_per_week"]
    )
    cap_save_pct = float((full_add_kwh - targ_add_kwh) / full_add_kwh * Decimal(100))
    alloc_save_kwh = float(
        Decimal(cap_pt["post_cap_inc_full_fleet_relief"]["pocket_pal_allocated_charging_kwh_per_week"])
        - Decimal(cap_pt["post_cap_inc_targeted_fleet_relief"]["pocket_pal_allocated_charging_kwh_per_week"])
    )

    fl_base_pct = float(Decimal(fl["florida_compound_midday_base_kwh_d"]) / Decimal(fl["florida_curtailed_wet_kwh_d"]) * Decimal(100))
    fl_plus1_pct = float(Decimal(fl["florida_compound_midday_plus1_kwh_d"]) / Decimal(fl["florida_curtailed_wet_kwh_d"]) * Decimal(100))

    ds_heat_delta = float(Decimal(ds["deep_space_primary_heat_kw_v2"]) - Decimal(ds["deep_space_primary_heat_kw_14_repo"]))
    ds_water_delta = float(Decimal(ds["deep_space_water_l_d_v2"]) - Decimal(ds["deep_space_water_l_d_14_repo"]))

    fab_disp = float(
        Decimal(cap_pt["post_cap_inc_targeted_fleet_relief"]["fabrication_bay_allocated_hours"])
        - Decimal(cap_pt["post_cap_inc_full_fleet_relief"]["fabrication_bay_allocated_hours"])
    )
    same_overflow = float(
        Decimal(cap_pt["post_cap_inc_same_fleet"]["crew_hours"])
        - Decimal(cap_pt["post_cap_inc_same_fleet"]["s3_crew_hours"])
    )

    base_and_variants = {
        f"{CID}-20:targeted-relief-charging-savings": ((cap_save_pct, 5.0), (alloc_save_kwh, 5.0)),
        f"{CID}-20:florida-compound-midday-share": ((fl_base_pct, 5.0), (fl_plus1_pct, 5.0)),
        f"{CID}-20:deep-space-thermal-delta": ((ds_heat_delta, 0.1), (ds_water_delta, 0.1)),
        f"{CID}-20:fabrication-bay-displacement": ((fab_disp, 5.0), (same_overflow, 2.0)),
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

    sc_item = BANK[f"{CID}-20:dual-crosscheck-and-targeted-relief"]
    assert [
        i
        for i in range(len(sc_item["options"]))
        if grade(sc_item, AttemptRequest(response=str(i))).correct
    ] == [0]

    ms_item = BANK[f"{CID}-20:consolidation-and-overlay-boundaries"]
    key = ms_item["solution_spec"]["answer"]
    wrong = next(i for i in range(len(ms_item["options"])) if i not in key)
    assert grade(ms_item, AttemptRequest(response=key)).score == pytest.approx(2)
    assert grade(ms_item, AttemptRequest(response=[*key, wrong])).score < 2
    assert grade(ms_item, AttemptRequest(response=[wrong])).score == 0

    lesson_cards = [c for c in CARDS if c["lesson_id"] == f"{CID}-20"]
    assert len(lesson_cards) == 3
    assert {oid for c in lesson_cards for oid in c["objective_ids"]} == {
        f"{CID}-20-objective-1",
        f"{CID}-20-objective-2",
        f"{CID}-20-objective-3",
    }
