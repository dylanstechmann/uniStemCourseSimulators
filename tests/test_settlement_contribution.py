"""Tests for the settlement-001 curriculum mapper and contribution emitter.

Agent-run structural, determinism, and schema-invariant tests for the synthetic
hobby/learning settlement-001 contribution. Courses remain partial, unreviewed,
and formative-only; BG-001..015 remain UNRESOLVED and sustainability remains
not_assessed.
"""

from __future__ import annotations

from decimal import Decimal
import json
from pathlib import Path
import shutil

import pytest

from tools import settlement_contribution as sc

ROOT = Path(__file__).resolve().parents[1]
SCENARIO_PATH = ROOT / "examples" / "settlement-001" / "scenario.json"
CONTRIBUTION_PATH = ROOT / "examples" / "settlement-001" / "contribution.json"

PINNED_SCENARIO_BYTES = 6432
PINNED_SCENARIO_SHA256 = "7f0afd3e4553a3ba2560fba8256aba6ba68c4c8fb0c75b495e51cb2317f73e00"
PINNED_CONTRIBUTION_BYTES = 7931
PINNED_CONTRIBUTION_SHA256 = "1bdfdeba1080934a0c42df7090ee28809a0f5496128a38c64aadd08d0cec53f3"


def test_vendored_scenario_matches_pin() -> None:
    raw = SCENARIO_PATH.read_bytes()
    assert len(raw) == PINNED_SCENARIO_BYTES
    assert sc.sha256_bytes(raw) == PINNED_SCENARIO_SHA256
    scenario, sha = sc.load_scenario(SCENARIO_PATH, verify_pin=True)
    assert sha == PINNED_SCENARIO_SHA256
    assert scenario["schema"] == "settlement-scenario/1"
    assert scenario["scenario_id"] == "settlement-001"
    assert scenario["synthetic"] is True
    assert scenario["horizon_days"] == 30
    assert scenario["population"]["residents"] == 24
    assert len(scenario["resources"]) == 9
    assert len(scenario["zones"]) == 10


def test_curriculum_zone_mapper_covers_all_courses_and_zones_without_double_counting() -> None:
    mapping = sc.build_curriculum_zone_map(repo_root=ROOT, scenario_path=SCENARIO_PATH)
    totals = mapping["totals"]

    assert totals["course_count"] == 33
    assert totals["lesson_count"] == 738
    assert totals["instructional_weeks"] == 409
    assert totals["measured_workload_courses"] == 0
    assert totals["unmeasured_workload_courses"] == 33
    assert totals["all_zones_covered"] is True
    assert totals["crew_hours_status"] == "declared_assumption"
    assert totals["total_horizon_training_hours"] == 738.0
    assert totals["total_daily_crew_hours"] == 24.6
    assert totals["daily_hours_per_resident"] == 1.025

    # Every course appears in exactly one zone's primary_course_ids (no double counting).
    primary_ids = [cid for zone in mapping["zones"] for cid in zone["primary_course_ids"]]
    assert len(primary_ids) == 33
    assert len(set(primary_ids)) == 33
    assert sum(zone["primary_lesson_count"] for zone in mapping["zones"]) == 738
    assert sum(zone["horizon_training_hours"] for zone in mapping["zones"]) == 738.0

    # Markdown rendering includes all 10 zones and exact summary figures.
    md = sc.render_curriculum_markdown(mapping)
    assert "738 crew-hours / 30 days = **24.6 crew-hours/day**" in md
    for zone in mapping["zones"]:
        assert f"| `{zone['zone_id']}` |" in md


def test_committed_contribution_matches_deterministic_emitter_and_pin() -> None:
    committed_raw = CONTRIBUTION_PATH.read_bytes()
    assert len(committed_raw) == PINNED_CONTRIBUTION_BYTES
    assert sc.sha256_bytes(committed_raw) == PINNED_CONTRIBUTION_SHA256

    built = sc.build_contribution(repo_root=ROOT, scenario_path=SCENARIO_PATH)
    emitted_raw = sc.canonical_json_bytes(built)
    assert emitted_raw == committed_raw
    assert b"\r\n" not in committed_raw
    assert committed_raw.endswith(b"\n")


def test_contribution_schema_invariants_and_honesty_boundaries() -> None:
    scenario, sha = sc.load_scenario(SCENARIO_PATH, verify_pin=True)
    obj, _ = sc.load_strict_json(CONTRIBUTION_PATH)

    assert sc.validate_contribution_invariants(obj, scenario, sha) == []
    assert obj["schema"] == "settlement-contribution/1"
    assert obj["scenario_id"] == "settlement-001"
    assert obj["scenario_sha256"] == PINNED_SCENARIO_SHA256
    assert obj["repo"] == "uniStemCourseSimulators"
    assert obj["zone_id"] == "training-center"
    assert obj["site"] == "earth-subsurface"
    assert obj["synthetic"] is True
    assert obj["generated_by"] == sc.GENERATED_BY_CMD

    by_resource = {r["resource"]: r for r in obj["resources"]}
    assert set(by_resource.keys()) == set(scenario["resources"])
    assert len(obj["resources"]) == 9

    assert by_resource["crew_hours_per_day"]["direction"] == "demand"
    assert by_resource["crew_hours_per_day"]["status"] == "declared_assumption"
    assert by_resource["crew_hours_per_day"]["value"] == 24.6
    assert "workload.estimated_total_hours = null" in by_resource["crew_hours_per_day"]["basis"]

    assert by_resource["electricity_kwh_per_day"]["direction"] == "demand"
    assert by_resource["electricity_kwh_per_day"]["status"] == "declared_assumption"
    assert by_resource["electricity_kwh_per_day"]["value"] == 3.69

    unmodeled = {
        "water_l_per_day",
        "floor_area_m2",
        "robot_hours_per_day",
        "drone_flight_minutes_per_day",
        "oxygen_kg_per_day",
        "consumables_kg_per_day",
        "food_kcal_per_day",
    }
    for res_name in unmodeled:
        entry = by_resource[res_name]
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
    assert "Sustainability remains not_assessed" in gates_text
    assert "partial, unreviewed, and formative-only" in gates_text


def test_fail_closed_on_scenario_pin_mismatch_and_unmapped_course(tmp_path: Path) -> None:
    bad_scenario = tmp_path / "scenario.json"
    scenario_obj = json.loads(SCENARIO_PATH.read_text(encoding="utf-8"))
    scenario_obj["horizon_days"] = 45
    bad_scenario.write_bytes(sc.canonical_json_bytes(scenario_obj))

    with pytest.raises(sc.SettlementContributionError, match="SHA-256 mismatch"):
        sc.load_scenario(bad_scenario, verify_pin=True)

    # Without pin verification, scaling horizon_days to 45 scales daily hours proportionally.
    mapping_45 = sc.build_curriculum_zone_map(
        repo_root=ROOT,
        scenario_path=bad_scenario,
        verify_pin=False,
    )
    assert mapping_45["totals"]["total_daily_crew_hours"] == float(round(Decimal(738) / Decimal(45), 6))

    # Copying manifests and adding an unmapped course must fail closed.
    fake_root = tmp_path / "repo"
    fake_courses = fake_root / "content" / "courses"
    for src in (ROOT / "content" / "courses").glob("*/course.json"):
        dest = fake_courses / src.parent.name / "course.json"
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
    extra = fake_courses / "unmapped-demo-course" / "course.json"
    extra.parent.mkdir(parents=True, exist_ok=True)
    extra.write_text('{"id": "unmapped-demo-course"}\n', encoding="utf-8")

    with pytest.raises(sc.SettlementContributionError, match="unmapped course"):
        sc.build_curriculum_zone_map(repo_root=fake_root, scenario_path=SCENARIO_PATH)


def test_cli_check_emit_and_map(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert sc.main(["check"]) == 0
    out_check = capsys.readouterr().out
    assert PINNED_CONTRIBUTION_SHA256 in out_check

    assert sc.main(["map", "--format", "json"]) == 0
    mapped = json.loads(capsys.readouterr().out)
    assert mapped["totals"]["lesson_count"] == 738

    out_file = tmp_path / "contribution.json"
    assert sc.main(["emit", "--out", str(out_file)]) == 0
    assert out_file.read_bytes() == CONTRIBUTION_PATH.read_bytes()

    # Drift detection fails closed with non-zero exit code.
    out_file.write_text("{}\n", encoding="utf-8")
    assert sc.main(["emit", "--out", str(out_file), "--check"]) == 2
