"""Tests for the settlement-001 curriculum mapper and contribution emitter.

Agent-run structural, determinism, and schema-invariant tests for the synthetic
hobby/learning settlement-001 contribution. Live curriculum-map assertions derive
directly from ``content/courses/*/course.json`` manifests, while the committed
``examples/settlement-001/contribution.json`` remains pinned to the frozen Phase 2
738-lesson snapshot referenced by ``habitat-resource-sandbox`` commit ``ea23ff22``.

Courses remain partial, unreviewed, and formative-only; BG-001..015 remain
UNRESOLVED and sustainability remains not_assessed.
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

# Frozen Phase 2 snapshot pinned by habitat-resource-sandbox commit ea23ff22.
PINNED_CONTRIBUTION_BYTES = 7931
PINNED_CONTRIBUTION_SHA256 = "1bdfdeba1080934a0c42df7090ee28809a0f5496128a38c64aadd08d0cec53f3"
MIN_LESSONS_ADDED_AFTER_PHASE_2 = 3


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


def test_curriculum_zone_mapper_covers_all_live_courses_and_zones_without_double_counting() -> None:
    live = _read_live_manifest_counts()
    mapping = sc.build_curriculum_zone_map(repo_root=ROOT, scenario_path=SCENARIO_PATH)
    totals = mapping["totals"]

    expected_horizon_hours = Decimal(live["lesson_count"]) * sc.SYNTHETIC_HOURS_PER_LESSON
    expected_daily_hours = expected_horizon_hours / Decimal(30)
    expected_per_resident = expected_daily_hours / Decimal(24)

    assert totals["course_count"] == live["course_count"]
    assert totals["lesson_count"] == live["lesson_count"]
    assert totals["instructional_weeks"] == live["instructional_weeks"]
    assert totals["measured_workload_courses"] == live["measured_courses"]
    assert totals["unmeasured_workload_courses"] == live["unmeasured_courses"]
    assert totals["all_zones_covered"] is True
    assert totals["crew_hours_status"] == "declared_assumption"
    assert totals["total_horizon_training_hours"] == float(round(expected_horizon_hours, 6))
    assert totals["total_daily_crew_hours"] == float(round(expected_daily_hours, 6))
    assert totals["daily_hours_per_resident"] == float(round(expected_per_resident, 6))

    # Every course appears in exactly one zone's primary_course_ids (no double counting).
    primary_ids = [cid for zone in mapping["zones"] for cid in zone["primary_course_ids"]]
    assert len(primary_ids) == live["course_count"]
    assert len(set(primary_ids)) == live["course_count"]
    assert sum(zone["primary_lesson_count"] for zone in mapping["zones"]) == live["lesson_count"]
    assert sum(zone["horizon_training_hours"] for zone in mapping["zones"]) == float(
        round(expected_horizon_hours, 6)
    )

    # Markdown rendering includes all 10 zones and exact live summary figures.
    md = sc.render_curriculum_markdown(mapping)
    assert f"{live['lesson_count']} crew-hours / 30 days =" in md
    for zone in mapping["zones"]:
        assert f"| `{zone['zone_id']}` |" in md


def test_frozen_phase2_snapshot_pin_and_post_phase2_lesson_delta() -> None:
    committed_raw = CONTRIBUTION_PATH.read_bytes()
    assert len(committed_raw) == PINNED_CONTRIBUTION_BYTES
    assert sc.sha256_bytes(committed_raw) == PINNED_CONTRIBUTION_SHA256
    assert b"\r\n" not in committed_raw
    assert committed_raw.endswith(b"\n")

    # Live catalog differs from the frozen Phase 2 snapshot by the lessons added after Phase 2.
    live = _read_live_manifest_counts()
    snapshot_lessons = sc.FROZEN_PHASE2_LESSON_COUNT
    assert live["lesson_count"] - snapshot_lessons >= MIN_LESSONS_ADDED_AFTER_PHASE_2

    # Live emission is deterministic and self-validating against the current catalog.
    live_1 = sc.build_contribution(repo_root=ROOT, scenario_path=SCENARIO_PATH)
    live_2 = sc.build_contribution(repo_root=ROOT, scenario_path=SCENARIO_PATH)
    live_bytes_1 = sc.canonical_json_bytes(live_1)
    live_bytes_2 = sc.canonical_json_bytes(live_2)
    assert live_bytes_1 == live_bytes_2
    assert b"\r\n" not in live_bytes_1

    expected_live_crew = Decimal(live["lesson_count"]) / Decimal(30)
    expected_live_elec = expected_live_crew * sc.WORKSTATION_KW_PER_ACTIVE_LEARNER
    live_by_res = {r["resource"]: r for r in live_1["resources"]}
    assert live_by_res["crew_hours_per_day"]["value"] == float(round(expected_live_crew, 6))
    assert live_by_res["electricity_kwh_per_day"]["value"] == float(round(expected_live_elec, 6))


def test_frozen_contribution_schema_invariants_and_honesty_boundaries() -> None:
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
    assert by_resource["crew_hours_per_day"]["value"] == float(sc.FROZEN_PHASE2_CREW_HOURS_PER_DAY)
    assert "workload.estimated_total_hours = null" in by_resource["crew_hours_per_day"]["basis"]

    assert by_resource["electricity_kwh_per_day"]["direction"] == "demand"
    assert by_resource["electricity_kwh_per_day"]["status"] == "declared_assumption"
    assert by_resource["electricity_kwh_per_day"]["value"] == float(
        sc.FROZEN_PHASE2_ELECTRICITY_KWH_PER_DAY
    )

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
    live = _read_live_manifest_counts()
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
    assert mapping_45["totals"]["total_daily_crew_hours"] == float(
        round(Decimal(live["lesson_count"]) / Decimal(45), 6)
    )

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
    live = _read_live_manifest_counts()
    expected_delta = live["lesson_count"] - sc.FROZEN_PHASE2_LESSON_COUNT
    expected_delta_str = f"+{expected_delta}" if expected_delta >= 0 else str(expected_delta)
    assert sc.main(["check"]) == 0
    out_check = capsys.readouterr().out
    assert PINNED_CONTRIBUTION_SHA256 in out_check
    assert f"{live['lesson_count']} lessons" in out_check
    assert expected_delta_str in out_check

    assert sc.main(["map", "--format", "json"]) == 0
    mapped = json.loads(capsys.readouterr().out)
    assert mapped["totals"]["lesson_count"] == live["lesson_count"]

    out_file = tmp_path / "contribution.json"
    assert sc.main(["emit", "--out", str(out_file)]) == 0
    assert sc.main(["emit", "--out", str(out_file), "--check"]) == 0

    # Drift detection fails closed with non-zero exit code.
    out_file.write_text("{}\n", encoding="utf-8")
    assert sc.main(["emit", "--out", str(out_file), "--check"]) == 2
