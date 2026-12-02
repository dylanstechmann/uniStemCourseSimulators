#!/usr/bin/env python3
"""Settlement-004 Operations & Longevity contribution emitter and validator.

AI-assisted personal hobby and learning prototype. Reads the vendored
``settlement-operations-scenario/2`` contract (``examples/settlement-004/scenario.json``),
verifies backing module evidence in ``content/courses/geroscience/course.json`` (0.8.0)
and ``content/courses/agriculture-construction-habitats/course.json``, and emits the
canonical ``operations-contribution/2`` JSON artifact for
``uniStemCourseSimulators`` (zone ``training-center``) at
``examples/settlement-004/operations-contribution.json``.

All task hours, instructor-crew capacities, and educational longevity hallmark links
are synthetic and illustrative (``R0`` declared assumptions /
``literature_evidence_only`` / ``curriculum_only``). Every course package in
``uniStemCourseSimulators`` remains partial, unreviewed, and formative-only
(``workload.estimated_total_hours`` is ``null`` / unmeasured in all 33 manifests); no
academic credit, accreditation, university equivalency, course completion, or
operational competency is claimed. ``BG-001..015`` remain UNRESOLVED,
``sustainability`` remains ``not_assessed``, and ``deep-space-ship`` enters
``comparative_transit_ledger`` operations bookkeeping with
``physical_flight_ready=false`` and ``habitability_assessed=false``. No flight,
clinical, wet-lab protocol, therapeutic, habitation, life-support, agronomic,
fabrication, or construction readiness is claimed.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

try:
    from tools import settlement_004_contract as contract
except ModuleNotFoundError:  # pragma: no cover - direct CLI invocation
    import settlement_004_contract as contract

SCENARIO_SCHEMA = contract.SCENARIO_SCHEMA
CONTRIBUTION_SCHEMA = contract.CONTRIBUTION_SCHEMA
EXPECTED_SCENARIO_ID = contract.SCENARIO_ID
REPO_ID = "uniStemCourseSimulators"
ZONE_ID = "training-center"

EXPECTED_SCENARIO_BYTES = 12094
EXPECTED_SCENARIO_SHA256 = (
    "a6294aebab8d506ac3039c3cfb3256060952581cf8ce54d9908264246b12846b"
)
EXPECTED_CONTRACT_BYTES = 47100
EXPECTED_CONTRACT_SHA256 = (
    "79caca0e4e5c874382bf08ba822a8ce6b73cd934e2cd99ef1244705afa416a47"
)

# Pinned Phase 2 canonical operations-contribution/2 snapshot.
PINNED_CONTRIBUTION_BYTES = 10116
PINNED_CONTRIBUTION_SHA256 = (
    "2fb21dc796a04ffe78b50da8c63ca770abf2381afa55572b5640c5d85217050a"
)

GENERATED_BY_CMD = (
    "python3 -B tools/settlement_004.py emit-settlement-004 "
    "--out examples/settlement-004/operations-contribution.json"
)

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCENARIO_PATH = REPO_ROOT / "examples" / "settlement-004" / "scenario.json"
DEFAULT_CONTRIBUTION_PATH = (
    REPO_ROOT / "examples" / "settlement-004" / "operations-contribution.json"
)
CONTRACT_MODULE_PATH = REPO_ROOT / "tools" / "settlement_004_contract.py"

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
# covered in content/courses/geroscience/course.json (version 0.8.0), including the
# conceptual dysbiosis subsection added in Module 22 (geroscience-22).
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

OperationsError = contract.OperationsError
canonical_json_bytes = contract.canonical_json_bytes
sha256_bytes = contract.sha256_bytes
load_strict_json = contract.load_strict_json
validate_contribution = contract.validate_contribution


def verify_vendored_contract(
    contract_path: Path = CONTRACT_MODULE_PATH,
    *,
    verify_pin: bool = True,
) -> tuple[int, str]:
    """Verify the vendored settlement_004_contract.py module matches its pin."""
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


def load_scenario_v4(
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    *,
    verify_pin: bool = True,
) -> tuple[dict[str, Any], str]:
    """Load, strictly validate, and optionally verify the pinned settlement-004 scenario."""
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


def _verify_geroscience_hallmark_evidence(
    repo_root: Path,
    declared_hallmarks: set[str],
) -> list[str]:
    """Confirm all 12 claimed hallmarks map to existing modules/readings in geroscience."""
    course_dir = repo_root / "content" / "courses" / "geroscience"
    manifest_path = course_dir / "course.json"
    if not manifest_path.is_file():
        raise OperationsError(f"missing geroscience manifest: {manifest_path}")

    manifest, _ = load_strict_json(manifest_path)
    if not isinstance(manifest, dict) or manifest.get("id") != "geroscience":
        raise OperationsError(f"invalid geroscience course manifest: {manifest_path}")

    modules_by_id: dict[str, dict[str, Any]] = {}
    for mod in manifest.get("modules", []):
        if isinstance(mod, dict) and isinstance(mod.get("id"), str):
            modules_by_id[mod["id"]] = mod

    covered = sorted(GEROSCIENCE_HALLMARK_EVIDENCE.keys())
    if set(covered) != declared_hallmarks:
        raise OperationsError(
            "hallmark evidence map does not match scenario.hallmarks exactly"
        )

    for hallmark in covered:
        evidence_pairs = GEROSCIENCE_HALLMARK_EVIDENCE[hallmark]
        if not evidence_pairs:
            raise OperationsError(f"hallmark {hallmark!r} has no backing module evidence")
        for mod_id, reading_rel in evidence_pairs:
            mod = modules_by_id.get(mod_id)
            if mod is None:
                raise OperationsError(
                    f"geroscience manifest missing backing module {mod_id!r} for hallmark {hallmark!r}"
                )
            lesson_readings = {
                lesson.get("reading")
                for lesson in mod.get("lessons", [])
                if isinstance(lesson, dict)
            }
            if reading_rel not in lesson_readings:
                raise OperationsError(
                    f"geroscience module {mod_id!r} does not reference reading {reading_rel!r} "
                    f"for hallmark {hallmark!r}"
                )
            reading_path = course_dir / reading_rel
            if not reading_path.is_file():
                raise OperationsError(
                    f"missing geroscience backing reading {reading_path} for hallmark {hallmark!r}"
                )

    return covered


def build_operations_contribution(
    *,
    repo_root: Path = REPO_ROOT,
    scenario_path: Path = DEFAULT_SCENARIO_PATH,
    verify_pin: bool = True,
) -> dict[str, Any]:
    """Build and strictly validate uniStemCourseSimulators' operations-contribution/2 object."""
    scenario, scenario_sha = load_scenario_v4(scenario_path, verify_pin=verify_pin)

    scenario_site_ids = {s["site_id"] for s in scenario["sites"]}
    declared_hallmarks = set(scenario["hallmarks"])

    expected_sites = set(CREWED_TRAINING_SITES) | set(EXCLUDED_SITES)
    if not expected_sites.issubset(scenario_site_ids):
        missing = sorted(expected_sites - scenario_site_ids)
        raise OperationsError(f"scenario missing expected site_ids: {', '.join(missing)}")
    if set(CREWED_TRAINING_SITES) & set(EXCLUDED_SITES):
        raise OperationsError("CREWED_TRAINING_SITES overlaps EXCLUDED_SITES")

    # Verify backing course manifests and evidence files exist locally.
    hab_manifest_path = (
        repo_root / "content" / "courses" / "agriculture-construction-habitats" / "course.json"
    )
    if not hab_manifest_path.is_file():
        raise OperationsError(f"missing habitat course manifest: {hab_manifest_path}")
    hab_manifest, _ = load_strict_json(hab_manifest_path)
    if not isinstance(hab_manifest, dict) or hab_manifest.get("id") != "agriculture-construction-habitats":
        raise OperationsError(f"invalid habitat course manifest: {hab_manifest_path}")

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
            "source_ref": "tools/settlement_004.py",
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
            "description": (
                "Geroscience & Regenerative Biology 0.8.0 (partial, unreviewed, formative-only "
                "course) teaches mechanism appraisal, synthetic-data quantitative checks, and "
                "translational caution across all 12 López-Otín et al. (2023) hallmarks of "
                "aging: genomic instability (Module 9), telomere attrition (Modules 18-19), "
                "epigenetic alterations (Module 8), loss of proteostasis (Module 10), disabled "
                "macroautophagy (Module 10), deregulated nutrient sensing (Module 11), "
                "mitochondrial dysfunction (Module 10), cellular senescence (Modules 2 and 6), "
                "stem-cell exhaustion (Modules 3 and 7), altered intercellular communication "
                "(Modules 1-3 and 7: SASP, niche, parabiosis/blood-exchange and circulating "
                "factors), chronic inflammation (Modules 2 and 7), and dysbiosis (Module 22 / "
                "geroscience-22: conceptual subsection on microbiome-age confounding and causal "
                "study-design limits introduced in geroscience 0.8.0). Graded curriculum_only "
                "(education_training / literature_evidence_only) to distinguish educational "
                "appraisal from non-educational research or experimental coverage; link-only "
                "primary literature references only, with no clinical, wet-lab protocol, "
                "therapeutic, or human-aging intervention claim."
            ),
            "source_ref": "content/courses/geroscience/course.json",
        }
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
                "contribution for uniStemCourseSimulators (training-center, settlement-004). "
                "All task hours, instructor-crew capacities, and educational hallmark links are "
                "synthetic and illustrative (R0 declared assumptions / literature_evidence_only / "
                "curriculum_only). Every course package remains partial, unreviewed, and "
                "formative-only (workload.estimated_total_hours = null in all 33 manifests); no "
                "academic credit, accreditation, university equivalency, course completion, or "
                "operational competency is claimed. BG-001..015 remain UNRESOLVED, sustainability "
                "remains not_assessed, and deep-space-ship enters comparative_transit_ledger "
                "operations bookkeeping with physical_flight_ready=false and "
                "habitability_assessed=false. No flight, clinical, wet-lab protocol, therapeutic, "
                "habitation, life-support, agronomic, fabrication, or construction readiness is "
                "claimed."
            ),
            "tasks": tasks,
            "capabilities": capabilities,
            "longevity_links": longevity_links,
            "longevity_note": (
                "uniStemCourseSimulators contributes educational literature appraisal and "
                "synthetic-data quantitative exercises (education_training / "
                "literature_evidence_only / curriculum_only) via "
                "content/courses/geroscience/course.json (version 0.8.0) covering all 12 "
                "López-Otín et al. (2023) hallmarks of aging, including the conceptual dysbiosis "
                "subsection added in Module 22 (geroscience-22). Curriculum-only educational "
                "coverage does not establish non-educational research coverage, and the course "
                "remains partial, unreviewed, and formative-only with no clinical, wet-lab "
                "protocol, therapeutic, or human-aging intervention claims."
            ),
            "gates": [
                "BG-001..015 remain UNRESOLVED (human authority required; constructionBlocked=true, nonHabitable=true).",
                "Sustainability remains not_assessed across all 9 settlement-004 sites.",
                "deep-space-ship enters comparative_transit_ledger operations bookkeeping via 5/5 synthetic ledgers in examples/settlement-004/deep-space-ship-ledgers-v2.json (upstream habitat-resource-sandbox), with physical_flight_ready=false and habitability_assessed=false.",
                "All 33 course packages in uniStemCourseSimulators remain partial, unreviewed, and formative-only (workload.estimated_total_hours = null in all manifests); no academic credit, accreditation, university equivalency, course completion, or operational competency is claimed.",
                "Instructor-crew capacity (12 h/wk, limited strictly to teaching_training) and weekly training/validation task hours apply across the 8 active crewed/field/transit sites (including deep-space-ship) as synthetic illustrative R0 declared assumptions; uncrewed satellite-platform carries no onsite training tasks or instructor-crew allocation.",
                "Geroscience longevity link is educational literature appraisal only (education_training / literature_evidence_only / curriculum_only) covering all 12 López-Otín et al. (2023) hallmarks in geroscience 0.8.0 (including the conceptual dysbiosis subsection in geroscience-module-22 / geroscience-22); curriculum-only coverage does not establish non-educational research coverage or clinical, wet-lab protocol, therapeutic, or human-aging intervention readiness.",
                "Owner review and approval of synthetic settlement-004 operations and longevity contribution pending (AI-assisted personal hobby and learning prototype).",
            ],
            "dependencies": [
                {
                    "on_repo": "artificial-womb-models",
                    "reason": (
                        "Link-only hobby and learning perfusion/neonatal-support educational "
                        "reference cited from Geroscience & Regenerative Biology (no clinical "
                        "or wet-lab protocol import)."
                    ),
                },
                {
                    "on_repo": "habitat-resource-sandbox",
                    "reason": (
                        "Electrical power for local CourseLab workstations, upstream "
                        "settlement-004 scenario contract/allocator, and cross-site habitat "
                        "and comparative deep-space-ship life-support reference parameters."
                    ),
                },
                {
                    "on_repo": "open-construction-equipment",
                    "reason": (
                        "Link-only R0-R5 fabrication-readiness and construction safety-gate "
                        "context informing educational materials and habitat construction "
                        "coursework."
                    ),
                },
                {
                    "on_repo": "regen-workbench",
                    "reason": (
                        "Link-only hobby and learning regenerative-biology reference desk "
                        "aligned with Geroscience & Regenerative Biology appraisal modules "
                        "(no clinical or wet-lab protocol import)."
                    ),
                },
                {
                    "on_repo": "rural-florida-agriculture",
                    "reason": (
                        "Terrestrial field-site (earth-surface-rural-florida) farm operations "
                        "reference scenarios for educational agriculture and outage-accounting "
                        "coursework."
                    ),
                },
            ],
        }
    )

    if errors := validate_contribution(contribution, scenario, scenario_sha, repo_root=repo_root):
        raise OperationsError(
            "built invalid settlement-004 operations contribution: " + "; ".join(errors)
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

        contract._check_safe_output_path(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(payload)
    except (OSError, OperationsError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"Wrote {out_path} ({len(payload)} bytes, sha256={sha256_bytes(payload)})")
    return 0


def _cmd_check(args: argparse.Namespace) -> int:
    scenario_path = Path(args.scenario)
    contrib_path = Path(args.contribution)
    verify_pin = not args.no_pin
    try:
        _, contract_sha = verify_vendored_contract(
            CONTRACT_MODULE_PATH, verify_pin=verify_pin
        )
        scenario, scenario_sha = load_scenario_v4(scenario_path, verify_pin=verify_pin)
        if not contrib_path.is_file():
            print(f"ERROR: missing contribution file: {contrib_path}", file=sys.stderr)
            return 2

        committed_obj, committed_raw = load_strict_json(contrib_path)
        errors = validate_contribution(
            committed_obj, scenario, scenario_sha, repo_root=REPO_ROOT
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
                "ERROR: settlement-004 operations contribution emission is non-deterministic",
                file=sys.stderr,
            )
            return 2
        if committed_raw != rebuilt_1:
            print(
                f"DRIFT: {contrib_path} differs from re-emitted canonical bytes "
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
                f"ERROR: contribution pin mismatch for {contrib_path} "
                f"(got {len(committed_raw)} bytes / {committed_sha}, expected "
                f"{PINNED_CONTRIBUTION_BYTES} bytes / {PINNED_CONTRIBUTION_SHA256})",
                file=sys.stderr,
            )
            return 2
    except (OSError, OperationsError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print(
        f"OK: {contrib_path} valid ({len(committed_raw)} bytes, sha256={committed_sha}); "
        f"scenario={scenario_sha[:12]} ({len(scenario['sites'])} sites, "
        f"{len(scenario['contributing_repos'])} repos); "
        f"contract={contract_sha[:12]}; "
        f"tasks={len(committed_obj['tasks'])}, "
        f"capabilities={len(committed_obj['capabilities'])}, "
        f"longevity_links={len(committed_obj['longevity_links'])}"
    )
    return 0


def _add_emit_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-operations-scenario/2 JSON file.",
    )
    parser.add_argument(
        "--out",
        default=str(DEFAULT_CONTRIBUTION_PATH),
        help="Output path for operations-contribution/2 JSON.",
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
    """Build the settlement-004 CLI argument parser."""
    parser = argparse.ArgumentParser(
        description=(
            "Emit and verify uniStemCourseSimulators' settlement-004 "
            "operations-contribution/2 JSON artifact."
        )
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_emit_s4 = sub.add_parser(
        "emit-settlement-004",
        help="Emit canonical settlement-004 operations-contribution/2 JSON.",
    )
    _add_emit_args(p_emit_s4)

    p_emit = sub.add_parser(
        "emit",
        help="Alias for emit-settlement-004 (matching tools/settlement_operations.py).",
    )
    _add_emit_args(p_emit)

    p_check = sub.add_parser(
        "check",
        help=(
            "Verify vendored contract/scenario pins, schema and source_ref validity, "
            "and byte-exact contribution determinism."
        ),
    )
    p_check.add_argument(
        "--scenario",
        default=str(DEFAULT_SCENARIO_PATH),
        help="Path to vendored settlement-operations-scenario/2 JSON file.",
    )
    p_check.add_argument(
        "--contribution",
        default=str(DEFAULT_CONTRIBUTION_PATH),
        help="Path to committed operations-contribution/2 JSON file.",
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
