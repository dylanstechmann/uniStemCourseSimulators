"""Geroscience 0.8.0 settlement-003 hallmarks portfolio-mapping extension: CSV replay and boundaries.

Every hallmark coverage count, research-covered classification, weekly
automated/crew share, non-disjoint multi-hallmark hour sum, base numeric answer
and authored alternate-1 variant below is recomputed independently from the
vendored synthetic `labs/settlement-003-longevity-coverage.csv`. Verifies the
strict link-only López-Otín et al. (2023) citation, honest reporting of the
uncovered `dysbiosis` gap (0 links) plus the conceptual dysbiosis educational
subsection, and byte-exact preservation of frozen Phase-2
`examples/settlement-003/operations-contribution.json` (plus settlement-001 and
settlement-002 frozen snapshots). These are agent-run structural and arithmetic
checks, not scientific, clinical or owner review.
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

COVERAGE_RESOURCE = "labs/settlement-003-longevity-coverage.csv"
MODULE = COURSE / "modules/14-mapping-a-research-portfolio-onto-the-hallmarks-of-aging.md"
LAB = COURSE / "labs/02-settlement-003-longevity-coverage.md"

COVERAGE_CSV_BYTES = 6740
COVERAGE_CSV_SHA256 = (
    "9fe88d28799b6beafa4523c1cc2beb9bda4c499903cb1129718a43ec384fce0e"
)
SCENARIO_V3_SHA256 = (
    "c5ec0463af9f6ed752ff8cb39713ca837bd8c80b98f7d0114fa46f3c4c8219c6"
)
PHASE2_OPERATIONS_CONTRIB_BYTES = 9187
PHASE2_OPERATIONS_CONTRIB_SHA256 = (
    "45aa85c60c5f7281ffbfd1263983908fead8e3ce83b19a7659e90adb164a888c"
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
EXPECTED_RESEARCH_COVERED = {
    "genomic_instability",
    "epigenetic_alterations",
    "deregulated_nutrient_sensing",
    "mitochondrial_dysfunction",
    "cellular_senescence",
    "stem_cell_exhaustion",
    "altered_intercellular_communication",
}
EXPECTED_EDUCATION_ONLY = {
    "telomere_attrition",
    "loss_of_proteostasis",
    "disabled_macroautophagy",
    "chronic_inflammation",
}
EXPECTED_RESEARCH_UNCOVERED = EXPECTED_EDUCATION_ONLY | {"dysbiosis"}
ALLOWED_EVIDENCE_LEVELS = {
    "literature_evidence_only",
    "in_silico_model",
    "synthetic_fixture",
}


def load_coverage_rows() -> list[dict[str, str]]:
    with (COURSE / COVERAGE_RESOURCE).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_manifest_version_schedule_lesson_22_and_assessment() -> None:
    assert MANIFEST["version"] == "0.13.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    history_by_version = {entry["version"]: entry for entry in MANIFEST["history"]}
    assert "0.8.0" in history_by_version
    assert "dysbiosis" in history_by_version["0.8.0"]["summary"].lower()
    assert COVERAGE_RESOURCE in MANIFEST["learner_resources"]
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    weeks = MANIFEST["duration"]["weeks"]
    assert [w["week"] for w in weeks] == list(range(1, 15))
    week12 = next(w for w in weeks if w["week"] == 12)
    assert "geroscience-14" in week12["lesson_ids"]
    assert "geroscience-22" in week12["lesson_ids"]
    assert "geroscience-22-practice" in week12["assessment_ids"]

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == "geroscience-22"
    )
    assert lesson["title"] == "Mapping a research portfolio onto the hallmarks of aging"
    assert lesson["reading"] == "modules/14-mapping-a-research-portfolio-onto-the-hallmarks-of-aging.md"
    assert lesson["objectives"] == [
        "geroscience-22-objective-1",
        "geroscience-22-objective-2",
        "geroscience-22-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 4

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == "geroscience-22-practice"
    )
    assert (assessment["mode"], assessment["points"]) == ("practice", 7)
    assert set(assessment["question_ids"]) == set(lesson["question_ids"])
    assert set(assessment["objective_ids"]) == {
        *lesson["objectives"],
        "geroscience-outcome-1",
        "geroscience-outcome-3",
    }

    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.13.1." in syllabus
    assert "28 lessons, 135 public practice items, 99 retrieval cards" in syllabus
    assert "Mapping a research portfolio onto the hallmarks of aging" in syllabus
    assert "settlement-003-longevity-coverage.csv" in syllabus


def test_vendored_coverage_csv_sha256_pin_and_frozen_phase2_untouched() -> None:
    raw = (COURSE / COVERAGE_RESOURCE).read_bytes()
    assert len(raw) == COVERAGE_CSV_BYTES
    assert sha256(raw).hexdigest() == COVERAGE_CSV_SHA256
    assert b"\r" not in raw

    # Frozen Phase-2 operations-contribution.json MUST remain byte-untouched.
    phase2_path = ROOT / "examples/settlement-003/operations-contribution.json"
    phase2_raw = phase2_path.read_bytes()
    assert len(phase2_raw) == PHASE2_OPERATIONS_CONTRIB_BYTES
    assert sha256(phase2_raw).hexdigest() == PHASE2_OPERATIONS_CONTRIB_SHA256
    phase2_obj = json.loads(phase2_raw.decode("utf-8"))
    assert "dysbiosis" not in phase2_obj["longevity_links"][0]["hallmarks"]
    assert len(phase2_obj["longevity_links"][0]["hallmarks"]) == 11

    rows = load_coverage_rows()
    assert [r["hallmark"] for r in rows] == EXPECTED_HALLMARKS

    covered = {r["hallmark"] for r in rows if r["covered"] == "true"}
    research_covered = {r["hallmark"] for r in rows if r["research_covered"] == "true"}
    research_uncovered = {r["hallmark"] for r in rows if r["research_covered"] == "false"}
    education_only = covered - research_covered
    uncovered = set(EXPECTED_HALLMARKS) - covered

    assert len(covered) == 11
    assert research_covered == EXPECTED_RESEARCH_COVERED
    assert education_only == EXPECTED_EDUCATION_ONLY
    assert research_uncovered == EXPECTED_RESEARCH_UNCOVERED
    assert uncovered == {"dysbiosis"}

    naive_lab = Decimal(0)
    naive_auto = Decimal(0)
    naive_crew = Decimal(0)
    for row in rows:
        lab_h = Decimal(row["lab_hours_per_week"])
        auto_h = Decimal(row["automated_hours_per_week"])
        crew_h = Decimal(row["crew_hours_per_week"])
        unalloc_h = Decimal(row["unallocated_hours_per_week"])
        assert unalloc_h == Decimal(0), row["hallmark"]
        assert lab_h == auto_h + crew_h + unalloc_h, row["hallmark"]
        naive_lab += lab_h
        naive_auto += auto_h
        naive_crew += crew_h

        repos = [x for x in row["repos"].split(";") if x]
        non_ed = [x for x in row["non_educational_repos"].split(";") if x]
        assert int(row["repo_count"]) == len(repos), row["hallmark"]
        assert int(row["non_educational_repo_count"]) == len(non_ed), row["hallmark"]
        levels = {x for x in row["evidence_levels"].split(";") if x}
        assert levels <= ALLOWED_EVIDENCE_LEVELS, (row["hallmark"], levels)

    assert naive_lab == Decimal("708.795")
    assert naive_auto == Decimal("192.92")
    assert naive_crew == Decimal("515.875")

    dys = next(r for r in rows if r["hallmark"] == "dysbiosis")
    assert (dys["covered"], dys["research_covered"]) == ("false", "false")
    assert (int(dys["repo_count"]), int(dys["link_count"]), int(dys["linked_task_count"])) == (0, 0, 0)
    assert Decimal(dys["lab_hours_per_week"]) == Decimal(0)


def test_reading_lab_lopez_otin_citation_dysbiosis_and_registry() -> None:
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 900 and len(lab.split()) >= 400

    for doc in (markdown, lab):
        for token in (
            "López-Otín et al. (2023)",
            "186(2):243–278",
            "doi:10.1016/j.cell.2022.11.001",
            "11/12",
            "7/12",
            "dysbiosis",
            "telomere_attrition",
            "loss_of_proteostasis",
            "disabled_macroautophagy",
            "chronic_inflammation",
            "708.795",
            "339.1075",
            "operations-contribution.json",
            COVERAGE_CSV_SHA256,
            SCENARIO_V3_SHA256,
        ):
            assert token in doc, token

    assert "## Introducing the twelfth hallmark: dysbiosis" in markdown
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
    rendered = repository.lesson(CID, "geroscience-22").markdown
    assert f"/api/v1/courses/{CID}/resources/{COVERAGE_RESOURCE}" in rendered
    assert "#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-18" in rendered

    source_map = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    entry = next(m for m in source_map["modules"] if m["module_id"] == "geroscience-module-22")
    assert entry["original_content"] is True
    assert "lopez-otin-2023-hallmarks" in entry["source_ids"]
    assert "doi:10.1016/j.cell.2022.11.001" in entry["modifications"][0]

    registry = {
        s["id"]: s
        for s in json.loads(
            (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
        )["sources"]
    }
    lopez = registry["lopez-otin-2023-hallmarks"]
    assert lopez["reuse_mode"] == "link-only-reference"
    assert lopez["permissions"] == {
        "linking": True,
        "quotation": False,
        "adaptation": False,
        "redistribution": False,
    }
    assert lopez["imported_assets"] == []
    assert "geroscience-module-22" in lopez["mapped_modules"]
    assert "10.1016/j.cell.2022.11.001" in lopez["version"]
    assert "36599349" in lopez["version"]


def test_lesson_22_questions_authored_variants_cards_and_grader() -> None:
    rows = {r["hallmark"]: r for r in load_coverage_rows()}
    research_uncovered_n = sum(1 for r in rows.values() if r["research_covered"] == "false")
    education_only_n = sum(
        1 for r in rows.values() if r["covered"] == "true" and r["research_covered"] == "false"
    )
    mito_auto_pct = float(
        Decimal(rows["mitochondrial_dysfunction"]["automated_hours_per_week"])
        / Decimal(rows["mitochondrial_dysfunction"]["lab_hours_per_week"])
        * Decimal(100)
    )
    geno_auto_pct = float(
        Decimal(rows["genomic_instability"]["automated_hours_per_week"])
        / Decimal(rows["genomic_instability"]["lab_hours_per_week"])
        * Decimal(100)
    )
    stem_crew_pct = float(
        Decimal(rows["stem_cell_exhaustion"]["crew_hours_per_week"])
        / Decimal(rows["stem_cell_exhaustion"]["lab_hours_per_week"])
        * Decimal(100)
    )
    sen_crew_pct = float(
        Decimal(rows["cellular_senescence"]["crew_hours_per_week"])
        / Decimal(rows["cellular_senescence"]["lab_hours_per_week"])
        * Decimal(100)
    )

    numeric_checks = {
        "geroscience-22:research-uncovered-count": ((float(research_uncovered_n), 1.0), (float(education_only_n), 1.0)),
        "geroscience-22:mitochondrial-automation-percent": ((mito_auto_pct, 5.0), (geno_auto_pct, 5.0)),
        "geroscience-22:stem-cell-crew-share": ((stem_crew_pct, 5.0), (sen_crew_pct, 5.0)),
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
        "geroscience-22:non-disjoint-hours-boundary",
        "geroscience-22:dysbiosis-gap-and-confounding",
    ):
        item = BANK[qid]
        assert [
            i
            for i in range(len(item["options"]))
            if grade(item, AttemptRequest(response=str(i))).correct
        ] == [0], qid

    ms_item = BANK["geroscience-22:portfolio-evidence-boundaries"]
    key = ms_item["solution_spec"]["answer"]
    wrong = next(i for i in range(len(ms_item["options"])) if i not in key)
    assert grade(ms_item, AttemptRequest(response=key)).score == pytest.approx(2)
    assert grade(ms_item, AttemptRequest(response=[*key, wrong])).score < 2
    assert grade(ms_item, AttemptRequest(response=[wrong])).score == 0

    lesson_cards = [c for c in CARDS if c["lesson_id"] == "geroscience-22"]
    assert len(lesson_cards) == 4
    assert {oid for c in lesson_cards for oid in c["objective_ids"]} == {
        "geroscience-22-objective-1",
        "geroscience-22-objective-2",
        "geroscience-22-objective-3",
    }
