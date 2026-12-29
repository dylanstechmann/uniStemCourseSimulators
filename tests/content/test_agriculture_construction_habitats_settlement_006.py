"""Agriculture/habitat 0.14.0 settlement-006 physical-closure, stationary-first & storm-sizing tests.

Every deep-space passive 290 K radiator vs heat-pump trade, water-matched O2 recovery
break-even vs pure chemical CO2 stoichiometric ceiling, 6-habitat electrical bus closure
metric, stationary-first Allocator v4 vs legacy standard comparison (65/0/6/102 kWh/wk
saved, 0 fab -> hum cannibalization, 0 crew delta), Florida storm-resilience battery
sizing & Nutrient salt B logistics ROP check, base numeric answer and authored
alternate-1 variant below is recomputed independently from the four vendored synthetic
settlement-006 CSVs (`labs/settlement-006-site-summary.csv`,
`labs/settlement-006-closure-trade-summary.csv`,
`labs/settlement-006-energy-thermal-overlay.csv` and
`labs/settlement-006-counterfactual-cap-inc.csv`). All twenty prior course CSV pins and
frozen Phase-2 `examples/settlement-006/operations-contribution.json` are checked
unchanged. These are agent-run structural and arithmetic checks, not scientific,
engineering, flight, nuclear, microgrid, agronomic, robotic, life-support or owner
review.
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

SITE_SUMMARY_RESOURCE = "labs/settlement-006-site-summary.csv"
CLOSURE_RESOURCE = "labs/settlement-006-closure-trade-summary.csv"
OVERLAY_RESOURCE = "labs/settlement-006-energy-thermal-overlay.csv"
CAP_INC_RESOURCE = "labs/settlement-006-counterfactual-cap-inc.csv"
MODULE = COURSE / "modules/16-radiator-o2-bus-closure-and-florida-storm-sizing.md"
LAB = COURSE / "labs/settlement-006-closure-trades-and-storm-sizing.md"

SITE_SUMMARY_BYTES = 2203
SITE_SUMMARY_SHA256 = (
    "1b05b34a101a60f4ce982014cd9f19d3675774213e8256dca9b7b25a39923a34"
)
CLOSURE_BYTES = 8409
CLOSURE_SHA256 = (
    "35b575569169488e8d92e5d7fadd0c59c5988b72dbea6f9f9d8eb27b41210338"
)
OVERLAY_BYTES = 5981
OVERLAY_SHA256 = (
    "91258a6c29a733860122159c8f7932dad87f58c2677cd7331429af1a7cfe512c"
)
CAP_INC_BYTES = 11704
CAP_INC_SHA256 = (
    "bc39b6f51908caf6dbcbe7c8473b204e8fa582f126d1e1a22d8274f9923d794f"
)
SCENARIO_V6_SHA256 = (
    "ede4fbba0218b1fc2a05c4cf329e0730f952c81094161a45395d13ed16e92ff8"
)
PHASE2_S6_CONTRIB_BYTES = 13805
PHASE2_S6_CONTRIB_SHA256 = (
    "693ce394de8746cabfbd19a4f27fcecad0f8945216817853832ec8b391498a6d"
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
    "labs/settlement-005-site-summary.csv": "e81a89b9531c046f522dccbdb310d5dde5e80d1d0f9692a23ff97f3fc81e0c98",
    "labs/settlement-005-counterfactual-cap-inc.csv": "2bdaa2ff855fbb68b980bcdedbb961bbfa1a27d60372391f6ccf218fec711ba4",
    "labs/settlement-005-energy-thermal-overlay.csv": "ddea3d440b0652ba734f93030590a1f3311d415f5f1f3940abb4d1ea7c190df3",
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


def test_manifest_version_history_lesson_21_and_assessment() -> None:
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
    assert "radiator" in history_by_version["0.14.0"]["summary"].lower()
    assert "storm-resilience" in history_by_version["0.14.0"]["summary"].lower()
    assert "sustainability" in history_by_version["0.14.0"]["summary"].lower()

    for rel_path in (
        SITE_SUMMARY_RESOURCE,
        CLOSURE_RESOURCE,
        OVERLAY_RESOURCE,
        CAP_INC_RESOURCE,
    ):
        assert rel_path in MANIFEST["learner_resources"]
    assert len(MANIFEST["learner_resources"]) == 28
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-21"
    )
    assert (
        lesson["title"]
        == "Radiator area, O₂ closure, 6-habitat electrical bus closure & Florida storm-resilience sizing"
    )
    assert (
        lesson["reading"]
        == "modules/16-radiator-o2-bus-closure-and-florida-storm-sizing.md"
    )
    assert lesson["objectives"] == [
        f"{CID}-21-objective-1",
        f"{CID}-21-objective-2",
        f"{CID}-21-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-21-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-6"]
    assert OBJECTIVES[f"{CID}-21-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-7"]
    assert OBJECTIVES[f"{CID}-21-objective-3"]["course_outcome_ids"] == [
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    ]

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == f"{CID}-21-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    }

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 17)
    assert week["lesson_ids"] == [f"{CID}-21"]
    assert week["assessment_ids"] == [f"{CID}-21-practice"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "settlement-006-closure-trade-summary.csv" in syllabus


def test_vendored_csv_pins_and_independent_settlement_006_replay() -> None:
    for rel_path, expected_bytes, expected_sha in (
        (SITE_SUMMARY_RESOURCE, SITE_SUMMARY_BYTES, SITE_SUMMARY_SHA256),
        (CLOSURE_RESOURCE, CLOSURE_BYTES, CLOSURE_SHA256),
        (OVERLAY_RESOURCE, OVERLAY_BYTES, OVERLAY_SHA256),
        (CAP_INC_RESOURCE, CAP_INC_BYTES, CAP_INC_SHA256),
    ):
        raw = (COURSE / rel_path).read_bytes()
        assert len(raw) == expected_bytes, rel_path
        assert sha256(raw).hexdigest() == expected_sha, rel_path
        assert b"\r" not in raw, rel_path

    assert len(PRIOR_CSV_PINS) == 20
    for rel_path, expected_sha in PRIOR_CSV_PINS.items():
        assert sha256((COURSE / rel_path).read_bytes()).hexdigest() == expected_sha, rel_path

    # Frozen Phase-2 examples/settlement-006/operations-contribution.json untouched.
    phase2_raw = (ROOT / "examples/settlement-006/operations-contribution.json").read_bytes()
    assert len(phase2_raw) == PHASE2_S6_CONTRIB_BYTES
    assert sha256(phase2_raw).hexdigest() == PHASE2_S6_CONTRIB_SHA256

    # 1. Nine-site stationary-first baseline summary
    site_rows = load_csv(SITE_SUMMARY_RESOURCE)
    assert [r["site_id"] for r in site_rows] == EXPECTED_SITES
    assert all(r["primary_tie_break_mode"] == "prefer_non_humanoid_stationary_first" for r in site_rows)
    assert sum(int(r["task_unit_count"]) for r in site_rows) == 283
    assert sum(Decimal(r["total_demand_hours"]) for r in site_rows) == Decimal("722.902354")
    assert sum(Decimal(r["automated_hours"]) for r in site_rows) == Decimal("352.402354")
    assert sum(Decimal(r["crew_hours"]) for r in site_rows) == Decimal("370.5")
    assert sum(Decimal(r["s2_or_lower_crew_and_unallocated_hours"]) for r in site_rows) == Decimal("219.5")
    assert sum(Decimal(r["s3_crew_hours"]) for r in site_rows) == Decimal("151")
    assert sum(Decimal(r["humanoid_hours"]) for r in site_rows) == Decimal("76")
    assert sum(Decimal(r["fabrication_bay_hours"]) for r in site_rows) == Decimal("80.652354")
    assert [
        r["site_id"]
        for r in site_rows
        if r["settlement_002_frozen_crosscheck_status"] == "exceeds_settlement_002_surplus"
    ] == ["orbital-station"]
    assert sum(
        1
        for r in site_rows
        if r["settlement_002_adjusted_14_repo_status"] == "within_active_14_repo_adjusted_surplus"
    ) == 7

    # 2. Closure trade summary (20 rows)
    closure_rows = load_csv(CLOSURE_RESOURCE)
    assert len(closure_rows) == 20
    for r in closure_rows:
        assert r["physical_flight_ready"] == "false"
        assert r["habitability_assessed"] == "false"
        assert r["sustainability"] == "not_assessed"
        assert r["gates_status"] == "BG-001..015 UNRESOLVED"

    by_case = {r["site_or_case_id"]: r for r in closure_rows}
    assert Decimal(by_case["deep_space_cruise_nominal_50K"]["primary_metric_value"]) == Decimal("53.926833")
    assert Decimal(by_case["sunlit_near_planet_conservative_200K"]["primary_metric_value"]) == Decimal("69.630994")
    assert Decimal(by_case["warm_planetary_high_beta_stress_240K"]["primary_metric_value"]) == Decimal("101.483921")
    assert Decimal(by_case["sunlit_near_planet_conservative_200K"]["secondary_metric_value"]) == Decimal("196.309938")
    assert Decimal(by_case["warm_planetary_high_beta_stress_240K"]["secondary_metric_value"]) == Decimal("514.839214")
    for hp in ("heat_pump_lift_300k", "heat_pump_lift_315k", "heat_pump_lift_330k"):
        assert "passive_290k_dominates=true" in by_case[hp]["boundary_or_conclusion"]
    assert Decimal(by_case["water_matched_breakeven"]["primary_metric_value"]) == Decimal("53.878348")
    assert Decimal(by_case["water_matched_breakeven"]["secondary_metric_value"]) == Decimal("258.116556")
    assert "exceeds_co2_stoich=true" in by_case["above_co2_stoich_85pct"]["boundary_or_conclusion"]
    assert "non_co2_o2=0.383882 kg/d" in by_case["above_co2_stoich_85pct"]["boundary_or_conclusion"]
    assert Decimal(by_case["tank_only_50pct_o2_to_match_75pct_water"]["primary_metric_value"]) == Decimal("252.268603")

    # 3. Four-scenario counterfactual CAP-INC replay (40 rows)
    cap_rows = load_csv(CAP_INC_RESOURCE)
    assert len(cap_rows) == 40
    by_scen: dict[str, dict[str, dict[str, str]]] = {}
    for row in cap_rows:
        assert row["primary_tie_break_mode"] == "prefer_non_humanoid_stationary_first"
        assert row["counterfactual_simulation_only"] == "true"
        assert row["readiness"] == "R0"
        assert row["physical_operation_authorized"] == "false"
        assert row["sterile_fluid_path"] == "false"
        assert row["gates_status"] == "BG-001..015 UNRESOLVED"
        assert Decimal(row["crew_delta_vs_legacy_standard_hours"]) == Decimal(0)
        by_scen.setdefault(row["scenario_name"], {})[row["site_id"]] = row

    for sc_name, expected_saved in (
        ("baseline_r0", Decimal("65")),
        ("post_cap_inc_same_fleet", Decimal("0")),
        ("post_cap_inc_targeted_fleet_relief", Decimal("6")),
        ("post_cap_inc_full_fleet_relief", Decimal("102")),
    ):
        pt = by_scen[sc_name]["PORTFOLIO_TOTAL"]
        assert Decimal(pt["fabrication_bay_allocated_hours"]) == Decimal("80.652354")
        assert Decimal(pt["charging_saved_vs_legacy_standard_kwh_per_week"]) == expected_saved

    # 4. Energy-thermal overlay (10 rows) & non-aggregation on PORTFOLIO_TOTAL
    ov_rows = load_csv(OVERLAY_RESOURCE)
    assert len(ov_rows) == 10
    ov = {r["site_id"]: r for r in ov_rows}
    assert Decimal(ov["moon-subsurface"]["bus_cea_dehum_share_of_demand_pct"]) == Decimal("37.959039")
    assert Decimal(ov["moon-subsurface"]["bus_led_4p0_deficit_closed_pct"]) == Decimal("8.771263")
    assert Decimal(ov["mars-subsurface"]["bus_coupled_incremental_kwe"]) == Decimal("37.669805")
    assert Decimal(ov["deep-space-ship"]["deep_space_o2_water_matched_breakeven_pct"]) == Decimal("53.878348")
    assert Decimal(ov["deep-space-ship"]["deep_space_o2_co2_stoichiometric_ceiling_pct"]) == Decimal("83.095825")
    pt_ov = ov["PORTFOLIO_TOTAL"]
    assert pt_ov["bus_coupled_deficit_kwh_d"] == ""
    assert pt_ov["florida_solar_baseline_kwh_d"] == ""
    assert pt_ov["deep_space_aug_heat_kw_14_repo"] == ""
    assert Decimal(pt_ov["pocket_pal_targeted_vs_full_cap_savings_kwh_wk"]) == Decimal("378")
    assert Decimal(pt_ov["pocket_pal_targeted_vs_full_alloc_savings_kwh_wk"]) == Decimal("0")
    assert Decimal(pt_ov["charging_saved_vs_legacy_std_baseline_kwh_wk"]) == Decimal("65")
    assert Decimal(pt_ov["charging_saved_vs_legacy_std_targeted_kwh_wk"]) == Decimal("6")
    assert Decimal(pt_ov["charging_saved_vs_legacy_std_full_kwh_wk"]) == Decimal("102")


def test_lesson_21_numeric_variants_choice_keys_cards_and_serving() -> None:
    expected_numeric = {
        f"{CID}-21:passive-radiator-mass-delta": (
            ((69.630994 - 50) * 10, 69.630994),
            ((101.483921 - 50) * 10, 101.483921),
        ),
        f"{CID}-21:o2-breakeven-and-stoich-ceiling": (
            ((1 - (2400 / 258.116556) / 20.16) * 100, 50.0),
            ((23.04 * 31.9988 / 44.0095) / 20.16 * 100, 85.0),
        ),
        f"{CID}-21:bus-closure-led-and-dehum-share": (
            ((37.677582 - 34.372782) / 37.677582 * 100, 37.959039),
            (904.075323 / 24, 904.075323),
        ),
        f"{CID}-21:stationary-first-charging-and-florida-rop": (
            (693 - 591, 591),
            (12 + 0.50 * 14, 9),
        ),
    }

    for qid, ((base_exp, base_wrong), (alt_exp, alt_wrong)) in expected_numeric.items():
        item = BANK[qid]
        for variant_id, expected, wrong in (("base", base_exp, base_wrong), ("alternate-1", alt_exp, alt_wrong)):
            resolved = resolve_variant(item, variant_id)
            spec = resolved["solution_spec"]
            assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"] + 1e-9), (qid, variant_id)
            assert resolved["prompt"].endswith("Enter the number only.")
            assert grade(resolved, AttemptRequest(response=str(spec["answer"]))).correct, (qid, variant_id)
            assert not grade(resolved, AttemptRequest(response=str(wrong))).correct, (qid, variant_id)

    sc = BANK[f"{CID}-21:architecture-and-displacement-interpretation"]
    assert grade(sc, AttemptRequest(response="0")).correct
    assert not grade(sc, AttemptRequest(response="1")).correct

    ms = BANK[f"{CID}-21:closure-sizing-and-non-readiness-boundaries"]
    assert ms["points"] == 2
    assert grade(ms, AttemptRequest(response=[0, 1, 2, 4])).score == pytest.approx(2)
    assert grade(ms, AttemptRequest(response=[3])).score == 0

    cards_21 = [c for c in CARDS if c["lesson_id"] == f"{CID}-21"]
    assert len(cards_21) == 3

    # Verify reading/lab content, zero host paths, and byte-exact resource serving
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 1000 and len(lab.split()) >= 450
    forbidden_host = "/" + "workspace/"
    for path in (MODULE, LAB, Path(__file__)):
        assert forbidden_host not in path.read_text(encoding="utf-8"), path

    for token in (
        "53.926833",
        "69.630994",
        "101.483921",
        "53.878348%",
        "83.095825%",
        "50.0%",
        "b1bf34a7712a2a0507f8b34c53a48408ff60173cffa70f97eca0225ade607fa6",
        "56b808f8bb82fdecefa9cb1d95e271379a0da8b214777a9e7b1ae2253742a9a6",
        "prefer_non_humanoid_stationary_first",
        "134.537324",
        "Nutrient salt B",
        "agronomic_ready=false",
        "physical_flight_ready=false",
        "BG-001..015",
        SCENARIO_V6_SHA256,
    ):
        assert token in markdown, token
    assert "41.547913" not in markdown

    repo = ContentRepository(ROOT / "content")
    for rel_path in (
        SITE_SUMMARY_RESOURCE,
        CLOSURE_RESOURCE,
        OVERLAY_RESOURCE,
        CAP_INC_RESOURCE,
    ):
        assert repo.learner_resource(CID, rel_path) == (COURSE / rel_path).read_bytes()
        assert f"/api/v1/courses/{CID}/resources/{rel_path}" in repo.lesson(CID, f"{CID}-21").markdown
