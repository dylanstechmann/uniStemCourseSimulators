"""Molecular Lab Practice 0.1.0 package validation, provenance, CSV checks, and independent recalculations."""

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
from courselab.units import parse_unit
from courselab.variants import assignment_form_ids, resolve_variant
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/molecular-lab-practice"
CID = "molecular-lab-practice"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))[
        "questions"
    ]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
CASES = json.loads((COURSE / "rubrics/case-studio.json").read_text(encoding="utf-8"))["cases"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {
    s["id"]: s
    for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))[
        "sources"
    ]
}

SOURCE_IDS = {
    "mlp-mit-ocw-7-002",
    "mlp-mit-ocw-7-002-syllabus",
    "mlp-bustin-2009-miqe",
    "mlp-clsi-ep17",
    "mlp-nist-tn1297",
    "mlp-nhgri-pcr",
    "mlp-aslanzadeh-2004-contamination",
    "mlp-thermo-nanodrop-nucleic-acid",
    "mlp-illumina-ngs-library-prep",
    "mlp-thermo-dna-seq-library-prep",
    "mlp-ecfr-21cfr11",
    "mlp-who-lbs4",
    "mlp-openstax-biology-dna",
    "mlp-nist-sematech-handbook",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def fmt(value: float, unit: str = "") -> str:
    return f"{value:.12g}" + (f" {unit}" if unit else "")


def calc(family: str, p: list) -> float:
    if family == "a260_dna":
        a260, df = p
        return a260 * df * 50.0
    if family == "yield_ug":
        conc, vol = p
        return conc * vol / 1000.0
    if family == "ratio":
        a, b = p
        return a / b
    if family == "gel_size":
        (d,) = p
        return 10 ** (2 - (d - 40) / 30)
    if family == "mass_ng":
        conc, vol = p
        return conc * vol
    if family == "wallace":
        gc, at = p
        return 4 * gc + 2 * at
    if family == "dilution_volume":
        c1, c2, v2 = p
        return c2 * v2 / c1
    if family == "efficiency_pct":
        (slope,) = p
        return (10 ** (-1.0 / slope) - 1.0) * 100.0
    if family == "copies":
        conc, length = p
        return conc * 6.022e23 / (length * 660.0 * 1e9)
    if family == "fold_change":
        (ddcq,) = p
        return 2 ** (-ddcq)
    if family == "coverage":
        reads, read_length, genome = p
        return reads * read_length / genome
    if family == "molarity":
        conc, length = p
        return conc * 1e6 / (length * 660.0)
    if family == "carryover":
        copies_per_ml, drop_ul, buffer_ml, aliquot_ul = p
        return copies_per_ml * (drop_ul / 1000.0) / buffer_ml * (aliquot_ul / 1000.0)
    if family == "percent_of":
        value, divisor = p
        return value / divisor
    if family == "lod":
        mean, sd = p
        return mean + 3.0 * sd
    if family == "loq":
        mean, sd = p
        return mean + 10.0 * sd
    if family == "cv":
        sd, mean = p
        return sd / mean * 100.0
    if family == "recovery":
        measured, nominal = p
        return measured / nominal * 100.0
    if family == "pool":
        conc, sample_vol, total_vol = p
        return conc * sample_vol / total_vol
    if family == "elapsed_minutes":
        h1, m1, h2, m2 = p
        return (h2 * 60 + m2) - (h1 * 60 + m1)
    if family == "completeness":
        done, total = p
        return done / total * 100.0
    if family == "cq_shift":
        (eff,) = p
        return 1.0 / math.log10(1.0 + eff)
    if family == "master_mix":
        n, v, overage, dead = p
        return n * v * (1.0 + overage) + dead
    if family == "normalization":
        target, final_vol, stock = p
        return target * final_vol / stock
    if family == "integrated_yield":
        a260, df, vol = p
        return a260 * df * 50.0 * vol / 1000.0
    if family == "eff_fold":
        eff, ddcq = p
        return (1.0 + eff) ** (-ddcq)
    raise AssertionError(f"Unknown family: {family}")


NUM_CASES = [
    (f"{CID}-1:dsdna-concentration", "a260_dna", [0.18, 25]),
    (f"{CID}-1:total-yield", "yield_ug", [225.0, 40.0]),
    (f"{CID}-2:a260-concentration", "a260_dna", [0.28, 20]),
    (f"{CID}-2:a260-a230-ratio", "ratio", [0.28, 0.14]),
    (f"{CID}-3:fragment-size", "gel_size", [22.0]),
    (f"{CID}-3:lane-mass", "mass_ng", [80.0, 5.0]),
    (f"{CID}-4:wallace-tm", "wallace", [11, 9]),
    (f"{CID}-4:primer-dilution", "dilution_volume", [100.0, 5.0, 200.0]),
    (f"{CID}-5:efficiency", "efficiency_pct", [-3.45]),
    (f"{CID}-5:copy-number", "copies", [10.0, 500.0]),
    (f"{CID}-5:fold-change", "fold_change", [1.5]),
    (f"{CID}-6:coverage", "coverage", [20e6, 150.0, 3.0e9]),
    (f"{CID}-6:library-molarity", "molarity", [15.0, 350.0]),
    (f"{CID}-7:carryover-copies", "carryover", [1e9, 1.0, 1.0, 10.0]),
    (f"{CID}-7:bleach-concentration", "percent_of", [5.25, 10.0]),
    (f"{CID}-8:lod", "lod", [0.08, 0.02]),
    (f"{CID}-8:cv", "cv", [2.5, 50.0]),
    (f"{CID}-8:recovery", "recovery", [48.0, 50.0]),
    (f"{CID}-9:pool-concentration", "pool", [100.0, 200.0, 1000.0]),
    (f"{CID}-9:bleach-volume", "dilution_volume", [5.0, 0.5, 500.0]),
    (f"{CID}-10:elapsed-minutes", "elapsed_minutes", [9, 15, 10, 5]),
    (f"{CID}-10:completeness", "completeness", [17, 20]),
    (f"{CID}-11:expected-cq-shift", "cq_shift", [0.90]),
    (f"{CID}-11:recovery", "recovery", [72.0, 90.0]),
    (f"{CID}-12:master-mix", "master_mix", [96, 20.0, 0.10, 150.0]),
    (f"{CID}-12:normalization", "normalization", [4.0, 50.0, 20.0]),
    (f"{CID}-13:integrated-yield", "integrated_yield", [0.30, 10.0, 50.0]),
    (f"{CID}-13:efficiency-fold", "eff_fold", [0.92, 2.0]),
    (f"{CID}-14:rehearsal-r1-yield", "integrated_yield", [0.25, 20.0, 50.0]),
    (f"{CID}-14:candidate-p3-yield", "integrated_yield", [0.12, 10.0, 50.0]),
    (f"{CID}-14:candidate-p2-ratio", "ratio", [0.20, 0.11]),
]

VARIANT_CASES = [
    (f"{CID}-1:dsdna-concentration", "v1", "a260_dna", [0.24, 20]),
    (f"{CID}-2:a260-concentration", "v1", "a260_dna", [0.32, 25]),
    (f"{CID}-4:wallace-tm", "v1", "wallace", [13, 7]),
    (f"{CID}-5:efficiency", "v1", "efficiency_pct", [-3.60]),
    (f"{CID}-6:coverage", "v1", "coverage", [30e6, 150.0, 3.0e9]),
    (f"{CID}-8:cv", "v1", "cv", [3.0, 40.0]),
]

DI_EXPECTED = {
    (f"{CID}-1:sample-qc-table", "conc"): ("a260_dna", [0.22, 10]),
    (f"{CID}-1:sample-qc-table", "ratio"): ("ratio", [0.22, 0.12]),
    (f"{CID}-3:ladder-sizing", "size_28"): ("gel_size", [28.0]),
    (f"{CID}-3:ladder-sizing", "size_16"): ("gel_size", [16.0]),
    (f"{CID}-4:gradient-pcr", "tm"): ("wallace", [12, 8]),
    (f"{CID}-6:run-qc", "coverage"): ("coverage", [35e6, 150.0, 3.2e9]),
    (f"{CID}-6:run-qc", "q30"): ("percent_of", [88.0, 1.0]),
    (f"{CID}-7:contamination-trace", "ntc_copies"): ("percent_of", [120.0, 1.0]),
    (f"{CID}-10:audit-trail-review", "version"): ("percent_of", [3.0, 1.0]),
    (f"{CID}-12:plate-map", "stock_volume"): ("normalization", [4.0, 50.0, 20.0]),
    (f"{CID}-13:audit-table", "p1_yield"): ("integrated_yield", [0.30, 10.0, 50.0]),
    (f"{CID}-13:audit-table", "p2_efficiency"): ("percent_of", [95.0, 1.0]),
    (f"{CID}-14:candidate-screen", "p1_ratio"): ("ratio", [0.30, 0.18]),
    (f"{CID}-14:candidate-screen", "p4_library"): ("percent_of", [12.0, 1.0]),
}


def test_package_inventory_provenance_sources_and_schema():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Molecular Lab Practice: Nucleic Acid Methods, Assay Validation, and Contamination Control"
    assert MANIFEST["domain"] == "Life sciences laboratory"
    assert MANIFEST["level"] == "Year 3"
    assert MANIFEST["version"] == "0.1.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["content_origin"]["kind"] == "original"
    assert any("AI-assisted" in item for item in MANIFEST["content_origin"]["modifications"])
    assert set(MANIFEST["prerequisites"]["course_ids"]) == {
        "molecular-biology",
        "lab-measurement",
        "lab-biosafety",
    }
    assert set(MANIFEST["prerequisites"]["recommended_course_ids"]) == {"biochemistry", "microbiology"}
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 14
    assert len(MANIFEST["outcomes"]) == 8
    assert len(MANIFEST["lesson_objectives"]) == 42
    assert len(MANIFEST["assessments"]) == 16

    all_lessons = []
    guide_found = False
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        all_lessons.append(lesson)
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        assert len(lesson["objectives"]) == 3
        assert len(lesson["card_ids"]) == 4
        text = (COURSE / lesson["reading"]).read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 400, lesson["reading"]
        assert text.count("$$") >= 2 and text.count("$$") % 2 == 0, lesson["reading"]
        assert "## Fully worked example" in text, lesson["reading"]
        assert "## Limits" in text, lesson["reading"]
        if lesson["reading"].startswith("assignments/") and "Project Guide" in lesson["title"]:
            guide_found = True
        assert set(module["source_ids"]) <= SOURCE_IDS
    assert guide_found

    counts = {
        "numeric": sum(q["type"] == "numeric" for q in BANK.values()),
        "single_choice": sum(q["type"] == "single_choice" for q in BANK.values()),
        "multiple_select": sum(q["type"] == "multiple_select" for q in BANK.values()),
        "data_interpretation": sum(q["type"] == "data_interpretation" for q in BANK.values()),
        "structured": sum(q["type"] == "structured" for q in BANK.values()),
        "symbolic": sum(q["type"] == "symbolic" for q in BANK.values()),
        "graph": sum(q["type"] == "graph" for q in BANK.values()),
    }
    assert counts == {
        "numeric": 31,
        "single_choice": 14,
        "multiple_select": 14,
        "data_interpretation": 11,
        "structured": 3,
        "symbolic": 3,
        "graph": 2,
    }
    assert len(BANK) == 78
    assert sum(q["points"] for q in BANK.values()) == 242
    assert sum("randomization" in q for q in BANK.values()) == 6
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 6
    assert counts["structured"] >= 2

    for q in BANK.values():
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        if q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
            assert 0 < q["solution_spec"]["tolerance"] < abs(q["solution_spec"]["answer"]), q["id"]
    for qid in BANK:
        if "randomization" in BANK[qid]:
            forms = assignment_form_ids([BANK[qid]])
            assert forms == ["base", "v1"], qid

    all_lo_ids = {lo["id"] for lo in MANIFEST["lesson_objectives"]}
    practiced = {oid for q in BANK.values() for oid in q["objective_ids"]}
    assert all_lo_ids <= practiced, sorted(all_lo_ids - practiced)
    for lo in MANIFEST["lesson_objectives"]:
        assert lo["course_outcome_ids"]

    assert len(CARDS) == 56
    assert len({c["id"] for c in CARDS}) == 56
    lesson_ids = {lesson["id"] for lesson in all_lessons}
    for card in CARDS:
        assert card["lesson_id"] in lesson_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40, card["id"]

    assert len(CASES) == 6
    milestones = {c["id"] for c in CASES if ":project-m" in c["id"]}
    assert len(milestones) == 5
    assert f"{CID}:case" in {c["id"] for c in CASES}

    assert len(SOURCE_MAP["modules"]) == 14
    source_map_modules = {entry["module_id"]: set(entry["source_ids"]) for entry in SOURCE_MAP["modules"]}
    assert source_map_modules == {module["id"]: set(module["source_ids"]) for module in MANIFEST["modules"]}
    used_sources = {sid for ids in source_map_modules.values() for sid in ids}
    assert used_sources == SOURCE_IDS
    for sid in SOURCE_IDS:
        source = REGISTRY[sid]
        assert source["reuse_mode"] == "link-only-reference" or source["reuse_mode"] == "link-only-comparator", sid
        assert source["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }, sid
        assert source["imported_assets"] == [] and source["checksum"] is None, sid
        assert source["mapped_courses"] == [CID], sid
        assert set(source["mapped_modules"]) == {
            module_id for module_id, ids in source_map_modules.items() if sid in ids
        }, sid

    q_schema = json.loads((ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8"))
    reg = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1", Resource.from_contents(q_schema)
    )
    for schema_name, doc in [
        ("course.schema.json", MANIFEST),
        (
            "question-bank.schema.json",
            {"schema_version": "1.0", "course_id": CID, "license": "CC-BY-4.0", "questions": list(BANK.values())},
        ),
    ]:
        jsonschema.Draft202012Validator(
            json.loads((ROOT / "content/schemas" / schema_name).read_text(encoding="utf-8")),
            registry=reg,
        ).validate(doc)

    scope_text = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + (COURSE / "syllabus.md").read_text(encoding="utf-8")
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in ("unreviewed", "formative-only", "non-operational", "synthetic", "no physical wet-lab execution", "accreditation"):
        assert term in scope_text, term

    raw_e = re.compile(r"(?<![\w.`])\d+(?:\.\d+)?[eE][-+]?\d+\b")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert b"\r" not in path.read_bytes(), path
            if path.suffix in {".md", ".csv"}:
                text = path.read_text(encoding="utf-8")
                assert not raw_e.search(text), f"Raw E-notation in {path}: {raw_e.findall(text)}"


def test_assessment_points_weeks_and_guided_project():
    assessments = {a["id"]: a for a in MANIFEST["assessments"]}
    question_assessments = [a for a in assessments.values() if a["question_ids"]]
    assert len(question_assessments) == 14
    for assessment in question_assessments:
        assert set(assessment["question_ids"]) <= set(BANK), assessment["id"]
        assert assessment["points"] == sum(BANK[qid]["points"] for qid in assessment["question_ids"]), assessment["id"]
        assert assessment["points"] > 0
    assert sum(a["points"] for a in question_assessments) == 242

    project = assessments[f"{CID}-integrative-project"]
    assert project["type"] == "project"
    assert (project["mode"], project["points"], project["question_ids"]) == ("self-assessment", 0, [])
    case = assessments[f"{CID}-case"]
    assert case["type"] == "case"
    assert (case["mode"], case["points"], case["question_ids"]) == ("self-assessment", 0, [])

    guide = next(
        lesson
        for module in MANIFEST["modules"]
        for lesson in module["lessons"]
        if lesson["reading"].startswith("assignments/") and "Project Guide" in lesson["title"]
    )
    assert guide["id"] == f"{CID}-14"
    assert guide["question_ids"]
    weeks = {week["week"]: week for week in MANIFEST["duration"]["weeks"]}
    assert any(guide["id"] in week["lesson_ids"] for week in weeks.values())
    assert weeks[13]["assessment_ids"] == [f"{CID}-13-lab", f"{CID}-project-rehearsal-practice"]
    assert weeks[14]["assessment_ids"] == [project["id"], case["id"]]
    rehearsal = assessments[f"{CID}-project-rehearsal-practice"]
    assert set(guide["question_ids"]) <= set(rehearsal["question_ids"])

    milestone_ids = {c["id"] for c in CASES if ":project-m" in c["id"]}
    assert milestone_ids == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
    }
    for case in CASES:
        if ":project-m" in case["id"]:
            assert sum(criterion["points"] for criterion in case["rubric"]) == 0
            assert len(case["rubric"]) >= 3
            assert case["mode"] == "self-assessment"


@pytest.mark.parametrize("qid,family,params", NUM_CASES)
def test_numeric_items_recompute_and_grade(qid: str, family: str, params: list):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), qid
    assert grade(item, AttemptRequest(response=fmt(expected, spec["unit"]))).correct, qid
    wrong = expected * 1.30 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(item, AttemptRequest(response=fmt(wrong, spec["unit"]))).correct, qid


@pytest.mark.parametrize("qid,vid,family,params", VARIANT_CASES)
def test_seeded_variants_resolve_recompute_and_grade(qid: str, vid: str, family: str, params: list):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    expected = calc(family, params)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, vid)
    assert grade(resolved, AttemptRequest(response=fmt(expected, spec["unit"]))).correct, (qid, vid)
    wrong = expected * 1.30 + spec["tolerance"] * 4.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=fmt(wrong, spec["unit"]))).correct, (qid, vid)


def test_data_interpretation_numeric_fields_recompute_and_grade():
    seen = set()
    for qid, item in BANK.items():
        if item["type"] != "data_interpretation":
            continue
        specs = {spec["id"]: spec for spec in item["solution_spec"]["field_specs"]}
        for fid, spec in specs.items():
            if spec["type"] != "numeric":
                continue
            family, params = DI_EXPECTED[(qid, fid)]
            expected = calc(family, params)
            assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, fid)
            seen.add((qid, fid))
        response = {}
        for fid, spec in specs.items():
            if spec["type"] == "numeric":
                response[fid] = fmt(float(spec["answer"]))
            else:
                response[fid] = str(spec["answer"])
        assert grade(item, AttemptRequest(response=response)).correct, qid
    assert seen == set(DI_EXPECTED)


def test_choice_and_structured_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            answer = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=answer)).correct, qid
            assert not grade(item, AttemptRequest(response=(answer + 1) % len(item["options"]))).correct, qid
        elif item["type"] == "multiple_select":
            answer = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=answer)).correct, qid
            wrong = [index for index in range(len(item["options"])) if index not in answer]
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid
    assert_structured_rubric_items(
        BANK,
        [
            f"{CID}-2:qc-decision-audit",
            f"{CID}-8:validation-audit",
            f"{CID}-14:final-audit-memo",
        ],
    )


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (f"{CID}-4:master-mix-expression", "(n+1)*(v_mm+v_primer+v_template+v_water)", "n*(v_mm+v_primer+v_template+v_water)"),
            (f"{CID}-5:dilution-expression", "V2*C2/C1", "C1*V2/C2"),
            (f"{CID}-12:master-mix-general", "n*v*(1+o)+v_dead", "n*v*o+v_dead"),
        ],
        [f"{CID}-5:standard-curve", f"{CID}-6:coverage-scaling"],
        symbolic_points=3.0,
        graph_points=4.0,
    )


def test_synthetic_csv_labs_recalculate_and_preserve_missing_values():
    qc = {row["sample_id"]: row for row in load_csv("labs/nucleic-acid-qc-synthetic.csv")}
    assert set(qc) == {"N1", "N2", "N3", "N4", "N5", "N6"}
    assert qc["N5"]["a260"] == "" and qc["N5"]["fluorometric_ng_uL"] == ""
    n1 = qc["N1"]
    assert float(n1["a260"]) * float(n1["dilution_factor"]) * 50 == pytest.approx(125.0)
    assert float(n1["a260"]) / float(n1["a280"]) == pytest.approx(1.7857, abs=1e-3)
    assert float(n1["a260"]) / float(n1["a230"]) == pytest.approx(2.0833, abs=1e-3)

    standard = load_csv("labs/qpcr-standard-curve-synthetic.csv")
    xs = [float(row["log10_copies"]) for row in standard]
    means = [
        sum(float(row[key]) for key in ("cq_rep1", "cq_rep2", "cq_rep3")) / 3.0
        for row in standard
    ]
    mx = sum(xs) / len(xs)
    my = sum(means) / len(means)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, means)) / sum((x - mx) ** 2 for x in xs)
    assert slope == pytest.approx(-3.3367, abs=1e-3)
    assert (10 ** (-1.0 / slope) - 1.0) * 100.0 == pytest.approx(99.39, abs=0.05)

    libraries = {row["sample_id"]: row for row in load_csv("labs/library-prep-index-synthetic.csv")}
    assert libraries["L1"]["index_id"] == "IDX01"
    assert libraries["L3"]["index_id"] == libraries["L2"]["index_id"]
    assert libraries["L6"]["reads"] == ""
    l1 = libraries["L1"]
    assert float(l1["library_ng_uL"]) * 1e6 / (float(l1["fragment_bp"]) * 660.0) == pytest.approx(77.92, abs=0.02)
    l2 = libraries["L2"]
    assert float(l2["reads"]) * 150.0 / 2.0e9 == pytest.approx(1.125)

    validation = {row["run_id"]: row for row in load_csv("labs/assay-validation-precision-synthetic.csv")}
    v3 = validation["V3"]
    vals = [float(v3[f"measured_{i}"]) for i in range(1, 6)]
    mean = sum(vals) / len(vals)
    sd = math.sqrt(sum((value - mean) ** 2 for value in vals) / (len(vals) - 1))
    assert mean == pytest.approx(22.0)
    assert sd / mean * 100 == pytest.approx(7.187, abs=0.01)
    v4 = validation["V4"]
    assert float(v4["blank_mean"]) + 3.0 * float(v4["blank_sd"]) == pytest.approx(0.10)


def audit_row(row: dict[str, str]) -> dict[str, float]:
    a260 = float(row["a260"])
    df = float(row["dilution_factor"])
    volume = float(row["volume_uL"])
    conc = a260 * df * 50.0
    return {
        "conc": conc,
        "yield": conc * volume / 1000.0,
        "r280": a260 / float(row["a280"]),
        "r230": a260 / float(row["a230"]),
        "eff": float(row["qpcr_efficiency"]),
        "ntc": float(row["ntc_copies"]),
        "library": float(row["library_nM"]),
        "coverage": float(row["coverage_x"]),
    }


def failed_gates(values: dict[str, float]) -> set[str]:
    failures: set[str] = set()
    if not 150.0 <= values["conc"] <= 400.0:
        failures.add("concentration")
    if values["yield"] < 5.0:
        failures.add("yield")
    if not 1.75 <= values["r280"] <= 1.95:
        failures.add("purity280")
    if values["r230"] < 1.8:
        failures.add("purity230")
    if not 90.0 <= values["eff"] <= 110.0:
        failures.add("efficiency")
    if values["ntc"] > 0.0:
        failures.add("ntc")
    if values["library"] < 20.0:
        failures.add("library")
    if values["coverage"] < 1.0:
        failures.add("coverage")
    return failures


def test_rehearsal_and_project_candidates_recalculate_and_screen():
    rehearsal = {row["candidate_id"]: audit_row(row) for row in load_csv("assignments/molecular-audit-rehearsal.csv")}
    assert set(rehearsal) == {"R1", "R2"}
    assert rehearsal["R1"]["yield"] == pytest.approx(12.5)
    assert rehearsal["R1"]["r280"] == pytest.approx(1.7857, abs=1e-3)
    assert failed_gates(rehearsal["R1"]) == set()
    assert rehearsal["R2"]["r280"] == pytest.approx(1.6364, abs=1e-3)
    assert failed_gates(rehearsal["R2"]) == {"purity280", "efficiency", "library", "coverage"}

    candidates = {row["candidate_id"]: audit_row(row) for row in load_csv("assignments/molecular-audit-candidates.csv")}
    assert set(candidates) == {"P1", "P2", "P3", "P4"}
    assert candidates["P1"]["yield"] == pytest.approx(7.5)
    assert failed_gates(candidates["P1"]) == {"purity280"}
    assert failed_gates(candidates["P2"]) == {"ntc"}
    assert candidates["P3"]["yield"] == pytest.approx(3.0)
    assert failed_gates(candidates["P3"]) == {"concentration", "yield", "purity280"}
    assert candidates["P4"]["library"] == pytest.approx(12.0)
    assert failed_gates(candidates["P4"]) == {"efficiency", "library", "coverage"}

    worked = (COURSE / "assignments/molecular-audit-worked-example.md").read_text(encoding="utf-8")
    for number in ("250", "12.5", "180", "9.0", "150", "7.5", "200", "10.0", "60", "3.0", "350", "17.5"):
        assert number in worked, number


def test_sources_are_link_only_and_specific():
    for sid in SOURCE_IDS:
        source = REGISTRY[sid]
        assert source["url"].startswith("https://"), sid
        assert source["accessed_at"] == "2027-01-01", sid
        assert source["third_party_notes"], sid
    assert REGISTRY["mlp-mit-ocw-7-002"]["license"] == "CC-BY-NC-SA-4.0"
    assert REGISTRY["mlp-clsi-ep17"]["reuse_mode"] == "link-only-reference"
    assert REGISTRY["mlp-nist-tn1297"]["reuse_mode"] == "link-only-reference"
    assert "2025" in REGISTRY["mlp-mit-ocw-7-002"]["version"]


def test_syllabus_scope_crosswalk_and_readings_state_limits():
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.1.0." in syllabus
    assert len(re.findall(r"\w+", syllabus)) >= 100
    assert "7.002" in syllabus and "Spring 2025 edition" in syllabus
    assert "https://ocw.mit.edu/courses/7-002-fundamentals-of-experimental-molecular-biology-spring-2025/" in syllabus
    assert len(re.findall(r"^\| [1-9]|^\| 1[0-4] ", syllabus, flags=re.MULTILINE)) >= 14

    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    for heading in ("## Covered", "## Shallow", "## Absent", "## Deferred"):
        assert heading in crosswalk
    for term in ("No physical", "not a substitute", "link-only"):
        assert term.casefold() in crosswalk.casefold()

    for module in MANIFEST["modules"]:
        text = (COURSE / module["lessons"][0]["reading"]).read_text(encoding="utf-8")
        assert "synthetic" in text.casefold()
        assert "does not establish" in text.casefold() or "does not validate" in text.casefold()
