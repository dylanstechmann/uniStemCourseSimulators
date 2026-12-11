"""Tests for the settlement-002 7-site curriculum mapper and contribution emitter.

Agent-run structural, determinism, and schema-invariant tests for the synthetic
hobby/learning settlement-002 multi-site contribution. Live curriculum-map and
emission assertions derive dynamically from ``content/courses/*/course.json``
manifests, while the committed ``examples/settlement-002/contribution.json``
remains pinned to the frozen Phase 2 739-lesson snapshot (Option A1 design so
subsequent curriculum additions such as Phase 4 Lesson 17 keep snapshot pins
intact while live emission tracks the catalog).

Courses remain partial, unreviewed, and formative-only; BG-001..015 remain
UNRESOLVED, deep-space-ship remains deferred, and sustainability remains
not_assessed.
"""

from __future__ import annotations

import copy
import json
import shutil
from decimal import Decimal
from pathlib import Path

import pytest

from tools import settlement_multisite as sm

ROOT = Path(__file__).resolve().parents[1]
SCENARIO_V2_PATH = ROOT / "examples" / "settlement-002" / "scenario.json"
CONTRIBUTION_V2_PATH = ROOT / "examples" / "settlement-002" / "contribution.json"
SCENARIO_V1_PATH = ROOT / "examples" / "settlement-001" / "scenario.json"
CONTRIBUTION_V1_PATH = ROOT / "examples" / "settlement-001" / "contribution.json"

PINNED_SCENARIO_V2_BYTES = 9129
PINNED_SCENARIO_V2_SHA256 = "6ea84242c01b3dfdb44ce62723e6de99651c0ccab531f7f120cfd0ea1b35e9ea"

PINNED_CONTRIBUTION_V2_BYTES = 37712
PINNED_CONTRIBUTION_V2_SHA256 = (
    "b125d5c57b0f894b36237814be26483bff644e7755e4e29de0aeb0ccdb84ba8b"
)

PINNED_SCENARIO_V1_BYTES = 6432
PINNED_SCENARIO_V1_SHA256 = "7f0afd3e4553a3ba2560fba8256aba6ba68c4c8fb0c75b495e51cb2317f73e00"
PINNED_CONTRIBUTION_V1_BYTES = 7931
PINNED_CONTRIBUTION_V1_SHA256 = (
    "1bdfdeba1080934a0c42df7090ee28809a0f5496128a38c64aadd08d0cec53f3"
)

EXPECTED_SORTED_SITES = [
    "earth-subsurface",
    "earth-underwater",
    "mars-subsurface",
    "moon-subsurface",
    "orbital-station",
    "satellite-platform",
    "sky-island",
]
CREWED_SITES = [s for s in EXPECTED_SORTED_SITES if s != "satellite-platform"]
UNMODELED_RESOURCES = {
    "water_l_per_day",
    "floor_area_m2",
    "robot_hours_per_day",
    "drone_flight_minutes_per_day",
    "oxygen_kg_per_day",
    "consumables_kg_per_day",
    "food_kcal_per_day",
}


def _read_live_manifest_counts() -> dict[str, int]:
    """Read exact live course, lesson, week, and workload counts from course.json manifests."""
    manifest_paths = sorted((ROOT / "content" / "courses").glob("*/course.json"))
    course_count = len(manifest_paths)
    lesson_count = 0
    instructional_weeks = 0
    measured_courses = 0
    for path in manifest_paths:
        manifest = json.loads(path.read_text(encoding="utf-8"))
        lesson_count += sum(len(mod.get("lessons", [])) for mod in manifest.get("modules", []))
        instructional_weeks += int(manifest["duration"]["instructional_weeks"] or 0)
        if manifest["workload"]["estimated_total_hours"] is not None:
            measured_courses += 1
    return {
        "course_count": course_count,
        "lesson_count": lesson_count,
        "instructional_weeks": instructional_weeks,
        "measured_courses": measured_courses,
        "unmeasured_courses": course_count - measured_courses,
    }


def test_vendored_scenario_v2_matches_pin() -> None:
    raw = SCENARIO_V2_PATH.read_bytes()
    assert len(raw) == PINNED_SCENARIO_V2_BYTES
    assert sm.sha256_bytes(raw) == PINNED_SCENARIO_V2_SHA256
    scenario, sha = sm.load_scenario_v2(SCENARIO_V2_PATH, verify_pin=True)
    assert sha == PINNED_SCENARIO_V2_SHA256
    assert scenario["schema"] == "settlement-scenario/2"
    assert scenario["scenario_id"] == "settlement-002"
    assert scenario["synthetic"] is True
    assert scenario["horizon_days"] == 30
    assert scenario["population"]["residents"] == 24
    assert len(scenario["resources"]) == 9
    assert sorted(s["site_id"] for s in scenario["sites"]) == EXPECTED_SORTED_SITES
    assert len(scenario["zones"]) == 10
    assert [d["site_id"] for d in scenario["deferred_sites"]] == ["deep-space-ship"]


def test_settlement_001_artifacts_remain_untouched() -> None:
    s1_raw = SCENARIO_V1_PATH.read_bytes()
    assert len(s1_raw) == PINNED_SCENARIO_V1_BYTES
    assert sm.sha256_bytes(s1_raw) == PINNED_SCENARIO_V1_SHA256

    c1_raw = CONTRIBUTION_V1_PATH.read_bytes()
    assert len(c1_raw) == PINNED_CONTRIBUTION_V1_BYTES
    assert sm.sha256_bytes(c1_raw) == PINNED_CONTRIBUTION_V1_SHA256


def test_multisite_curriculum_mapper_dynamic_live_manifests_and_zero_double_counting() -> None:
    live = _read_live_manifest_counts()
    assert live["lesson_count"] >= sm.FROZEN_PHASE2_LESSON_COUNT

    mapping = sm.build_multisite_curriculum_map(repo_root=ROOT, scenario_path=SCENARIO_V2_PATH)
    cat = mapping["catalog"]

    expected_horizon_hours = Decimal(live["lesson_count"]) * sm.SYNTHETIC_HOURS_PER_LESSON
    expected_daily_hours = expected_horizon_hours / Decimal(30)
    expected_per_resident = expected_daily_hours / Decimal(24)
    expected_kwh = (expected_horizon_hours * sm.WORKSTATION_KW_PER_ACTIVE_LEARNER) / Decimal(30)

    assert cat["course_count"] == live["course_count"]
    assert cat["lesson_count"] == live["lesson_count"]
    assert cat["instructional_weeks"] == live["instructional_weeks"]
    assert cat["measured_workload_courses"] == live["measured_courses"]
    assert cat["unmeasured_workload_courses"] == live["unmeasured_courses"]
    assert cat["settlement_001_baseline_lessons"] == 738
    assert cat["lessons_delta_vs_settlement_001"] == live["lesson_count"] - 738
    assert cat["lessons_delta_vs_settlement_001"] >= 1
    assert cat["all_zones_covered"] is True
    assert cat["crew_hours_status"] == "declared_assumption"
    assert cat["total_horizon_training_hours"] == float(round(expected_horizon_hours, 6))
    assert cat["crewed_daily_crew_hours"] == float(round(expected_daily_hours, 6))
    assert cat["crewed_daily_hours_per_resident"] == float(round(expected_per_resident, 6))
    assert cat["crewed_daily_workstation_kwh"] == float(round(expected_kwh, 6))

    # Every course maps to exactly one primary zone (no double counting).
    primary_ids = [cid for zone in mapping["zones"] for cid in zone["primary_course_ids"]]
    assert len(primary_ids) == live["course_count"]
    assert len(set(primary_ids)) == live["course_count"]
    assert sum(zone["primary_lesson_count"] for zone in mapping["zones"]) == live["lesson_count"]

    # All 7 sites sorted by site_id with exact crewed vs uncrewed demand.
    assert [s["site_id"] for s in mapping["sites"]] == EXPECTED_SORTED_SITES
    by_site = {s["site_id"]: s for s in mapping["sites"]}
    assert by_site["earth-subsurface"]["applicability"] == "applicable"
    for sid in CREWED_SITES:
        assert by_site[sid]["crewed"] is True
        assert by_site[sid]["crew_hours_per_day"] == float(round(expected_daily_hours, 6))
        assert by_site[sid]["electricity_kwh_per_day"] == float(round(expected_kwh, 6))
        assert by_site[sid]["not_assessed_resource_count"] == 7
    sat = by_site["satellite-platform"]
    assert sat["crewed"] is False
    assert sat["applicability"] == "not_applicable"
    assert sat["crew_hours_per_day"] == 0.0
    assert sat["electricity_kwh_per_day"] == 0.0
    assert sat["not_assessed_resource_count"] == 7

    md = sm.render_multisite_markdown(mapping)
    assert f"({live['lesson_count']} lessons across {live['instructional_weeks']} declared instructional weeks" in md
    assert "deep-space-ship" in md
    for sid in EXPECTED_SORTED_SITES:
        assert f"| `{sid}` |" in md
    for zone in mapping["zones"]:
        assert f"| `{zone['zone_id']}` |" in md


def test_frozen_phase2_snapshot_pin_and_deterministic_live_emission() -> None:
    committed_raw = CONTRIBUTION_V2_PATH.read_bytes()
    assert len(committed_raw) == PINNED_CONTRIBUTION_V2_BYTES
    assert sm.sha256_bytes(committed_raw) == PINNED_CONTRIBUTION_V2_SHA256
    assert b"\r\n" not in committed_raw
    assert committed_raw.endswith(b"\n")

    live = _read_live_manifest_counts()
    assert live["lesson_count"] >= sm.FROZEN_PHASE2_LESSON_COUNT

    live_1 = sm.build_multisite_contribution(repo_root=ROOT, scenario_path=SCENARIO_V2_PATH)
    live_2 = sm.build_multisite_contribution(repo_root=ROOT, scenario_path=SCENARIO_V2_PATH)
    live_bytes_1 = sm.canonical_json_bytes(live_1)
    live_bytes_2 = sm.canonical_json_bytes(live_2)
    assert live_bytes_1 == live_bytes_2
    assert b"\r\n" not in live_bytes_1
    assert live_bytes_1.endswith(b"\n")

    if live["lesson_count"] == sm.FROZEN_PHASE2_LESSON_COUNT:
        assert live_bytes_1 == committed_raw

    expected_live_crew = Decimal(live["lesson_count"]) / Decimal(30)
    expected_live_elec = (Decimal(live["lesson_count"]) * sm.WORKSTATION_KW_PER_ACTIVE_LEARNER) / Decimal(30)
    by_site = {sp["site_id"]: sp for sp in live_1["site_profiles"]}
    for sid in CREWED_SITES:
        res_map = {r["resource"]: r for r in by_site[sid]["resources"]}
        assert res_map["crew_hours_per_day"]["value"] == float(round(expected_live_crew, 6))
        assert res_map["electricity_kwh_per_day"]["value"] == float(round(expected_live_elec, 6))
    sat_map = {r["resource"]: r for r in by_site["satellite-platform"]["resources"]}
    assert sat_map["crew_hours_per_day"]["value"] == 0.0
    assert sat_map["electricity_kwh_per_day"]["value"] == 0.0


def test_frozen_contribution_v2_schema_invariants_7_sites_and_honesty_boundaries() -> None:
    scenario, sha = sm.load_scenario_v2(SCENARIO_V2_PATH, verify_pin=True)
    obj, _ = sm.load_strict_json(CONTRIBUTION_V2_PATH)

    assert sm.validate_multisite_contribution_invariants(obj, scenario, sha) == []
    assert set(obj.keys()) == sm.REQUIRED_CONTRIBUTION_V2_KEYS
    assert obj["schema"] == "settlement-contribution/2"
    assert obj["scenario_id"] == "settlement-002"
    assert obj["scenario_sha256"] == PINNED_SCENARIO_V2_SHA256
    assert obj["repo"] == "uniStemCourseSimulators"
    assert obj["zone_id"] == "training-center"
    assert obj["synthetic"] is True
    assert obj["generated_by"] == sm.GENERATED_BY_CMD

    site_profiles = obj["site_profiles"]
    assert len(site_profiles) == 7
    assert [sp["site_id"] for sp in site_profiles] == EXPECTED_SORTED_SITES

    canonical_resources = set(scenario["resources"])
    for sp in site_profiles:
        assert set(sp.keys()) == sm.REQUIRED_SITE_PROFILE_KEYS
        by_res = {r["resource"]: r for r in sp["resources"]}
        assert len(sp["resources"]) == 9
        assert set(by_res.keys()) == canonical_resources

        if sp["site_id"] == "earth-subsurface":
            assert sp["applicability"] == "applicable"
        elif sp["site_id"] == "satellite-platform":
            assert sp["applicability"] == "not_applicable"
        else:
            assert sp["applicability"] == "limited_envelope"

        if sp["site_id"] == "satellite-platform":
            assert by_res["crew_hours_per_day"]["direction"] == "demand"
            assert by_res["crew_hours_per_day"]["status"] == "declared_assumption"
            assert by_res["crew_hours_per_day"]["value"] == 0.0
            assert by_res["electricity_kwh_per_day"]["direction"] == "demand"
            assert by_res["electricity_kwh_per_day"]["status"] == "declared_assumption"
            assert by_res["electricity_kwh_per_day"]["value"] == 0.0
        else:
            assert by_res["crew_hours_per_day"]["direction"] == "demand"
            assert by_res["crew_hours_per_day"]["status"] == "declared_assumption"
            assert by_res["crew_hours_per_day"]["value"] == float(sm.FROZEN_PHASE2_CREW_HOURS_PER_DAY)
            assert "workload.estimated_total_hours = null" in by_res["crew_hours_per_day"]["basis"]
            assert by_res["electricity_kwh_per_day"]["direction"] == "demand"
            assert by_res["electricity_kwh_per_day"]["status"] == "declared_assumption"
            assert by_res["electricity_kwh_per_day"]["value"] == float(
                sm.FROZEN_PHASE2_ELECTRICITY_KWH_PER_DAY
            )

        for res_name in UNMODELED_RESOURCES:
            entry = by_res[res_name]
            assert entry["direction"] == "demand"
            assert entry["status"] == "not_assessed"
            assert entry["value"] is None

    services_by_id = {s["service_id"]: s for s in obj["services"]}
    assert set(services_by_id.keys()) == {
        "crew_training",
        "power_and_water_utilities",
        "evidence_desk",
    }
    assert services_by_id["crew_training"]["direction"] == "provides"
    assert services_by_id["crew_training"]["counterpart_zone"] is None
    assert services_by_id["crew_training"]["status"] == "derived"
    assert services_by_id["power_and_water_utilities"]["direction"] == "needs"
    assert services_by_id["power_and_water_utilities"]["counterpart_zone"] == "life-support"
    assert services_by_id["power_and_water_utilities"]["status"] == "declared_assumption"
    assert services_by_id["evidence_desk"]["direction"] == "needs"
    assert services_by_id["evidence_desk"]["counterpart_zone"] == "medical-research"
    assert services_by_id["evidence_desk"]["status"] == "planned"

    gates_text = "\n".join(obj["gates"])
    assert "BG-001..015 remain UNRESOLVED" in gates_text
    assert "deep-space-ship" in gates_text
    assert "Sustainability remains not_assessed" in gates_text
    assert "partial, unreviewed, and formative-only" in gates_text
    assert "workload.estimated_total_hours = null" in gates_text


def test_fail_closed_on_scenario_pin_unmapped_course_unmapped_site_and_imputation(
    tmp_path: Path,
) -> None:
    live = _read_live_manifest_counts()
    scenario_obj = json.loads(SCENARIO_V2_PATH.read_text(encoding="utf-8"))

    # Pin mismatch on modified scenario.
    scaled_scenario = tmp_path / "scenario-45d.json"
    scaled_obj = copy.deepcopy(scenario_obj)
    scaled_obj["horizon_days"] = 45
    scaled_scenario.write_bytes(sm.canonical_json_bytes(scaled_obj))

    with pytest.raises(sm.SettlementMultisiteError, match="mismatch"):
        sm.load_scenario_v2(scaled_scenario, verify_pin=True)

    # Without pin verification, scaling horizon_days to 45 scales daily hours proportionally.
    mapping_45 = sm.build_multisite_curriculum_map(
        repo_root=ROOT,
        scenario_path=scaled_scenario,
        verify_pin=False,
    )
    assert mapping_45["catalog"]["crewed_daily_crew_hours"] == float(
        round(Decimal(live["lesson_count"]) / Decimal(45), 6)
    )

    # Undeclared site in scenario must fail closed.
    extra_site_scenario = tmp_path / "scenario-extra-site.json"
    extra_site_obj = copy.deepcopy(scenario_obj)
    extra_site_obj["sites"].append(
        {
            "atmosphere_mode": "pressurized_test",
            "gravity_g": 0.5,
            "resupply_mode": "periodic_test",
            "site_id": "ceres-demo",
            "source_fixture": "examples/demo.json",
            "tier": "comparative_exploration",
            "title": "Ceres Demo",
        }
    )
    extra_site_scenario.write_bytes(sm.canonical_json_bytes(extra_site_obj))
    with pytest.raises(sm.SettlementMultisiteError, match="unmapped site"):
        sm.build_multisite_curriculum_map(
            repo_root=ROOT,
            scenario_path=extra_site_scenario,
            verify_pin=False,
        )

    # Unmapped course on disk must fail closed.
    fake_root = tmp_path / "repo"
    fake_courses = fake_root / "content" / "courses"
    for src in (ROOT / "content" / "courses").glob("*/course.json"):
        dest = fake_courses / src.parent.name / "course.json"
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
    extra_course = fake_courses / "unmapped-multisite-course" / "course.json"
    extra_course.parent.mkdir(parents=True, exist_ok=True)
    extra_course.write_text('{"id": "unmapped-multisite-course"}\n', encoding="utf-8")

    with pytest.raises(sm.SettlementMultisiteError, match="unmapped course"):
        sm.build_multisite_curriculum_map(repo_root=fake_root, scenario_path=SCENARIO_V2_PATH)

    # Imputing a numeric value for not_assessed or unsorting site_profiles must fail validation.
    scenario, sha = sm.load_scenario_v2(SCENARIO_V2_PATH, verify_pin=True)
    mutated = json.loads(CONTRIBUTION_V2_PATH.read_text(encoding="utf-8"))
    for res in mutated["site_profiles"][0]["resources"]:
        if res["status"] == "not_assessed":
            res["value"] = 0.0
            break
    errs = sm.validate_multisite_contribution_invariants(mutated, scenario, sha)
    assert any("must be null for not_assessed" in e for e in errs)

    unsorted = json.loads(CONTRIBUTION_V2_PATH.read_text(encoding="utf-8"))
    unsorted["site_profiles"] = list(reversed(unsorted["site_profiles"]))
    errs_sort = sm.validate_multisite_contribution_invariants(unsorted, scenario, sha)
    assert any("sorted" in e for e in errs_sort)


def test_cli_check_map_and_emit_drift_detection(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    live = _read_live_manifest_counts()
    expected_delta = live["lesson_count"] - sm.FROZEN_PHASE2_LESSON_COUNT
    expected_delta_str = f"+{expected_delta}" if expected_delta >= 0 else str(expected_delta)

    assert sm.main(["check"]) == 0
    out_check = capsys.readouterr().out
    assert PINNED_CONTRIBUTION_V2_SHA256 in out_check
    assert f"{live['lesson_count']} lessons" in out_check
    assert "7 sites" in out_check
    assert expected_delta_str in out_check

    assert sm.main(["map", "--format", "json"]) == 0
    mapped = json.loads(capsys.readouterr().out)
    assert mapped["catalog"]["lesson_count"] == live["lesson_count"]
    assert [s["site_id"] for s in mapped["sites"]] == EXPECTED_SORTED_SITES

    assert sm.main(["map", "--format", "markdown"]) == 0
    md_out = capsys.readouterr().out
    for sid in EXPECTED_SORTED_SITES:
        assert f"`{sid}`" in md_out

    out_file = tmp_path / "contribution.json"
    assert sm.main(["emit", "--out", str(out_file)]) == 0
    assert sm.main(["emit", "--out", str(out_file), "--check"]) == 0

    # Drift detection fails closed with exit code 2.
    out_file.write_text("{}\n", encoding="utf-8")
    assert sm.main(["emit", "--out", str(out_file), "--check"]) == 2
