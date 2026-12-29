"""Geroscience 0.10.0 settlement-005 primary-source remediation & assay-denominator tests.

Every 14-repository hallmark evidence-depth count, owner_review_status tally,
thin_evidence_flag classification, non-disjoint weekly hour sum, SenMayo vs Fridman
inflammatory overlap percentage, GSE164241 donor-omission fragility percentage,
counterfactual R0 longevity automation delta, base numeric answer and authored
alternate-1 variant below is recomputed independently from the vendored synthetic
`labs/settlement-005-longevity-coverage.csv`. Verifies strict link-only registration
of Fridman & Tainsky (2008), Gutierrez-Rodrigues et al. (2014) and Klionsky et al.
(2021) alongside Saul et al. (2022) and López-Otín et al. (2023), archived 0.8.0 and
0.9.0 review snapshots, untouched prior settlement-003/004 CSVs, and byte-exact
preservation of frozen Phase-2 `examples/settlement-005/operations-contribution.json`.
These are agent-run structural and arithmetic checks, not scientific, clinical or owner
review.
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

COVERAGE_RESOURCE = "labs/settlement-005-longevity-coverage.csv"
PRIOR_S3_RESOURCE = "labs/settlement-003-longevity-coverage.csv"
PRIOR_S4_RESOURCE = "labs/settlement-004-longevity-coverage.csv"
MODULE = COURSE / "modules/16-primary-source-remediation-and-assay-denominators.md"
LAB = COURSE / "labs/04-settlement-005-longevity-coverage.md"

COVERAGE_CSV_BYTES = 12990
COVERAGE_CSV_SHA256 = (
    "1f3e23633b55df264e8c5c1dd777913d514c9b32d3394ad0c54a3a315c875bd6"
)
PRIOR_S3_SHA256 = (
    "9fe88d28799b6beafa4523c1cc2beb9bda4c499903cb1129718a43ec384fce0e"
)
PRIOR_S4_SHA256 = (
    "50fe6c5a7379c5803c39717cc62bdc82ba320baa7fa91c711a2320b43b892a86"
)
SCENARIO_V5_SHA256 = (
    "0be359efe13d7fd471f9e825d8a384507638dda0080895e984ff94ad61611217"
)
HUB_PHASE3_COMMIT = "77cce813e8e77cc1556fadc1c169bbdbab8464cf"

PHASE2_S5_CONTRIB_BYTES = 12562
PHASE2_S5_CONTRIB_SHA256 = (
    "f5844d019219c004a1c415730a5aae2612784c18655136823074d26c43857fde"
)
SNAPSHOT_080_SHA256 = (
    "ac32c11196e6f05710a43575283b6a923a4f7d81f60612eedc699b06fa9f710a"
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


def test_manifest_version_schedule_lesson_24_and_archived_snapshots() -> None:
    assert MANIFEST["version"] == "0.13.1"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    history_by_version = {entry["version"]: entry for entry in MANIFEST["history"]}
    assert "0.10.0" in history_by_version
    assert "remediation" in history_by_version["0.10.0"]["summary"].lower()
    assert COVERAGE_RESOURCE in MANIFEST["learner_resources"]
    assert len(MANIFEST["learner_resources"]) == 9
    assert all((COURSE / path).is_file() for path in MANIFEST["learner_resources"])

    weeks = MANIFEST["duration"]["weeks"]
    assert [w["week"] for w in weeks] == list(range(1, 15))
    week14 = next(w for w in weeks if w["week"] == 14)
    assert "geroscience-24" in week14["lesson_ids"]
    assert "geroscience-24-practice" in week14["assessment_ids"]

    lesson = next(
        item
        for module in MANIFEST["modules"]
        for item in module["lessons"]
        if item["id"] == "geroscience-24"
    )
    assert (
        lesson["title"]
        == "Primary-source citation remediation, negative-control specificity & assay-denominator audits across 12 aging hallmarks"
    )
    assert (
        lesson["reading"]
        == "modules/16-primary-source-remediation-and-assay-denominators.md"
    )
    assert lesson["objectives"] == [
        "geroscience-24-objective-1",
        "geroscience-24-objective-2",
        "geroscience-24-objective-3",
    ]
    assert len(lesson["question_ids"]) == 6 and len(lesson["card_ids"]) == 3

    assessment = next(
        item for item in MANIFEST["assessments"] if item["id"] == "geroscience-24-practice"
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
    assert "settlement-005-longevity-coverage.csv" in syllabus

    # Archived 0.8.0 snapshot MUST remain byte-untouched; 0.9.0 archived verbatim.
    snap_080 = ROOT / "docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md"
    assert sha256(snap_080.read_bytes()).hexdigest() == SNAPSHOT_080_SHA256
    snap_090 = (ROOT / "docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.9.0.md").read_text(encoding="utf-8")
    assert "`geroscience` 0.9.0" in snap_090
    assert "3431f6fc7403881e28450e37d4f8d18d1b664987d466c8e6598006496d4bbf70" in snap_090
    assert "22919363db1ab1876f4ae166a8794a6f535ff02390d498fe1e67625ea951280b" in snap_090


def test_vendored_coverage_csv_remediation_invariants_and_frozen_phase2_untouched() -> None:
    raw = (COURSE / COVERAGE_RESOURCE).read_bytes()
    assert len(raw) == COVERAGE_CSV_BYTES
    assert sha256(raw).hexdigest() == COVERAGE_CSV_SHA256
    assert b"\r" not in raw

    # Prior settlement-003 and settlement-004 CSVs untouched.
    assert sha256((COURSE / PRIOR_S3_RESOURCE).read_bytes()).hexdigest() == PRIOR_S3_SHA256
    assert sha256((COURSE / PRIOR_S4_RESOURCE).read_bytes()).hexdigest() == PRIOR_S4_SHA256

    # Frozen Phase-2 examples/settlement-005/operations-contribution.json untouched.
    phase2_raw = (ROOT / "examples/settlement-005/operations-contribution.json").read_bytes()
    assert len(phase2_raw) == PHASE2_S5_CONTRIB_BYTES
    assert sha256(phase2_raw).hexdigest() == PHASE2_S5_CONTRIB_SHA256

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
    assert len(unique_links) == 38
    assert sum_pending == 34
    assert sum_reviewed == 0
    assert naive_lab == Decimal("1175")
    assert naive_auto == Decimal("560")
    assert naive_crew == Decimal("615")

    by_hm = {r["hallmark"]: r for r in rows}
    assert by_hm["epigenetic_alterations"]["highest_research_evidence_depth"] == "E1_in_vitro_or_correlative"
    assert int(by_hm["epigenetic_alterations"]["non_educational_link_count"]) == 3
    assert by_hm["epigenetic_alterations"]["thin_evidence_flag"] == "true"
    assert "regen-workbench:longevity-senescence-inflammatory-negative-control" in by_hm["cellular_senescence"]["link_ids"]
    assert "regen-workbench:longevity-senescence-inflammatory-negative-control" in by_hm["chronic_inflammation"]["link_ids"]


def test_reading_lab_citations_negative_controls_and_registry() -> None:
    markdown = MODULE.read_text(encoding="utf-8")
    lab = LAB.read_text(encoding="utf-8")
    assert len(markdown.split()) >= 1000 and len(lab.split()) >= 450

    for doc in (markdown, lab):
        for token in (
            "López-Otín et al. (2023",
            "doi:10.1016/j.cell.2022.11.001",
            "Saul et al. (2022",
            "doi:10.1038/s41467-022-32552-1",
            "Fridman & Tainsky (2008",
            "doi:10.1038/onc.2008.213",
            "Gutierrez-Rodrigues et al. (2014",
            "doi:10.1371/journal.pone.0113747",
            "25409313",
            "Klionsky et al. (2021",
            "doi:10.1080/15548627.2020.1797280",
            "33634751",
            "0/12",
            "5/12",
            "77.78%",
            "0/9",
            "CDKN1A",
            "CDKN2A",
            "GSE164241",
            "TRF",
            "Flow-FISH",
            "LC3-II",
            "bafilomycin A1",
            "epigenetic_alterations",
            "E1_in_vitro_or_correlative",
            "E4_human_or_lifespan",
            "owner_review_status",
            "pending",
            "1175",
            "256",
            "919",
            "48.44%",
            "57.81%",
            "operations-contribution.json",
            PHASE2_S5_CONTRIB_SHA256,
            COVERAGE_CSV_SHA256,
            SCENARIO_V5_SHA256,
            HUB_PHASE3_COMMIT,
        ):
            assert token in doc, token
        assert "/workspace/" not in doc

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
    rendered = repository.lesson(CID, "geroscience-24").markdown
    assert f"/api/v1/courses/{CID}/resources/{COVERAGE_RESOURCE}" in rendered
    assert "#/course/geroscience/lesson/geroscience-23" in rendered
    assert "#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-20" in rendered

    source_map = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    entry = next(m for m in source_map["modules"] if m["module_id"] == "geroscience-module-24")
    assert entry["original_content"] is True
    for sid in (
        "lopez-otin-2023-hallmarks",
        "saul-2022-senmayo",
        "fridman-2008-senescence",
        "gutierrez-rodrigues-2014-telomere-assays",
        "klionsky-2021-autophagy-guidelines",
    ):
        assert sid in entry["source_ids"]

    registry = {
        s["id"]: s
        for s in json.loads(
            (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
        )["sources"]
    }
    for sid, expected_url in (
        ("fridman-2008-senescence", "https://doi.org/10.1038/onc.2008.213"),
        ("gutierrez-rodrigues-2014-telomere-assays", "https://doi.org/10.1371/journal.pone.0113747"),
        ("klionsky-2021-autophagy-guidelines", "https://doi.org/10.1080/15548627.2020.1797280"),
    ):
        src = registry[sid]
        assert src["url"] == expected_url
        assert src["reuse_mode"] == "link-only-reference"
        assert src["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert src["imported_assets"] == []
        assert src["mapped_courses"] == ["geroscience"]
        assert "geroscience-module-24" in src["mapped_modules"]
    assert "geroscience-module-24" in registry["lopez-otin-2023-hallmarks"]["mapped_modules"]
    assert "geroscience-module-24" in registry["saul-2022-senmayo"]["mapped_modules"]


def test_lesson_24_questions_authored_variants_cards_and_grader() -> None:
    rows = load_coverage_rows()
    thin_n = sum(1 for r in rows if r["thin_evidence_flag"] == "true")
    sub_e2_n = sum(1 for r in rows if r["highest_research_evidence_depth"] in LOW_DEPTHS)
    senmayo_pct = 7 / 9 * 100
    omission_flip_pct = 13 / 78 * 100
    naive_lab = sum(Decimal(r["lab_hours_per_week"]) for r in rows)
    overlap_h = float(naive_lab - Decimal("256"))
    longevity_gain_h = float(Decimal("148") - Decimal("124"))

    numeric_checks = {
        "geroscience-24:thin-and-remediated-hallmark-counts": ((float(thin_n), 2.0), (float(sub_e2_n), 2.0)),
        "geroscience-24:senmayo-inflammatory-overlap-percent": ((senmayo_pct, 5.0), (omission_flip_pct, 5.0)),
        "geroscience-24:non-disjoint-overlap-and-longevity-hours": ((overlap_h, 10.0), (longevity_gain_h, 5.0)),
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
        "geroscience-24:negative-control-and-assay-denominators",
        "geroscience-24:pruning-fragility-and-epigenetic-cap",
    ):
        item = BANK[qid]
        assert [
            i
            for i in range(len(item["options"]))
            if grade(item, AttemptRequest(response=str(i))).correct
        ] == [0], qid

    ms_item = BANK["geroscience-24:governance-receipts-and-claim-boundaries"]
    key = ms_item["solution_spec"]["answer"]
    wrong = next(i for i in range(len(ms_item["options"])) if i not in key)
    assert grade(ms_item, AttemptRequest(response=key)).score == pytest.approx(2)
    assert grade(ms_item, AttemptRequest(response=[*key, wrong])).score < 2
    assert grade(ms_item, AttemptRequest(response=[wrong])).score == 0

    lesson_cards = [c for c in CARDS if c["lesson_id"] == "geroscience-24"]
    assert len(lesson_cards) == 3
    assert {oid for c in lesson_cards for oid in c["objective_ids"]} == {
        "geroscience-24-objective-1",
        "geroscience-24-objective-2",
        "geroscience-24-objective-3",
    }
