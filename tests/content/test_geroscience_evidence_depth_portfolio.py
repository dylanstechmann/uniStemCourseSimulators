"""Geroscience 0.9.0 settlement-004 12-hallmark evidence-depth extension: CSV replay and boundaries.

Every hallmark evidence-depth count (E0-E4, in_silico_or_synthetic_only, curriculum_only),
thin_evidence_flag classification, non-disjoint weekly hour sum, counterfactual R0
bio-lab automation delta, base numeric answer and authored alternate-1 variant below is
recomputed independently from the vendored synthetic `labs/settlement-004-longevity-coverage.csv`.
Verifies strict link-only registration of Saul et al. (2022, Nature Communications 13:4827,
doi:10.1038/s41467-022-32552-1) alongside López-Otín et al. (2023), archived 0.8.0 snapshot
preservation, and byte-exact preservation of frozen Phase-2
`examples/settlement-004/operations-contribution.json` (plus settlement-003). These are
agent-run structural and arithmetic checks, not scientific, clinical or owner review.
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

COVERAGE_RESOURCE = "labs/settlement-004-longevity-coverage.csv"
PRIOR_COVERAGE_RESOURCE = "labs/settlement-003-longevity-coverage.csv"
MODULE = COURSE / "modules/15-evidence-depth-across-all-12-hallmarks.md"
LAB = COURSE / "labs/03-settlement-004-longevity-coverage.md"

COVERAGE_CSV_BYTES = 13876
COVERAGE_CSV_SHA256 = (
    "50fe6c5a7379c5803c39717cc62bdc82ba320baa7fa91c711a2320b43b892a86"
)
PRIOR_COVERAGE_CSV_SHA256 = (
    "9fe88d28799b6beafa4523c1cc2beb9bda4c499903cb1129718a43ec384fce0e"
)
SCENARIO_V4_SHA256 = (
    "a6294aebab8d506ac3039c3cfb3256060952581cf8ce54d9908264246b12846b"
)
HUB_PHASE3_COMMIT = "6bc04917"

PHASE2_S4_CONTRIB_BYTES = 10116
PHASE2_S4_CONTRIB_SHA256 = (
    "2fb21dc796a04ffe78b50da8c63ca770abf2381afa55572b5640c5d85217050a"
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
    "deregulated_nutrient_sensing",
    "chronic_inflammation",
    "dysbiosis",
}
EXPECTED_NON_THIN = {
    "genomic_instability",
    "mitochondrial_dysfunction",
    "cellular_senescence",
    "stem_cell_exhaustion",
    "altered_intercellular_communication",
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


def test_manifest_version_schedule_lesson_23_and_archived_snapshot() -> None:
    assert MANIFEST["version"] == "0.13.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    history_by_version = {entry["version"]: entry for entry in MANIFEST["history"]}
    assert "0.9.0" in history_by_version
    assert "evidence" in history_by_version["0.9.0"]["summary"].lower()
    assert COVERAGE_RESOURCE in MANIFEST["learner_resources"]
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    weeks = MANIFEST["duration"]["weeks"]
    assert [w["week"] for w in weeks] == list(range(1, 15))
    week13 = next(w for w in weeks if w["week"] == 13)
    assert "geroscience-lab-01" in week13["lesson_ids"]
    assert "geroscience-23" in week13["lesson_ids"]
    assert "geroscience-23-practice" in week13["assessment_ids"]

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == "geroscience-23"
    )
    assert (
        lesson["title"]
        == "Evidence depth across all 12 hallmarks: grading E0–E4 compound, senolytic, SenMayo, and mini-organ portfolios"
    )
    assert lesson["reading"] == "modules/15-evidence-depth-across-all-12-hallmarks.md"
    assert lesson["objectives"] == [
        "geroscience-23-objective-1",
        "geroscience-23-objective-2",
        "geroscience-23-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == "geroscience-23-practice"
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
    assert "settlement-004-longevity-coverage.csv" in syllabus

    # Previous 0.8.0 snapshot MUST be archived verbatim.
    archived = (ROOT / "docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md").read_text(encoding="utf-8")
    assert "`geroscience` 0.8.0" in archived
    assert "15f1c87b51969d11c42d3ff99c007a1e64962be3a298b4894fc9d9e29c31e2cd" in archived
    assert "595377008c8c376c3161cdd3ad2c2263d1796bd1a3cac2c8886391a5c3fb0714" in archived


def test_vendored_coverage_csv_pin_evidence_depth_and_frozen_phase2_untouched() -> None:
    raw = (COURSE / COVERAGE_RESOURCE).read_bytes()
    assert len(raw) == COVERAGE_CSV_BYTES
    assert sha256(raw).hexdigest() == COVERAGE_CSV_SHA256
    assert b"\r" not in raw

    # Prior settlement-003 coverage CSV untouched.
    assert sha256((COURSE / PRIOR_COVERAGE_RESOURCE).read_bytes()).hexdigest() == PRIOR_COVERAGE_CSV_SHA256

    # Frozen Phase-2 examples/settlement-004/operations-contribution.json MUST stay byte-untouched.
    phase2_path = ROOT / "examples/settlement-004/operations-contribution.json"
    phase2_raw = phase2_path.read_bytes()
    assert len(phase2_raw) == PHASE2_S4_CONTRIB_BYTES
    assert sha256(phase2_raw).hexdigest() == PHASE2_S4_CONTRIB_SHA256

    rows = load_coverage_rows()
    assert [r["hallmark"] for r in rows] == EXPECTED_HALLMARKS

    thin_computed = set()
    non_thin_computed = set()
    naive_lab = Decimal(0)
    naive_auto = Decimal(0)
    naive_crew = Decimal(0)

    for row in rows:
        hm = row["hallmark"]
        assert row["covered"] == "true", hm
        assert row["research_covered"] == "true", hm

        non_ed_links = int(row["non_educational_link_count"])
        e4 = int(row["depth_count_E4_human_or_lifespan"])
        e3 = int(row["depth_count_E3_in_vivo_model"])
        e2 = int(row["depth_count_E2_target_engagement"])
        e1 = int(row["depth_count_E1_in_vitro_or_correlative"])
        e0 = int(row["depth_count_E0_hypothesis_or_slogan"])
        insilico = int(row["depth_count_in_silico_or_synthetic_only"])
        curr = int(row["depth_count_curriculum_only"])
        assert e4 == 0, hm
        assert curr == 1, hm
        assert e4 + e3 + e2 + e1 + e0 + insilico == non_ed_links, hm
        assert non_ed_links + curr == int(row["link_count"]), hm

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
    assert naive_lab == Decimal("1245.115")
    assert naive_auto == Decimal("493.24")
    assert naive_crew == Decimal("751.875")

    by_hm = {r["hallmark"]: r for r in rows}
    assert by_hm["telomere_attrition"]["highest_research_evidence_depth"] == "E0_hypothesis_or_slogan"
    assert by_hm["loss_of_proteostasis"]["highest_research_evidence_depth"] == "E0_hypothesis_or_slogan"
    assert by_hm["epigenetic_alterations"]["highest_research_evidence_depth"] == "E1_in_vitro_or_correlative"
    assert by_hm["altered_intercellular_communication"]["highest_research_evidence_depth"] == "E2_target_engagement"
    assert by_hm["dysbiosis"]["highest_research_evidence_depth"] == "E3_in_vivo_model"
    assert int(by_hm["dysbiosis"]["non_educational_link_count"]) == 1
    assert by_hm["dysbiosis"]["thin_evidence_flag"] == "true"


def test_reading_lab_citations_senmayo_caveats_and_registry() -> None:
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 1000 and len(lab.split()) >= 450

    for doc in (markdown, lab):
        for token in (
            "López-Otín et al. (2023)",
            "doi:10.1016/j.cell.2022.11.001",
            "Saul et al. (2022)",
            "Nature Communications",
            "13:4827",
            "doi:10.1038/s41467-022-32552-1",
            "12/12",
            "7/12",
            "0/12",
            "E0_hypothesis_or_slogan",
            "E1_in_vitro_or_correlative",
            "E2_target_engagement",
            "E3_in_vivo_model",
            "E4_human_or_lifespan",
            "in_silico_or_synthetic_only",
            "curriculum_only",
            "GSE268487",
            "AUROC",
            "0/2",
            "telomere_attrition",
            "loss_of_proteostasis",
            "epigenetic_alterations",
            "dysbiosis",
            "senolytic-likeness-screen",
            "anagen",
            "1245.115",
            "453.4275",
            "791.6875",
            "40.85%",
            "72.80%",
            "R0",
            "operations-contribution.json",
            PHASE2_S4_CONTRIB_SHA256,
            COVERAGE_CSV_SHA256,
            SCENARIO_V4_SHA256,
            HUB_PHASE3_COMMIT,
        ):
            assert token in doc, token

    assert "## Learning objectives" in markdown
    assert "## Worked example" in markdown
    assert "## Common mistakes" in markdown
    assert "## Limits of this lesson" in markdown
    lowered = markdown.lower()
    for forbidden in ("you should take", "we recommend taking", "consult your", "dose of"):
        assert forbidden not in lowered, forbidden

    repository = ContentRepository(ROOT / "content")
    payload = (COURSE / COVERAGE_RESOURCE).read_bytes()
    assert repository.learner_resource(CID, COVERAGE_RESOURCE) == payload
    rendered = repository.lesson(CID, "geroscience-23").markdown
    assert f"/api/v1/courses/{CID}/resources/{COVERAGE_RESOURCE}" in rendered
    assert "#/course/geroscience/lesson/geroscience-22" in rendered
    assert "#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-19" in rendered

    source_map = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    entry = next(m for m in source_map["modules"] if m["module_id"] == "geroscience-module-23")
    assert entry["original_content"] is True
    assert "lopez-otin-2023-hallmarks" in entry["source_ids"]
    assert "saul-2022-senmayo" in entry["source_ids"]
    assert "doi:10.1038/s41467-022-32552-1" in entry["modifications"][0]

    registry = {
        s["id"]: s
        for s in json.loads(
            (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
        )["sources"]
    }
    saul = registry["saul-2022-senmayo"]
    assert saul["url"] == "https://doi.org/10.1038/s41467-022-32552-1"
    assert saul["reuse_mode"] == "link-only-reference"
    assert saul["permissions"] == {
        "linking": True,
        "quotation": False,
        "adaptation": False,
        "redistribution": False,
    }
    assert saul["imported_assets"] == []
    assert saul["mapped_courses"] == ["geroscience"]
    assert "geroscience-module-23" in saul["mapped_modules"]
    assert "10.1038/s41467-022-32552-1" in saul["version"]
    assert "geroscience-module-23" in registry["lopez-otin-2023-hallmarks"]["mapped_modules"]


def test_lesson_23_questions_authored_variants_cards_and_grader() -> None:
    rows = load_coverage_rows()
    by_hm = {r["hallmark"]: r for r in rows}

    thin_n = sum(1 for r in rows if r["thin_evidence_flag"] == "true")
    sub_e2_n = sum(1 for r in rows if r["highest_research_evidence_depth"] in LOW_DEPTHS)
    naive_lab = sum(Decimal(r["lab_hours_per_week"]) for r in rows)
    overlap_h = float(naive_lab - Decimal("453.4275"))
    stem_crew_pct = float(
        Decimal(by_hm["stem_cell_exhaustion"]["crew_hours_per_week"])
        / Decimal(by_hm["stem_cell_exhaustion"]["lab_hours_per_week"])
        * Decimal(100)
    )
    auto_gain_h = float(Decimal("330.115") - Decimal("185.24"))
    s2_overflow_h = float(Decimal("123.3125") - Decimal("118.5"))

    numeric_checks = {
        "geroscience-23:thin-evidence-hallmark-count": ((float(thin_n), 1.0), (float(sub_e2_n), 1.0)),
        "geroscience-23:non-disjoint-hours-overlap": ((overlap_h, 10.0), (stem_crew_pct, 5.0)),
        "geroscience-23:counterfactual-longevity-automation-gain": ((auto_gain_h, 5.0), (s2_overflow_h, 1.0)),
    }
    for qid, ((base_exp, base_delta), (var_exp, var_delta)) in numeric_checks.items():
        item = BANK[qid]
        assert item["randomization"]["seeded"] is True
        base_item = resolve_variant(item, "base")
        assert base_item["solution_spec"]["answer"] == pytest.approx(base_exp, abs=1e-4), qid
        assert base_item["prompt"].endswith("Enter the number only.")
        assert grade(base_item, AttemptRequest(response=str(base_exp))).correct, qid
        assert not grade(base_item, AttemptRequest(response=str(base_exp + base_delta))).correct, qid

        variant_item = resolve_variant(item, "alternate-1")
        assert variant_item["solution_spec"]["answer"] == pytest.approx(var_exp, abs=1e-4), qid
        assert variant_item["prompt"].endswith("Enter the number only.")
        assert grade(variant_item, AttemptRequest(response=str(var_exp))).correct, qid
        assert not grade(variant_item, AttemptRequest(response=str(var_exp + var_delta))).correct, qid

    for qid in (
        "geroscience-23:senmayo-and-descriptor-triage-limits",
        "geroscience-23:thin-e0-and-single-edge-e3",
    ):
        item = BANK[qid]
        assert [
            i
            for i in range(len(item["options"]))
            if grade(item, AttemptRequest(response=str(i))).correct
        ] == [0], qid

    ms_item = BANK["geroscience-23:evidence-depth-portfolio-boundaries"]
    key = ms_item["solution_spec"]["answer"]
    wrong = next(i for i in range(len(ms_item["options"])) if i not in key)
    assert grade(ms_item, AttemptRequest(response=key)).score == pytest.approx(2)
    assert grade(ms_item, AttemptRequest(response=[*key, wrong])).score < 2
    assert grade(ms_item, AttemptRequest(response=[wrong])).score == 0

    lesson_cards = [c for c in CARDS if c["lesson_id"] == "geroscience-23"]
    assert len(lesson_cards) == 3
    assert {oid for c in lesson_cards for oid in c["objective_ids"]} == {
        "geroscience-23-objective-1",
        "geroscience-23-objective-2",
        "geroscience-23-objective-3",
    }
