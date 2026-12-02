"""Tests for the settlement-005 Operations & Longevity contribution emitter and validator.

Agent-run structural, determinism, provenance, live-catalog-floor, and schema-validation
tests for ``uniStemCourseSimulators``' synthetic ``operations-contribution/3`` artifact
(``examples/settlement-005/operations-contribution.json``).

Live catalog assertions validate dynamically (``>= 33`` courses, ``>= 745`` lessons) so
Phase-4 lesson additions to ``agriculture-construction-habitats`` and ``geroscience`` do
not break the frozen Phase-2 contribution pin. All course packages remain partial,
unreviewed, and formative-only; ``BG-001..015`` remain UNRESOLVED, ``sustainability``
remains ``not_assessed``, and ``deep-space-ship`` remains in
``comparative_transit_ledger`` operations bookkeeping with ``physical_flight_ready=false``
and ``habitability_assessed=false``.
"""

from __future__ import annotations

import copy
import json
import shutil
from decimal import Decimal
from pathlib import Path

import pytest

from tools import settlement_005 as s5
from tools import settlement_005_contract as contract

ROOT = Path(__file__).resolve().parents[1]
SCENARIO_V5_PATH = ROOT / "examples" / "settlement-005" / "scenario.json"
CONTRIBUTION_V5_PATH = ROOT / "examples" / "settlement-005" / "operations-contribution.json"
CONTRACT_V5_PATH = ROOT / "tools" / "settlement_005_contract.py"
EMITTER_V5_PATH = ROOT / "tools" / "settlement_005.py"
DOC_V5_PATH = ROOT / "docs" / "settlement-005.md"

SCENARIO_V1_PATH = ROOT / "examples" / "settlement-001" / "scenario.json"
CONTRIBUTION_V1_PATH = ROOT / "examples" / "settlement-001" / "contribution.json"
SCENARIO_V2_PATH = ROOT / "examples" / "settlement-002" / "scenario.json"
CONTRIBUTION_V2_PATH = ROOT / "examples" / "settlement-002" / "contribution.json"
SCENARIO_V3_PATH = ROOT / "examples" / "settlement-003" / "scenario.json"
CONTRIBUTION_V3_PATH = ROOT / "examples" / "settlement-003" / "operations-contribution.json"
CONTRACT_V3_PATH = ROOT / "tools" / "settlement_operations_contract.py"
SCENARIO_V4_PATH = ROOT / "examples" / "settlement-004" / "scenario.json"
CONTRIBUTION_V4_PATH = ROOT / "examples" / "settlement-004" / "operations-contribution.json"
CONTRACT_V4_PATH = ROOT / "tools" / "settlement_004_contract.py"
EMITTER_V4_PATH = ROOT / "tools" / "settlement_004.py"

PINNED_SCENARIO_V5_BYTES = 15581
PINNED_SCENARIO_V5_SHA256 = (
    "0be359efe13d7fd471f9e825d8a384507638dda0080895e984ff94ad61611217"
)
PINNED_CONTRACT_V5_BYTES = 66976
PINNED_CONTRACT_V5_SHA256 = (
    "e7835fac2ac0c7d4af753f0c92c229546ca0ee2c5e6a015a1b4ac8db3dfd5607"
)
PINNED_CONTRIBUTION_V5_BYTES = 12562
PINNED_CONTRIBUTION_V5_SHA256 = (
    "f5844d019219c004a1c415730a5aae2612784c18655136823074d26c43857fde"
)

EXPECTED_ACTIVE_TRAINING_SITES = [
    "deep-space-ship",
    "earth-subsurface",
    "earth-surface-rural-florida",
    "earth-underwater",
    "mars-subsurface",
    "moon-subsurface",
    "orbital-station",
    "sky-island",
]
EXPECTED_ALL_12_HALLMARKS = [
    "altered_intercellular_communication",
    "cellular_senescence",
    "chronic_inflammation",
    "deregulated_nutrient_sensing",
    "disabled_macroautophagy",
    "dysbiosis",
    "epigenetic_alterations",
    "genomic_instability",
    "loss_of_proteostasis",
    "mitochondrial_dysfunction",
    "stem_cell_exhaustion",
    "telomere_attrition",
]
EXPECTED_ACTIVE_DEPENDENCIES = [
    "artificial-womb-models",
    "base-editing-evidence",
    "bioprinting-workbench",
    "geroscience-compound-atlas",
    "habitat-resource-sandbox",
    "open-construction-equipment",
    "regen-workbench",
    "rural-florida-agriculture",
]
RETIRED_SETTLEMENT_004_REPOS = {
    "open-perfusion-rig",
    "organoid-oxygen-lab",
    "organoid-phenotyping",
    "regen-benchmark-kit",
    "senescence-module-score",
    "senolytic-likeness-screen",
}


def test_vendored_scenario_v5_and_contract_match_pins() -> None:
    raw_scen = SCENARIO_V5_PATH.read_bytes()
    assert len(raw_scen) == PINNED_SCENARIO_V5_BYTES
    assert s5.sha256_bytes(raw_scen) == PINNED_SCENARIO_V5_SHA256

    scenario, sha = s5.load_scenario_v5(SCENARIO_V5_PATH, verify_pin=True)
    assert sha == PINNED_SCENARIO_V5_SHA256
    assert scenario["schema"] == "settlement-operations-scenario/3"
    assert scenario["scenario_id"] == "settlement-005"
    assert scenario["horizon"] == "week"
    assert len(scenario["sites"]) == 9
    assert len(scenario["zones"]) == 10
    assert len(scenario["contributing_repos"]) == 14
    assert len(scenario["retired_repos"]) == 6
    assert "uniStemCourseSimulators" in scenario["contributing_repos"]
    assert "curriculum_only" in scenario["evidence_depth_grades"]
    assert "not_applicable_synthetic_or_curriculum" in scenario["owner_review_statuses"]
    assert {r["repo"] for r in scenario["retired_repos"]} == RETIRED_SETTLEMENT_004_REPOS

    sites_by_id = {site["site_id"]: site for site in scenario["sites"]}
    assert sites_by_id["deep-space-ship"]["tier"] == "comparative_transit_ledger"

    raw_contract = CONTRACT_V5_PATH.read_bytes()
    assert len(raw_contract) == PINNED_CONTRACT_V5_BYTES
    assert s5.sha256_bytes(raw_contract) == PINNED_CONTRACT_V5_SHA256
    size, digest = s5.verify_vendored_contract(CONTRACT_V5_PATH, verify_pin=True)
    assert size == PINNED_CONTRACT_V5_BYTES
    assert digest == PINNED_CONTRACT_V5_SHA256


def test_prior_settlement_001_through_004_artifacts_remain_untouched() -> None:
    assert s5.sha256_bytes(SCENARIO_V1_PATH.read_bytes()) == (
        "7f0afd3e4553a3ba2560fba8256aba6ba68c4c8fb0c75b495e51cb2317f73e00"
    )
    assert s5.sha256_bytes(CONTRIBUTION_V1_PATH.read_bytes()) == (
        "1bdfdeba1080934a0c42df7090ee28809a0f5496128a38c64aadd08d0cec53f3"
    )
    assert s5.sha256_bytes(SCENARIO_V2_PATH.read_bytes()) == (
        "6ea84242c01b3dfdb44ce62723e6de99651c0ccab531f7f120cfd0ea1b35e9ea"
    )
    assert s5.sha256_bytes(CONTRIBUTION_V2_PATH.read_bytes()) == (
        "b125d5c57b0f894b36237814be26483bff644e7755e4e29de0aeb0ccdb84ba8b"
    )
    assert s5.sha256_bytes(SCENARIO_V3_PATH.read_bytes()) == (
        "c5ec0463af9f6ed752ff8cb39713ca837bd8c80b98f7d0114fa46f3c4c8219c6"
    )
    assert s5.sha256_bytes(CONTRIBUTION_V3_PATH.read_bytes()) == (
        "45aa85c60c5f7281ffbfd1263983908fead8e3ce83b19a7659e90adb164a888c"
    )
    assert s5.sha256_bytes(CONTRACT_V3_PATH.read_bytes()) == (
        "fb45a5010c0db2917913efa9fc7dfab8d63b81b9a0612ff7718751b9122ec402"
    )
    assert s5.sha256_bytes(SCENARIO_V4_PATH.read_bytes()) == (
        "a6294aebab8d506ac3039c3cfb3256060952581cf8ce54d9908264246b12846b"
    )
    assert s5.sha256_bytes(CONTRIBUTION_V4_PATH.read_bytes()) == (
        "2fb21dc796a04ffe78b50da8c63ca770abf2381afa55572b5640c5d85217050a"
    )
    assert s5.sha256_bytes(CONTRACT_V4_PATH.read_bytes()) == (
        "79caca0e4e5c874382bf08ba822a8ce6b73cd934e2cd99ef1244705afa416a47"
    )
    assert s5.sha256_bytes(EMITTER_V4_PATH.read_bytes()) == (
        "35ece535cbdefe50ce1afdc287177b6a89d789d83a6d0f4ce7fc2e1a6643530b"
    )


def test_dynamic_live_catalog_meets_phase2_floor_without_breaking_phase4() -> None:
    live = s5.read_live_catalog_counts(ROOT)
    assert live["course_count"] >= s5.PINNED_PHASE2_COURSE_COUNT
    assert live["lesson_count"] >= s5.PINNED_PHASE2_LESSON_COUNT
    assert live["ach_lessons"] >= s5.PINNED_PHASE2_ACH_LESSONS
    assert live["gero_lessons"] >= s5.PINNED_PHASE2_GERO_LESSONS
    assert live["measured_courses"] == 0
    assert live["unmeasured_courses"] == live["course_count"]


def test_reemit_byte_equality_sha256_pin_and_contract_validation() -> None:
    committed_raw = CONTRIBUTION_V5_PATH.read_bytes()
    assert len(committed_raw) == PINNED_CONTRIBUTION_V5_BYTES
    assert s5.sha256_bytes(committed_raw) == PINNED_CONTRIBUTION_V5_SHA256
    assert b"\r\n" not in committed_raw
    assert committed_raw.endswith(b"\n")

    rebuilt_1 = s5.canonical_json_bytes(
        s5.build_operations_contribution(repo_root=ROOT, scenario_path=SCENARIO_V5_PATH)
    )
    rebuilt_2 = s5.canonical_json_bytes(
        s5.build_operations_contribution(repo_root=ROOT, scenario_path=SCENARIO_V5_PATH)
    )
    assert rebuilt_1 == rebuilt_2
    assert rebuilt_1 == committed_raw

    scenario, scenario_sha = contract.load_scenario(SCENARIO_V5_PATH)
    committed_obj, _ = contract.load_strict_json(CONTRIBUTION_V5_PATH)
    assert (
        contract.validate_contribution(
            committed_obj,
            scenario,
            scenario_sha,
            repo_root=ROOT,
            raise_on_error=False,
        )
        == []
    )


def test_contribution_v5_invariants_capabilities_tasks_hallmarks_and_live_deps() -> None:
    scenario, _ = contract.load_scenario(SCENARIO_V5_PATH)
    obj, _ = contract.load_strict_json(CONTRIBUTION_V5_PATH)

    assert obj["schema"] == "operations-contribution/3"
    assert obj["scenario_id"] == "settlement-005"
    assert obj["scenario_sha256"] == PINNED_SCENARIO_V5_SHA256
    assert obj["repo"] == "uniStemCourseSimulators"
    assert obj["zone_id"] == "training-center"
    assert obj["generated_by"] == s5.GENERATED_BY_CMD

    # Capability: strictly scoped instructor-crew limited to teaching_training across 8 active sites.
    assert len(obj["capabilities"]) == 1
    cap = obj["capabilities"][0]
    assert cap["capability_id"] == "uniStemCourseSimulators:instructor-crew"
    assert cap["performer_class"] == "crew"
    assert cap["skills"] == ["teaching_training"]
    assert cap["max_safety_class"] == "S3_crew_judgement_only"
    assert cap["readiness"] == "R0"
    assert cap["status"] == "declared_assumption"
    assert cap["hours_per_week"] == "12"
    assert cap["site_ids"] == EXPECTED_ACTIVE_TRAINING_SITES
    assert len(cap["site_ids"]) == 8
    assert "deep-space-ship" in cap["site_ids"]
    assert "satellite-platform" not in cap["site_ids"]
    assert cap["source_ref"] == "tools/settlement_005.py"
    assert (ROOT / cap["source_ref"]).is_file()

    # Tasks: prefixed with repo id, covering S3 teaching_training and S0 data_review_evidence across 8 active sites.
    tasks_by_id = {t["task_id"]: t for t in obj["tasks"]}
    assert set(tasks_by_id.keys()) == {
        "uniStemCourseSimulators:crew-stem-habitat-operations-training",
        "uniStemCourseSimulators:geroscience-curriculum-evidence-training",
        "uniStemCourseSimulators:catalog-and-lab-validator-checks",
    }

    stem_task = tasks_by_id["uniStemCourseSimulators:crew-stem-habitat-operations-training"]
    assert stem_task["required_skills"] == ["teaching_training"]
    assert stem_task["safety_class"] == "S3_crew_judgement_only"
    assert stem_task["hours_per_week"] == "4"
    assert stem_task["site_ids"] == EXPECTED_ACTIVE_TRAINING_SITES
    assert stem_task["longevity_hallmarks"] == []

    gero_task = tasks_by_id["uniStemCourseSimulators:geroscience-curriculum-evidence-training"]
    assert gero_task["required_skills"] == ["teaching_training"]
    assert gero_task["safety_class"] == "S3_crew_judgement_only"
    assert gero_task["hours_per_week"] == "2"
    assert gero_task["site_ids"] == EXPECTED_ACTIVE_TRAINING_SITES
    assert gero_task["longevity_hallmarks"] == EXPECTED_ALL_12_HALLMARKS
    assert len(gero_task["longevity_hallmarks"]) == 12
    assert "dysbiosis" in gero_task["longevity_hallmarks"]
    assert gero_task["source_ref"] == "content/courses/geroscience/course.json"

    val_task = tasks_by_id["uniStemCourseSimulators:catalog-and-lab-validator-checks"]
    assert val_task["required_skills"] == ["data_review_evidence"]
    assert val_task["safety_class"] == "S0_software_only"
    assert val_task["hours_per_week"] == "2"
    assert val_task["site_ids"] == EXPECTED_ACTIVE_TRAINING_SITES
    assert val_task["longevity_hallmarks"] == []
    assert val_task["source_ref"] == "tools/validate_content.py"

    # Weekly teaching demand fits within declared instructor-crew capacity.
    teaching_hours = sum(
        Decimal(t["hours_per_week"])
        for t in obj["tasks"]
        if "teaching_training" in t["required_skills"]
    )
    assert teaching_hours <= Decimal(cap["hours_per_week"])

    for task in obj["tasks"]:
        assert task["zone_id"] == "training-center"
        assert task["status"] == "declared_assumption"
        assert (ROOT / task["source_ref"]).is_file()

    # Longevity links: education_training / literature_evidence_only / curriculum_only /
    # not_applicable_synthetic_or_curriculum; all 12 hallmarks.
    assert len(obj["longevity_links"]) == 1
    link = obj["longevity_links"][0]
    assert link["link_id"] == "uniStemCourseSimulators:geroscience-hallmarks-curriculum"
    assert link["approach"] == "education_training"
    assert link["evidence_level"] == "literature_evidence_only"
    assert link["evidence_depth"] == "curriculum_only"
    assert link["owner_review_status"] == "not_applicable_synthetic_or_curriculum"
    assert link["source_ref"] == "content/courses/geroscience/course.json"
    assert link["hallmarks"] == EXPECTED_ALL_12_HALLMARKS
    assert len(link["hallmarks"]) == 12
    assert "dysbiosis" in link["hallmarks"]
    assert (ROOT / link["source_ref"]).is_file()

    # Active dependencies ONLY: exact 8 active repos, zero retired settlement-004 repos.
    dep_repos = [dep["on_repo"] for dep in obj["dependencies"]]
    assert dep_repos == EXPECTED_ACTIVE_DEPENDENCIES
    assert len(dep_repos) == 8
    active_set = set(scenario["contributing_repos"])
    retired_set = {r["repo"] for r in scenario["retired_repos"]}
    assert set(dep_repos).issubset(active_set)
    assert set(dep_repos).isdisjoint(retired_set)

    # Governance gates & honest boundaries.
    gates_text = "\n".join(obj["gates"])
    assert "BG-001..015 remain UNRESOLVED" in gates_text
    assert "Sustainability remains not_assessed" in gates_text
    assert "comparative_transit_ledger" in gates_text
    assert "physical_flight_ready=false" in gates_text
    assert "habitability_assessed=false" in gates_text
    assert "partial, unreviewed, and formative-only" in gates_text
    assert "curriculum_only" in gates_text
    assert "not_applicable_synthetic_or_curriculum" in gates_text
    assert "retired_repos" in gates_text
    assert "dysbiosis" in gates_text.lower()


def test_zero_host_workspace_paths_in_settlement_005_files() -> None:
    forbidden_host_prefix = "/" + "workspace/"
    for path in (
        CONTRACT_V5_PATH,
        EMITTER_V5_PATH,
        SCENARIO_V5_PATH,
        CONTRIBUTION_V5_PATH,
        DOC_V5_PATH,
        Path(__file__),
    ):
        text = path.read_text(encoding="utf-8")
        assert forbidden_host_prefix not in text, f"host path found in {path}"


def test_fail_closed_on_pins_missing_modules_retired_deps_and_schema_v3_rules(
    tmp_path: Path,
) -> None:
    scenario_obj = json.loads(SCENARIO_V5_PATH.read_text(encoding="utf-8"))

    # Tampered scenario must fail pin check.
    tampered_scenario = tmp_path / "scenario-tampered.json"
    tampered_obj = copy.deepcopy(scenario_obj)
    tampered_obj["disclaimer"] = "Tampered scenario disclaimer."
    tampered_scenario.write_bytes(s5.canonical_json_bytes(tampered_obj))

    with pytest.raises(s5.OperationsError, match="mismatch"):
        s5.load_scenario_v5(tampered_scenario, verify_pin=True)

    # Missing backing module for dysbiosis (geroscience-module-22) or evidence-depth audit
    # (geroscience-module-23) must fail closed.
    fake_root = tmp_path / "repo"
    for course_name in ("agriculture-construction-habitats", "geroscience"):
        src_dir = ROOT / "content" / "courses" / course_name
        shutil.copytree(src_dir, fake_root / "content" / "courses" / course_name)
    for rel in ("tools/settlement_005.py", "tools/validate_content.py"):
        dest = fake_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, dest)

    gero_manifest_path = fake_root / "content" / "courses" / "geroscience" / "course.json"
    orig_gero_text = gero_manifest_path.read_text(encoding="utf-8")

    # Dropping Module 22 reduces lesson count AND removes dysbiosis module (keep lesson count >=25 by duplicating a stub to isolate module check).
    gero_manifest = json.loads(orig_gero_text)
    gero_manifest["modules"] = [
        m for m in gero_manifest["modules"] if m["id"] != "geroscience-module-22"
    ]
    gero_manifest["modules"].append(
        {"id": "geroscience-module-extra", "lessons": [{"id": "extra", "reading": "modules/01-aging-as-a-systems-process.md"}]}
    )
    gero_manifest_path.write_text(json.dumps(gero_manifest, indent=2) + "\n", encoding="utf-8")

    with pytest.raises(s5.OperationsError, match="geroscience-module-22"):
        s5.build_operations_contribution(repo_root=fake_root, scenario_path=SCENARIO_V5_PATH)

    # Dropping Module 23 must also fail closed.
    gero_manifest = json.loads(orig_gero_text)
    gero_manifest["modules"] = [
        m for m in gero_manifest["modules"] if m["id"] != "geroscience-module-23"
    ]
    gero_manifest["modules"].append(
        {"id": "geroscience-module-extra", "lessons": [{"id": "extra", "reading": "modules/01-aging-as-a-systems-process.md"}]}
    )
    gero_manifest_path.write_text(json.dumps(gero_manifest, indent=2) + "\n", encoding="utf-8")

    with pytest.raises(s5.OperationsError, match="geroscience-module-23"):
        s5.build_operations_contribution(repo_root=fake_root, scenario_path=SCENARIO_V5_PATH)

    # Restore manifest, then verify non-existent source_ref, bad evidence_depth, overclaiming,
    # bad owner_review_status, and retired dependency fail contract validation.
    scenario, scenario_sha = contract.load_scenario(SCENARIO_V5_PATH)
    base_contrib = json.loads(CONTRIBUTION_V5_PATH.read_text(encoding="utf-8"))

    mutated_ref = copy.deepcopy(base_contrib)
    mutated_ref["tasks"][0]["source_ref"] = "content/courses/does-not-exist/course.json"
    errors = contract.validate_contribution(
        mutated_ref, scenario, scenario_sha, repo_root=ROOT, raise_on_error=False
    )
    assert any("does not exist under repo_root" in err for err in errors)

    bad_depth = copy.deepcopy(base_contrib)
    bad_depth["longevity_links"][0]["evidence_depth"] = "unrecognized_grade"
    depth_errors = contract.validate_contribution(
        bad_depth, scenario, scenario_sha, repo_root=ROOT, raise_on_error=False
    )
    assert any("evidence_depth" in err for err in depth_errors)

    overclaim = copy.deepcopy(base_contrib)
    overclaim["longevity_links"][0]["evidence_depth"] = "E3_in_vivo_model"
    overclaim_errors = contract.validate_contribution(
        overclaim, scenario, scenario_sha, repo_root=ROOT, raise_on_error=False
    )
    assert any("education_training" in err for err in overclaim_errors)

    bad_review = copy.deepcopy(base_contrib)
    bad_review["longevity_links"][0]["owner_review_status"] = "invalid_status"
    review_errors = contract.validate_contribution(
        bad_review, scenario, scenario_sha, repo_root=ROOT, raise_on_error=False
    )
    assert any("owner_review_status" in err for err in review_errors)

    retired_dep = copy.deepcopy(base_contrib)
    retired_dep["dependencies"].append(
        {"on_repo": "senescence-module-score", "reason": "Retired repo should be rejected."}
    )
    retired_errors = contract.validate_contribution(
        retired_dep, scenario, scenario_sha, repo_root=ROOT, raise_on_error=False
    )
    assert any("retired settlement-004 repo" in err for err in retired_errors)


def test_cli_check_emit_contract_validate_and_drift_detection(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert s5.main(["check"]) == 0
    out_check = capsys.readouterr().out
    assert PINNED_CONTRIBUTION_V5_SHA256 in out_check
    assert "9 sites" in out_check
    assert "14 repos" in out_check
    assert "6 retired" in out_check
    assert "tasks=3" in out_check
    assert "capabilities=1" in out_check
    assert "longevity_links=1" in out_check
    assert "dependencies=8" in out_check

    assert (
        contract.main(
            [
                "validate-contribution",
                str(CONTRIBUTION_V5_PATH),
                "--scenario",
                str(SCENARIO_V5_PATH),
                "--repo-root",
                str(ROOT),
            ]
        )
        == 0
    )

    out_file_1 = tmp_path / "operations-contribution-1.json"
    assert s5.main(["emit-settlement-005", "--out", str(out_file_1)]) == 0
    assert s5.main(["emit-settlement-005", "--out", str(out_file_1), "--check"]) == 0
    assert out_file_1.read_bytes() == CONTRIBUTION_V5_PATH.read_bytes()

    out_file_2 = tmp_path / "operations-contribution-2.json"
    assert s5.main(["emit", "--out", str(out_file_2)]) == 0
    assert s5.main(["emit", "--out", str(out_file_2), "--check"]) == 0
    assert out_file_2.read_bytes() == CONTRIBUTION_V5_PATH.read_bytes()

    # Drift detection fails closed with exit code 2.
    out_file_1.write_text("{}\n", encoding="utf-8")
    assert s5.main(["emit-settlement-005", "--out", str(out_file_1), "--check"]) == 2
    assert s5.main(["check", "--contribution", str(out_file_1)]) == 2
