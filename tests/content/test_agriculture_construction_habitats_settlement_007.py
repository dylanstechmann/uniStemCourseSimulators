"""Agriculture/habitat 0.16.0 settlement-007 O2 pyrolysis/Bosch & transient storage tests.

Every deep-space >50% O2 pyrolysis/PPA/Bosch stoichiometry calculation (r_O2 = 1 / (2 - alpha):
50.0% Sabatier, partial 19.195581% PPA closing 53.878348% water-matched breakeven with 0 kg
solid C and 217.110784 kg @ 50 K beating +252.268603 kg tank-only over 258.116556 d [breakeven
222.143728 d], 80.0% full PPA ceiling, 83.095825% pure CO2 ceiling forcing 901.572941 Mode A /
1131.818699 kg/180 d Mode B solid C, and 85.0% requiring >= 0.383882 kg/d non-CO2 O2), hourly
transient Moon (708 h) / Mars (720 h) shared-bus storage reduction (hybrid 20-30 kWe fission
41.43-67.26% / 39.53-66.20%; steady 43 kWe fission + 48 h scram at 14.23 t cutting 86.44% /
75.00%), Florida 3-day consecutive storm carry (Day-2 C_min 135.421655 kWh: 135 fails by
0.379489 kWh while 140 passes 6/6; Day-2 0.25x squall hybrid 25 kW burns 15.716029 L; Day-1
>= 54/94 L water pre-fill), base numeric answer and authored alternate-1 variant below is
recomputed independently from the three vendored synthetic settlement-007 CSVs
(`labs/settlement-007-site-summary.csv`, `labs/settlement-007-closure-trade-summary.csv` and
`labs/settlement-007-energy-thermal-overlay.csv`). All twenty-four prior course CSV pins and
frozen Phase-2 `examples/settlement-007/operations-contribution.json` are checked unchanged.
These are agent-run structural and arithmetic checks, not scientific, engineering, flight,
nuclear, microgrid, agronomic, robotic, life-support or owner review.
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

SITE_SUMMARY_RESOURCE = "labs/settlement-007-site-summary.csv"
CLOSURE_RESOURCE = "labs/settlement-007-closure-trade-summary.csv"
OVERLAY_RESOURCE = "labs/settlement-007-energy-thermal-overlay.csv"
MODULE = COURSE / "modules/17-post-sabatier-o2-closure-and-transient-outage-storage.md"
LAB = COURSE / "labs/settlement-007-o2-pyrolysis-and-transient-storage.md"

SITE_SUMMARY_BYTES = 2203
SITE_SUMMARY_SHA256 = (
    "1b05b34a101a60f4ce982014cd9f19d3675774213e8256dca9b7b25a39923a34"
)
CLOSURE_BYTES = 27446
CLOSURE_SHA256 = (
    "9eca507dd842c6e962c3259d0a153405a64abfdd5d2b5812f3f8de199257efac"
)
OVERLAY_BYTES = 7085
OVERLAY_SHA256 = (
    "678f5dede32d74d11b3657ab1a2d6b23b3c1a293dd4cb9f2c118bfefeaa8ade3"
)
SCENARIO_V7_SHA256 = (
    "c116fd948ed6bd31aa4b4f4145330ab20ae06b77cb656273a021050c145ab475"
)
PHASE2_S7_CONTRIB_BYTES = 14458
PHASE2_S7_CONTRIB_SHA256 = (
    "5f389ceeb08bc92cdd1cb140b63b042732fcf0bea8b05a11f4eb5a02d85ba740"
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
    "labs/settlement-006-site-summary.csv": "1b05b34a101a60f4ce982014cd9f19d3675774213e8256dca9b7b25a39923a34",
    "labs/settlement-006-closure-trade-summary.csv": "35b575569169488e8d92e5d7fadd0c59c5988b72dbea6f9f9d8eb27b41210338",
    "labs/settlement-006-energy-thermal-overlay.csv": "91258a6c29a733860122159c8f7932dad87f58c2677cd7331429af1a7cfe512c",
    "labs/settlement-006-counterfactual-cap-inc.csv": "bc39b6f51908caf6dbcbe7c8473b204e8fa582f126d1e1a22d8274f9923d794f",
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


def test_manifest_version_history_lesson_22_and_assessment() -> None:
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
    assert "ppa" in history_by_version["0.15.0"]["summary"].lower()
    assert "transient" in history_by_version["0.15.0"]["summary"].lower()
    assert "sustainability" in history_by_version["0.15.0"]["summary"].lower()

    for rel_path in (SITE_SUMMARY_RESOURCE, CLOSURE_RESOURCE, OVERLAY_RESOURCE):
        assert rel_path in MANIFEST["learner_resources"]
    assert len(MANIFEST["learner_resources"]) == 28
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-22"
    )
    assert (
        lesson["title"]
        == "Post-Sabatier >50% O₂ closure (PPA/Bosch r_O2 = 1/(2 − α)) & transient multi-day Lunar/Mars/Florida outage storage"
    )
    assert (
        lesson["reading"]
        == "modules/17-post-sabatier-o2-closure-and-transient-outage-storage.md"
    )
    assert lesson["objectives"] == [
        f"{CID}-22-objective-1",
        f"{CID}-22-objective-2",
        f"{CID}-22-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-22-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-6"]
    assert OBJECTIVES[f"{CID}-22-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-7"]
    assert OBJECTIVES[f"{CID}-22-objective-3"]["course_outcome_ids"] == [
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    ]

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == f"{CID}-22-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    }

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 18)
    assert week["lesson_ids"] == [f"{CID}-22"]
    assert week["assessment_ids"] == [f"{CID}-22-practice"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "settlement-007-closure-trade-summary.csv" in syllabus


def test_vendored_csv_pins_and_independent_settlement_007_replay() -> None:
    for rel_path, expected_bytes, expected_sha in (
        (SITE_SUMMARY_RESOURCE, SITE_SUMMARY_BYTES, SITE_SUMMARY_SHA256),
        (CLOSURE_RESOURCE, CLOSURE_BYTES, CLOSURE_SHA256),
        (OVERLAY_RESOURCE, OVERLAY_BYTES, OVERLAY_SHA256),
    ):
        raw = (COURSE / rel_path).read_bytes()
        assert len(raw) == expected_bytes, rel_path
        assert sha256(raw).hexdigest() == expected_sha, rel_path
        assert b"\r" not in raw, rel_path

    assert len(PRIOR_CSV_PINS) == 24
    for rel_path, expected_sha in PRIOR_CSV_PINS.items():
        assert sha256((COURSE / rel_path).read_bytes()).hexdigest() == expected_sha, rel_path

    # Frozen Phase-2 examples/settlement-007/operations-contribution.json untouched.
    phase2_raw = (ROOT / "examples/settlement-007/operations-contribution.json").read_bytes()
    assert len(phase2_raw) == PHASE2_S7_CONTRIB_BYTES
    assert sha256(phase2_raw).hexdigest() == PHASE2_S7_CONTRIB_SHA256

    # 1. Nine-site stationary-first baseline summary
    site_rows = load_csv(SITE_SUMMARY_RESOURCE)
    assert [r["site_id"] for r in site_rows] == EXPECTED_SITES
    assert all(r["primary_tie_break_mode"] == "prefer_non_humanoid_stationary_first" for r in site_rows)
    assert sum(int(r["task_unit_count"]) for r in site_rows) == 283
    assert sum(Decimal(r["total_demand_hours"]) for r in site_rows) == Decimal("722.902354")
    assert sum(Decimal(r["fabrication_bay_hours"]) for r in site_rows) == Decimal("80.652354")

    # 2. Closure trade summary (62 rows: 16 O2 pyrolysis/Bosch + 26 transient + 7 bus + 13 s006)
    closure_rows = load_csv(CLOSURE_RESOURCE)
    assert len(closure_rows) == 62
    for r in closure_rows:
        assert r["physical_flight_ready"] == "false"
        assert r["habitability_assessed"] == "false"
        assert r["sustainability"] == "not_assessed"
        assert r["gates_status"] == "BG-001..015 UNRESOLVED"

    o2_rows = [r for r in closure_rows if r["study_id"] == "deep_space_o2_pyrolysis_bosch_trade"]
    tr_rows = [r for r in closure_rows if r["study_id"] == "transient_bus_storage_study"]
    assert len(o2_rows) == 16
    assert len(tr_rows) == 26
    infeasible_o2 = [r for r in o2_rows if r["primary_metric_value"] == "false"]
    assert len(infeasible_o2) == 2

    by_case = {r["site_or_case_id"]: r for r in closure_rows}
    # Partial PPA water-matched breakeven
    wm_ppa = by_case["regime_b_water_matched_53p88pct__sabatier_plus_ppa"]
    assert Decimal(wm_ppa["primary_metric_value"]) == Decimal("217.110784")
    assert Decimal(wm_ppa["secondary_metric_value"]) == Decimal("0")
    assert "f_ppa=19.195581%" in wm_ppa["boundary_or_conclusion"]
    assert "breakeven_50k=222.143728 d" in wm_ppa["boundary_or_conclusion"]
    # Full PPA 80% ceiling
    ppa_80 = by_case["regime_c_ppa_ceiling_80pct__sabatier_plus_ppa"]
    assert "o2=80%" in ppa_80["boundary_or_conclusion"]
    assert "alpha=75%" in ppa_80["boundary_or_conclusion"]
    assert Decimal(ppa_80["secondary_metric_value"]) == Decimal("0")
    # 83.095825% CO2 ceiling solid C
    assert Decimal(by_case["regime_c2_co2_stoich_ceiling_83p10pct__sabatier_plus_ch4_pyrolysis_mode_a"]["secondary_metric_value"]) == Decimal("901.572941")
    assert Decimal(by_case["regime_c2_co2_stoich_ceiling_83p10pct__standalone_bosch_mode_b"]["secondary_metric_value"]) == Decimal("1131.818699")
    # 85% non-CO2 makeup
    assert "non_co2_o2=0.383882 kg/d" in by_case["regime_d_hybrid_85pct__sabatier_plus_ch4_pyrolysis_mode_a"]["boundary_or_conclusion"]

    # Hourly transient Moon/Mars storage checks
    assert Decimal(by_case["moon-subsurface__pure_pv_li_ion_led_2p4_baseline"]["primary_metric_value"]) == Decimal("115636.58707")
    assert Decimal(by_case["mars-subsurface__pure_pv_li_ion_led_2p4_baseline"]["primary_metric_value"]) == Decimal("64759.141961")
    assert Decimal(by_case["moon-subsurface__hybrid_20kwe_fission_pv_batt"]["secondary_metric_value"]) == Decimal("41.433182")
    assert Decimal(by_case["moon-subsurface__hybrid_30kwe_fission_pv_batt"]["secondary_metric_value"]) == Decimal("67.259047")
    assert Decimal(by_case["mars-subsurface__hybrid_20kwe_fission_pv_batt"]["secondary_metric_value"]) == Decimal("39.525983")
    assert Decimal(by_case["mars-subsurface__hybrid_30kwe_fission_pv_batt"]["secondary_metric_value"]) == Decimal("66.202003")
    assert Decimal(by_case["moon-subsurface__fission_43kwe_scram_48h_48h_batt"]["primary_metric_value"]) == Decimal("14225.861431")
    assert Decimal(by_case["moon-subsurface__fission_43kwe_scram_48h_48h_batt"]["secondary_metric_value"]) == Decimal("86.440677")
    assert Decimal(by_case["mars-subsurface__fission_43kwe_scram_48h_48h_batt"]["primary_metric_value"]) == Decimal("14223.269069")
    assert Decimal(by_case["mars-subsurface__fission_43kwe_scram_48h_48h_batt"]["secondary_metric_value"]) == Decimal("74.999999")

    # 3. Energy-thermal overlay (10 rows) & non-aggregation on PORTFOLIO_TOTAL
    ov_rows = load_csv(OVERLAY_RESOURCE)
    assert len(ov_rows) == 10
    ov = {r["site_id"]: r for r in ov_rows}
    assert ov["moon-subsurface"]["transient_cycle_hours"] == "708"
    assert ov["mars-subsurface"]["transient_cycle_hours"] == "720"
    assert Decimal(ov["deep-space-ship"]["deep_space_water_matched_partial_ppa_split_pct"]) == Decimal("19.195581")
    assert Decimal(ov["deep-space-ship"]["deep_space_water_matched_partial_ppa_50k_dry_mass_258d_kg"]) == Decimal("217.110784")
    assert Decimal(ov["deep-space-ship"]["deep_space_ppa_max_o2_recovery_pct"]) == Decimal("80")
    assert Decimal(ov["deep-space-ship"]["deep_space_co2_ceiling_mode_a_solid_c_180d_kg"]) == Decimal("901.572941")
    assert Decimal(ov["deep-space-ship"]["deep_space_co2_ceiling_mode_b_solid_c_180d_kg"]) == Decimal("1131.818699")
    pt_ov = ov["PORTFOLIO_TOTAL"]
    assert pt_ov["bus_coupled_deficit_kwh_d"] == ""
    assert pt_ov["transient_pure_pv_li_ion_mass_kg"] == ""
    assert pt_ov["deep_space_water_matched_partial_ppa_split_pct"] == ""
    assert Decimal(pt_ov["pocket_pal_targeted_vs_full_cap_savings_kwh_wk"]) == Decimal("378")
    assert Decimal(pt_ov["charging_saved_vs_legacy_std_baseline_kwh_wk"]) == Decimal("65")
    assert Decimal(pt_ov["charging_saved_vs_legacy_std_targeted_kwh_wk"]) == Decimal("6")
    assert Decimal(pt_ov["charging_saved_vs_legacy_std_full_kwh_wk"]) == Decimal("102")


def test_lesson_22_numeric_variants_choice_keys_cards_and_serving() -> None:
    expected_numeric = {
        f"{CID}-22:ppa-o2-closure-law": (
            (1 / (2 - 0.75) * 100, 75.0),
            (252.268603 - 217.110784, 217.110784),
        ),
        f"{CID}-22:solid-carbon-and-non-co2-makeup": (
            (1131.818699 - 901.572941, 901.572941),
            (17.136 - 16.752118, 0.432250),
        ),
        f"{CID}-22:transient-bus-li-ion-reduction": (
            ((1 - 14225.861431 / 104915.722958) * 100, 14.225861),
            ((1 - 19228.7194 / 56893.07352) * 100, 39.525983),
        ),
        f"{CID}-22:florida-multiday-storm-and-prefill": (
            (52.386762 * 0.3, 52.386762),
            (54 + 40, 54),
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

    sc = BANK[f"{CID}-22:ppa-ceiling-and-transient-storage-physics"]
    assert grade(sc, AttemptRequest(response="0")).correct
    assert not grade(sc, AttemptRequest(response="1")).correct

    ms = BANK[f"{CID}-22:closure-transient-and-non-readiness-boundaries"]
    assert ms["points"] == 2
    assert grade(ms, AttemptRequest(response=[0, 1, 2, 4])).score == pytest.approx(2)
    assert grade(ms, AttemptRequest(response=[3])).score == 0

    cards_22 = [c for c in CARDS if c["lesson_id"] == f"{CID}-22"]
    assert len(cards_22) == 3

    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 1000 and len(lab.split()) >= 450
    forbidden_host = "/" + "workspace/"
    for path in (MODULE, LAB, Path(__file__)):
        assert forbidden_host not in path.read_text(encoding="utf-8"), path

    for token in (
        "r_O2 = 1 / (2 − α)",
        "19.195581%",
        "53.878348%",
        "217.110784",
        "252.268603",
        "222.143728",
        "80.0%",
        "83.095825%",
        "901.572941",
        "1131.818699",
        "0.383882",
        "708 h",
        "720 h",
        "14225.861431",
        "86.440677%",
        "74.999999%",
        "135.421655",
        "0.379489",
        "15.716029",
        "94 L",
        "agronomic_ready=false",
        "physical_flight_ready=false",
        "BG-001..015",
        SCENARIO_V7_SHA256,
    ):
        assert token in markdown, token

    repo = ContentRepository(ROOT / "content")
    for rel_path in (SITE_SUMMARY_RESOURCE, CLOSURE_RESOURCE, OVERLAY_RESOURCE):
        assert repo.learner_resource(CID, rel_path) == (COURSE / rel_path).read_bytes()
        assert f"/api/v1/courses/{CID}/resources/{rel_path}" in repo.lesson(CID, f"{CID}-22").markdown
