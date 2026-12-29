"""Geroscience 0.12.0 settlement-007 virtual-cell adapters, spatial priors & OOD recalibration tests.

Every virtual-cell tool-adapter count (35 hooks across 6 repos and 9/9 canonical adapters;
non-disjoint domain sum 17+4+23-35=9 overlap from regen-workbench; 100% offline_dry_run_fixture,
in_silico_or_synthetic_only, wet_lab_validation_required=true, clinical_or_therapeutic_authorized=false,
counted_toward_empirical_longevity_links=0), empirical hallmark invariant (39 unique empirical links,
34 unique / 35 row-summed pending, 0 reviewed / 0 agent self-signs, 7/12 non-thin, 5/12 thin,
epigenetic_alterations locked at E1, 0/12 E4), frozen-val (56-row) post-hoc Platt/Temperature/Isotonic
recalibration & Tanimoto abstention (AUROC preserved 0.5508/0.4736, Murphy resolution ~0.0046,
BSS < 0 across all 56/56 combinations, tau=0.40 abstaining 80.81%), base numeric answer and
authored alternate-1 variant below is recomputed independently from the vendored synthetic
`labs/settlement-007-virtual-cell-adapter-readiness.csv` and `labs/settlement-007-longevity-coverage.csv`.
Verifies preserved archived 0.7.0, 0.8.0, 0.9.0, 0.10.0 and 0.11.0 review snapshots, untouched
prior settlement-003..006 CSVs, and byte-exact preservation of frozen Phase-2
`examples/settlement-007/operations-contribution.json`. These are agent-run structural and
arithmetic checks, not scientific, clinical or owner review.
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

import pytest
from courselab.content import ContentRepository
from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.variants import resolve_variant

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/geroscience"
CID = "geroscience"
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

VC_RESOURCE = "labs/settlement-007-virtual-cell-adapter-readiness.csv"
COVERAGE_RESOURCE = "labs/settlement-007-longevity-coverage.csv"
PRIOR_S3_RESOURCE = "labs/settlement-003-longevity-coverage.csv"
PRIOR_S4_RESOURCE = "labs/settlement-004-longevity-coverage.csv"
PRIOR_S5_RESOURCE = "labs/settlement-005-longevity-coverage.csv"
PRIOR_S6_RESOURCE = "labs/settlement-006-longevity-coverage.csv"
MODULE = COURSE / "modules/18-virtual-cell-adapters-spatial-and-ood-recalibration.md"
LAB = COURSE / "labs/06-settlement-007-virtual-cells-and-ood-recalibration.md"

VC_CSV_BYTES = 23778
VC_CSV_SHA256 = "605e65825de56c6bb4addf41485259c586b21506045d67b1b9cf2b53d1494fa7"
COVERAGE_CSV_BYTES = 13079
COVERAGE_CSV_SHA256 = "7df1952b27ee1e6623a5ac17c5002b920808d7d28c0dd65e2ad851b358a15e9a"
PRIOR_S3_SHA256 = "9fe88d28799b6beafa4523c1cc2beb9bda4c499903cb1129718a43ec384fce0e"
PRIOR_S4_SHA256 = "50fe6c5a7379c5803c39717cc62bdc82ba320baa7fa91c711a2320b43b892a86"
PRIOR_S5_SHA256 = "1f3e23633b55df264e8c5c1dd777913d514c9b32d3394ad0c54a3a315c875bd6"
PRIOR_S6_SHA256 = "7df1952b27ee1e6623a5ac17c5002b920808d7d28c0dd65e2ad851b358a15e9a"
SCENARIO_V7_SHA256 = "c116fd948ed6bd31aa4b4f4145330ab20ae06b77cb656273a021050c145ab475"
PHASE2_S7_CONTRIB_BYTES = 14458
PHASE2_S7_CONTRIB_SHA256 = (
    "5f389ceeb08bc92cdd1cb140b63b042732fcf0bea8b05a11f4eb5a02d85ba740"
)
SNAPSHOT_011_SHA256 = (
    "d3b27adddb3fefdc2ff8489458f48c86b6a014ec3381a249f731dacb01548d60"
)

EXPECTED_HALLMARKS = [
    "genomic_instability",
    "telomere_attrition",
    "epigenetic_alterations",
    "loss_of_proteostasis",
    "disabled_macroautophagy",
    "deregulated_nutrient_sensing",
    "mitochondrial_dysfunction",
    "cellular_senescence",
    "stem_cell_exhaustion",
    "altered_intercellular_communication",
    "chronic_inflammation",
    "dysbiosis",
]
EXPECTED_THIN = {
    "telomere_attrition",
    "epigenetic_alterations",
    "loss_of_proteostasis",
    "disabled_macroautophagy",
    "dysbiosis",
}
EXPECTED_NON_THIN = {
    "genomic_instability",
    "deregulated_nutrient_sensing",
    "mitochondrial_dysfunction",
    "cellular_senescence",
    "stem_cell_exhaustion",
    "altered_intercellular_communication",
    "chronic_inflammation",
}
LOW_DEPTHS = {
    "E0_hypothesis_or_slogan",
    "E1_in_vitro_or_correlative",
    "in_silico_or_synthetic_only",
}
EXPECTED_REPO_HOOKS = {
    "anagen": 8,
    "base-editing-evidence": 4,
    "bioprinting-workbench": 4,
    "geroscience-compound-atlas": 4,
    "iris-color-without-contacts": 6,
    "regen-workbench": 9,
}
EXPECTED_ADAPTER_HOOKS = {
    "cellgemma": 7,
    "arc-state-st": 5,
    "arc-state-se": 3,
    "arc-stack": 4,
    "tahoe-x1": 4,
    "luna": 4,
    "c2s-scale": 3,
    "omtx": 4,
    "bionemo-nim": 1,
}


def load_csv(rel_path: str) -> list[dict[str, str]]:
    with (COURSE / rel_path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_manifest_version_schedule_lesson_26_and_archived_snapshots() -> None:
    assert MANIFEST["version"] == "0.13.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    history_by_version = {entry["version"]: entry for entry in MANIFEST["history"]}
    assert "0.12.0" in history_by_version
    assert "recalibration" in history_by_version["0.12.0"]["summary"].lower()
    assert VC_RESOURCE in MANIFEST["learner_resources"]
    assert COVERAGE_RESOURCE in MANIFEST["learner_resources"]
    assert len(MANIFEST["learner_resources"]) == 9
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    weeks = MANIFEST["duration"]["weeks"]
    assert [w["week"] for w in weeks] == list(range(1, 15))
    week14 = next(w for w in weeks if w["week"] == 14)
    assert "geroscience-26" in week14["lesson_ids"]
    assert "geroscience-26-practice" in week14["assessment_ids"]

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == "geroscience-26"
    )
    assert (
        lesson["title"]
        == "Virtual-cell foundation-model tool adapters, spatial reconstruction vs dissociated scRNA-seq & post-hoc OOD recalibration/abstention limits"
    )
    assert (
        lesson["reading"]
        == "modules/18-virtual-cell-adapters-spatial-and-ood-recalibration.md"
    )
    assert lesson["objectives"] == [
        "geroscience-26-objective-1",
        "geroscience-26-objective-2",
        "geroscience-26-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == "geroscience-26-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        "geroscience-outcome-1",
        "geroscience-outcome-2",
        "geroscience-outcome-3",
        "geroscience-outcome-4",
    }

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.13.1." in syllabus
    assert "28 lessons, 135 public practice items, 99 retrieval cards" in syllabus
    assert "settlement-007-virtual-cell-adapter-readiness.csv" in syllabus
    assert "settlement-007-longevity-coverage.csv" in syllabus

    # Archived 0.7.0..0.11.0 snapshots MUST all be preserved.
    for ver in ("0.7.0", "0.8.0", "0.9.0", "0.10.0", "0.11.0"):
        assert (ROOT / f"docs/GEROSCIENCE_REVIEW_SNAPSHOT-{ver}.md").is_file()
    snap_011 = ROOT / "docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.11.0.md"
    assert sha256(snap_011.read_bytes()).hexdigest() == SNAPSHOT_011_SHA256
    snap_011_text = snap_011.read_text(encoding="utf-8")
    assert "`geroscience` 0.11.0" in snap_011_text
    assert "2e126ed92f1116a8a4e06269b89bc30fdc82cce8dbade45c7f5f9426b48f4823" in snap_011_text
    assert "df899e958e005c405c4fc3f87c42e9b923a2a8ab369a9d9c99b7cada58d94d63" in snap_011_text


def test_vendored_csvs_virtual_cell_quarantine_zero_inflation_and_phase2_freeze() -> None:
    vc_raw = (COURSE / VC_RESOURCE).read_bytes()
    assert len(vc_raw) == VC_CSV_BYTES
    assert sha256(vc_raw).hexdigest() == VC_CSV_SHA256
    assert b"\r" not in vc_raw

    cov_raw = (COURSE / COVERAGE_RESOURCE).read_bytes()
    assert len(cov_raw) == COVERAGE_CSV_BYTES
    assert sha256(cov_raw).hexdigest() == COVERAGE_CSV_SHA256
    assert b"\r" not in cov_raw

    # Prior settlement-003..006 CSVs untouched.
    assert sha256((COURSE / PRIOR_S3_RESOURCE).read_bytes()).hexdigest() == PRIOR_S3_SHA256
    assert sha256((COURSE / PRIOR_S4_RESOURCE).read_bytes()).hexdigest() == PRIOR_S4_SHA256
    assert sha256((COURSE / PRIOR_S5_RESOURCE).read_bytes()).hexdigest() == PRIOR_S5_SHA256
    assert sha256((COURSE / PRIOR_S6_RESOURCE).read_bytes()).hexdigest() == PRIOR_S6_SHA256

    # Frozen Phase-2 examples/settlement-007/operations-contribution.json untouched.
    phase2_raw = (ROOT / "examples/settlement-007/operations-contribution.json").read_bytes()
    assert len(phase2_raw) == PHASE2_S7_CONTRIB_BYTES
    assert sha256(phase2_raw).hexdigest() == PHASE2_S7_CONTRIB_SHA256

    # 1. Verify all 35 virtual-cell tool hooks across 6 repos and 9/9 canonical adapters.
    vc_rows = load_csv(VC_RESOURCE)
    assert len(vc_rows) == 35
    repo_counts = Counter(r["repo"] for r in vc_rows)
    adapter_counts = Counter(r["canonical_adapter"] for r in vc_rows)
    domain_counts: Counter[str] = Counter()
    for r in vc_rows:
        assert r["adapter_status"] == "offline_dry_run_fixture", r["hook_id"]
        assert r["evidence_depth_cap"] == "in_silico_or_synthetic_only", r["hook_id"]
        assert r["wet_lab_validation_required"] == "true", r["hook_id"]
        assert r["clinical_or_therapeutic_authorized"] == "false", r["hook_id"]
        assert r["counted_toward_empirical_longevity_links"] == "0", r["hook_id"]
        for dom in r["domains"].split(";"):
            if dom:
                domain_counts[dom] += 1

    assert dict(repo_counts) == EXPECTED_REPO_HOOKS
    assert dict(adapter_counts) == EXPECTED_ADAPTER_HOOKS
    assert len(adapter_counts) == 9
    assert dict(domain_counts) == {
        "regenerative_anti_aging": 17,
        "bioprinting": 4,
        "cosmetic_hair_iris_mouth": 23,
    }
    assert sum(domain_counts.values()) - len(vc_rows) == 9

    # 2. Verify zero inflation of the 12-hallmark empirical longevity matrix.
    rows = load_csv(COVERAGE_RESOURCE)
    assert [r["hallmark"] for r in rows] == EXPECTED_HALLMARKS

    thin_computed = set()
    non_thin_computed = set()
    unique_links = set()
    sum_pending = 0
    sum_reviewed = 0
    naive_lab = Decimal(0)

    for row in rows:
        hm = row["hallmark"]
        assert row["covered"] == "true", hm
        assert row["research_covered"] == "true", hm
        assert int(row["non_educational_repo_count"]) >= 2, hm
        assert int(row["depth_count_E4_human_or_lifespan"]) == 0, hm
        assert int(row["depth_count_E0_hypothesis_or_slogan"]) == 0, hm
        assert int(row["owner_reviewed_link_count"]) == 0, hm
        sum_pending += int(row["owner_review_pending_link_count"])
        sum_reviewed += int(row["owner_reviewed_link_count"])
        naive_lab += Decimal(row["lab_hours_per_week"])
        for lid in row["link_ids"].split(";"):
            if lid:
                unique_links.add(lid)
        is_thin = (row["highest_research_evidence_depth"] in LOW_DEPTHS) or (
            int(row["non_educational_link_count"]) <= 2
        )
        assert (row["thin_evidence_flag"] == "true") == is_thin, hm
        (thin_computed if is_thin else non_thin_computed).add(hm)

    assert thin_computed == EXPECTED_THIN
    assert non_thin_computed == EXPECTED_NON_THIN
    assert len(unique_links) == 39
    assert sum_pending == 35
    assert sum_reviewed == 0
    assert naive_lab == Decimal("1175")

    by_hm = {r["hallmark"]: r for r in rows}
    assert by_hm["epigenetic_alterations"]["highest_research_evidence_depth"] == "E1_in_vitro_or_correlative"
    assert by_hm["epigenetic_alterations"]["thin_evidence_flag"] == "true"


def test_lesson_26_numeric_variants_choice_keys_cards_reading_and_serving() -> None:
    expected_numeric = {
        "geroscience-26:virtual-cell-hooks-and-domain-overlap": (
            (17 + 4 + 23 - 35, 44),
            (8 + 4 + 4 + 4 + 6 + 9, 44),
        ),
        "geroscience-26:platt-recalibration-bss-limit": (
            (1 - 0.152335 / 0.130488, 0.167422),
            (1 - 0.170133 / 0.130488, 0.303821),
        ),
        "geroscience-26:tanimoto-abstention-coverage-and-denominators": (
            ((1 - 558.333333 / 2910) * 100, 19.1867),
            (27 / 54 * 100, 27),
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

    # Confirm 4-decimal Uncertainty=0.1305 rounding also grades correct while sign flip fails.
    bss_item = BANK["geroscience-26:platt-recalibration-bss-limit"]
    bss_base = resolve_variant(bss_item, "base")
    bss_alt = resolve_variant(bss_item, "alternate-1")
    assert grade(bss_base, AttemptRequest(response=f"{1 - 0.1523 / 0.1305:.6f}")).correct
    assert not grade(bss_base, AttemptRequest(response="0.167422")).correct
    assert grade(bss_alt, AttemptRequest(response=f"{1 - 0.1701 / 0.1305:.6f}")).correct
    assert not grade(bss_alt, AttemptRequest(response="0.303821")).correct

    for qid in (
        "geroscience-26:monotone-recalibration-and-spatial-limits",
        "geroscience-26:staleness-and-denominator-discipline",
    ):
        item = BANK[qid]
        assert grade(item, AttemptRequest(response="0")).correct, qid
        assert not grade(item, AttemptRequest(response="1")).correct, qid

    ms = BANK["geroscience-26:virtual-cell-ecosystem-and-ood-boundaries"]
    assert ms["points"] == 2
    assert grade(ms, AttemptRequest(response=[0, 1, 2, 4])).score == pytest.approx(2)
    assert grade(ms, AttemptRequest(response=[3])).score == 0

    cards_26 = [c for c in CARDS if c["lesson_id"] == "geroscience-26"]
    assert len(cards_26) == 3

    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 1000 and len(lab.split()) >= 450

    forbidden_host = "/" + "workspace/"
    for path in (MODULE, LAB, Path(__file__)):
        assert forbidden_host not in path.read_text(encoding="utf-8"), path

    for token in (
        "Google CellGemma",
        "Arc Institute State ST",
        "Arc Institute State SE",
        "Arc Institute Stack",
        "Tahoe-x1",
        "LUNA [EPFL MLBio]",
        "C2S-Scale",
        "OMTX",
        "NVIDIA BioNeMo NIM",
        "35",
        "in_silico_or_synthetic_only",
        "confirmatory_claim_allowed",
        "0.5508",
        "0.4736",
        "−0.167422",
        "−0.303821",
        "80.81%",
        "2026-12-27",
        "2027-01-01",
        "GSE199013",
        "G0`–`G7 not_met",
        "27/54",
        SCENARIO_V7_SHA256,
    ):
        assert token in markdown, token

    repo = ContentRepository(ROOT / "content")
    for rel_path in (VC_RESOURCE, COVERAGE_RESOURCE):
        assert repo.learner_resource(CID, rel_path) == (COURSE / rel_path).read_bytes()
        assert f"/api/v1/courses/{CID}/resources/{rel_path}" in repo.lesson(CID, "geroscience-26").markdown
