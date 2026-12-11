"""Tests for the settlement-004 Operations & Longevity contribution emitter and validator.

Agent-run structural, determinism, provenance, and schema-validation tests for
``uniStemCourseSimulators``' synthetic ``operations-contribution/2`` artifact
(``examples/settlement-004/operations-contribution.json``).

All course packages remain partial, unreviewed, and formative-only; ``BG-001..015``
remain UNRESOLVED, ``sustainability`` remains ``not_assessed``, and
``deep-space-ship`` enters ``comparative_transit_ledger`` operations bookkeeping with
``physical_flight_ready=false`` and ``habitability_assessed=false``.
"""

from __future__ import annotations

import copy
import json
import shutil
from decimal import Decimal
from pathlib import Path

import pytest

from tools import settlement_004 as s4
from tools import settlement_004_contract as contract

ROOT = Path(__file__).resolve().parents[1]
SCENARIO_V4_PATH = ROOT / "examples" / "settlement-004" / "scenario.json"
CONTRIBUTION_V4_PATH = ROOT / "examples" / "settlement-004" / "operations-contribution.json"
CONTRACT_V4_PATH = ROOT / "tools" / "settlement_004_contract.py"

SCENARIO_V1_PATH = ROOT / "examples" / "settlement-001" / "scenario.json"
CONTRIBUTION_V1_PATH = ROOT / "examples" / "settlement-001" / "contribution.json"
SCENARIO_V2_PATH = ROOT / "examples" / "settlement-002" / "scenario.json"
CONTRIBUTION_V2_PATH = ROOT / "examples" / "settlement-002" / "contribution.json"
SCENARIO_V3_PATH = ROOT / "examples" / "settlement-003" / "scenario.json"
CONTRIBUTION_V3_PATH = ROOT / "examples" / "settlement-003" / "operations-contribution.json"
CONTRACT_V3_PATH = ROOT / "tools" / "settlement_operations_contract.py"

PINNED_SCENARIO_V4_BYTES = 12094
PINNED_SCENARIO_V4_SHA256 = (
    "a6294aebab8d506ac3039c3cfb3256060952581cf8ce54d9908264246b12846b"
)
PINNED_CONTRACT_V4_BYTES = 47100
PINNED_CONTRACT_V4_SHA256 = (
    "79caca0e4e5c874382bf08ba822a8ce6b73cd934e2cd99ef1244705afa416a47"
)
PINNED_CONTRIBUTION_V4_BYTES = 10116
PINNED_CONTRIBUTION_V4_SHA256 = (
    "2fb21dc796a04ffe78b50da8c63ca770abf2381afa55572b5640c5d85217050a"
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


def test_vendored_scenario_v4_and_contract_match_pins() -> None:
    raw_scen = SCENARIO_V4_PATH.read_bytes()
    assert len(raw_scen) == PINNED_SCENARIO_V4_BYTES
    assert s4.sha256_bytes(raw_scen) == PINNED_SCENARIO_V4_SHA256

    scenario, sha = s4.load_scenario_v4(SCENARIO_V4_PATH, verify_pin=True)
    assert sha == PINNED_SCENARIO_V4_SHA256
    assert scenario["schema"] == "settlement-operations-scenario/2"
    assert scenario["scenario_id"] == "settlement-004"
    assert scenario["horizon"] == "week"
    assert len(scenario["sites"]) == 9
    assert len(scenario["contributing_repos"]) == 20
    assert "uniStemCourseSimulators" in scenario["contributing_repos"]
    assert "curriculum_only" in scenario["evidence_depth_grades"]

    sites_by_id = {site["site_id"]: site for site in scenario["sites"]}
    assert sites_by_id["deep-space-ship"]["tier"] == "comparative_transit_ledger"

    raw_contract = CONTRACT_V4_PATH.read_bytes()
    assert len(raw_contract) == PINNED_CONTRACT_V4_BYTES
    assert s4.sha256_bytes(raw_contract) == PINNED_CONTRACT_V4_SHA256
    size, digest = s4.verify_vendored_contract(CONTRACT_V4_PATH, verify_pin=True)
    assert size == PINNED_CONTRACT_V4_BYTES
    assert digest == PINNED_CONTRACT_V4_SHA256


def test_prior_settlement_001_002_and_003_artifacts_remain_untouched() -> None:
    assert s4.sha256_bytes(SCENARIO_V1_PATH.read_bytes()) == (
        "7f0afd3e4553a3ba2560fba8256aba6ba68c4c8fb0c75b495e51cb2317f73e00"
    )
    assert s4.sha256_bytes(CONTRIBUTION_V1_PATH.read_bytes()) == (
        "1bdfdeba1080934a0c42df7090ee28809a0f5496128a38c64aadd08d0cec53f3"
    )
    assert s4.sha256_bytes(SCENARIO_V2_PATH.read_bytes()) == (
        "6ea84242c01b3dfdb44ce62723e6de99651c0ccab531f7f120cfd0ea1b35e9ea"
    )
    assert s4.sha256_bytes(CONTRIBUTION_V2_PATH.read_bytes()) == (
        "b125d5c57b0f894b36237814be26483bff644e7755e4e29de0aeb0ccdb84ba8b"
    )
    assert s4.sha256_bytes(SCENARIO_V3_PATH.read_bytes()) == (
        "c5ec0463af9f6ed752ff8cb39713ca837bd8c80b98f7d0114fa46f3c4c8219c6"
    )
    assert s4.sha256_bytes(CONTRIBUTION_V3_PATH.read_bytes()) == (
        "45aa85c60c5f7281ffbfd1263983908fead8e3ce83b19a7659e90adb164a888c"
    )
    assert s4.sha256_bytes(CONTRACT_V3_PATH.read_bytes()) == (
        "fb45a5010c0db2917913efa9fc7dfab8d63b81b9a0612ff7718751b9122ec402"
    )


def test_reemit_byte_equality_sha256_pin_and_contract_validation() -> None:
    committed_raw = CONTRIBUTION_V4_PATH.read_bytes()
    assert len(committed_raw) == PINNED_CONTRIBUTION_V4_BYTES
    assert s4.sha256_bytes(committed_raw) == PINNED_CONTRIBUTION_V4_SHA256
    assert b"\r\n" not in committed_raw
    assert committed_raw.endswith(b"\n")

    rebuilt_1 = s4.canonical_json_bytes(
        s4.build_operations_contribution(repo_root=ROOT, scenario_path=SCENARIO_V4_PATH)
    )
    rebuilt_2 = s4.canonical_json_bytes(
        s4.build_operations_contribution(repo_root=ROOT, scenario_path=SCENARIO_V4_PATH)
    )
    assert rebuilt_1 == rebuilt_2
    assert rebuilt_1 == committed_raw

    scenario, scenario_sha = contract.load_scenario(SCENARIO_V4_PATH)
    committed_obj, _ = contract.load_strict_json(CONTRIBUTION_V4_PATH)
    assert (
        contract.validate_contribution(
            committed_obj, scenario, scenario_sha, repo_root=ROOT
        )
        == []
    )


def test_contribution_v4_invariants_capabilities_tasks_and_12_hallmarks() -> None:
    obj, _ = contract.load_strict_json(CONTRIBUTION_V4_PATH)

    assert obj["schema"] == "operations-contribution/2"
    assert obj["scenario_id"] == "settlement-004"
    assert obj["scenario_sha256"] == PINNED_SCENARIO_V4_SHA256
    assert obj["repo"] == "uniStemCourseSimulators"
    assert obj["zone_id"] == "training-center"
    assert obj["generated_by"] == s4.GENERATED_BY_CMD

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

    # Longevity links: education_training / literature_evidence_only / curriculum_only; all 12 hallmarks.
    assert len(obj["longevity_links"]) == 1
    link = obj["longevity_links"][0]
    assert link["link_id"] == "uniStemCourseSimulators:geroscience-hallmarks-curriculum"
    assert link["approach"] == "education_training"
    assert link["evidence_level"] == "literature_evidence_only"
    assert link["evidence_depth"] == "curriculum_only"
    assert link["source_ref"] == "content/courses/geroscience/course.json"
    assert link["hallmarks"] == EXPECTED_ALL_12_HALLMARKS
    assert len(link["hallmarks"]) == 12
    assert "dysbiosis" in link["hallmarks"]
    assert (ROOT / link["source_ref"]).is_file()

    # Governance gates & honest boundaries.
    gates_text = "\n".join(obj["gates"])
    assert "BG-001..015 remain UNRESOLVED" in gates_text
    assert "Sustainability remains not_assessed" in gates_text
    assert "comparative_transit_ledger" in gates_text
    assert "physical_flight_ready=false" in gates_text
    assert "habitability_assessed=false" in gates_text
    assert "partial, unreviewed, and formative-only" in gates_text
    assert "curriculum_only" in gates_text
    assert "dysbiosis" in gates_text.lower()


def test_fail_closed_on_scenario_pin_missing_module_bad_source_ref_and_depth(
    tmp_path: Path,
) -> None:
    scenario_obj = json.loads(SCENARIO_V4_PATH.read_text(encoding="utf-8"))

    # Tampered scenario must fail pin check.
    tampered_scenario = tmp_path / "scenario-tampered.json"
    tampered_obj = copy.deepcopy(scenario_obj)
    tampered_obj["disclaimer"] = "Tampered scenario disclaimer."
    tampered_scenario.write_bytes(s4.canonical_json_bytes(tampered_obj))

    with pytest.raises(s4.OperationsError, match="mismatch"):
        s4.load_scenario_v4(tampered_scenario, verify_pin=True)

    # Missing backing module for dysbiosis (geroscience-module-22) must fail closed.
    fake_root = tmp_path / "repo"
    for course_name in ("agriculture-construction-habitats", "geroscience"):
        src_dir = ROOT / "content" / "courses" / course_name
        shutil.copytree(src_dir, fake_root / "content" / "courses" / course_name)
    for rel in ("tools/settlement_004.py", "tools/validate_content.py"):
        dest = fake_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, dest)

    gero_manifest_path = fake_root / "content" / "courses" / "geroscience" / "course.json"
    gero_manifest = json.loads(gero_manifest_path.read_text(encoding="utf-8"))
    gero_manifest["modules"] = [
        m for m in gero_manifest["modules"] if m["id"] != "geroscience-module-22"
    ]
    gero_manifest_path.write_text(json.dumps(gero_manifest, indent=2) + "\n", encoding="utf-8")

    with pytest.raises(s4.OperationsError, match="geroscience-module-22"):
        s4.build_operations_contribution(repo_root=fake_root, scenario_path=SCENARIO_V4_PATH)

    # Non-existent source_ref must fail contract.validate_contribution when repo_root is supplied.
    scenario, scenario_sha = contract.load_scenario(SCENARIO_V4_PATH)
    mutated = json.loads(CONTRIBUTION_V4_PATH.read_text(encoding="utf-8"))
    mutated["tasks"][0]["source_ref"] = "content/courses/does-not-exist/course.json"
    errors = contract.validate_contribution(mutated, scenario, scenario_sha, repo_root=ROOT)
    assert any("does not exist under repo_root" in err for err in errors)

    # Invalid evidence_depth must fail contract.validate_contribution.
    bad_depth = json.loads(CONTRIBUTION_V4_PATH.read_text(encoding="utf-8"))
    bad_depth["longevity_links"][0]["evidence_depth"] = "unrecognized_grade"
    depth_errors = contract.validate_contribution(bad_depth, scenario, scenario_sha, repo_root=ROOT)
    assert any("evidence_depth" in err for err in depth_errors)


def test_cli_check_emit_and_drift_detection(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert s4.main(["check"]) == 0
    out_check = capsys.readouterr().out
    assert PINNED_CONTRIBUTION_V4_SHA256 in out_check
    assert "9 sites" in out_check
    assert "20 repos" in out_check
    assert "tasks=3" in out_check
    assert "capabilities=1" in out_check
    assert "longevity_links=1" in out_check

    out_file_1 = tmp_path / "operations-contribution-1.json"
    assert s4.main(["emit-settlement-004", "--out", str(out_file_1)]) == 0
    assert s4.main(["emit-settlement-004", "--out", str(out_file_1), "--check"]) == 0
    assert out_file_1.read_bytes() == CONTRIBUTION_V4_PATH.read_bytes()

    out_file_2 = tmp_path / "operations-contribution-2.json"
    assert s4.main(["emit", "--out", str(out_file_2)]) == 0
    assert s4.main(["emit", "--out", str(out_file_2), "--check"]) == 0
    assert out_file_2.read_bytes() == CONTRIBUTION_V4_PATH.read_bytes()

    # Drift detection fails closed with exit code 2.
    out_file_1.write_text("{}\n", encoding="utf-8")
    assert s4.main(["emit-settlement-004", "--out", str(out_file_1), "--check"]) == 2
    assert s4.main(["check", "--contribution", str(out_file_1)]) == 2
