#!/usr/bin/env python3
"""Settlement-007 Operations & Longevity contribution emitter and validator.

AI-assisted personal hobby and learning prototype. Reads the vendored
``settlement-operations-scenario/5`` contract (``examples/settlement-007/scenario.json``),
verifies backing module evidence in ``content/courses/geroscience/course.json`` (0.11.0+ /
>= 27 lessons) and ``content/courses/agriculture-construction-habitats/course.json``
(0.14.0+ / >= 21 lessons), and emits the canonical ``operations-contribution/5`` JSON
artifact for ``uniStemCourseSimulators`` (zone ``training-center``) at
``examples/settlement-007/operations-contribution.json``.

Pinned to the Phase-2 live catalog snapshot (33 courses / 749 lessons / ``geroscience``
``0.11.0`` / ``agriculture-construction-habitats`` ``0.14.0``) so subsequent Phase-4 lesson
additions preserve the frozen Phase-2 contribution bytes while passing dynamic catalog
floor checks (``>= 33`` courses, ``>= 749`` lessons).

All task hours, instructor-crew capacities, and educational longevity hallmark links are
synthetic and illustrative (``R0`` declared assumptions / ``literature_evidence_only`` /
``curriculum_only`` / ``owner_review_status = not_applicable_synthetic_or_curriculum``).
Every course package in ``uniStemCourseSimulators`` remains partial, unreviewed, and
formative-only (``workload.estimated_total_hours`` is ``null`` / unmeasured in all 33
manifests); no academic credit, accreditation, university equivalency, course completion,
or operational competency is claimed. ``BG-001..015`` remain UNRESOLVED,
``sustainability`` remains ``not_assessed``, ``deep-space-ship`` remains in
``comparative_transit_ledger`` operations bookkeeping with ``physical_flight_ready=false``
and ``habitability_assessed=false``, and all 6 pruned ``settlement-004`` repositories are
recorded read-only in ``scenario.retired_repos`` with zero retired dependencies declared.
No flight, clinical, wet-lab protocol, therapeutic, habitation, life-support, agronomic,
fabrication, or construction readiness is claimed.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

try:
    from tools import settlement_007_contract as contract
except ModuleNotFoundError:  # pragma: no cover - direct CLI invocation
    import settlement_007_contract as contract

SCENARIO_SCHEMA = contract.SCENARIO_SCHEMA
CONTRIBUTION_SCHEMA = contract.CONTRIBUTION_SCHEMA
EXPECTED_SCENARIO_ID = contract.SCENARIO_ID
PRIMARY_TIE_BREAK_MODE = contract.PRIMARY_TIE_BREAK_MODE
LEGACY_COMPARISON_TIE_BREAK_MODE = contract.LEGACY_COMPARISON_TIE_BREAK_MODE
REPO_ID = "uniStemCourseSimulators"
ZONE_ID = "training-center"

EXPECTED_SCENARIO_BYTES = 16908
EXPECTED_SCENARIO_SHA256 = (
    "c116fd948ed6bd31aa4b4f4145330ab20ae06b77cb656273a021050c145ab475"
)
EXPECTED_CONTRACT_BYTES = 107744
EXPECTED_CONTRACT_SHA256 = (
    "90c3245a41067833281c309ffb885be0e30c7be7a5256885f92b5f444c2f511e"
)

# Phase-2 catalog floor at the time of settlement-007 contribution emission.
PINNED_PHASE2_COURSE_COUNT = 33
PINNED_PHASE2_LESSON_COUNT = 749
PINNED_PHASE2_ACH_LESSONS = 21
PINNED_PHASE2_GERO_LESSONS = 27
PINNED_PHASE2_ACH_VERSION = "0.14.0"
PINNED_PHASE2_GERO_VERSION = "0.11.0"

OWNER_REVIEW_STATUS = "not_applicable_synthetic_or_curriculum"

# Pinned Phase 2 canonical operations-contribution/5 snapshot.
PINNED_CONTRIBUTION_BYTES = 14458
PINNED_CONTRIBUTION_SHA256 = (
    "5f389ceeb08bc92cdd1cb140b63b042732fcf0bea8b05a11f4eb5a02d85ba740"
)

GENERATED_BY_CMD = (
    "python3 -B tools/settlement_007.py emit-settlement-007 "
    "--out examples/settlement-007/operations-contribution.json"
)

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCENARIO_PATH = REPO_ROOT / "examples" / "settlement-007" / "scenario.json"
DEFAULT_CONTRIBUTION_PATH = (
    REPO_ROOT / "examples" / "settlement-007" / "operations-contribution.json"
)
CONTRACT_MODULE_PATH = REPO_ROOT / "tools" / "settlement_007_contract.py"

# 6 crewed settlement-002 habitat sites + terrestrial field site
# earth-surface-rural-florida + comparative_transit_ledger deep-space-ship.
# Uncrewed satellite-platform carries no onsite training tasks or instructor-crew allocation.
CREWED_TRAINING_SITES: tuple[str, ...] = (
    "deep-space-ship",
    "earth-subsurface",
    "earth-surface-rural-florida",
    "earth-underwater",
    "mars-subsurface",
    "moon-subsurface",
    "orbital-station",
    "sky-island",
)
EXCLUDED_SITES: tuple[str, ...] = ("satellite-platform",)

# Synthetic illustrative R0 declared assumptions (hours per week per active site).
INSTRUCTOR_CREW_HOURS_PER_WEEK = "12"
STEM_HABITAT_TRAINING_HOURS_PER_WEEK = "4"
GEROSCIENCE_TRAINING_HOURS_PER_WEEK = "2"
CATALOG_VALIDATOR_HOURS_PER_WEEK = "2"

# Exhaustive module-level evidence map for all 12 López-Otín et al. (2023) hallmarks
# covered in content/courses/geroscience/course.json (version 0.11.0+ / >= 27 lessons),
# including the conceptual dysbiosis subsection added in Module 22 (geroscience-22),
# cross-hallmark E0-E4 evidence-depth portfolio auditing added in Module 23 (geroscience-23),
# primary-source citation remediation & assay-denominator auditing added in Module 24
# (geroscience-24), and human S3 full-text adjudication governance, virtual-cell hypothesis
# generation vs wet-lab validation, and thin-hallmark falsification criteria added in
# Module 25 (geroscience-25).
GEROSCIENCE_HALLMARK_EVIDENCE: dict[str, tuple[tuple[str, str], ...]] = {
    "altered_intercellular_communication": (
        ("geroscience-module-1", "modules/01-aging-as-a-systems-process.md"),
        ("geroscience-module-2", "modules/02-senescence-inflammation-and-tissue-context.md"),
        ("geroscience-module-3", "modules/03-stem-cells-niches-and-regenerative-capacity.md"),
        ("geroscience-module-7", "modules/03b-clonal-hematopoiesis-and-circulating-factors.md"),
    ),
    "cellular_senescence": (
        ("geroscience-module-2", "modules/02-senescence-inflammation-and-tissue-context.md"),
        ("geroscience-module-6", "modules/02b-testing-senescent-cell-causality.md"),
    ),
    "chronic_inflammation": (
        ("geroscience-module-2", "modules/02-senescence-inflammation-and-tissue-context.md"),
        ("geroscience-module-7", "modules/03b-clonal-hematopoiesis-and-circulating-factors.md"),
    ),
    "deregulated_nutrient_sensing": (
        ("geroscience-module-11", "modules/07-nutrient-sensing-and-lifespan-interventions.md"),
    ),
    "disabled_macroautophagy": (
        ("geroscience-module-10", "modules/06-proteostasis-autophagy-and-mitochondria.md"),
    ),
    "dysbiosis": (
        ("geroscience-module-22", "modules/14-mapping-a-research-portfolio-onto-the-hallmarks-of-aging.md"),
    ),
    "epigenetic_alterations": (
        ("geroscience-module-8", "modules/04b-aging-clocks-and-partial-reprogramming.md"),
    ),
    "genomic_instability": (
        ("geroscience-module-9", "modules/05-genome-instability-and-repair-capacity.md"),
    ),
    "loss_of_proteostasis": (
        ("geroscience-module-10", "modules/06-proteostasis-autophagy-and-mitochondria.md"),
    ),
    "mitochondrial_dysfunction": (
        ("geroscience-module-10", "modules/06-proteostasis-autophagy-and-mitochondria.md"),
    ),
    "stem_cell_exhaustion": (
        ("geroscience-module-3", "modules/03-stem-cells-niches-and-regenerative-capacity.md"),
        ("geroscience-module-7", "modules/03b-clonal-hematopoiesis-and-circulating-factors.md"),
    ),
    "telomere_attrition": (
        ("geroscience-module-18", "modules/telomere-maintenance-short-ends-and-evidence.md"),
        ("geroscience-module-19", "assignments/coursework-01-telomere-rescue-comparison.md"),
    ),
}

GEROSCIENCE_PORTFOLIO_AUDIT_EVIDENCE: tuple[tuple[str, str], ...] = (
    ("geroscience-module-23", "modules/15-evidence-depth-across-all-12-hallmarks.md"),
    ("geroscience-module-24", "modules/16-primary-source-remediation-and-assay-denominators.md"),
    ("geroscience-module-25", "modules/17-s3-adjudication-virtual-cells-and-thin-hallmark-falsification.md"),
)

ACH_BACKING_MODULE_READINGS: tuple[str, ...] = (
    "modules/14-deep-space-transit-ledgers-and-fleet-relief.md",
    "modules/15-portfolio-consolidation-targeted-relief-and-microgrid-stress.md",
    "modules/16-radiator-o2-bus-closure-and-florida-storm-sizing.md",
)

# Active settlement-007 dependencies ONLY (zero retired settlement-004 repositories).
ACTIVE_DEPENDENCY_REPOS: tuple[str, ...] = (
    "artificial-womb-models",
    "base-editing-evidence",
    "bioprinting-workbench",
    "geroscience-compound-atlas",
    "habitat-resource-sandbox",
    "open-construction-equipment",
    "regen-workbench",
    "rural-florida-agriculture",
)

OperationsError = contract.ContractError
canonical_json_bytes = contract.canonical_json_bytes
sha256_bytes = contract.sha256_bytes
load_strict_json = contract.load_strict_json
validate_contribution = contract.validate_contribution


def _display_path(path: Path, repo_root: Path = REPO_ROOT) -> str:
    try:
        return path.resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        return path.name


def verify_vendored_contract(
    contract_path: Path = CONTRACT_MODULE_PATH,
    *,
    verify_pin: bool = True,
) -> tuple[int, str]:
    """Verify the vendored settlement_007_contract.py module matches its pin."""
    if not contract_path.is_file():
        raise OperationsError(f"missing vendored contract module: {contract_path}")
    raw = contract_path.read_bytes()
    digest = sha256_bytes(raw)
    if verify_pin:
        if len(raw) != EXPECTED_CONTRACT_BYTES:
            raise OperationsError(
                f"vendored contract byte-size mismatch: expected {EXPECTED_CONTRACT_BYTES}, "
                f"got {len(raw)}"
            )
        if digest != EXPECTED_CONTRACT_SHA256:
            raise OperationsError(
                f"vendored contract SHA-256 mismatch: expected {EXPECTED_CONTRACT_SHA256}, "
                f"got {digest}"
            )
    return len(raw), digest


def load_scenario_v7(
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    *,
    verify_pin: bool = True,
) -> tuple[dict[str, Any], str]:
    """Load, strictly validate, and optionally verify the pinned settlement-007 scenario."""
    scenario, scenario_sha = contract.load_scenario(scenario_path)
    raw = scenario_path.read_bytes()
    if verify_pin:
        if scenario.get("scenario_id") != EXPECTED_SCENARIO_ID:
            raise OperationsError(
                f"scenario_id mismatch: expected {EXPECTED_SCENARIO_ID!r}, "
                f"got {scenario.get('scenario_id')!r}"
            )
        if len(raw) != EXPECTED_SCENARIO_BYTES:
            raise OperationsError(
                f"scenario byte-size mismatch: expected {EXPECTED_SCENARIO_BYTES}, "
                f"got {len(raw)}"
            )
        if scenario_sha != EXPECTED_SCENARIO_SHA256:
            raise OperationsError(
                f"scenario SHA-256 mismatch: expected {EXPECTED_SCENARIO_SHA256}, "
                f"got {scenario_sha}"
            )
    return scenario, scenario_sha


def read_live_catalog_counts(repo_root: Path = REPO_ROOT) -> dict[str, Any]:
    """Read live course, lesson, workload, and key package counts from course.json manifests."""
    courses_dir = repo_root / "content" / "courses"
    manifest_paths = sorted(courses_dir.glob("*/course.json"))
    course_count = len(manifest_paths)
    lesson_count = 0
    measured_courses = 0
    ach_lessons = 0
    gero_lessons = 0
    ach_version: str | None = None
    gero_version: str | None = None

    for path in manifest_paths:
        manifest, _ = load_strict_json(path)
        if not isinstance(manifest, dict):
            raise OperationsError(f"invalid course manifest: {path}")
        pkg_lessons = sum(
            len(mod.get("lessons", []))
            for mod in manifest.get("modules", [])
            if isinstance(mod, dict)
        )
        lesson_count += pkg_lessons
        workload = manifest.get("workload")
        if isinstance(workload, dict) and workload.get("estimated_total_hours") is not None:
            measured_courses += 1
        course_id = manifest.get("id")
        if course_id == "agriculture-construction-habitats":
            ach_lessons = pkg_lessons
            ach_version = manifest.get("version")
        elif course_id == "geroscience":
            gero_lessons = pkg_lessons
            gero_version = manifest.get("version")

    return {
        "course_count": course_count,
        "lesson_count": lesson_count,
        "measured_courses": measured_courses,
        "unmeasured_courses": course_count - measured_courses,
        "ach_lessons": ach_lessons,
        "ach_version": ach_version,
        "gero_lessons": gero_lessons,
        "gero_version": gero_version,
    }


def _verify_geroscience_hallmark_evidence(
    repo_root: Path,
    declared_hallmarks: set[str],
) -> list[str]:
    """Confirm all 12 claimed hallmarks and Modules 23-25 map to existing geroscience readings."""
    course_dir = repo_root / "content" / "courses" / "geroscience"
    manifest_path = course_dir / "course.json"
    if not manifest_path.is_file():
        raise OperationsError(f"missing geroscience manifest: {manifest_path}")

    manifest, _ = load_strict_json(manifest_path)
    if not isinstance(manifest, dict) or manifest.get("id") != "geroscience":
        raise OperationsError(f"invalid geroscience course manifest: {manifest_path}")

    modules_by_id: dict[str, dict[str, Any]] = {}
    lesson_count = 0
    for mod in manifest.get("modules", []):
        if isinstance(mod, dict) and isinstance(mod.get("id"), str):
            modules_by_id[mod["id"]] = mod
            lesson_count += len(mod.get("lessons", []))

    if lesson_count < PINNED_PHASE2_GERO_LESSONS:
        raise OperationsError(
            f"geroscience lesson count regression: expected >= {PINNED_PHASE2_GERO_LESSONS}, "
            f"got {lesson_count}"
        )

    covered = sorted(GEROSCIENCE_HALLMARK_EVIDENCE.keys())
    if set(covered) != declared_hallmarks:
        raise OperationsError(
            "hallmark evidence map does not match scenario.hallmarks exactly"
        )

    def _check_evidence_pair(mod_id: str, reading_rel: str, label: str) -> None:
        mod = modules_by_id.get(mod_id)
        if mod is None:
            raise OperationsError(
                f"geroscience manifest missing backing module {mod_id!r} for {label}"
            )
        lesson_readings = {
            lesson.get("reading")
            for lesson in mod.get("lessons", [])
            if isinstance(lesson, dict)
        }
        if reading_rel not in lesson_readings:
            raise OperationsError(
                f"geroscience module {mod_id!r} does not reference reading {reading_rel!r} "
                f"for {label}"
            )
        reading_path = course_dir / reading_rel
        if not reading_path.is_file():
            raise OperationsError(
                f"missing geroscience backing reading {reading_path} for {label}"
            )

    for hallmark in covered:
        evidence_pairs = GEROSCIENCE_HALLMARK_EVIDENCE[hallmark]
        if not evidence_pairs:
            raise OperationsError(f"hallmark {hallmark!r} has no backing module evidence")
        for mod_id, reading_rel in evidence_pairs:
            _check_evidence_pair(mod_id, reading_rel, f"hallmark {hallmark!r}")

    for mod_id, reading_rel in GEROSCIENCE_PORTFOLIO_AUDIT_EVIDENCE:
        _check_evidence_pair(
            mod_id, reading_rel, "12-hallmark evidence-depth, remediation, and adjudication audit"
        )

    return covered


def _verify_ach_manifest(repo_root: Path) -> None:
    """Confirm agriculture-construction-habitats manifest and backing modules exist locally."""
    course_dir = repo_root / "content" / "courses" / "agriculture-construction-habitats"
    manifest_path = course_dir / "course.json"
    if not manifest_path.is_file():
        raise OperationsError(f"missing habitat course manifest: {manifest_path}")
    manifest, _ = load_strict_json(manifest_path)
    if (
        not isinstance(manifest, dict)
        or manifest.get("id") != "agriculture-construction-habitats"
    ):
        raise OperationsError(f"invalid habitat course manifest: {manifest_path}")

    lesson_count = sum(
        len(mod.get("lessons", []))
        for mod in manifest.get("modules", [])
        if isinstance(mod, dict)
    )
    if lesson_count < PINNED_PHASE2_ACH_LESSONS:
        raise OperationsError(
            f"agriculture-construction-habitats lesson count regression: expected >= "
            f"{PINNED_PHASE2_ACH_LESSONS}, got {lesson_count}"
        )
    for reading_rel in ACH_BACKING_MODULE_READINGS:
        reading_path = course_dir / reading_rel
        if not reading_path.is_file():
            raise OperationsError(
                f"missing agriculture-construction-habitats backing reading: {reading_path}"
            )


def build_operations_contribution(
    *,
    repo_root: Path = REPO_ROOT,
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    verify_pin: bool = True,
) -> dict[str, Any]:
    """Build and strictly validate uniStemCourseSimulators' operations-contribution/5 object."""
    scenario, scenario_sha = load_scenario_v7(scenario_path, verify_pin=verify_pin)

    scenario_site_ids = {s["site_id"] for s in scenario["sites"]}
    declared_hallmarks = set(scenario["hallmarks"])
    active_repos = set(scenario["contributing_repos"])
    retired_repos = {r["repo"] for r in scenario["retired_repos"]}

    expected_sites = set(CREWED_TRAINING_SITES) | set(EXCLUDED_SITES)
    if not expected_sites.issubset(scenario_site_ids):
        missing = sorted(expected_sites - scenario_site_ids)
        raise OperationsError(f"scenario missing expected site_ids: {', '.join(missing)}")
    if set(CREWED_TRAINING_SITES) & set(EXCLUDED_SITES):
        raise OperationsError("CREWED_TRAINING_SITES overlaps EXCLUDED_SITES")

    # Enforce active-only dependencies prior to building contribution.
    if retired_hits := sorted(set(ACTIVE_DEPENDENCY_REPOS) & retired_repos):
        raise OperationsError(
            f"ACTIVE_DEPENDENCY_REPOS includes retired repos: {', '.join(retired_hits)}"
        )
    if unknown_hits := sorted(set(ACTIVE_DEPENDENCY_REPOS) - active_repos):
        raise OperationsError(
            f"ACTIVE_DEPENDENCY_REPOS includes non-active repos: {', '.join(unknown_hits)}"
        )

    # Verify backing course manifests and evidence files exist locally.
    _verify_ach_manifest(repo_root)
    covered_hallmarks = _verify_geroscience_hallmark_evidence(repo_root, declared_hallmarks)
    crewed_sites = sorted(CREWED_TRAINING_SITES)

    capabilities = [
        {
            "capability_id": f"{REPO_ID}:instructor-crew",
            "performer_class": "crew",
            "skills": ["teaching_training"],
            "site_ids": list(crewed_sites),
            "max_safety_class": "S3_crew_judgement_only",
            "hours_per_week": INSTRUCTOR_CREW_HOURS_PER_WEEK,
            "readiness": "R0",
            "status": "declared_assumption",
            "source_ref": "tools/settlement_007.py",
        }
    ]

    tasks = [
        {
            "task_id": f"{REPO_ID}:crew-stem-habitat-operations-training",
            "title": "Crew STEM, habitat & operations simulator training",
            "zone_id": ZONE_ID,
            "site_ids": list(crewed_sites),
            "required_skills": ["teaching_training"],
            "safety_class": "S3_crew_judgement_only",
            "hours_per_week": STEM_HABITAT_TRAINING_HOURS_PER_WEEK,
            "status": "declared_assumption",
            "source_ref": "content/courses/agriculture-construction-habitats/course.json",
            "longevity_hallmarks": [],
        },
        {
            "task_id": f"{REPO_ID}:geroscience-curriculum-evidence-training",
            "title": "Geroscience & regenerative biology evidence-appraisal training",
            "zone_id": ZONE_ID,
            "site_ids": list(crewed_sites),
            "required_skills": ["teaching_training"],
            "safety_class": "S3_crew_judgement_only",
            "hours_per_week": GEROSCIENCE_TRAINING_HOURS_PER_WEEK,
            "status": "declared_assumption",
            "source_ref": "content/courses/geroscience/course.json",
            "longevity_hallmarks": list(covered_hallmarks),
        },
        {
            "task_id": f"{REPO_ID}:catalog-and-lab-validator-checks",
            "title": "Course catalog & lab validator checks",
            "zone_id": ZONE_ID,
            "site_ids": list(crewed_sites),
            "required_skills": ["data_review_evidence"],
            "safety_class": "S0_software_only",
            "hours_per_week": CATALOG_VALIDATOR_HOURS_PER_WEEK,
            "status": "declared_assumption",
            "source_ref": "tools/validate_content.py",
            "longevity_hallmarks": [],
        },
    ]

    longevity_links = [
        {
            "link_id": f"{REPO_ID}:geroscience-hallmarks-curriculum",
            "hallmarks": list(covered_hallmarks),
            "approach": "education_training",
            "evidence_level": "literature_evidence_only",
            "evidence_depth": "curriculum_only",
            "owner_review_status": OWNER_REVIEW_STATUS,
            "description": (
                "Geroscience & Regenerative Biology 0.11.0 (partial, unreviewed, formative-only "
                "course; 27 lessons in the 33-course / 749-lesson Phase-2 catalog snapshot) "
                "teaches mechanism appraisal, synthetic-data quantitative checks, structured "
                "E0-E4 evidence-depth portfolio auditing (Module 23 / geroscience-23), "
                "primary-source citation remediation, negative-control specificity, and "
                "assay-denominator auditing (Module 24 / geroscience-24), human S3 full-text "
                "adjudication governance, virtual-cell hypothesis generation vs wet-lab "
                "validation capped at in_silico_or_synthetic_only, and thin-hallmark "
                "falsification criteria (Module 25 / geroscience-25), and translational "
                "caution across all 12 López-Otín et al. (2023) hallmarks of aging: genomic "
                "instability (Module 9), telomere attrition (Modules 18-19), epigenetic "
                "alterations (Module 8), loss of proteostasis (Module 10), disabled "
                "macroautophagy (Module 10), deregulated nutrient sensing (Module 11), "
                "mitochondrial dysfunction (Module 10), cellular senescence (Modules 2 and 6), "
                "stem-cell exhaustion (Modules 3 and 7), altered intercellular communication "
                "(Modules 1-3 and 7: SASP, niche, parabiosis/blood-exchange and circulating "
                "factors), chronic inflammation (Modules 2 and 7), and dysbiosis (Module 22 / "
                "geroscience-22: conceptual subsection on microbiome-age confounding and causal "
                "study-design limits). Graded curriculum_only (education_training / "
                "literature_evidence_only) with owner_review_status "
                "not_applicable_synthetic_or_curriculum so educational appraisal stays "
                "quarantined from non-educational research, experimental depth, optional "
                "virtual_cell_tool_hooks, and empirical owner-S3 adjudication worksheets; "
                "link-only primary literature references only, with no clinical, wet-lab "
                "protocol, therapeutic, or human-aging intervention claim."
            ),
            "source_ref": "content/courses/geroscience/course.json",
        }
    ]

    dependencies = [
        {
            "on_repo": "artificial-womb-models",
            "reason": (
                "Link-only hobby and learning perfusion/neonatal-support educational "
                "reference cited from Geroscience & Regenerative Biology 0.11.0 (no clinical "
                "or wet-lab protocol import)."
            ),
        },
        {
            "on_repo": "base-editing-evidence",
            "reason": (
                "Link-only plant base-editing evidence-appraisal context aligned with "
                "Agriculture, Construction and Closed-Loop Habitats 0.14.0 molecular-versus-"
                "agronomic comparator coursework (no operational editing protocol import)."
            ),
        },
        {
            "on_repo": "bioprinting-workbench",
            "reason": (
                "Link-only biofabrication, biomaterials, and tissue-engineering educational "
                "reference context aligned with Biomaterials, Bioreactors, and Geroscience "
                "0.11.0 coursework (no wet-lab or clinical protocol import)."
            ),
        },
        {
            "on_repo": "geroscience-compound-atlas",
            "reason": (
                "Link-only compound evidence-depth curation, primary-source citation "
                "appraisal, and human S3 adjudication reference context aligned with "
                "Geroscience & Regenerative Biology 0.11.0 E0-E4, assay-denominator, and "
                "falsification coursework (no clinical, supplement, or wet-lab protocol import)."
            ),
        },
        {
            "on_repo": "habitat-resource-sandbox",
            "reason": (
                "Electrical power for local CourseLab workstations, upstream "
                "settlement-007 scenario contract/allocator (operations-contribution/5, "
                "primary stationary-first tie-break policy "
                "prefer_non_humanoid_stationary_first with standard legacy comparison, and "
                "optional in_silico_or_synthetic_only virtual_cell_tool_hooks), and "
                "cross-site habitat, electrical bus closure, and comparative deep-space-ship "
                "life-support reference parameters informing Agriculture, Construction and "
                "Closed-Loop Habitats 0.14.0."
            ),
        },
        {
            "on_repo": "open-construction-equipment",
            "reason": (
                "Link-only R0-R5 fabrication-readiness and construction safety-gate context "
                "informing educational materials and habitat construction coursework "
                "(agriculture-construction-habitats 0.14.0 and "
                "materials-engineering-fabrication 0.2.0)."
            ),
        },
        {
            "on_repo": "regen-workbench",
            "reason": (
                "Link-only hobby and learning regenerative-biology reference desk aligned "
                "with Geroscience & Regenerative Biology 0.11.0 appraisal and virtual-cell "
                "falsification modules (no clinical or wet-lab protocol import)."
            ),
        },
        {
            "on_repo": "rural-florida-agriculture",
            "reason": (
                "Terrestrial field-site (earth-surface-rural-florida) farm operations and "
                "storm-resilience sizing reference scenarios for educational agriculture and "
                "compound-microgrid coursework (agriculture-construction-habitats 0.14.0)."
            ),
        },
    ]

    contribution = contract.canonicalize_contribution(
        {
            "schema": CONTRIBUTION_SCHEMA,
            "scenario_id": scenario["scenario_id"],
            "scenario_sha256": scenario_sha,
            "repo": REPO_ID,
            "zone_id": ZONE_ID,
            "generated_by": GENERATED_BY_CMD,
            "disclaimer": (
                "AI-assisted personal hobby and learning operations and longevity curriculum "
                "contribution for uniStemCourseSimulators (training-center, settlement-007 "
                "Phase-2 pin, 14-repo active portfolio with 6 retired settlement-004 repos "
                "recorded read-only in scenario.retired_repos, primary tie-break policy "
                "prefer_non_humanoid_stationary_first with standard retained for legacy "
                "comparison). Pinned to the Phase-2 catalog snapshot (33 partial course "
                "packages / 749 lessons; agriculture-construction-habitats 0.14.0 with 21 "
                "lessons and geroscience 0.11.0 with 27 lessons); course content and review "
                "snapshots remain untouched in Phase 2 pending Phase 4 updates after Hub "
                "Phase 3 allocation. All task hours, instructor-crew capacities, and "
                "educational hallmark links are synthetic and illustrative (R0 declared "
                "assumptions / literature_evidence_only / curriculum_only / "
                "owner_review_status=not_applicable_synthetic_or_curriculum). Every course "
                "package remains partial, unreviewed, and formative-only "
                "(workload.estimated_total_hours = null in all 33 manifests); no academic "
                "credit, accreditation, university equivalency, course completion, or "
                "operational competency is claimed. BG-001..015 remain UNRESOLVED, "
                "sustainability remains not_assessed, and deep-space-ship remains in "
                "comparative_transit_ledger operations bookkeeping with "
                "physical_flight_ready=false and habitability_assessed=false. No flight, "
                "clinical, wet-lab protocol, therapeutic, habitation, life-support, "
                "agronomic, fabrication, or construction readiness is claimed."
            ),
            "tasks": tasks,
            "capabilities": capabilities,
            "longevity_links": longevity_links,
            "longevity_note": (
                "uniStemCourseSimulators contributes educational literature appraisal, "
                "synthetic-data quantitative exercises, structured E0-E4 evidence-depth "
                "auditing, primary-source citation/assay-denominator auditing, and human S3 "
                "adjudication / virtual-cell falsification governance (education_training / "
                "literature_evidence_only / curriculum_only / "
                "owner_review_status=not_applicable_synthetic_or_curriculum) via "
                "content/courses/geroscience/course.json (version 0.11.0 at Phase-2 pin, 27 "
                "lessons across 27 modules) covering all 12 López-Otín et al. (2023) "
                "hallmarks of aging, including the conceptual dysbiosis subsection in Module "
                "22 (geroscience-22), the 12-hallmark evidence-depth portfolio lesson in "
                "Module 23 (geroscience-23), primary-source citation remediation and "
                "negative-control/assay-denominator audits in Module 24 (geroscience-24), "
                "and S3 adjudication / virtual-cell hypothesis vs wet-lab validation "
                "boundaries in Module 25 (geroscience-25). Curriculum-only educational "
                "coverage stays quarantined from non-educational research coverage, optional "
                "in_silico_or_synthetic_only virtual_cell_tool_hooks, and empirical "
                "owner-s3-adjudication-worksheet/1 packages, and the course remains partial, "
                "unreviewed, and formative-only with no clinical, wet-lab protocol, "
                "therapeutic, or human-aging intervention claims."
            ),
            "gates": [
                "BG-001..015 remain UNRESOLVED (human authority required; constructionBlocked=true, nonHabitable=true).",
                "Sustainability remains not_assessed across all 9 settlement-007 sites.",
                "deep-space-ship remains in comparative_transit_ledger operations bookkeeping via frozen 5/5 synthetic ledgers in examples/settlement-004/deep-space-ship-ledgers-v2.json (upstream habitat-resource-sandbox), with physical_flight_ready=false and habitability_assessed=false.",
                "All 6 pruned settlement-004 repositories are recorded read-only in scenario.retired_repos; all 8 declared dependencies in this contribution target active settlement-007 contributing_repos only (zero retired repositories).",
                "All 33 course packages in uniStemCourseSimulators (749 lessons at Phase-2 pin, including agriculture-construction-habitats 0.14.0 with 21 lessons and geroscience 0.11.0 with 27 lessons) remain partial, unreviewed, and formative-only (workload.estimated_total_hours = null in all manifests); no academic credit, accreditation, university equivalency, course completion, or operational competency is claimed.",
                "Instructor-crew capacity (12 h/wk, limited strictly to teaching_training) and weekly training/validation task hours apply across the 8 active crewed/field/transit sites (including deep-space-ship) as synthetic illustrative R0 declared assumptions under settlement-007 primary tie-break policy prefer_non_humanoid_stationary_first (standard retained for legacy comparison); uncrewed satellite-platform carries no onsite training tasks or instructor-crew allocation.",
                "Geroscience longevity link is educational literature appraisal only (education_training / literature_evidence_only / curriculum_only / owner_review_status=not_applicable_synthetic_or_curriculum) covering all 12 López-Otín et al. (2023) hallmarks in geroscience 0.11.0 (including geroscience-module-22 / geroscience-22 dysbiosis, geroscience-module-23 / geroscience-23 12-hallmark evidence-depth auditing, geroscience-module-24 / geroscience-24 primary-source remediation and assay-denominator audits, and geroscience-module-25 / geroscience-25 human S3 adjudication, virtual-cell boundaries, and thin-hallmark falsification); curriculum-only coverage does not establish non-educational research coverage, requires no empirical owner-s3-adjudication-worksheet/1 sign-off, declares no virtual_cell_tool_hooks, and makes no clinical, wet-lab protocol, therapeutic, or human-aging intervention readiness claims.",
                "Owner review and approval of synthetic settlement-007 operations and longevity contribution pending (AI-assisted personal hobby and learning prototype).",
            ],
            "dependencies": dependencies,
        }
    )

    if errors := validate_contribution(
        contribution, scenario, scenario_sha, repo_root=repo_root, raise_on_error=False
    ):
        raise OperationsError(
            "built invalid settlement-007 operations contribution: " + "; ".join(errors)
        )
    return contribution


def _cmd_emit(args: argparse.Namespace) -> int:
    scenario_path = Path(args.scenario)
    out_path = Path(args.out)
    verify_pin = not args.no_pin
    try:
        contribution = build_operations_contribution(
            repo_root=REPO_ROOT,
            scenario_path=scenario_path,
            verify_pin=verify_pin,
        )
        payload = canonical_json_bytes(contribution)
        if args.check:
            if not out_path.is_file():
                print(
                    f"ERROR: missing contribution file: {_display_path(out_path)}",
                    file=sys.stderr,
                )
                return 2
            existing = out_path.read_bytes()
            if existing != payload:
                print(
                    f"DRIFT: {_display_path(out_path)} does not match freshly emitted canonical bytes "
                    f"(existing={sha256_bytes(existing)[:12]}, expected={sha256_bytes(payload)[:12]})",
                    file=sys.stderr,
                )
                return 2
            print(
                f"OK: {_display_path(out_path)} matches canonical output "
                f"({len(payload)} bytes, sha256={sha256_bytes(payload)})"
            )
            return 0

        contract._check_safe_output_path(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(payload)
    except (OSError, OperationsError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(
        f"Wrote {_display_path(out_path)} ({len(payload)} bytes, sha256={sha256_bytes(payload)})"
    )
    return 0


def _cmd_check(args: argparse.Namespace) -> int:
    scenario_path = Path(args.scenario)
    contrib_path = Path(args.contribution)
    verify_pin = not args.no_pin
    try:
        _, contract_sha = verify_vendored_contract(
            CONTRACT_MODULE_PATH, verify_pin=verify_pin
        )
        scenario, scenario_sha = load_scenario_v7(scenario_path, verify_pin=verify_pin)
        if not contrib_path.is_file():
            print(
                f"ERROR: missing contribution file: {_display_path(contrib_path)}",
                file=sys.stderr,
            )
            return 2

        live = read_live_catalog_counts(REPO_ROOT)
        if live["course_count"] < PINNED_PHASE2_COURSE_COUNT:
            print(
                f"ERROR: live course count regression: expected >= {PINNED_PHASE2_COURSE_COUNT}, "
                f"got {live['course_count']}",
                file=sys.stderr,
            )
            return 2
        if live["lesson_count"] < PINNED_PHASE2_LESSON_COUNT:
            print(
                f"ERROR: live lesson count regression: expected >= {PINNED_PHASE2_LESSON_COUNT}, "
                f"got {live['lesson_count']}",
                file=sys.stderr,
            )
            return 2

        committed_obj, committed_raw = load_strict_json(contrib_path)
        errors = validate_contribution(
            committed_obj, scenario, scenario_sha, repo_root=REPO_ROOT, raise_on_error=False
        )
        if errors:
            print(
                f"ERROR: contribution failed contract validation: {'; '.join(errors)}",
                file=sys.stderr,
            )
            return 2

        rebuilt_1 = canonical_json_bytes(
            build_operations_contribution(
                repo_root=REPO_ROOT,
                scenario_path=scenario_path,
                verify_pin=verify_pin,
            )
        )
        rebuilt_2 = canonical_json_bytes(
            build_operations_contribution(
                repo_root=REPO_ROOT,
                scenario_path=scenario_path,
                verify_pin=verify_pin,
            )
        )
        if rebuilt_1 != rebuilt_2:
            print(
                "ERROR: settlement-007 operations contribution emission is non-deterministic",
                file=sys.stderr,
            )
            return 2
        if committed_raw != rebuilt_1:
            print(
                f"DRIFT: {_display_path(contrib_path)} differs from re-emitted canonical bytes "
                f"(committed={sha256_bytes(committed_raw)}, rebuilt={sha256_bytes(rebuilt_1)})",
                file=sys.stderr,
            )
            return 2

        committed_sha = sha256_bytes(committed_raw)
        if verify_pin and (
            committed_sha != PINNED_CONTRIBUTION_SHA256
            or len(committed_raw) != PINNED_CONTRIBUTION_BYTES
        ):
            print(
                f"ERROR: contribution pin mismatch for {_display_path(contrib_path)} "
                f"(got {len(committed_raw)} bytes / {committed_sha}, expected "
                f"{PINNED_CONTRIBUTION_BYTES} bytes / {PINNED_CONTRIBUTION_SHA256})",
                file=sys.stderr,
            )
            return 2
    except (OSError, OperationsError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    lesson_delta = live["lesson_count"] - PINNED_PHASE2_LESSON_COUNT
    print(
        f"OK: {_display_path(contrib_path)} valid ({len(committed_raw)} bytes, sha256={committed_sha}); "
        f"scenario={scenario_sha[:12]} ({len(scenario['sites'])} sites, "
        f"{len(scenario['contributing_repos'])} repos, {len(scenario['retired_repos'])} retired, "
        f"tie_break={scenario['primary_tie_break_mode']}); "
        f"contract={contract_sha[:12]}; "
        f"catalog={live['course_count']} courses/{live['lesson_count']} lessons (+{lesson_delta}); "
        f"tasks={len(committed_obj['tasks'])}, "
        f"capabilities={len(committed_obj['capabilities'])}, "
        f"longevity_links={len(committed_obj['longevity_links'])}, "
        f"dependencies={len(committed_obj['dependencies'])}"
    )
    return 0


def _add_emit_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-operations-scenario/5 JSON file.",
    )
    parser.add_argument(
        "--out",
        default=str(DEFAULT_CONTRIBUTION_PATH),
        help="Output path for operations-contribution/5 JSON.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail non-zero if --out does not match freshly emitted canonical bytes.",
    )
    parser.add_argument(
        "--no-pin",
        action="store_true",
        help="Skip pinned scenario/contract SHA-256 verification (for synthetic test scenarios).",
    )
    parser.set_defaults(func=_cmd_emit)


def build_parser() -> argparse.ArgumentParser:
    """Build the settlement-007 CLI argument parser."""
    parser = argparse.ArgumentParser(
        description=(
            "Emit and verify uniStemCourseSimulators' settlement-007 "
            "operations-contribution/5 JSON artifact."
        )
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_emit_s7 = sub.add_parser(
        "emit-settlement-007",
        help="Emit canonical settlement-007 operations-contribution/5 JSON.",
    )
    _add_emit_args(p_emit_s7)

    p_emit = sub.add_parser(
        "emit",
        help="Alias for emit-settlement-007 (matching tools/settlement_006.py).",
    )
    _add_emit_args(p_emit)

    p_check = sub.add_parser(
        "check",
        help=(
            "Verify vendored contract/scenario pins, live catalog floors, schema and "
            "source_ref validity, and byte-exact contribution determinism."
        ),
    )
    p_check.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-operations-scenario/5 JSON file.",
    )
    p_check.add_argument(
        "--contribution",
        default=str(DEFAULT_CONTRIBUTION_PATH),
        help="Path to committed operations-contribution/5 JSON file.",
    )
    p_check.add_argument(
        "--no-pin",
        action="store_true",
        help="Skip pinned SHA-256 verification.",
    )
    p_check.set_defaults(func=_cmd_check)

    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
