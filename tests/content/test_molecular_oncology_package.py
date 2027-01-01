"""Molecular Oncology 0.1.0 package validation, provenance, lab recalculations, and capstone audits."""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.symbolic import SymbolicExpressionError, equivalent
from courselab.units import parse_unit
from courselab.variants import resolve_variant
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/molecular-oncology"
CID = "molecular-oncology"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))[
    "cards"
]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}

VETTED_SOURCE_IDS = {
    "moonc-mit-hst-161",
    "moonc-nci-genetics",
    "moonc-nci-targeted",
    "moonc-nci-immunotherapy",
    "moonc-genome-glossary-cancer",
    "moonc-clinvar",
    "moonc-cosmic",
    "moonc-gdc",
    "moonc-cbioportal",
    "moonc-oncokb",
}
STRUCTURED_QIDS = [
    f"{CID}-12:virtual-lab-hygiene-structured",
    f"{CID}-14:capstone-rehearsal-structured",
]


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def calc(family: str, p: list) -> float:
    if family == "growth_rate":
        return math.log(2.0) / p[0]
    if family == "cells":
        n0, hours, doubling = p
        return n0 * 2.0 ** (hours / doubling)
    if family == "detection":
        doubling, fold = p
        return doubling * math.log2(fold)
    if family == "doubling_from_fold":
        elapsed, fold = p
        return elapsed / math.log2(fold)
    if family == "poisson":
        return 100.0 * (1.0 - math.exp(-p[0]))
    if family == "wait":
        return 1.0 / p[0] + 1.0 / p[1]
    if family == "two_hit":
        r1, r2, years = p
        return 100.0 * (1.0 - math.exp(-r1 * years)) * (1.0 - math.exp(-r2 * years))
    if family == "burden":
        return p[0] * p[1]
    if family == "share":
        return 100.0 * p[0] / p[1]
    if family == "clock":
        return p[0] / p[1]
    if family == "repress":
        m, k, n = p
        return 100.0 / (1.0 + (m / k) ** n)
    if family == "fold":
        m, k, n = p
        return 1.0 + (m / k) ** n
    if family == "beta":
        m_sig, u_sig, alpha = p
        return m_sig / (m_sig + u_sig + alpha)
    if family == "diff_len":
        d, c0, q = p
        return math.sqrt(d * c0 / q)
    if family == "lactate":
        return p[0] * 2.0
    if family == "hypoxic":
        d, c0, q, radius = p
        return 100.0 * (1.0 - (math.sqrt(d * c0 / q) / radius) ** 3)
    if family == "neo":
        return p[0] * p[1]
    if family == "kill":
        k, e, hours = p
        return 100.0 * (1.0 - math.exp(-k * e * hours))
    if family == "eratio":
        survive, k, hours = p
        return -math.log(survive) / (k * hours)
    if family == "met":
        prob, cells = p
        return 100.0 * (1.0 - (1.0 - prob) ** cells)
    if family == "cascade":
        product = 1.0
        for value in p[0]:
            product *= value
        return 100.0 * product
    if family == "n50":
        return math.log(0.5) / math.log(1.0 - p[0])
    if family == "ppv":
        prev, sens, spec = p
        return 100.0 * (prev * sens) / (prev * sens + (1.0 - prev) * (1.0 - spec))
    if family == "tmb":
        return p[0] / p[1]
    if family == "copies":
        mass_ng, vaf = p
        return mass_ng / 0.0033 * vaf
    if family == "inhib":
        conc, k, n = p
        return 100.0 * conc**n / (k**n + conc**n)
    if family == "outgrowth":
        start, target, advantage = p
        return math.log(target / start) / advantage
    if family == "comb":
        return p[0] * p[1]
    if family == "occ":
        ligand, kd = p
        return 100.0 * ligand / (kd + ligand)
    if family == "expansion":
        infused, peak = p
        return peak / infused
    if family == "logkill":
        return 10.0 ** -p[0]
    if family == "vaf":
        return 100.0 * p[0] / p[1]
    if family == "post":
        prior, lr = p
        return 100.0 * (prior * lr) / (prior * lr + 1.0 - prior)
    if family == "depth":
        reads, vaf = p
        return reads / vaf
    if family == "cpm":
        return p[0] / p[1]
    if family == "log2fc":
        return math.log2(p[0] / p[1])
    if family == "bh":
        p_value, tests, rank = p
        return p_value * tests / rank
    if family == "arr":
        return p[0] - p[1]
    if family == "nnt":
        return 1.0 / p[0]
    if family == "over":
        detected, progressive = p
        return 100.0 * (detected - progressive) / detected
    if family == "ratio":
        return p[0] / p[1]
    raise AssertionError(f"Unknown family: {family}")


NUM_CASES = [
    (f"{CID}-1:growth-rate-per-day", "growth_rate", [30.0]),
    (f"{CID}-1:cells-after-90-days", "cells", [1.0, 90.0, 30.0]),
    (f"{CID}-1:detection-time-days", "detection", [30.0, 1000.0]),
    (f"{CID}-2:driver-hit-probability-pct", "poisson", [0.35]),
    (f"{CID}-2:two-hit-waiting-years", "wait", [0.0004, 0.001]),
    (f"{CID}-2:two-hit-probability-pct", "two_hit", [0.004, 0.005, 40.0]),
    (f"{CID}-3:mutations-per-genome", "burden", [1.2, 3000.0]),
    (f"{CID}-3:signature-fraction-pct", "share", [420.0, 1400.0]),
    (f"{CID}-3:clock-mutations-per-year", "clock", [1500.0, 60.0]),
    (f"{CID}-4:methylation-repression-pct", "repress", [0.80, 0.40, 2.0]),
    (f"{CID}-4:repression-fold", "fold", [0.80, 0.40, 2.0]),
    (f"{CID}-4:methylation-beta-value", "beta", [1800.0, 600.0, 100.0]),
    (f"{CID}-5:oxygen-diffusion-um", "diff_len", [2000.0, 0.06, 0.0006]),
    (f"{CID}-5:lactate-production-mmol-h", "lactate", [12.0]),
    (f"{CID}-5:hypoxic-fraction-pct", "hypoxic", [2000.0, 0.06, 0.0006, 600.0]),
    (f"{CID}-6:neoantigen-count", "neo", [3600.0, 0.015]),
    (f"{CID}-6:kill-fraction-pct", "kill", [0.004, 5.0, 24.0]),
    (f"{CID}-6:effector-ratio", "eratio", [0.1, 0.004, 24.0]),
    (f"{CID}-7:metastasis-probability-pct", "met", [0.001, 2000.0]),
    (f"{CID}-7:cascade-survival-pct", "cascade", [[0.8, 0.5, 0.2, 0.1]]),
    (f"{CID}-7:cells-for-50pct-take", "n50", [0.001]),
    (f"{CID}-8:ppv-pct", "ppv", [0.02, 0.80, 0.95]),
    (f"{CID}-8:tmb-mut-per-mb", "tmb", [240.0, 30.0]),
    (f"{CID}-8:ctdna-mutant-copies", "copies", [30.0, 0.005]),
    (f"{CID}-9:target-inhibition-pct", "inhib", [300.0, 100.0, 2.0]),
    (f"{CID}-9:resistance-outgrowth-days", "outgrowth", [0.001, 0.10, 0.05]),
    (f"{CID}-9:combination-resistance-prob", "comb", [0.001, 0.001]),
    (f"{CID}-10:receptor-occupancy-pct", "occ", [10.0, 2.5]),
    (f"{CID}-10:car-t-expansion-fold", "expansion", [0.01, 1.0]),
    (f"{CID}-10:log-kill-fraction", "logkill", [2.5]),
    (f"{CID}-11:variant-allele-fraction-pct", "vaf", [42.0, 600.0]),
    (f"{CID}-11:posterior-pathogenic-pct", "post", [0.10, 8.0]),
    (f"{CID}-11:depth-for-five-reads", "depth", [5.0, 0.01]),
    (f"{CID}-12:cpm-normalization", "cpm", [2500.0, 50.0]),
    (f"{CID}-12:log2-fold-change", "log2fc", [1200.0, 300.0]),
    (f"{CID}-12:bh-qvalue", "bh", [0.0004, 10000.0, 30.0]),
    (f"{CID}-13:absolute-risk-reduction-pct", "arr", [15.0, 12.0]),
    (f"{CID}-13:number-needed-to-treat", "nnt", [0.03]),
    (f"{CID}-13:overdiagnosis-pct", "over", [125.0, 100.0]),
    (f"{CID}-14:capstone-rehearsal-growth-rate", "growth_rate", [25.0]),
    (f"{CID}-14:capstone-rehearsal-ctdna-copies", "copies", [40.0, 0.006]),
    (f"{CID}-14:capstone-rehearsal-outgrowth-days", "outgrowth", [0.0005, 0.10, 0.06]),
]

VARIANT_CASES = [
    (f"{CID}-1:growth-rate-per-day", "q-02", "growth_rate", [40.0]),
    (f"{CID}-2:driver-hit-probability-pct", "q-02", "poisson", [0.20]),
    (f"{CID}-3:signature-fraction-pct", "q-02", "share", [300.0, 1200.0]),
    (f"{CID}-8:ppv-pct", "q-02", "ppv", [0.05, 0.80, 0.95]),
    (f"{CID}-9:target-inhibition-pct", "q-02", "inhib", [200.0, 100.0, 2.0]),
    (f"{CID}-11:posterior-pathogenic-pct", "q-02", "post", [0.20, 5.0]),
    (f"{CID}-14:capstone-rehearsal-ctdna-copies", "q-02", "copies", [50.0, 0.004]),
]

DI_CASES = [
    (f"{CID}-1:growth-series-trace", "doubling_days", "doubling_from_fold", [60.0, 8.0]),
    (f"{CID}-3:signature-mixture-trace", "apobec_share_pct", "share", [300.0, 1200.0]),
    (f"{CID}-3:signature-mixture-trace", "clock_share_pct", "share", [420.0, 1200.0]),
    (f"{CID}-5:hypoxia-profile-trace", "hypoxic_fraction_pct", "hypoxic", [2000.0, 0.06, 0.0006, 600.0]),
    (f"{CID}-6:neoantigen-presentation-trace", "presented_count", "neo", [3600.0, 0.015]),
    (f"{CID}-9:resistance-growth-trace", "fold_change", "ratio", [0.10, 0.001]),
    (f"{CID}-9:resistance-growth-trace", "outgrowth_days", "outgrowth", [0.001, 0.10, 0.05]),
    (f"{CID}-11:vus-evidence-trace", "vaf_pct", "vaf", [42.0, 600.0]),
    (f"{CID}-11:vus-evidence-trace", "posterior_pct", "post", [0.10, 8.0]),
    (f"{CID}-12:expression-normalization-trace", "cpm_x", "cpm", [2500.0, 50.0]),
    (f"{CID}-12:expression-normalization-trace", "log2fc_x", "log2fc", [1200.0, 300.0]),
    (f"{CID}-13:trial-evidence-trace", "arr_pct", "arr", [15.0, 12.0]),
    (f"{CID}-13:trial-evidence-trace", "nnt", "nnt", [0.03]),
]


def format_numeric(value: float, unit: str) -> str:
    return f"{value:.12g}" if not unit else f"{value:.12g} {unit}"


def test_package_structure_provenance_and_scope():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Molecular Oncology: Cancer Biology, Genomics, and Therapeutic Targeting"
    assert MANIFEST["domain"] == "Life sciences"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.1.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["review"]["reviewers"] == []
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["grading_policy"]["categories"] == []
    assert MANIFEST["prerequisites"]["course_ids"] == [
        "molecular-biology",
        "genetics",
        "cell-biology",
        "biochemistry",
    ]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == ["immunology", "statistics"]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 14
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 42

    all_lo_ids = {item["id"] for item in MANIFEST["lesson_objectives"]}
    outcome_ids = {item["id"] for item in MANIFEST["outcomes"]}
    assert all(set(item["course_outcome_ids"]) <= outcome_ids for item in MANIFEST["lesson_objectives"])

    lesson_ids = set()
    guides = []
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        lesson_ids.add(lesson["id"])
        assert len(lesson["objectives"]) == 3
        assert set(lesson["objectives"]) <= all_lo_ids
        if lesson["reading"].startswith("assignments/") and "project guide" in lesson["title"].lower():
            guides.append(lesson)
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 700, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert module["source_ids"]
        assert set(module["source_ids"]) <= VETTED_SOURCE_IDS

    assert len(guides) == 1
    assert guides[0]["id"] == f"{CID}-14"
    assert guides[0]["reading"] == "assignments/capstone-molecular-oncology-audit-guide.md"
    assert guides[0]["question_ids"]

    # One project, one guide rehearsal set, and only formative modes.
    projects = [item for item in MANIFEST["assessments"] if item["type"] == "project"]
    assert len(projects) == 1
    project = projects[0]
    assert (project["mode"], project["points"], project["question_ids"]) == ("self-assessment", 0, [])
    rehearsals = [
        item
        for item in MANIFEST["assessments"]
        if item["mode"] == "practice" and set(guides[0]["question_ids"]) <= set(item["question_ids"])
    ]
    assert len(rehearsals) == 1
    assert all(item["mode"] in {"practice", "self-assessment"} for item in MANIFEST["assessments"])
    assert all(item["points"] >= 0 for item in MANIFEST["assessments"])
    for week in MANIFEST["duration"]["weeks"]:
        assert week["lesson_ids"] and week["assessment_ids"]
    assert any(project["id"] in week["assessment_ids"] for week in MANIFEST["duration"]["weeks"])
    assert any(rehearsals[0]["id"] in week["assessment_ids"] for week in MANIFEST["duration"]["weeks"])

    # Exactly 82 items with the authored type breakdown.
    assert len(BANK) == 82
    assert {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
    } == {
        "numeric": 42,
        "symbolic": 2,
        "single_choice": 14,
        "multiple_select": 14,
        "data_interpretation": 8,
        "structured": 2,
    }
    assert len(NUM_CASES) == 42
    practiced = {oid for item in BANK.values() for oid in item["objective_ids"]}
    assert all_lo_ids <= practiced, sorted(all_lo_ids - practiced)
    variants = [
        (item["id"], variant["id"])
        for item in BANK.values()
        for variant in item.get("randomization", {}).get("variants", [])
    ]
    assert len(variants) == 7
    assert len({qid for qid, _ in variants}) == 7

    for item in BANK.values():
        assert item["provenance"]["kind"] == "original"
        assert item["visibility"] == "public-practice-authoring"
        if item["type"] == "multiple_select":
            assert 1 <= len(item["solution_spec"]["answer"]) < len(item["options"]), item["id"]
        if item["type"] == "numeric":
            parse_unit(item["solution_spec"]["unit"])
            for variant in item.get("randomization", {}).get("variants", []):
                parse_unit(variant["solution_spec"]["unit"])
        if item["type"] in {"data_interpretation", "structured"}:
            for spec in item["solution_spec"]["field_specs"]:
                if spec["type"] == "numeric":
                    parse_unit(spec["unit"])
            assert sum(field["points"] for field in item["response_fields"]) == pytest.approx(
                item["points"]
            )

    # Cards, cases, and learner resources.
    assert len(CARDS) == 56
    assert len({card["id"] for card in CARDS}) == 56
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
    assert len(CASES) == 6
    assert {case["id"] for case in CASES} == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
        f"{CID}:case",
    }
    assert all(case["mode"] == "self-assessment" for case in CASES)
    assert all(criterion["points"] == 0 for case in CASES for criterion in case["rubric"])
    assert len(MANIFEST["learner_resources"]) == 4
    for relative in MANIFEST["learner_resources"]:
        assert (COURSE / relative).is_file(), relative

    # Source provenance: only the vetted moonc-* link-only records.
    assert len(SOURCE_MAP["modules"]) == 14
    used = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert used == VETTED_SOURCE_IDS
    for sid in sorted(used):
        source = REGISTRY[sid]
        assert source["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert source["imported_assets"] == [] and source["checksum"] is None
        assert CID in source["mapped_courses"]

    # JSON Schema validation.
    question_schema = json.loads(
        (ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8")
    )
    registry = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1",
        Resource.from_contents(question_schema),
    )
    for schema_name, document in [
        ("course.schema.json", MANIFEST),
        (
            "question-bank.schema.json",
            {
                "schema_version": "1.0",
                "course_id": CID,
                "license": "CC-BY-4.0",
                "questions": list(BANK.values()),
            },
        ),
        ("source.schema.json", {"schema_version": "1.0", "sources": [REGISTRY[s] for s in used]}),
    ]:
        jsonschema.Draft202012Validator(
            json.loads((ROOT / "content/schemas" / schema_name).read_text(encoding="utf-8")),
            registry=registry,
        ).validate(document)

    # Explicit non-clinical, synthetic, no-credit, no-dosing scope language.
    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "assignments/capstone-molecular-oncology-audit-guide.md").read_text(
            encoding="utf-8"
        )
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "no university credit",
        "non-clinical",
        "non-diagnostic",
        "synthetic-original",
        "human dosing",
        "biohazard",
    ):
        assert term in scope_text, term

    # LF-only and no raw exponents or long floating-point artifacts.
    raw_exp = re.compile(r"(?<![\w.`])\d(?:\.\d+)?[eE][-+]?\d+\b")
    long_decimal = re.compile(r"\d+\.\d{9,}")
    code_span = re.compile(r"(```[\s\S]*?```|`[^`\n]*`)")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert b"\r" not in path.read_bytes(), path
    for path in sorted(COURSE.rglob("*.md")):
        prose = "".join(
            part
            for part in code_span.split(path.read_text(encoding="utf-8"))
            if not code_span.fullmatch(part)
        )
        assert not raw_exp.search(prose), path
        assert not long_decimal.search(prose), path


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    raw_item = BANK[qid]
    item = resolve_variant(raw_item, "base") if "randomization" in raw_item else raw_item
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), qid
    assert grade(item, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(item, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_variant_items_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=max(spec["tolerance"], 1e-5)), (qid, vid)
    assert grade(resolved, AttemptRequest(response=format_numeric(expected, spec["unit"]))).correct
    wrong = expected + spec["tolerance"] * 3.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=format_numeric(wrong, spec["unit"]))).correct


@pytest.mark.parametrize("qid,fid,family,params", DI_CASES)
def test_data_interpretation_fields_recompute_and_grade(qid: str, fid: str, family: str, params: list):
    item = BANK[qid]
    specs = {spec["id"]: spec for spec in item["solution_spec"]["field_specs"]}
    expected = calc(family, params)
    assert specs[fid]["answer"] == pytest.approx(expected, abs=max(specs[fid]["tolerance"], 1e-5)), (
        qid,
        fid,
    )
    response = {
        spec["id"]: (
            format_numeric(spec["answer"], spec["unit"])
            if spec["type"] == "numeric"
            else str(spec["answer"])
        )
        for spec in item["solution_spec"]["field_specs"]
    }
    assert grade(item, AttemptRequest(response=response)).correct, qid
    wrong_high = expected + max(abs(expected) * 0.25, specs[fid]["tolerance"] * 4.0 + 1.0)
    assert not grade(
        item,
        AttemptRequest(
            response={**response, fid: format_numeric(wrong_high, specs[fid]["unit"])}
        ),
    ).correct, (qid, fid)


def test_choice_structured_and_symbolic_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            answer = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=answer)).correct, qid
            assert not grade(
                item, AttemptRequest(response=(answer + 1) % len(item["options"]))
            ).correct, qid
        elif item["type"] == "multiple_select":
            answer = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=answer)).correct, qid
            wrong = [index for index in range(len(item["options"])) if index not in answer]
            assert wrong, qid
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    assert_structured_rubric_items(BANK, STRUCTURED_QIDS)
    assert_symbolic_and_graph_items(
        BANK,
        [
            (f"{CID}-2:symbolic-two-hit-fraction", "h_2 * h_1", "h_1 + h_2"),
            (
                f"{CID}-11:symbolic-posterior-probability",
                "(p * lr) / (1 + p * (lr - 1))",
                "p + lr",
            ),
        ],
        [],
    )
    beta = BANK[f"{CID}-2:symbolic-two-hit-fraction"]["solution_spec"]
    assert equivalent("h_1 * h_2", beta["expression"], beta["variables"], beta["assumptions"])
    with pytest.raises(SymbolicExpressionError):
        equivalent("exp(h_1)", beta["expression"], beta["variables"], beta["assumptions"])


def test_virtual_lab_tables_recalculate_and_preserve_missing_and_qc_rows():
    response = {row["sample_id"]: row for row in load_csv("labs/tumor-response-expression-synthetic.csv")}
    assert len(response) == 8
    assert all(row["data_status"] == "synthetic-original" for row in response.values())
    assert response["V4"]["raw_counts_gene_x"] == ""
    assert response["T4"]["qc_status"] == "low-complexity"
    for sample in ("V1", "V2", "V3", "T1", "T2", "T3"):
        row = response[sample]
        assert row["qc_status"] == "ok"
        expected_cpm = calc("cpm", [float(row["raw_counts_gene_x"]), float(row["library_millions"])])
        assert expected_cpm == pytest.approx(
            {"V1": 52.0, "V2": 48.0, "V3": 50.0, "T1": 200.0, "T2": 240.0, "T3": 180.0}[sample]
        )
    vehicle = [calc("cpm", [float(response[s]["raw_counts_gene_x"]), 50.0]) for s in ("V1", "V2", "V3")]
    treated = [calc("cpm", [float(response[s]["raw_counts_gene_x"]), 50.0]) for s in ("T1", "T2", "T3")]
    assert sum(vehicle) / 3 == pytest.approx(50.0)
    assert sum(treated) / 3 == pytest.approx(206.67, abs=0.01)
    assert calc("log2fc", [sum(treated) / 3, sum(vehicle) / 3]) == pytest.approx(2.047, abs=0.002)

    biomarker = {row["cohort_id"]: row for row in load_csv("labs/biomarker-contingency-synthetic.csv")}
    assert len(biomarker) == 4
    assert all(row["data_status"] == "synthetic-original" for row in biomarker.values())
    assert biomarker["COH-QC"]["true_positive_n"] == ""
    expected = {
        "COH-2": (24.62, 99.57),
        "COH-5": (45.71, 98.90),
        "COH-20": (80.00, 95.00),
    }
    for cohort, (ppv_expected, npv_expected) in expected.items():
        row = biomarker[cohort]
        tp, fn = float(row["true_positive_n"]), float(row["false_negative_n"])
        fp, tn = float(row["false_positive_n"]), float(row["true_negative_n"])
        prev = (tp + fn) / (tp + fn + fp + tn)
        ppt = calc("ppv", [prev, tp / (tp + fn), tn / (tn + fp)])
        npv = 100.0 * tn / (tn + fn)
        assert ppt == pytest.approx(ppv_expected, abs=0.01), cohort
        assert npv == pytest.approx(npv_expected, abs=0.01), cohort


def eval_capstone(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    rate = calc("growth_rate", [float(row["tumor_doubling_days"])])
    driver_probability = calc("poisson", [float(row["driver_mu_per_gene"])])
    burden = float(row["tmb_mut_per_mb"])
    copies = calc("copies", [float(row["cfdna_ng"]), float(row["ctdna_vaf_pct"]) / 100.0])
    inhibition = calc(
        "inhib",
        [float(row["peak_conc_nm"]), float(row["ic50_nm"]), float(row["hill_n"])],
    )
    outgrowth = calc(
        "outgrowth",
        [float(row["resistance_freq"]), 0.10, float(row["growth_advantage_per_day"])],
    )
    fails = set()
    if rate > 0.030:
        fails.add("fast-growth")
    if driver_probability < 20.0:
        fails.add("low-driver-probability")
    if burden < 10.0:
        fails.add("low-tmb")
    if copies < 20.0:
        fails.add("low-ctdna-sensitivity")
    if inhibition < 60.0:
        fails.add("insufficient-target-inhibition")
    if outgrowth < 120.0:
        fails.add("early-resistance-risk")
    return {
        "rate": rate,
        "driver_probability": driver_probability,
        "copies": copies,
        "inhibition": inhibition,
        "outgrowth": outgrowth,
    }, fails


def test_capstone_rehearsal_and_candidates_match_worked_example():
    rehearsal = {row["candidate_id"]: row for row in load_csv("assignments/capstone-rehearsal.csv")}
    assert set(rehearsal) == {"R_ONC_1", "R_ONC_2"}
    m1, f1 = eval_capstone(rehearsal["R_ONC_1"])
    assert m1["rate"] == pytest.approx(0.02773, abs=1e-5)
    assert m1["driver_probability"] == pytest.approx(32.97, abs=0.01)
    assert m1["copies"] == pytest.approx(72.73, abs=0.01)
    assert m1["inhibition"] == pytest.approx(90.00, abs=0.01)
    assert m1["outgrowth"] == pytest.approx(88.31, abs=0.01)
    assert f1 == {"early-resistance-risk"}

    m2, f2 = eval_capstone(rehearsal["R_ONC_2"])
    assert m2["rate"] == pytest.approx(0.03851, abs=1e-5)
    assert m2["driver_probability"] == pytest.approx(9.52, abs=0.01)
    assert m2["copies"] == pytest.approx(9.09, abs=0.01)
    assert m2["inhibition"] == pytest.approx(20.00, abs=0.01)
    assert m2["outgrowth"] == pytest.approx(57.56, abs=0.01)
    assert f2 == {
        "fast-growth",
        "low-driver-probability",
        "low-tmb",
        "low-ctdna-sensitivity",
        "insufficient-target-inhibition",
        "early-resistance-risk",
    }

    candidates = {row["candidate_id"]: row for row in load_csv("assignments/capstone-candidates.csv")}
    assert set(candidates) == {"P_ONC_1", "P_ONC_2", "P_ONC_3", "P_ONC_4"}
    expected_fails = {
        "P_ONC_1": {"early-resistance-risk"},
        "P_ONC_2": {"low-tmb"},
        "P_ONC_3": {
            "fast-growth",
            "low-ctdna-sensitivity",
            "insufficient-target-inhibition",
            "early-resistance-risk",
        },
        "P_ONC_4": {"low-driver-probability", "early-resistance-risk"},
    }
    for candidate, expected in expected_fails.items():
        _, fails = eval_capstone(candidates[candidate])
        assert fails == expected, (candidate, fails)

    worked = (COURSE / "assignments/capstone-worked-example.md").read_text(encoding="utf-8")
    for token in (
        "0.02773",
        "32.97",
        "72.73",
        "90.00",
        "88.31",
        "0.03851",
        "9.52",
        "57.56",
        "P_ONC_3",
        "early-resistance-risk",
        "low-ctdna-sensitivity",
    ):
        assert token in worked, token


def test_course_plan_row_matches_manifest():
    index = (ROOT / "docs/COURSE_PLAN_COMPLETION.md").read_text(encoding="utf-8")
    row = next(line for line in index.splitlines() if f"/courses/{CID}/syllabus.md)" in line)
    assert f"| {MANIFEST['version']} | {len(MANIFEST['duration']['weeks'])} |" in row
    guide = MANIFEST["modules"][-1]["lessons"][0]
    assert f"../content/courses/{CID}/{guide['reading']}" in row
