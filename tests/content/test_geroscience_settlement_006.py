"""Geroscience 0.11.0 settlement-006 S3 adjudication, virtual-cell OOD calibration & falsification tests.

Every 14-repository hallmark evidence-depth count, owner_review_status tally (39 unique
links, 34 unique pending / 35 row-summed pending, 0 reviewed / 0 agent self-signs),
thin_evidence_flag classification (7/12 non-thin, 5/12 thin, epigenetic_alterations
locked at E1, 0/12 E4), non-disjoint weekly hour sum (1175 vs 256 unique = 919 overlap),
external holdout OOD Brier Skill Score (BSS < 0 vs internal scaffold AUROC 0.9735),
base numeric answer and authored alternate-1 variant below is recomputed independently
from the vendored synthetic `labs/settlement-006-longevity-coverage.csv`. Verifies
preserved archived 0.7.0, 0.8.0, 0.9.0 and 0.10.0 review snapshots, untouched prior
settlement-003/004/005 CSVs, and byte-exact preservation of frozen Phase-2
`examples/settlement-006/operations-contribution.json`. These are agent-run structural
and arithmetic checks, not scientific, clinical or owner review.
"""

from __future__ import annotations

import csv
import json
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

COVERAGE_RESOURCE = "labs/settlement-006-longevity-coverage.csv"
PRIOR_S3_RESOURCE = "labs/settlement-003-longevity-coverage.csv"
PRIOR_S4_RESOURCE = "labs/settlement-004-longevity-coverage.csv"
PRIOR_S5_RESOURCE = "labs/settlement-005-longevity-coverage.csv"
MODULE = COURSE / "modules/17-s3-adjudication-virtual-cells-and-thin-hallmark-falsification.md"
LAB = COURSE / "labs/05-settlement-006-longevity-coverage.md"

COVERAGE_CSV_BYTES = 13079
COVERAGE_CSV_SHA256 = (
    "7df1952b27ee1e6623a5ac17c5002b920808d7d28c0dd65e2ad851b358a15e9a"
)
PRIOR_S3_SHA256 = (
    "9fe88d28799b6beafa4523c1cc2beb9bda4c499903cb1129718a43ec384fce0e"
)
PRIOR_S4_SHA256 = (
    "50fe6c5a7379c5803c39717cc62bdc82ba320baa7fa91c711a2320b43b892a86"
)
PRIOR_S5_SHA256 = (
    "1f3e23633b55df264e8c5c1dd777913d514c9b32d3394ad0c54a3a315c875bd6"
)
SCENARIO_V6_SHA256 = (
    "ede4fbba0218b1fc2a05c4cf329e0730f952c81094161a45395d13ed16e92ff8"
)
PHASE2_S6_CONTRIB_BYTES = 13805
PHASE2_S6_CONTRIB_SHA256 = (
    "693ce394de8746cabfbd19a4f27fcecad0f8945216817853832ec8b391498a6d"
)
SNAPSHOT_010_SHA256 = (
    "9ff66486d779f564530333ed73a327bb2eb02442a3491ce31ec0887bd27981d5"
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
ALLOWED_EVIDENCE_LEVELS = {
    "literature_evidence_only",
    "in_silico_model",
    "synthetic_fixture",
}


def load_coverage_rows() -> list[dict[str, str]]:
    with (COURSE / COVERAGE_RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_manifest_version_schedule_lesson_25_and_archived_snapshots() -> None:
    assert MANIFEST["version"] == "0.13.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    history_by_version = {entry["version"]: entry for entry in MANIFEST["history"]}
    assert "0.11.0" in history_by_version
    assert "adjudication" in history_by_version["0.11.0"]["summary"].lower()
    assert COVERAGE_RESOURCE in MANIFEST["learner_resources"]
    assert len(MANIFEST["learner_resources"]) == 9
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    weeks = MANIFEST["duration"]["weeks"]
    assert [w["week"] for w in weeks] == list(range(1, 15))
    week14 = next(w for w in weeks if w["week"] == 14)
    assert "geroscience-25" in week14["lesson_ids"]
    assert "geroscience-25-practice" in week14["assessment_ids"]

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == "geroscience-25"
    )
    assert (
        lesson["title"]
        == "Human S3 full-text adjudication governance, virtual-cell hypothesis generation vs wet-lab validation & thin-hallmark falsification criteria"
    )
    assert (
        lesson["reading"]
        == "modules/17-s3-adjudication-virtual-cells-and-thin-hallmark-falsification.md"
    )
    assert lesson["objectives"] == [
        "geroscience-25-objective-1",
        "geroscience-25-objective-2",
        "geroscience-25-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == "geroscience-25-practice"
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
    assert "settlement-006-longevity-coverage.csv" in syllabus

    # Archived 0.7.0, 0.8.0, 0.9.0 and 0.10.0 snapshots MUST all be preserved.
    for ver in ("0.7.0", "0.8.0", "0.9.0", "0.10.0"):
        assert (ROOT / f"docs/GEROSCIENCE_REVIEW_SNAPSHOT-{ver}.md").is_file()
    snap_010 = ROOT / "docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.10.0.md"
    assert sha256(snap_010.read_bytes()).hexdigest() == SNAPSHOT_010_SHA256
    snap_010_text = snap_010.read_text(encoding="utf-8")
    assert "`geroscience` 0.10.0" in snap_010_text
    assert "62c80674a6067fafd8da368aafdb6f1ca5cbf68f0371c2253330bb845043bf2b" in snap_010_text
    assert "54a5b3e2c06c92dda8894dd56ce6d2ca0691978f0a17a9da7714aa9d602e5906" in snap_010_text


def test_vendored_coverage_csv_s3_governance_invariants_and_frozen_phase2_untouched() -> None:
    raw = (COURSE / COVERAGE_RESOURCE).read_bytes()
    assert len(raw) == COVERAGE_CSV_BYTES
    assert sha256(raw).hexdigest() == COVERAGE_CSV_SHA256
    assert b"\r" not in raw

    # Prior settlement-003/004/005 CSVs untouched.
    assert sha256((COURSE / PRIOR_S3_RESOURCE).read_bytes()).hexdigest() == PRIOR_S3_SHA256
    assert sha256((COURSE / PRIOR_S4_RESOURCE).read_bytes()).hexdigest() == PRIOR_S4_SHA256
    assert sha256((COURSE / PRIOR_S5_RESOURCE).read_bytes()).hexdigest() == PRIOR_S5_SHA256

    # Frozen Phase-2 examples/settlement-006/operations-contribution.json untouched.
    phase2_raw = (ROOT / "examples/settlement-006/operations-contribution.json").read_bytes()
    assert len(phase2_raw) == PHASE2_S6_CONTRIB_BYTES
    assert sha256(phase2_raw).hexdigest() == PHASE2_S6_CONTRIB_SHA256

    rows = load_coverage_rows()
    assert [r["hallmark"] for r in rows] == EXPECTED_HALLMARKS

    thin_computed = set()
    non_thin_computed = set()
    unique_links = set()
    naive_lab = Decimal(0)
    naive_auto = Decimal(0)
    naive_crew = Decimal(0)
    sum_pending = 0
    sum_reviewed = 0

    for row in rows:
        hm = row["hallmark"]
        assert row["covered"] == "true", hm
        assert row["research_covered"] == "true", hm
        assert int(row["non_educational_repo_count"]) >= 2, hm

        non_ed_links = int(row["non_educational_link_count"])
        e4 = int(row["depth_count_E4_human_or_lifespan"])
        e3 = int(row["depth_count_E3_in_vivo_model"])
        e2 = int(row["depth_count_E2_target_engagement"])
        e1 = int(row["depth_count_E1_in_vitro_or_correlative"])
        e0 = int(row["depth_count_E0_hypothesis_or_slogan"])
        insilico = int(row["depth_count_in_silico_or_synthetic_only"])
        curr = int(row["depth_count_curriculum_only"])
        assert e4 == 0, hm
        assert e0 == 0, hm
        assert curr == 1, hm
        assert e4 + e3 + e2 + e1 + e0 + insilico == non_ed_links, hm
        assert non_ed_links + curr == int(row["link_count"]), hm

        pend = int(row["owner_review_pending_link_count"])
        rev = int(row["owner_reviewed_link_count"])
        na = int(row["owner_review_not_applicable_link_count"])
        assert rev == 0, hm
        assert pend + rev + na == int(row["link_count"]), hm
        sum_pending += pend
        sum_reviewed += rev

        for lid in row["link_ids"].split(";"):
            if lid:
                unique_links.add(lid)

        high_res = row["highest_research_evidence_depth"]
        is_thin = (high_res in LOW_DEPTHS) or (non_ed_links <= 2)
        assert (row["thin_evidence_flag"] == "true") == is_thin, hm
        if is_thin:
            thin_computed.add(hm)
        else:
            non_thin_computed.add(hm)

        lab_h = Decimal(row["lab_hours_per_week"])
        auto_h = Decimal(row["automated_hours_per_week"])
        crew_h = Decimal(row["crew_hours_per_week"])
        unalloc_h = Decimal(row["unallocated_hours_per_week"])
        assert unalloc_h == Decimal(0), hm
        assert lab_h == auto_h + crew_h + unalloc_h, hm
        naive_lab += lab_h
        naive_auto += auto_h
        naive_crew += crew_h

        levels = {x for x in row["evidence_levels"].split(";") if x}
        assert levels <= ALLOWED_EVIDENCE_LEVELS, (hm, levels)

    assert thin_computed == EXPECTED_THIN
    assert non_thin_computed == EXPECTED_NON_THIN
    assert len(unique_links) == 39
    assert sum_pending == 35
    assert sum_reviewed == 0
    assert naive_lab == Decimal("1175")
    assert naive_auto == Decimal("560")
    assert naive_crew == Decimal("615")

    by_hm = {r["hallmark"]: r for r in rows}
    assert by_hm["epigenetic_alterations"]["highest_research_evidence_depth"] == "E1_in_vitro_or_correlative"
    assert int(by_hm["epigenetic_alterations"]["non_educational_link_count"]) == 3
    assert by_hm["epigenetic_alterations"]["thin_evidence_flag"] == "true"
    mito_links = set(by_hm["mitochondrial_dysfunction"]["link_ids"].split(";"))
    assert "bioprinting-workbench:oxygen-diffusion-cross-geometry-boundary" in mito_links
    assert "bioprinting-workbench:nad-precursor-translation-limits" in mito_links
    assert "bioprinting-workbench:oxygen-diffusion-and-nad-boundary" not in mito_links
    assert int(by_hm["mitochondrial_dysfunction"]["depth_count_E1_in_vitro_or_correlative"]) == 1
    assert int(by_hm["mitochondrial_dysfunction"]["depth_count_in_silico_or_synthetic_only"]) == 1
    assert int(by_hm["mitochondrial_dysfunction"]["non_educational_link_count"]) == 5
    assert int(by_hm["mitochondrial_dysfunction"]["owner_review_pending_link_count"]) == 4


def test_lesson_25_numeric_variants_choice_keys_cards_reading_and_serving() -> None:
    expected_numeric = {
        "geroscience-25:pending-link-reconciliation": (
            (39 - 5, 39),
            (35, 34),
        ),
        "geroscience-25:ood-brier-skill-score-collapse": (
            (1 - 0.16427 / 0.130488, -0.250381),
            (1 - 0.178717 / 0.130488, -0.359970),
        ),
        "geroscience-25:thin-hallmarks-and-non-disjoint-hours": (
            (5, 7),
            (1175 - 256, 1175),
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
    bss_item = BANK["geroscience-25:ood-brier-skill-score-collapse"]
    bss_base = resolve_variant(bss_item, "base")
    bss_alt = resolve_variant(bss_item, "alternate-1")
    assert grade(bss_base, AttemptRequest(response=f"{1 - 0.1643 / 0.1305:.6f}")).correct
    assert not grade(bss_base, AttemptRequest(response="0.258885")).correct
    assert grade(bss_alt, AttemptRequest(response=f"{1 - 0.1787 / 0.1305:.6f}")).correct
    assert not grade(bss_alt, AttemptRequest(response="0.369603")).correct

    for qid in (
        "geroscience-25:virtual-cell-grade-and-calibration-limit",
        "geroscience-25:thin-hallmark-falsification-and-epigenetic-cap",
    ):
        item = BANK[qid]
        assert grade(item, AttemptRequest(response="0")).correct, qid
        assert not grade(item, AttemptRequest(response="1")).correct, qid

    ms = BANK["geroscience-25:s3-adjudication-governance-and-boundaries"]
    assert ms["points"] == 2
    assert grade(ms, AttemptRequest(response=[0, 1, 2, 4])).score == pytest.approx(2)
    assert grade(ms, AttemptRequest(response=[3])).score == 0

    cards_25 = [c for c in CARDS if c["lesson_id"] == "geroscience-25"]
    assert len(cards_25) == 3

    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 1000 and len(lab.split()) >= 450

    forbidden_host = "/" + "workspace/"
    for path in (MODULE, LAB, Path(__file__)):
        assert forbidden_host not in path.read_text(encoding="utf-8"), path

    for token in (
        "CellGemma",
        "Arc State",
        "Arc Stack",
        "Tahoe-x1",
        "LUNA",
        "C2S-Scale",
        "in_silico_or_synthetic_only",
        "0.9735",
        "0.1643",
        "0.1787",
        "0.130488",
        "−0.2589",
        "−0.3696",
        "bioprinting-workbench:oxygen-diffusion-cross-geometry-boundary",
        "bioprinting-workbench:nad-precursor-translation-limits",
        "authorizing=false",
        "human_adjudication_required=true",
        "agent_self_sign_forbidden=true",
        "epigenetic_alterations",
        SCENARIO_V6_SHA256,
    ):
        assert token in markdown, token
    assert "−0.250381" not in markdown
    assert "−0.359970" not in markdown

    repo = ContentRepository(ROOT / "content")
    assert repo.learner_resource(CID, COVERAGE_RESOURCE) == (COURSE / COVERAGE_RESOURCE).read_bytes()
    assert f"/api/v1/courses/{CID}/resources/{COVERAGE_RESOURCE}" in repo.lesson(CID, "geroscience-25").markdown
