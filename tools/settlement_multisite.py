#!/usr/bin/env python3
"""Settlement-002 7-site curriculum mapper and multi-site contribution emitter.

AI-assisted personal hobby and learning prototype. Reads declared course
manifests under ``content/courses/*/course.json``, partitions every authored
partial course package across the 10 settlement zones without double-counting,
maps synthetic training demand across all 7 ``settlement-002`` sites (6 crewed
sites + 1 uncrewed ``satellite-platform``, with integrated ``deep-space-ship``
explicitly deferred), and emits a canonical ``settlement-contribution/2`` JSON
artifact for ``uniStemCourseSimulators`` (zone ``training-center``).

All quantities are synthetic and illustrative. Every course package remains
partial, unreviewed, and formative-only (``workload.estimated_total_hours`` is
currently ``null`` / unmeasured in all manifests). No academic credit,
accreditation, university equivalency, course completion, sustainability,
physical, habitation, life-support, clinical, biological, agronomic, or
construction readiness is claimed. ``BG-001..015`` remain UNRESOLVED and
``sustainability`` remains ``not_assessed``.
"""

from __future__ import annotations

import argparse
import math
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any

try:
    from tools import settlement_contribution as v1
except ModuleNotFoundError:  # pragma: no cover - direct CLI invocation
    import settlement_contribution as v1

SCENARIO_V2_SCHEMA = "settlement-scenario/2"
CONTRIBUTION_V2_SCHEMA = "settlement-contribution/2"
EXPECTED_SCENARIO_ID = "settlement-002"
EXPECTED_SCENARIO_BYTES = 9129
EXPECTED_SCENARIO_SHA256 = "6ea84242c01b3dfdb44ce62723e6de99651c0ccab531f7f120cfd0ea1b35e9ea"

# Frozen Phase 2 snapshot pinned for the settlement-002 multi-site hub balance.
# Reconciles the settlement-001 738 -> 739 lesson delta after Lesson 16.
FROZEN_PHASE2_CONTRIBUTION_SHA256 = (
    "b125d5c57b0f894b36237814be26483bff644e7755e4e29de0aeb0ccdb84ba8b"
)
FROZEN_PHASE2_CONTRIBUTION_BYTES = 37712
FROZEN_PHASE2_LESSON_COUNT = 739
FROZEN_PHASE2_CREW_HOURS_PER_DAY = Decimal("24.633333")
FROZEN_PHASE2_ELECTRICITY_KWH_PER_DAY = Decimal("3.695")
SETTLEMENT_001_BASELINE_LESSON_COUNT = v1.FROZEN_PHASE2_LESSON_COUNT

REPO_ID = v1.REPO_ID
ZONE_ID = v1.ZONE_ID

SYNTHETIC_HOURS_PER_LESSON = v1.SYNTHETIC_HOURS_PER_LESSON
COHORT_PASSES_PER_HORIZON = v1.COHORT_PASSES_PER_HORIZON
WORKSTATION_KW_PER_ACTIVE_LEARNER = v1.WORKSTATION_KW_PER_ACTIVE_LEARNER

GENERATED_BY_CMD = (
    "python3 tools/settlement_multisite.py emit "
    "--out examples/settlement-002/contribution.json"
)

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCENARIO_PATH = REPO_ROOT / "examples" / "settlement-002" / "scenario.json"
DEFAULT_CONTRIBUTION_PATH = REPO_ROOT / "examples" / "settlement-002" / "contribution.json"

VALID_SITE_TIERS = frozenset({"priority_integrated", "comparative_exploration"})
VALID_APPLICABILITIES = frozenset({"applicable", "limited_envelope", "not_applicable"})

REQUIRED_CONTRIBUTION_V2_KEYS = frozenset(
    {
        "schema",
        "scenario_id",
        "scenario_sha256",
        "repo",
        "zone_id",
        "synthetic",
        "site_profiles",
        "services",
        "dependencies",
        "gates",
        "generated_by",
    }
)
REQUIRED_SITE_PROFILE_KEYS = frozenset(
    {"site_id", "applicability", "applicability_note", "resources"}
)
REQUIRED_RESOURCE_KEYS = frozenset(
    {"resource", "direction", "value", "status", "basis", "source_ref"}
)
REQUIRED_SERVICE_KEYS = frozenset(
    {"service_id", "direction", "counterpart_zone", "status", "description"}
)
REQUIRED_DEPENDENCY_KEYS = frozenset({"on_repo", "reason"})

# Exhaustive site applicability and crewing map across all 7 settlement-002 sites.
SITE_TRAINING_POLICIES: dict[str, dict[str, Any]] = {
    "earth-subsurface": {
        "crewed": True,
        "applicability": "applicable",
        "applicability_note": (
            "Priority integrated Earth subsurface baseline (1.0 g); all 33 partial STEM, "
            "habitat, agriculture, construction, bioengineering, and robotics courses and "
            "local CourseLab workstation assumptions apply directly to the 24-resident cohort."
        ),
    },
    "earth-underwater": {
        "crewed": True,
        "applicability": "limited_envelope",
        "applicability_note": (
            "Comparative Earth underwater habitat (1.0 g); offline digital STEM courseware "
            "applies to the 24-resident cohort at the baseline synthetic planning allowance, "
            "while hyperbaric/subsea hull engineering, marine corrosion, and interruptible "
            "surface-umbilical procedures remain outside current course packages."
        ),
    },
    "mars-subsurface": {
        "crewed": True,
        "applicability": "limited_envelope",
        "applicability_note": (
            "Priority integrated Mars subsurface habitat (0.38 g); offline digital STEM "
            "courseware applies to the 24-resident cohort and agriculture-construction-habitats "
            "includes a synthetic Earth/Moon/Mars water-delivery audit exercise, while Martian "
            "0.38 g mechanics, thin-CO2/dust constraints, and infrequent transfer-window "
            "operational modules remain unauthored."
        ),
    },
    "moon-subsurface": {
        "crewed": True,
        "applicability": "limited_envelope",
        "applicability_note": (
            "Priority integrated Moon subsurface habitat (0.165 g); offline digital STEM "
            "courseware applies to the 24-resident cohort and agriculture-construction-habitats "
            "includes a synthetic Earth/Moon/Mars water-delivery audit exercise, while lunar "
            "0.165 g mechanics, vacuum/regolith operations, radiation, and orbital-resupply "
            "operational modules remain unauthored."
        ),
    },
    "orbital-station": {
        "crewed": True,
        "applicability": "limited_envelope",
        "applicability_note": (
            "Comparative ISS-like microgravity orbital station (0.0 g); offline digital STEM "
            "courseware applies to the 24-resident cohort, while virtual wet-lab and "
            "bench-practice simulations assume terrestrial 1.0 g fluid handling and do not "
            "model microgravity procedures."
        ),
    },
    "satellite-platform": {
        "crewed": False,
        "applicability": "not_applicable",
        "applicability_note": (
            "Comparative uncrewed or periodically tended microgravity satellite platform (0.0 g); "
            "no permanent resident cohort is stationed onsite, so daily resident training hours "
            "and onboard training-workstation electricity are 0.0 (declared_assumption) and all "
            "other physical resources remain not_assessed."
        ),
    },
    "sky-island": {
        "crewed": True,
        "applicability": "limited_envelope",
        "applicability_note": (
            "Comparative high-altitude sky-island habitat (1.0 g); offline digital STEM "
            "courseware applies to the 24-resident cohort at the baseline synthetic planning "
            "allowance, while wind-intermittency and atmospheric-condensation-specific "
            "operations remain outside current course packages."
        ),
    },
}

SettlementMultisiteError = v1.SettlementContributionError
canonical_json_bytes = v1.canonical_json_bytes
sha256_bytes = v1.sha256_bytes
load_strict_json = v1.load_strict_json


def _is_non_empty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_valid_number(value: Any) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        and value >= 0
    )


def load_scenario_v2(
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    *,
    verify_pin: bool = True,
) -> tuple[dict[str, Any], str]:
    """Load and validate the vendored settlement-002 scenario file."""
    obj, raw = load_strict_json(scenario_path)
    if not isinstance(obj, dict):
        raise SettlementMultisiteError("scenario root must be a JSON object")
    if obj.get("schema") != SCENARIO_V2_SCHEMA:
        raise SettlementMultisiteError(
            f"scenario.schema must be {SCENARIO_V2_SCHEMA!r}, got {obj.get('schema')!r}"
        )
    if obj.get("synthetic") is not True:
        raise SettlementMultisiteError("scenario.synthetic must be true")
    horizon = obj.get("horizon_days")
    if not isinstance(horizon, int) or isinstance(horizon, bool) or horizon <= 0:
        raise SettlementMultisiteError("scenario.horizon_days must be a positive integer")
    pop = obj.get("population")
    if (
        not isinstance(pop, dict)
        or not isinstance(pop.get("residents"), int)
        or isinstance(pop.get("residents"), bool)
        or pop["residents"] <= 0
    ):
        raise SettlementMultisiteError("scenario.population.residents must be a positive integer")

    sites = obj.get("sites")
    if not isinstance(sites, list) or not sites:
        raise SettlementMultisiteError("scenario.sites must be a non-empty list")
    seen_sites: set[str] = set()
    for idx, site in enumerate(sites):
        if not isinstance(site, dict):
            raise SettlementMultisiteError(f"scenario.sites[{idx}] must be an object")
        sid = site.get("site_id")
        if not _is_non_empty_str(sid):
            raise SettlementMultisiteError(f"scenario.sites[{idx}].site_id must be a non-empty string")
        if sid in seen_sites:
            raise SettlementMultisiteError(f"duplicate scenario site_id: {sid!r}")
        seen_sites.add(sid)
        if site.get("tier") not in VALID_SITE_TIERS:
            raise SettlementMultisiteError(
                f"scenario.sites[{idx}].tier invalid: {site.get('tier')!r}"
            )
        if not _is_valid_number(site.get("gravity_g")):
            raise SettlementMultisiteError(f"scenario.sites[{idx}].gravity_g invalid")

    resources = obj.get("resources")
    if (
        not isinstance(resources, list)
        or not resources
        or not all(_is_non_empty_str(r) for r in resources)
        or len(set(resources)) != len(resources)
    ):
        raise SettlementMultisiteError("scenario.resources must be a non-empty list of unique strings")

    if not isinstance(obj.get("deferred_sites"), list):
        raise SettlementMultisiteError("scenario.deferred_sites must be a list")
    if not isinstance(obj.get("zones"), list) or not obj["zones"]:
        raise SettlementMultisiteError("scenario.zones must be a non-empty list")
    if not isinstance(obj.get("services"), list) or not obj["services"]:
        raise SettlementMultisiteError("scenario.services must be a non-empty list")

    scenario_sha = sha256_bytes(raw)
    if verify_pin:
        if obj.get("scenario_id") != EXPECTED_SCENARIO_ID:
            raise SettlementMultisiteError(
                f"scenario_id mismatch: expected {EXPECTED_SCENARIO_ID!r}, got {obj.get('scenario_id')!r}"
            )
        if len(raw) != EXPECTED_SCENARIO_BYTES:
            raise SettlementMultisiteError(
                f"scenario byte-size mismatch: expected {EXPECTED_SCENARIO_BYTES}, got {len(raw)}"
            )
        if scenario_sha != EXPECTED_SCENARIO_SHA256:
            raise SettlementMultisiteError(
                f"scenario SHA-256 mismatch: expected {EXPECTED_SCENARIO_SHA256}, got {scenario_sha}"
            )
    return obj, scenario_sha


def _scan_live_curriculum(
    repo_root: Path,
    scenario: dict[str, Any],
    *,
    hours_per_lesson: Decimal,
    cohort_passes: Decimal,
) -> dict[str, Any]:
    """Read live content/courses/*/course.json manifests and compute exact Decimal totals."""
    if hours_per_lesson <= 0:
        raise SettlementMultisiteError("hours_per_lesson must be positive")
    if cohort_passes <= 0:
        raise SettlementMultisiteError("cohort_passes must be positive")

    horizon_days = int(scenario["horizon_days"])
    residents = int(scenario["population"]["residents"])
    horizon_dec = Decimal(horizon_days)
    residents_dec = Decimal(residents)

    zones_by_id = {z["zone_id"]: z for z in scenario["zones"]}
    courses_dir = repo_root / "content" / "courses"
    if not courses_dir.is_dir():
        raise SettlementMultisiteError(f"courses directory not found: {courses_dir}")

    manifest_paths = sorted(courses_dir.glob("*/course.json"))
    if not manifest_paths:
        raise SettlementMultisiteError(f"no course.json manifests found under {courses_dir}")

    discovered_ids = {p.parent.name for p in manifest_paths}
    mapped_ids = set(v1.COURSE_ZONE_MAPPING.keys())
    unmapped = sorted(discovered_ids - mapped_ids)
    missing_from_disk = sorted(mapped_ids - discovered_ids)
    if unmapped:
        raise SettlementMultisiteError(
            "unmapped course(s) in content/courses/: " + ", ".join(unmapped)
        )
    if missing_from_disk:
        raise SettlementMultisiteError(
            "COURSE_ZONE_MAPPING references missing course(s): " + ", ".join(missing_from_disk)
        )

    course_records: list[dict[str, Any]] = []
    zone_acc: dict[str, dict[str, Any]] = {
        z["zone_id"]: {
            "zone_id": z["zone_id"],
            "zone_title": z["title"],
            "zone_repos": list(z["repos"]),
            "primary_course_ids": [],
            "secondary_course_ids": [],
            "primary_course_count": 0,
            "primary_lesson_count": 0,
            "primary_instructional_weeks": 0,
            "primary_lesson_question_refs": 0,
            "primary_lesson_card_refs": 0,
            "measured_workload_courses": 0,
            "unmeasured_workload_courses": 0,
            "_horizon_hours": Decimal(0),
        }
        for z in scenario["zones"]
    }

    total_lessons = 0
    total_weeks = 0
    total_lesson_q_refs = 0
    total_lesson_c_refs = 0
    total_assessments = 0
    measured_courses = 0
    unmeasured_courses = 0
    total_horizon_hours = Decimal(0)

    for manifest_path in manifest_paths:
        manifest, _ = load_strict_json(manifest_path)
        course_id = manifest["id"]
        if course_id != manifest_path.parent.name:
            raise SettlementMultisiteError(
                f"{manifest_path}: manifest id {course_id!r} != directory {manifest_path.parent.name!r}"
            )
        spec = v1.COURSE_ZONE_MAPPING[course_id]
        primary_zone = spec["primary_zone"]
        secondary_zones = tuple(spec["secondary_zones"])
        if primary_zone not in zones_by_id:
            raise SettlementMultisiteError(f"{course_id}: unknown primary_zone {primary_zone!r}")
        for sz in secondary_zones:
            if sz not in zones_by_id:
                raise SettlementMultisiteError(f"{course_id}: unknown secondary_zone {sz!r}")
            if sz == primary_zone:
                raise SettlementMultisiteError(
                    f"{course_id}: secondary_zone {sz!r} duplicates primary_zone"
                )

        modules = manifest.get("modules", [])
        lessons = [lesson for mod in modules for lesson in mod.get("lessons", [])]
        lesson_count = len(lessons)
        instructional_weeks = int(manifest["duration"]["instructional_weeks"] or 0)
        lesson_q_refs = sum(len(lesson.get("question_ids", [])) for lesson in lessons)
        lesson_c_refs = sum(len(lesson.get("card_ids", [])) for lesson in lessons)
        assessment_count = len(manifest.get("assessments", []))

        workload = manifest.get("workload", {})
        manifest_total_hours = workload.get("estimated_total_hours")
        workload_measured = (
            isinstance(manifest_total_hours, (int, float))
            and not isinstance(manifest_total_hours, bool)
            and math.isfinite(manifest_total_hours)
            and manifest_total_hours > 0
        )

        if workload_measured:
            horizon_hours = Decimal(str(manifest_total_hours)) * cohort_passes
            hours_status = "derived"
            measured_courses += 1
        else:
            horizon_hours = Decimal(lesson_count) * hours_per_lesson * cohort_passes
            hours_status = "declared_assumption"
            unmeasured_courses += 1

        daily_hours = horizon_hours / horizon_dec
        rel_source = f"content/courses/{course_id}/course.json"

        course_records.append(
            {
                "assessment_count": assessment_count,
                "course_id": course_id,
                "daily_training_hours": v1._decimal_to_float(daily_hours),
                "domain": manifest["domain"],
                "horizon_training_hours": v1._decimal_to_float(horizon_hours),
                "hours_status": hours_status,
                "instructional_weeks": instructional_weeks,
                "lesson_card_refs": lesson_c_refs,
                "lesson_count": lesson_count,
                "lesson_question_refs": lesson_q_refs,
                "level": manifest["level"],
                "manifest_total_hours": manifest_total_hours,
                "maturity": manifest["maturity"],
                "module_count": len(modules),
                "primary_zone": primary_zone,
                "rationale": spec["rationale"],
                "secondary_zones": list(secondary_zones),
                "source_ref": rel_source,
                "title": manifest["title"],
                "version": manifest["version"],
                "workload_basis": workload.get("basis", ""),
                "workload_measured": workload_measured,
            }
        )

        zrec = zone_acc[primary_zone]
        zrec["primary_course_ids"].append(course_id)
        zrec["primary_course_count"] += 1
        zrec["primary_lesson_count"] += lesson_count
        zrec["primary_instructional_weeks"] += instructional_weeks
        zrec["primary_lesson_question_refs"] += lesson_q_refs
        zrec["primary_lesson_card_refs"] += lesson_c_refs
        if workload_measured:
            zrec["measured_workload_courses"] += 1
        else:
            zrec["unmeasured_workload_courses"] += 1
        zrec["_horizon_hours"] += horizon_hours

        for sz in secondary_zones:
            zone_acc[sz]["secondary_course_ids"].append(course_id)

        total_lessons += lesson_count
        total_weeks += instructional_weeks
        total_lesson_q_refs += lesson_q_refs
        total_lesson_c_refs += lesson_c_refs
        total_assessments += assessment_count
        total_horizon_hours += horizon_hours

    zones_summary: list[dict[str, Any]] = []
    for z in scenario["zones"]:
        zrec = zone_acc[z["zone_id"]]
        zhours: Decimal = zrec.pop("_horizon_hours")
        zrec["primary_course_ids"].sort()
        zrec["secondary_course_ids"].sort()
        zrec["horizon_training_hours"] = v1._decimal_to_float(zhours)
        zrec["daily_training_hours"] = v1._decimal_to_float(zhours / horizon_dec)
        zones_summary.append(zrec)

    crewed_daily_crew_hours = total_horizon_hours / horizon_dec
    crewed_daily_per_resident = crewed_daily_crew_hours / residents_dec
    crewed_daily_kwh = (total_horizon_hours * WORKSTATION_KW_PER_ACTIVE_LEARNER) / horizon_dec
    crew_hours_status = "derived" if unmeasured_courses == 0 else "declared_assumption"

    return {
        "courses": course_records,
        "zones": zones_summary,
        "course_count": len(course_records),
        "lesson_count": total_lessons,
        "instructional_weeks": total_weeks,
        "lesson_question_refs": total_lesson_q_refs,
        "lesson_card_refs": total_lesson_c_refs,
        "assessment_count": total_assessments,
        "measured_courses": measured_courses,
        "unmeasured_courses": unmeasured_courses,
        "total_horizon_hours_dec": total_horizon_hours,
        "crewed_daily_crew_hours_dec": crewed_daily_crew_hours,
        "crewed_daily_per_resident_dec": crewed_daily_per_resident,
        "crewed_daily_kwh_dec": crewed_daily_kwh,
        "crew_hours_status": crew_hours_status,
        "all_zones_covered": all(z["primary_course_count"] >= 1 for z in zones_summary),
    }


def _verify_site_policy_coverage(scenario: dict[str, Any]) -> None:
    declared_sites = {s["site_id"] for s in scenario["sites"]}
    mapped_sites = set(SITE_TRAINING_POLICIES.keys())
    unmapped = sorted(declared_sites - mapped_sites)
    extra = sorted(mapped_sites - declared_sites)
    if unmapped:
        raise SettlementMultisiteError(
            "unmapped site(s) in scenario.sites: " + ", ".join(unmapped)
        )
    if extra:
        raise SettlementMultisiteError(
            "SITE_TRAINING_POLICIES references undeclared site(s): " + ", ".join(extra)
        )


def build_multisite_curriculum_map(
    repo_root: Path = REPO_ROOT,
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    *,
    verify_pin: bool = True,
    hours_per_lesson: Decimal = SYNTHETIC_HOURS_PER_LESSON,
    cohort_passes: Decimal = COHORT_PASSES_PER_HORIZON,
) -> dict[str, Any]:
    """Read live course manifests and compute per-site training demand across all 7 sites."""
    scenario, scenario_sha = load_scenario_v2(scenario_path, verify_pin=verify_pin)
    _verify_site_policy_coverage(scenario)
    scan = _scan_live_curriculum(
        repo_root=repo_root,
        scenario=scenario,
        hours_per_lesson=hours_per_lesson,
        cohort_passes=cohort_passes,
    )

    horizon_days = int(scenario["horizon_days"])
    residents = int(scenario["population"]["residents"])
    site_records: list[dict[str, Any]] = []
    for site_meta in sorted(scenario["sites"], key=lambda s: s["site_id"]):
        sid = site_meta["site_id"]
        policy = SITE_TRAINING_POLICIES[sid]
        crewed = bool(policy["crewed"])
        if crewed:
            crew_h = v1._decimal_to_float(scan["crewed_daily_crew_hours_dec"])
            per_res = v1._decimal_to_float(scan["crewed_daily_per_resident_dec"])
            elec_kwh = v1._decimal_to_float(scan["crewed_daily_kwh_dec"])
            crew_status = scan["crew_hours_status"]
        else:
            crew_h = 0.0
            per_res = 0.0
            elec_kwh = 0.0
            crew_status = "declared_assumption"

        site_records.append(
            {
                "applicability": policy["applicability"],
                "applicability_note": policy["applicability_note"],
                "assessed_resource_count": 2,
                "atmosphere_mode": site_meta["atmosphere_mode"],
                "course_count": scan["course_count"],
                "crew_hours_per_day": crew_h,
                "crew_hours_status": crew_status,
                "crewed": crewed,
                "daily_hours_per_resident": per_res,
                "electricity_kwh_per_day": elec_kwh,
                "electricity_status": "declared_assumption",
                "gravity_g": site_meta["gravity_g"],
                "lesson_count": scan["lesson_count"],
                "not_assessed_resource_count": len(scenario["resources"]) - 2,
                "resupply_mode": site_meta["resupply_mode"],
                "site_id": sid,
                "tier": site_meta["tier"],
                "title": site_meta["title"],
            }
        )

    return {
        "assumptions": {
            "cohort_passes_per_horizon": v1._decimal_to_float(cohort_passes),
            "synthetic_hours_per_lesson": v1._decimal_to_float(hours_per_lesson),
            "workstation_kw_per_active_learner": v1._decimal_to_float(
                WORKSTATION_KW_PER_ACTIVE_LEARNER
            ),
        },
        "catalog": {
            "all_zones_covered": scan["all_zones_covered"],
            "assessment_count": scan["assessment_count"],
            "course_count": scan["course_count"],
            "crew_hours_status": scan["crew_hours_status"],
            "crewed_daily_crew_hours": v1._decimal_to_float(scan["crewed_daily_crew_hours_dec"]),
            "crewed_daily_hours_per_resident": v1._decimal_to_float(
                scan["crewed_daily_per_resident_dec"]
            ),
            "crewed_daily_workstation_kwh": v1._decimal_to_float(scan["crewed_daily_kwh_dec"]),
            "instructional_weeks": scan["instructional_weeks"],
            "lesson_card_refs": scan["lesson_card_refs"],
            "lesson_count": scan["lesson_count"],
            "lesson_question_refs": scan["lesson_question_refs"],
            "lessons_delta_vs_settlement_001": (
                scan["lesson_count"] - SETTLEMENT_001_BASELINE_LESSON_COUNT
            ),
            "measured_workload_courses": scan["measured_courses"],
            "settlement_001_baseline_lessons": SETTLEMENT_001_BASELINE_LESSON_COUNT,
            "total_horizon_training_hours": v1._decimal_to_float(scan["total_horizon_hours_dec"]),
            "unmeasured_workload_courses": scan["unmeasured_courses"],
        },
        "courses": scan["courses"],
        "deferred_sites": list(scenario["deferred_sites"]),
        "horizon_days": horizon_days,
        "residents": residents,
        "scenario_id": scenario["scenario_id"],
        "scenario_sha256": scenario_sha,
        "sites": site_records,
        "synthetic": True,
        "zones": scan["zones"],
    }


def render_multisite_markdown(mapping: dict[str, Any]) -> str:
    """Render a deterministic Markdown summary of 7-site training demand and 10-zone coverage."""
    cat = mapping["catalog"]
    assumptions = mapping["assumptions"]
    delta_v1 = cat["lessons_delta_vs_settlement_001"]
    delta_v1_str = f"+{delta_v1}" if delta_v1 >= 0 else str(delta_v1)

    lines = [
        f"# Settlement 7-Site Curriculum Demand & Zone Map — `{mapping['scenario_id']}`",
        "",
        f"- **Scenario SHA-256:** `{mapping['scenario_sha256']}`",
        f"- **Horizon:** {mapping['horizon_days']} synthetic days ({mapping['residents']} residents on crewed sites)",
        f"- **Authored partial courses mapped:** {cat['course_count']} "
        f"({cat['lesson_count']} lessons across {cat['instructional_weeks']} declared instructional weeks; "
        f"delta vs `settlement-001` baseline {cat['settlement_001_baseline_lessons']}: `{delta_v1_str}`)",
        f"- **Manifest workload status:** {cat['measured_workload_courses']} measured, "
        f"{cat['unmeasured_workload_courses']} unmeasured (`workload.estimated_total_hours = null`)",
        f"- **Synthetic planning allowance (crewed sites):** "
        f"{v1._format_decimal(Decimal(str(assumptions['synthetic_hours_per_lesson'])))} h/lesson × "
        f"{v1._format_decimal(Decimal(str(assumptions['cohort_passes_per_horizon'])))} cohort pass / "
        f"{mapping['horizon_days']} days = "
        f"**{v1._format_decimal(Decimal(str(cat['crewed_daily_crew_hours'])))} crew-hours/day** "
        f"({v1._format_decimal(Decimal(str(cat['crewed_daily_hours_per_resident'])))} h/resident/day) and "
        f"**{v1._format_decimal(Decimal(str(cat['crewed_daily_workstation_kwh'])))} kWh/day** "
        f"at {v1._format_decimal(Decimal(str(assumptions['workstation_kw_per_active_learner'])))} kW/active learner-hour",
        "",
        "## 7-site training demand profile",
        "",
        "| Site | Tier | Gravity (g) | Applicability | `crew_hours_per_day` | `electricity_kwh_per_day` | `not_assessed` |",
        "| --- | --- | ---: | --- | ---: | ---: | ---: |",
    ]
    for site in mapping["sites"]:
        lines.append(
            f"| `{site['site_id']}` | `{site['tier']}` | {site['gravity_g']} | "
            f"`{site['applicability']}` | "
            f"{v1._format_decimal(Decimal(str(site['crew_hours_per_day'])))} | "
            f"{v1._format_decimal(Decimal(str(site['electricity_kwh_per_day'])))} | "
            f"{site['not_assessed_resource_count']} |"
        )

    lines.extend(["", "## Deferred sites", ""])
    for item in mapping["deferred_sites"]:
        lines.append(
            f"- **`{item['site_id']}`** (`{item['status']}`): {item['reason']} (`{item['boundary_ref']}`)"
        )

    lines.extend(
        [
            "",
            "## 10-zone curriculum partition (zero double-counting)",
            "",
            "| Zone | Primary courses | Lessons | Horizon hours (30 d) | Daily crew-hours |",
            "| --- | --- | ---: | ---: | ---: |",
        ]
    )
    for zone in mapping["zones"]:
        primary_str = ", ".join(f"`{cid}`" for cid in zone["primary_course_ids"])
        lines.append(
            f"| `{zone['zone_id']}` | {primary_str} | {zone['primary_lesson_count']} | "
            f"{v1._format_decimal(Decimal(str(zone['horizon_training_hours'])))} | "
            f"{v1._format_decimal(Decimal(str(zone['daily_training_hours'])))} |"
        )
    lines.append("")
    return "\n".join(lines)


def _build_site_resources(
    *,
    site_meta: dict[str, Any],
    policy: dict[str, Any],
    scan: dict[str, Any],
    horizon_days: int,
    residents: int,
    zone_count: int,
) -> list[dict[str, Any]]:
    """Build the 9 canonical resource entries for one site_profile without imputation."""
    site_id = site_meta["site_id"]
    crewed = bool(policy["crewed"])
    course_count = int(scan["course_count"])
    lesson_count = int(scan["lesson_count"])
    measured_count = int(scan["measured_courses"])
    unmeasured_count = int(scan["unmeasured_courses"])
    total_horizon_hours: Decimal = scan["total_horizon_hours_dec"]
    crew_hours_per_day: Decimal = scan["crewed_daily_crew_hours_dec"]
    hours_per_resident: Decimal = scan["crewed_daily_per_resident_dec"]
    workstation_kwh_per_day: Decimal = scan["crewed_daily_kwh_dec"]
    crew_hours_status = str(scan["crew_hours_status"])

    if crewed:
        elec_value: float | None = v1._decimal_to_float(workstation_kwh_per_day)
        elec_status = "declared_assumption"
        elec_basis = (
            f"Declared synthetic training-center workstation and local CourseLab reader electrical load "
            f"for crewed site {site_id}: {v1._format_decimal(crew_hours_per_day)} crew-hours/day * "
            f"{v1._format_decimal(WORKSTATION_KW_PER_ACTIVE_LEARNER)} kW/active learner-hour "
            f"(150 W average workstation, display, and local reader server share) = "
            f"{v1._format_decimal(workstation_kwh_per_day)} kWh/day across the {horizon_days}-day horizon; "
            f"facility HVAC and ambient lighting are excluded and not imputed."
        )
        elec_ref = "tools/settlement_multisite.py; content/courses/*/course.json"

        crew_value: float | None = v1._decimal_to_float(crew_hours_per_day)
        crew_status = crew_hours_status
        crew_basis = (
            f"Daily synthetic resident training demand for crewed site {site_id} across {course_count} "
            f"partial courses ({lesson_count} authored lessons read directly from "
            f"content/courses/*/course.json, partitioned across all {zone_count} settlement-002 zones "
            f"with zero double-counting). Because {unmeasured_count}/{course_count} course manifests "
            f"declare workload.estimated_total_hours = null (unmeasured; {measured_count} measured), "
            f"a declared synthetic planning allowance of {v1._format_decimal(SYNTHETIC_HOURS_PER_LESSON)} "
            f"h/lesson for {v1._format_decimal(COHORT_PASSES_PER_HORIZON)} cohort pass across the "
            f"{horizon_days}-day horizon gives {v1._format_decimal(total_horizon_hours)} h / "
            f"{horizon_days} d = {v1._format_decimal(crew_hours_per_day)} crew-hours/day "
            f"({v1._format_decimal(hours_per_resident)} h/resident/day for {residents} residents). "
            f"Not measured workload, semester credit, or competency evidence."
        )
        crew_ref = "content/courses/*/course.json; tools/settlement_multisite.py"
    else:
        elec_value = 0.0
        elec_status = "declared_assumption"
        elec_basis = (
            f"Uncrewed or periodically tended site {site_id} has 0 permanent resident learners onsite; "
            f"onboard training-center workstation electrical load is 0.0 kWh/day (declared synthetic "
            f"assumption; ground-operator workstation power is outside the onsite platform ledger)."
        )
        elec_ref = "tools/settlement_multisite.py; examples/settlement-002/scenario.json"

        crew_value = 0.0
        crew_status = "declared_assumption"
        crew_basis = (
            f"Uncrewed or periodically tended site {site_id} has 0 permanent resident crew onsite; "
            f"onsite resident STEM training demand is 0.0 crew-hours/day (declared synthetic "
            f"assumption; ground-operator training is outside the onsite platform ledger)."
        )
        crew_ref = "tools/settlement_multisite.py; examples/settlement-002/scenario.json"

    return [
        {
            "resource": "electricity_kwh_per_day",
            "direction": "demand",
            "value": elec_value,
            "status": elec_status,
            "basis": elec_basis,
            "source_ref": elec_ref,
        },
        {
            "resource": "water_l_per_day",
            "direction": "demand",
            "value": None,
            "status": "not_assessed",
            "basis": (
                f"uniStemCourseSimulators models digital STEM courseware, local study calculators, "
                f"and virtual bench-practice simulations only; training-center facility water demand "
                f"at {site_id} is not modeled and not imputed."
            ),
            "source_ref": "README.md",
        },
        {
            "resource": "floor_area_m2",
            "direction": "demand",
            "value": None,
            "status": "not_assessed",
            "basis": (
                f"uniStemCourseSimulators is a courseware and simulation repository without physical "
                f"classroom or training-center architectural floor-area sizing at {site_id}; not imputed."
            ),
            "source_ref": "README.md",
        },
        {
            "resource": "crew_hours_per_day",
            "direction": "demand",
            "value": crew_value,
            "status": crew_status,
            "basis": crew_basis,
            "source_ref": crew_ref,
        },
        {
            "resource": "robot_hours_per_day",
            "direction": "demand",
            "value": None,
            "status": "not_assessed",
            "basis": (
                f"uniStemCourseSimulators authors educational robotics and mechatronics lessons only "
                f"and does not allocate physical humanoid robot operating hours at {site_id}; not imputed."
            ),
            "source_ref": "content/courses/robotics/course.json",
        },
        {
            "resource": "drone_flight_minutes_per_day",
            "direction": "demand",
            "value": None,
            "status": "not_assessed",
            "basis": (
                f"uniStemCourseSimulators does not schedule or model physical aerial drone flight "
                f"minutes at {site_id}; cross-ledger survey exercises use synthetic teaching worksheets only."
            ),
            "source_ref": "content/courses/agriculture-construction-habitats/course.json",
        },
        {
            "resource": "oxygen_kg_per_day",
            "direction": "demand",
            "value": None,
            "status": "not_assessed",
            "basis": (
                f"uniStemCourseSimulators does not model resident metabolic oxygen consumption at "
                f"{site_id}; habitat atmosphere ledgers are owned by life-support."
            ),
            "source_ref": "README.md",
        },
        {
            "resource": "consumables_kg_per_day",
            "direction": "demand",
            "value": None,
            "status": "not_assessed",
            "basis": (
                f"uniStemCourseSimulators delivers digital courseware and virtual bench simulations "
                f"only; physical laboratory or classroom consumables mass at {site_id} is not modeled "
                f"and not imputed."
            ),
            "source_ref": "README.md",
        },
        {
            "resource": "food_kcal_per_day",
            "direction": "demand",
            "value": None,
            "status": "not_assessed",
            "basis": (
                f"uniStemCourseSimulators does not model resident caloric food consumption at "
                f"{site_id}; food supply and demand are modeled outside the training-center courseware repo."
            ),
            "source_ref": "README.md",
        },
    ]


def build_multisite_contribution(
    repo_root: Path = REPO_ROOT,
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    *,
    verify_pin: bool = True,
) -> dict[str, Any]:
    """Build and self-validate the settlement-contribution/2 JSON for training-center."""
    scenario, scenario_sha = load_scenario_v2(scenario_path, verify_pin=verify_pin)
    _verify_site_policy_coverage(scenario)
    scan = _scan_live_curriculum(
        repo_root=repo_root,
        scenario=scenario,
        hours_per_lesson=SYNTHETIC_HOURS_PER_LESSON,
        cohort_passes=COHORT_PASSES_PER_HORIZON,
    )

    horizon_days = int(scenario["horizon_days"])
    residents = int(scenario["population"]["residents"])
    zone_count = len(scenario["zones"])
    course_count = int(scan["course_count"])
    lesson_count = int(scan["lesson_count"])
    unmeasured_count = int(scan["unmeasured_courses"])
    workstation_kwh_per_day: Decimal = scan["crewed_daily_kwh_dec"]

    site_profiles: list[dict[str, Any]] = []
    for site_meta in sorted(scenario["sites"], key=lambda s: s["site_id"]):
        sid = site_meta["site_id"]
        policy = SITE_TRAINING_POLICIES[sid]
        site_profiles.append(
            {
                "site_id": sid,
                "applicability": policy["applicability"],
                "applicability_note": policy["applicability_note"],
                "resources": _build_site_resources(
                    site_meta=site_meta,
                    policy=policy,
                    scan=scan,
                    horizon_days=horizon_days,
                    residents=residents,
                    zone_count=zone_count,
                ),
            }
        )

    crewed_site_count = sum(1 for p in SITE_TRAINING_POLICIES.values() if p["crewed"])

    contribution: dict[str, Any] = {
        "schema": CONTRIBUTION_V2_SCHEMA,
        "scenario_id": scenario["scenario_id"],
        "scenario_sha256": scenario_sha,
        "repo": REPO_ID,
        "zone_id": ZONE_ID,
        "synthetic": True,
        "site_profiles": site_profiles,
        "services": [
            {
                "service_id": "crew_training",
                "direction": "provides",
                "counterpart_zone": None,
                "status": "derived",
                "description": (
                    f"Provides {course_count} partial, unreviewed, formative-only interactive STEM, "
                    f"habitat, agriculture, construction, bioengineering, and robotics courses "
                    f"({lesson_count} authored lessons mapped across all {zone_count} settlement-002 "
                    f"zones and {crewed_site_count} crewed sites; uncrewed satellite-platform marked "
                    f"not_applicable), local study calculators, and virtual bench-practice protocols. "
                    f"No academic credit, accreditation, university equivalency, course completion, "
                    f"or operational competency is claimed."
                ),
            },
            {
                "service_id": "power_and_water_utilities",
                "direction": "needs",
                "counterpart_zone": "life-support",
                "status": "declared_assumption",
                "description": (
                    f"Requires shared electrical bus supply ({v1._format_decimal(workstation_kwh_per_day)} "
                    f"kWh/day declared synthetic workstation and local reader assumption on each of the "
                    f"{crewed_site_count} crewed sites; 0.0 kWh/day on uncrewed satellite-platform) "
                    f"from life-support."
                ),
            },
            {
                "service_id": "evidence_desk",
                "direction": "needs",
                "counterpart_zone": "medical-research",
                "status": "planned",
                "description": (
                    "Planned link-only evidence-desk provenance coordination for reproducible "
                    "cross-study citations and availability-status alignment in bioengineering and "
                    "regenerative-biology courses."
                ),
            },
        ],
        "dependencies": [
            {
                "on_repo": "habitat-resource-sandbox",
                "reason": (
                    "Canonical settlement-002 multi-site scenario contract, 7-site balance validator, "
                    "and link-only life-support utility context for closed-loop habitat courses."
                ),
            },
            {
                "on_repo": "rural-florida-agriculture",
                "reason": (
                    "Link-only agronomic and farm dispatch/recovery reference context for "
                    "agriculture-construction-habitats."
                ),
            },
            {
                "on_repo": "open-construction-equipment",
                "reason": (
                    "Link-only construction-gate (BG-001..015) and earthworks energy context for "
                    "agriculture-construction-habitats."
                ),
            },
            {
                "on_repo": "humanoid-robotics",
                "reason": (
                    "Link-only humanoid shared-workspace and robotics operations context for "
                    "robotics and agriculture-construction-habitats."
                ),
            },
            {
                "on_repo": "follow-me-drone-agent",
                "reason": "Link-only aerial inspection context for cross-ledger reconciliation lessons.",
            },
            {
                "on_repo": "aerial-workload-study",
                "reason": (
                    "Link-only aerial survey workload and coverage-gap review context for "
                    "cross-ledger reconciliation lessons."
                ),
            },
            {
                "on_repo": "base-editing-evidence",
                "reason": (
                    "Link-only plant base-editing evidence appraisal context for "
                    "agriculture-construction-habitats."
                ),
            },
            {
                "on_repo": "regen-workbench",
                "reason": (
                    "Planned evidence-desk provenance and availability-status alignment for "
                    "medical-research courses."
                ),
            },
        ],
        "gates": [
            "Owner review and approval of synthetic settlement-002 7-site curriculum mapping and workstation energy assumptions pending.",
            (
                f"All {course_count} course packages remain partial, unreviewed, and formative-only; "
                "no academic credit, accreditation, university equivalency, course completion, or "
                "operational competency is claimed."
            ),
            (
                f"All {unmeasured_count} unmeasured course.json manifests declare "
                "workload.estimated_total_hours = null; synthetic crew_hours_per_day on crewed sites "
                f"uses an explicitly declared planning allowance ({v1._format_decimal(SYNTHETIC_HOURS_PER_LESSON)} "
                "h/lesson) rather than measured learner hours."
            ),
            "BG-001..015 remain UNRESOLVED (human authority required; no fabrication or construction authorization).",
            (
                "Integrated deep-space-ship variant remains deferred pending the five physical "
                "ledgers in examples/spaceship-concept-boundary.json."
            ),
            "Sustainability remains not_assessed across all 7 modeled sites and all courses.",
            (
                "No physical, habitation, life-support, clinical, biological, agronomic, or construction "
                "readiness claimed; AI-assisted synthetic hobby/learning prototype only."
            ),
        ],
        "generated_by": GENERATED_BY_CMD,
    }

    errors = validate_multisite_contribution_invariants(contribution, scenario, scenario_sha)
    if errors:
        raise SettlementMultisiteError(
            "built multi-site contribution failed invariant checks: " + "; ".join(errors)
        )
    return contribution


def validate_multisite_contribution_invariants(
    obj: dict[str, Any],
    scenario: dict[str, Any],
    expected_scenario_sha256: str,
) -> list[str]:
    """Verify settlement-contribution/2 invariants locally without importing external repos."""
    errors: list[str] = []
    if not isinstance(obj, dict):
        return ["contribution root must be a JSON object"]

    if set(obj.keys()) != REQUIRED_CONTRIBUTION_V2_KEYS:
        errors.append(f"top-level key mismatch: {sorted(obj.keys())}")
    if obj.get("schema") != CONTRIBUTION_V2_SCHEMA:
        errors.append(f"schema must be {CONTRIBUTION_V2_SCHEMA!r}")
    if obj.get("scenario_id") != scenario["scenario_id"]:
        errors.append("scenario_id mismatch")
    if obj.get("scenario_sha256") != expected_scenario_sha256:
        errors.append("scenario_sha256 mismatch")
    if obj.get("synthetic") is not True:
        errors.append("synthetic must be true")

    zone_map = {z["zone_id"]: set(z["repos"]) for z in scenario["zones"]}
    zone_id = obj.get("zone_id")
    repo = obj.get("repo")
    if zone_id not in zone_map:
        errors.append(f"zone_id {zone_id!r} not declared in scenario.zones")
    elif repo not in zone_map[zone_id]:
        errors.append(f"repo {repo!r} not listed under zone {zone_id!r}")
    if not _is_non_empty_str(obj.get("generated_by")):
        errors.append("generated_by must be a non-empty string")

    expected_site_ids = sorted(s["site_id"] for s in scenario["sites"])
    canonical_resources = list(scenario["resources"])
    canonical_res_set = set(canonical_resources)
    site_profiles = obj.get("site_profiles")
    if not isinstance(site_profiles, list):
        errors.append("site_profiles must be a list")
    else:
        seen_sites: list[str] = []
        for s_idx, sp in enumerate(site_profiles):
            sp_prefix = f"site_profiles[{s_idx}]"
            if not isinstance(sp, dict):
                errors.append(f"{sp_prefix} must be an object")
                continue
            if set(sp.keys()) != REQUIRED_SITE_PROFILE_KEYS:
                errors.append(f"{sp_prefix} key mismatch: {sorted(sp.keys())}")
            sid = sp.get("site_id")
            if not isinstance(sid, str) or sid not in expected_site_ids:
                errors.append(f"{sp_prefix}.site_id invalid: {sid!r}")
            else:
                seen_sites.append(sid)
            if sp.get("applicability") not in VALID_APPLICABILITIES:
                errors.append(f"{sp_prefix}.applicability invalid: {sp.get('applicability')!r}")
            if not _is_non_empty_str(sp.get("applicability_note")):
                errors.append(f"{sp_prefix}.applicability_note must be a non-empty string")

            resources = sp.get("resources")
            if not isinstance(resources, list):
                errors.append(f"{sp_prefix}.resources must be a list")
                continue
            seen_res: set[str] = set()
            seen_pairs: set[tuple[str, str]] = set()
            for r_idx, entry in enumerate(resources):
                ep = f"{sp_prefix}.resources[{r_idx}]"
                if not isinstance(entry, dict):
                    errors.append(f"{ep} must be an object")
                    continue
                if set(entry.keys()) != REQUIRED_RESOURCE_KEYS:
                    errors.append(f"{ep} key mismatch: {sorted(entry.keys())}")
                res = entry.get("resource")
                direction = entry.get("direction")
                status = entry.get("status")
                value = entry.get("value")
                if res not in canonical_res_set:
                    errors.append(f"{ep}.resource invalid: {res!r}")
                else:
                    seen_res.add(res)
                if direction not in v1.VALID_DIRECTIONS:
                    errors.append(f"{ep}.direction invalid: {direction!r}")
                pair = (str(res), str(direction))
                if pair in seen_pairs:
                    errors.append(f"{ep} duplicate pair {pair}")
                seen_pairs.add(pair)
                if status not in v1.VALID_RESOURCE_STATUSES:
                    errors.append(f"{ep}.status invalid: {status!r}")
                elif status == "not_assessed":
                    if value is not None:
                        errors.append(f"{ep}.value must be null for not_assessed")
                else:
                    if not _is_valid_number(value):
                        errors.append(f"{ep}.value must be finite non-negative number")
                if not _is_non_empty_str(entry.get("basis")):
                    errors.append(f"{ep}.basis must be a non-empty string")
                if not _is_non_empty_str(entry.get("source_ref")):
                    errors.append(f"{ep}.source_ref must be a non-empty string")

            missing_res = [r for r in canonical_resources if r not in seen_res]
            if missing_res:
                errors.append(f"{sp_prefix}.resources missing: {', '.join(missing_res)}")

        if len(set(seen_sites)) != len(seen_sites):
            errors.append("site_profiles contains duplicate site_id entries")
        if seen_sites != expected_site_ids:
            errors.append(
                f"site_profiles must cover and be sorted by all {len(expected_site_ids)} sites "
                f"(expected {expected_site_ids}, got {seen_sites})"
            )

    service_ids = {s["service_id"] for s in scenario["services"]}
    services = obj.get("services")
    if not isinstance(services, list):
        errors.append("services must be a list")
    else:
        seen_svc: set[tuple[str, str, str | None]] = set()
        for idx, svc in enumerate(services):
            if not isinstance(svc, dict) or set(svc.keys()) != REQUIRED_SERVICE_KEYS:
                errors.append(f"services[{idx}] key mismatch")
                continue
            sid = svc.get("service_id")
            direction = svc.get("direction")
            cz = svc.get("counterpart_zone")
            if sid not in service_ids:
                errors.append(f"services[{idx}].service_id invalid: {sid!r}")
            if direction not in v1.VALID_SERVICE_DIRECTIONS:
                errors.append(f"services[{idx}].direction invalid")
            if svc.get("status") not in v1.VALID_SERVICE_STATUSES:
                errors.append(f"services[{idx}].status invalid")
            if cz is not None and cz not in zone_map:
                errors.append(f"services[{idx}].counterpart_zone invalid: {cz!r}")
            if not _is_non_empty_str(svc.get("description")):
                errors.append(f"services[{idx}].description must be non-empty")
            key = (str(sid), str(direction), cz if isinstance(cz, str) else None)
            if key in seen_svc:
                errors.append(f"services[{idx}] duplicates {key}")
            seen_svc.add(key)

    dependencies = obj.get("dependencies")
    if not isinstance(dependencies, list):
        errors.append("dependencies must be a list")
    else:
        seen_deps: set[tuple[str, str]] = set()
        for idx, dep in enumerate(dependencies):
            if not isinstance(dep, dict) or set(dep.keys()) != REQUIRED_DEPENDENCY_KEYS:
                errors.append(f"dependencies[{idx}] key mismatch")
                continue
            on_repo = dep.get("on_repo")
            reason = dep.get("reason")
            if not _is_non_empty_str(on_repo) or not _is_non_empty_str(reason):
                errors.append(f"dependencies[{idx}] requires non-empty on_repo and reason")
            else:
                pair = (on_repo, reason)
                if pair in seen_deps:
                    errors.append(f"dependencies[{idx}] duplicates {pair}")
                seen_deps.add(pair)

    gates = obj.get("gates")
    if not isinstance(gates, list) or not all(_is_non_empty_str(g) for g in gates):
        errors.append("gates must be a list of non-empty strings")
    elif len(set(gates)) != len(gates):
        errors.append("duplicate gates entries")

    return errors


def _cmd_emit(args: argparse.Namespace) -> int:
    scenario_path = Path(args.scenario)
    out_path = Path(args.out)
    try:
        contribution = build_multisite_contribution(
            repo_root=REPO_ROOT,
            scenario_path=scenario_path,
            verify_pin=not args.no_pin,
        )
        payload = canonical_json_bytes(contribution)
        if args.check:
            if not out_path.is_file():
                print(f"ERROR: missing contribution file: {out_path}", file=sys.stderr)
                return 2
            existing = out_path.read_bytes()
            if existing != payload:
                print(
                    f"DRIFT: {out_path} does not match freshly emitted canonical bytes "
                    f"(existing={sha256_bytes(existing)[:12]}, expected={sha256_bytes(payload)[:12]})",
                    file=sys.stderr,
                )
                return 2
            print(
                f"OK: {out_path} matches canonical output "
                f"({len(payload)} bytes, sha256={sha256_bytes(payload)})"
            )
            return 0

        v1._check_safe_output_path(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(payload)
    except (OSError, SettlementMultisiteError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"Wrote {out_path} ({len(payload)} bytes, sha256={sha256_bytes(payload)})")
    return 0


def _cmd_map(args: argparse.Namespace) -> int:
    scenario_path = Path(args.scenario)
    try:
        mapping = build_multisite_curriculum_map(
            repo_root=REPO_ROOT,
            scenario_path=scenario_path,
            verify_pin=not args.no_pin,
        )
    except (OSError, SettlementMultisiteError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if args.format == "markdown":
        sys.stdout.write(render_multisite_markdown(mapping))
    else:
        sys.stdout.write(canonical_json_bytes(mapping).decode("utf-8"))
    return 0


def _cmd_check(args: argparse.Namespace) -> int:
    scenario_path = Path(args.scenario)
    contrib_path = Path(args.contribution)
    verify_pin = not args.no_pin
    try:
        scenario, scenario_sha = load_scenario_v2(scenario_path, verify_pin=verify_pin)
        if not contrib_path.is_file():
            print(f"ERROR: missing contribution file: {contrib_path}", file=sys.stderr)
            return 2

        # (a) Verify committed frozen Phase 2 snapshot is schema-valid and matches pinned SHA-256.
        frozen_obj, frozen_raw = load_strict_json(contrib_path)
        frozen_errors = validate_multisite_contribution_invariants(
            frozen_obj, scenario, scenario_sha
        )
        if frozen_errors:
            print(
                f"ERROR: frozen contribution failed schema validation: {'; '.join(frozen_errors)}",
                file=sys.stderr,
            )
            return 2
        frozen_sha = sha256_bytes(frozen_raw)
        if verify_pin and (
            frozen_sha != FROZEN_PHASE2_CONTRIBUTION_SHA256
            or len(frozen_raw) != FROZEN_PHASE2_CONTRIBUTION_BYTES
        ):
            print(
                f"ERROR: frozen contribution pin mismatch for {contrib_path} "
                f"(got {len(frozen_raw)} bytes / {frozen_sha}, expected "
                f"{FROZEN_PHASE2_CONTRIBUTION_BYTES} bytes / {FROZEN_PHASE2_CONTRIBUTION_SHA256})",
                file=sys.stderr,
            )
            return 2

        # (b) Verify live catalog emission is deterministic across two independent runs.
        live_map = build_multisite_curriculum_map(
            repo_root=REPO_ROOT,
            scenario_path=scenario_path,
            verify_pin=verify_pin,
        )
        live_payload_1 = canonical_json_bytes(
            build_multisite_contribution(
                repo_root=REPO_ROOT,
                scenario_path=scenario_path,
                verify_pin=verify_pin,
            )
        )
        live_payload_2 = canonical_json_bytes(
            build_multisite_contribution(
                repo_root=REPO_ROOT,
                scenario_path=scenario_path,
                verify_pin=verify_pin,
            )
        )
        if live_payload_1 != live_payload_2:
            print("ERROR: live multi-site contribution emission is non-deterministic", file=sys.stderr)
            return 2
    except (OSError, SettlementMultisiteError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    live_lessons = int(live_map["catalog"]["lesson_count"])
    delta_lessons = live_lessons - FROZEN_PHASE2_LESSON_COUNT
    delta_str = f"+{delta_lessons}" if delta_lessons >= 0 else str(delta_lessons)
    print(
        f"OK: frozen snapshot {contrib_path} valid ({len(frozen_raw)} bytes, sha256={frozen_sha}); "
        f"live catalog deterministic ({live_lessons} lessons, 7 sites, delta vs Phase 2 snapshot "
        f"{FROZEN_PHASE2_LESSON_COUNT}: {delta_str}, live_sha256={sha256_bytes(live_payload_1)})"
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Map uniStemCourseSimulators courses across the 7 settlement-002 sites and "
            "emit/verify examples/settlement-002/contribution.json."
        )
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_emit = sub.add_parser("emit", help="Emit canonical settlement-contribution/2 JSON.")
    p_emit.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-scenario/2 JSON file.",
    )
    p_emit.add_argument(
        "--out",
        default=str(DEFAULT_CONTRIBUTION_PATH),
        help="Output path for settlement-contribution/2 JSON.",
    )
    p_emit.add_argument(
        "--check",
        action="store_true",
        help="Fail non-zero if --out does not match freshly emitted canonical bytes.",
    )
    p_emit.add_argument(
        "--no-pin",
        action="store_true",
        help="Skip pinned scenario SHA-256 verification (for synthetic test scenarios).",
    )
    p_emit.set_defaults(func=_cmd_emit)

    p_map = sub.add_parser("map", help="Print 7-site curriculum demand and 10-zone coverage report.")
    p_map.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-scenario/2 JSON file.",
    )
    p_map.add_argument(
        "--format",
        choices=("json", "markdown"),
        default="markdown",
        help="Output format (default: markdown).",
    )
    p_map.add_argument(
        "--no-pin",
        action="store_true",
        help="Skip pinned scenario SHA-256 verification.",
    )
    p_map.set_defaults(func=_cmd_map)

    p_check = sub.add_parser(
        "check",
        help="Verify scenario pin, frozen snapshot pin/schema, and deterministic live emission.",
    )
    p_check.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-scenario/2 JSON file.",
    )
    p_check.add_argument(
        "--contribution",
        default=str(DEFAULT_CONTRIBUTION_PATH),
        help="Path to committed contribution JSON file.",
    )
    p_check.add_argument(
        "--no-pin",
        action="store_true",
        help="Skip pinned scenario SHA-256 verification.",
    )
    p_check.set_defaults(func=_cmd_check)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
