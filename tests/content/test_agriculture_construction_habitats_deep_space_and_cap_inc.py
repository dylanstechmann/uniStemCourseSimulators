"""Agriculture/habitat 0.12.0 settlement-004 deep-space transit & counterfactual CAP-INC extension.

Every physical deep-space transit ledger (Stefan-Boltzmann radiator area, zero-ISRU
endurance, Tsiolkovsky wet mass, microgravity forced ventilation/phase separation,
and thin-shell areal-density radiation shielding mass), nine-site weekly rollup,
counterfactual CAP-INC saturation/fleet-relief scenario, base numeric answer and
authored alternate-1 variant below is recomputed independently from the three
vendored synthetic settlement-004 CSVs (`labs/settlement-004-deep-space-ledgers.csv`,
`labs/settlement-004-site-summary.csv` and
`labs/settlement-004-counterfactual-cap-inc.csv`). All fourteen prior course CSV pins
and frozen settlement-001/002/003/004 contribution snapshots are checked unchanged.
These are agent-run structural and arithmetic checks, not scientific, engineering,
flight, radiation-transport, robotic, life-support or owner review.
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

DEEP_SPACE_RESOURCE = "labs/settlement-004-deep-space-ledgers.csv"
SITE_SUMMARY_RESOURCE = "labs/settlement-004-site-summary.csv"
CAP_INC_RESOURCE = "labs/settlement-004-counterfactual-cap-inc.csv"
MODULE = COURSE / "modules/14-deep-space-transit-ledgers-and-fleet-relief.md"
LAB = COURSE / "labs/settlement-004-deep-space-and-cap-inc.md"

DEEP_SPACE_BYTES = 12886
DEEP_SPACE_SHA256 = (
    "d74f01ba36f5a07f094bfa60ea0c5212a9f37fa6e86b2c90c53f2304d7dad22a"
)
SITE_SUMMARY_BYTES = 1432
SITE_SUMMARY_SHA256 = (
    "14bfa63719dc28f845a0505269a60aeffb91675e274f39c168cc789db6f5aac2"
)
CAP_INC_BYTES = 6279
CAP_INC_SHA256 = (
    "dda2488f7ee05d3e9878482934e469fc5c8245400f486cda65e166008ebf0776"
)
SCENARIO_V4_SHA256 = (
    "a6294aebab8d506ac3039c3cfb3256060952581cf8ce54d9908264246b12846b"
)
HUB_PHASE1_COMMIT = "9a95640"
HUB_PHASE3_COMMIT = "6bc04917"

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


def test_manifest_version_history_lesson_19_and_assessment() -> None:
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
    assert "deep-space" in history_by_version["0.12.0"]["summary"].lower()
    assert "fleet-relief" in history_by_version["0.12.0"]["summary"].lower()
    assert "sustainability" in history_by_version["0.12.0"]["summary"].lower()
    for rel_path in (DEEP_SPACE_RESOURCE, SITE_SUMMARY_RESOURCE, CAP_INC_RESOURCE):
        assert rel_path in MANIFEST["learner_resources"]
    assert len(MANIFEST["learner_resources"]) == 28
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == f"{CID}-19"
    )
    assert (
        lesson["title"]
        == "Deep-space closed-loop transit ledgers & humanoid fleet-relief tradeoffs"
    )
    assert lesson["reading"] == "modules/14-deep-space-transit-ledgers-and-fleet-relief.md"
    assert lesson["objectives"] == [
        f"{CID}-19-objective-1",
        f"{CID}-19-objective-2",
        f"{CID}-19-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3
    assert OBJECTIVES[f"{CID}-19-objective-1"]["course_outcome_ids"] == [f"{CID}-outcome-6"]
    assert OBJECTIVES[f"{CID}-19-objective-2"]["course_outcome_ids"] == [f"{CID}-outcome-7"]
    assert OBJECTIVES[f"{CID}-19-objective-3"]["course_outcome_ids"] == [
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    ]

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == f"{CID}-19-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        f"{CID}-outcome-6",
        f"{CID}-outcome-7",
    }

    week = next(item for item in MANIFEST["duration"]["weeks"] if item["week"] == 15)
    assert week["lesson_ids"] == [f"{CID}-19"]
    assert week["assessment_ids"] == [f"{CID}-19-practice"]

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.16.1." in syllabus
    assert "138 items worth 161 practice points and 69 cards" in syllabus
    assert "deep-space closed-loop transit ledgers" in syllabus.lower()


def test_vendored_csv_pins_and_independent_physics_and_cap_inc_replay() -> None:
    for rel_path, expected_bytes, expected_sha in (
        (DEEP_SPACE_RESOURCE, DEEP_SPACE_BYTES, DEEP_SPACE_SHA256),
        (SITE_SUMMARY_RESOURCE, SITE_SUMMARY_BYTES, SITE_SUMMARY_SHA256),
        (CAP_INC_RESOURCE, CAP_INC_BYTES, CAP_INC_SHA256),
    ):
        raw = (COURSE / rel_path).read_bytes()
        assert len(raw) == expected_bytes, rel_path
        assert sha256(raw).hexdigest() == expected_sha, rel_path
        assert b"\r" not in raw, rel_path

    assert len(PRIOR_CSV_PINS) == 14
    for rel_path, expected_sha in PRIOR_CSV_PINS.items():
        assert sha256((COURSE / rel_path).read_bytes()).hexdigest() == expected_sha, rel_path

    # 1. Independently recompute all five physical deep-space transit ledgers (43 rows).
    ledger_rows = load_csv(DEEP_SPACE_RESOURCE)
    assert len(ledger_rows) == 43
    expected_flags = (
        "ledgers_present=5/5;boundary_ledgers_complete=true;"
        "comparative_ledger_ready=true;physical_flight_ready=false;"
        "habitability_assessed=false;sustainability=not_assessed"
    )
    assert all(r["boundary_flags"] == expected_flags for r in ledger_rows)
    assert {r["ledger_id"] for r in ledger_rows} == {
        "deep_space_radiator_sink",
        "zero_local_isru_collection",
        "tanked_propellant_and_consumable_resupply_mass",
        "microgravity_fluid_and_ventilation_separation",
        "radiation_shielding_and_dose_budget",
    }

    by_key = {(r["ledger_id"], r["metric_id"], r["case_label"]): Decimal(r["value"]) for r in ledger_rows}

    # Ledger 1: Stefan-Boltzmann radiator area
    sigma = 5.670374419e-8
    eps = 0.85
    t_r = 290.0
    q_load_w = 15651.523708
    for label, t_sink in (("T_sink=2.7K", 2.7), ("T_sink=50.0K", 50.0), ("T_sink=200.0K", 200.0), ("T_sink=240.0K", 240.0)):
        expected_area = q_load_w / (eps * sigma * (t_r**4 - t_sink**4))
        actual_area = float(by_key[("deep_space_radiator_sink", "required_radiator_area_m2", label)])
        assert actual_area == pytest.approx(expected_area, abs=1e-5), label

    # Ledger 2: Zero local ISRU invariants and reserve endurance bounds
    for metric in ("local_water_l_per_hour", "local_o2_kg_per_hour", "local_regolith_kg_per_hour"):
        assert by_key[("zero_local_isru_collection", metric, "transit_invariant")] == Decimal(0)
    assert float(by_key[("zero_local_isru_collection", "transit_endurance_bound_days", "conservative_open_loop")]) == pytest.approx(
        12000.0 / 186.4817, abs=1e-5
    )
    assert float(by_key[("zero_local_isru_collection", "transit_endurance_bound_days", "declared_nominal_partial_closure")]) == pytest.approx(
        2400.0 / 10.08, abs=1e-5
    )

    # Ledger 3: Tsiolkovsky wet mass
    m_dry = float(by_key[("tanked_propellant_and_consumable_resupply_mass", "total_dry_mass_m_dry_kg", "24_resident_180d_manifest")])
    assert m_dry == pytest.approx(139860.0)
    g0 = 9.80665
    for mode, isp in (("storable_chemical_320s", 320.0), ("cryo_hydrolox_450s", 450.0), ("nuclear_thermal_ref_900s", 900.0)):
        for dv_label, dv_ms in (("1.0km/s", 1000.0), ("3.2km/s", 3200.0), ("4.5km/s", 4500.0)):
            expected_wet = m_dry * math.exp(dv_ms / (isp * g0))
            actual_wet = float(by_key[("tanked_propellant_and_consumable_resupply_mass", "wet_mass_kg", f"{mode}@{dv_label}")])
            assert actual_wet == pytest.approx(expected_wet, abs=1e-4), (mode, dv_label)

    # Ledger 4: Microgravity ventilation and phase separation
    blower_8 = by_key[("microgravity_fluid_and_ventilation_separation", "blower_power_kw", "8.0ACH")]
    sep = by_key[("microgravity_fluid_and_ventilation_separation", "total_separator_power_kw", "rotary_centrifugal_separator")]
    hyd = by_key[("microgravity_fluid_and_ventilation_separation", "total_hydroponic_delivery_power_kw", "porous_tube_capillary_loop")]
    combined = by_key[("microgravity_fluid_and_ventilation_separation", "total_microgravity_fluid_ventilation_kw", "combined_nominal_8ACH")]
    assert float(blower_8 + sep + hyd) == pytest.approx(float(combined), abs=1e-5)

    # Ledger 5: Thin-shell areal-density radiation shielding (1 g/cm^2 = 10 kg/m^2)
    hab_area = 2 * math.pi * 4.0 * (24.0 + 4.0)
    shelter_area = 2 * math.pi * 2.0 * (12.0 + 2.0)
    assert hab_area / shelter_area == pytest.approx(4.0, abs=1e-12)
    for gcm2, dose_msv in ((20.0, 500.0), (40.0, 400.0), (60.0, 340.0)):
        kg_m2 = gcm2 * 10.0
        assert float(by_key[("radiation_shielding_and_dose_budget", "shielding_mass_kg", f"habitable_cylinder@{gcm2}g/cm2")]) == pytest.approx(
            hab_area * kg_m2, abs=1e-4
        )
        assert float(by_key[("radiation_shielding_and_dose_budget", "shielding_mass_kg", f"spe_storm_shelter@{gcm2}g/cm2")]) == pytest.approx(
            shelter_area * kg_m2, abs=1e-4
        )
        assert float(by_key[("radiation_shielding_and_dose_budget", "years_to_nasa_600_msv_with_one_annual_spe", f"{gcm2}g/cm2_water_pe_eq")]) == pytest.approx(
            600.0 / dose_msv, abs=1e-5
        )

    # 2. Nine-site summary verification
    site_rows = load_csv(SITE_SUMMARY_RESOURCE)
    assert [r["site_id"] for r in site_rows] == EXPECTED_SITES
    assert sum(int(r["task_unit_count"]) for r in site_rows) == 341
    assert sum(Decimal(r["total_demand_hours"]) for r in site_rows) == Decimal("911.079854")
    assert sum(Decimal(r["automated_hours"]) for r in site_rows) == Decimal("401.392354")
    assert sum(Decimal(r["crew_hours"]) for r in site_rows) == Decimal("509.6875")
    by_site = {r["site_id"]: r for r in site_rows}
    assert by_site["deep-space-ship"]["tier"] == "comparative_transit_ledger"
    assert int(by_site["deep-space-ship"]["task_unit_count"]) == 36
    assert Decimal(by_site["deep-space-ship"]["total_demand_hours"]) == Decimal("68.02")
    assert sorted(
        r["site_id"] for r in site_rows if r["settlement_002_crosscheck_status"] == "exceeds_settlement_002_surplus"
    ) == ["earth-subsurface", "orbital-station"]

    # 3. Counterfactual CAP-INC saturation & fleet-relief verification (30 rows)
    cap_rows = load_csv(CAP_INC_RESOURCE)
    assert len(cap_rows) == 30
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

    assert set(by_scen) == {"baseline_r0", "post_cap_inc_same_fleet", "post_cap_inc_with_fleet_relief"}
    for sc_name, sc_map in by_scen.items():
        site_only = [sc_map[sid] for sid in EXPECTED_SITES]
        pt = sc_map["PORTFOLIO_TOTAL"]
        assert sum(Decimal(r["total_demand_hours"]) for r in site_only) == Decimal(pt["total_demand_hours"]), sc_name
        assert sum(Decimal(r["automated_hours"]) for r in site_only) == Decimal(pt["automated_hours"]), sc_name
        assert sum(Decimal(r["crew_hours"]) for r in site_only) == Decimal(pt["crew_hours"]), sc_name
        assert sum(Decimal(r["humanoid_capacity_hours"]) for r in site_only) == Decimal(pt["humanoid_capacity_hours"]), sc_name
        assert sum(Decimal(r["humanoid_allocated_hours"]) for r in site_only) == Decimal(pt["humanoid_allocated_hours"]), sc_name

    sat_base = [sid for sid in EXPECTED_SITES if by_scen["baseline_r0"][sid]["humanoid_saturated"] == "true"]
    sat_same = [sid for sid in EXPECTED_SITES if by_scen["post_cap_inc_same_fleet"][sid]["humanoid_saturated"] == "true"]
    sat_relief = [sid for sid in EXPECTED_SITES if by_scen["post_cap_inc_with_fleet_relief"][sid]["humanoid_saturated"] == "true"]
    assert sat_base == []
    assert len(sat_same) == 6
    assert sat_relief == ["orbital-station"]

    pt_base = by_scen["baseline_r0"]["PORTFOLIO_TOTAL"]
    pt_same = by_scen["post_cap_inc_same_fleet"]["PORTFOLIO_TOTAL"]
    pt_relief = by_scen["post_cap_inc_with_fleet_relief"]["PORTFOLIO_TOTAL"]
    assert float(pt_base["automation_fraction"]) == pytest.approx(0.440568, abs=1e-6)
    assert float(pt_same["automation_fraction"]) == pytest.approx(0.697274, abs=1e-6)
    assert float(pt_relief["automation_fraction"]) == pytest.approx(0.808126, abs=1e-6)
    assert Decimal(pt_relief["crew_hours"]) == Decimal("174.8125")
    assert Decimal(pt_relief["crew_hours"]) - Decimal("164.5") == Decimal("10.3125")


def test_reading_lab_resources_source_map_and_registry() -> None:
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 900 and len(lab.split()) >= 450
    for doc in (markdown, lab):
        for token in (
            "synthetic",
            "unreviewed",
            "formative-only",
            "Stefan–Boltzmann",
            "Tsiolkovsky",
            "1 g/cm^2 = 10 kg/m^2",
            "44.06%",
            "69.73%",
            "80.81%",
            "164.5",
            "Pocket Pal",
            "orbital-station",
            "physical_flight_ready",
            "habitability_assessed",
            "physical_operation_authorized=false",
            "sterile_fluid_path=false",
            "BG-001..015",
            "UNRESOLVED",
            "not_assessed",
            "not independent replicates",
            DEEP_SPACE_SHA256,
            SITE_SUMMARY_SHA256,
            CAP_INC_SHA256,
            SCENARIO_V4_SHA256,
            HUB_PHASE1_COMMIT,
            HUB_PHASE3_COMMIT,
        ):
            assert token in doc, token

    repository = ContentRepository(ROOT / "content")
    for rel_path in (DEEP_SPACE_RESOURCE, SITE_SUMMARY_RESOURCE, CAP_INC_RESOURCE):
        payload = (COURSE / rel_path).read_bytes()
        assert repository.learner_resource(CID, rel_path) == payload

    rendered = repository.lesson(CID, f"{CID}-19").markdown
    for rel_path in (DEEP_SPACE_RESOURCE, SITE_SUMMARY_RESOURCE, CAP_INC_RESOURCE):
        assert f"/api/v1/courses/{CID}/resources/{rel_path}" in rendered
    assert f"#/course/{CID}/lesson/{CID}-18" in rendered
    assert f"#/course/{CID}/lesson/{CID}-17" in rendered
    assert f"#/course/{CID}/lesson/{CID}-15" in rendered
    assert "#/course/geroscience/lesson/geroscience-23" in rendered

    mapping = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    assert len(mapping["modules"]) == 16
    entry = next(item for item in mapping["modules"] if item["module_id"] == f"{CID}-module-13")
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
        assert f"{CID}-module-13" in src["mapped_modules"]


def test_lesson_19_questions_authored_variants_cards_and_grader() -> None:
    by_key = {
        (r["ledger_id"], r["metric_id"], r["case_label"]): Decimal(r["value"])
        for r in load_csv(DEEP_SPACE_RESOURCE)
    }
    cap_pt = {
        r["scenario_name"]: r
        for r in load_csv(CAP_INC_RESOURCE)
        if r["site_id"] == "PORTFOLIO_TOTAL"
    }

    a50 = by_key[("deep_space_radiator_sink", "required_radiator_area_m2", "T_sink=50.0K")]
    a240 = by_key[("deep_space_radiator_sink", "required_radiator_area_m2", "T_sink=240.0K")]
    a200 = by_key[("deep_space_radiator_sink", "required_radiator_area_m2", "T_sink=200.0K")]
    rad_240_pct = float((a240 - a50) / a50 * Decimal(100))
    rad_200_pct = float((a200 - a50) / a50 * Decimal(100))

    m_dry = by_key[("tanked_propellant_and_consumable_resupply_mass", "total_dry_mass_m_dry_kg", "24_resident_180d_manifest")]
    prop_chem = float(
        by_key[("tanked_propellant_and_consumable_resupply_mass", "wet_mass_kg", "storable_chemical_320s@4.5km/s")] - m_dry
    )
    prop_ntr = float(
        by_key[("tanked_propellant_and_consumable_resupply_mass", "wet_mass_kg", "nuclear_thermal_ref_900s@4.5km/s")] - m_dry
    )

    save_40 = float(
        by_key[("radiation_shielding_and_dose_budget", "shielding_mass_kg", "habitable_cylinder@40.0g/cm2")]
        - by_key[("radiation_shielding_and_dose_budget", "shielding_mass_kg", "spe_storm_shelter@40.0g/cm2")]
    )
    save_20 = float(
        by_key[("radiation_shielding_and_dose_budget", "shielding_mass_kg", "habitable_cylinder@20.0g/cm2")]
        - by_key[("radiation_shielding_and_dose_budget", "shielding_mass_kg", "spe_storm_shelter@20.0g/cm2")]
    )

    relief_pp = float(
        (Decimal(cap_pt["post_cap_inc_with_fleet_relief"]["automation_fraction"])
         - Decimal(cap_pt["post_cap_inc_same_fleet"]["automation_fraction"])) * Decimal(100)
    )
    overflow_s2 = float(Decimal(cap_pt["post_cap_inc_with_fleet_relief"]["crew_hours"]) - Decimal("164.5"))

    base_and_variants = {
        f"{CID}-19:radiator-area-ratio": ((rad_240_pct, 5.0), (rad_200_pct, 5.0)),
        f"{CID}-19:propellant-mass-tsiolkovsky": ((prop_chem, 5000.0), (prop_ntr, 5000.0)),
        f"{CID}-19:shielding-mass-areal-density": ((save_40, 5000.0), (save_20, 5000.0)),
        f"{CID}-19:fleet-relief-automation-gain": ((relief_pp, 2.0), (overflow_s2, 2.0)),
    }
    for qid, ((base_exp, base_delta), (var_exp, var_delta)) in base_and_variants.items():
        item = BANK[qid]
        assert item["randomization"]["seeded"] is True
        base_item = resolve_variant(item, "base")
        assert base_item["solution_spec"]["answer"] == pytest.approx(base_exp, abs=1e-3), qid
        assert base_item["prompt"].endswith("Enter the number only.")
        assert grade(base_item, AttemptRequest(response=str(base_exp))).correct, qid
        assert not grade(base_item, AttemptRequest(response=str(base_exp + base_delta))).correct, qid

        variant_item = resolve_variant(item, "alternate-1")
        assert variant_item["solution_spec"]["answer"] == pytest.approx(var_exp, abs=1e-3), qid
        assert variant_item["prompt"].endswith("Enter the number only.")
        assert grade(variant_item, AttemptRequest(response=str(var_exp))).correct, qid
        assert not grade(variant_item, AttemptRequest(response=str(var_exp + var_delta))).correct, qid

    sc_item = BANK[f"{CID}-19:saturation-and-s3-floor"]
    assert [
        i
        for i in range(len(sc_item["options"]))
        if grade(sc_item, AttemptRequest(response=str(i))).correct
    ] == [0]

    ms_item = BANK[f"{CID}-19:transit-and-counterfactual-boundaries"]
    key = ms_item["solution_spec"]["answer"]
    wrong = next(i for i in range(len(ms_item["options"])) if i not in key)
    assert grade(ms_item, AttemptRequest(response=key)).score == pytest.approx(2)
    assert grade(ms_item, AttemptRequest(response=[*key, wrong])).score < 2
    assert grade(ms_item, AttemptRequest(response=[wrong])).score == 0

    lesson_cards = [c for c in CARDS if c["lesson_id"] == f"{CID}-19"]
    assert len(lesson_cards) == 3
    assert {oid for c in lesson_cards for oid in c["objective_ids"]} == {
        f"{CID}-19-objective-1",
        f"{CID}-19-objective-2",
        f"{CID}-19-objective-3",
    }
