"""Lab Quality Systems 0.1.0 package validation, provenance, CSV checks, and independent recalculations."""

from __future__ import annotations

import csv
import datetime as dt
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
COURSE = ROOT / "content/courses/lab-quality-systems"
CID = "lab-quality-systems"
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
FRAGMENT_PATH = Path("/tmp/wave23/fragments/lab-quality-systems.json")


def _load_source_records() -> dict[str, dict]:
    records = {
        source["id"]: source
        for source in json.loads(
            (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
        )["sources"]
    }
    if FRAGMENT_PATH.is_file():
        for source in json.loads(FRAGMENT_PATH.read_text(encoding="utf-8"))["sources"]:
            records.setdefault(source["id"], source)
    return records


REGISTRY = _load_source_records()

SOURCE_IDS = {
    "lqs-ascp-mb-content-guideline",
    "lqs-ecfr-21cfr58",
    "lqs-ecfr-42cfr493",
    "lqs-ecfr-21cfr11",
    "lqs-fda-ldt",
    "lqs-fda-ruo-guidance",
    "lqs-fda-asr-guidance",
    "lqs-fda-ivd-overview",
    "lqs-fda-clia",
    "lqs-fda-clia-categorizations",
    "lqs-cms-clia",
    "lqs-cms-clia-proficiency-testing",
    "lqs-who-lqms-handbook",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def fmt(value: float, unit: str = "") -> str:
    return f"{value:.12g}" + (f" {unit}" if unit else "")


def _date(value: str) -> dt.date:
    return dt.date.fromisoformat(value)


def calc(family: str, p: list) -> float:
    if family == "elapsed_minutes":
        h1, m1, h2, m2 = p
        return (h2 * 60 + m2) - (h1 * 60 + m1)
    if family == "pct":
        value, total = p
        return value / total * 100.0
    if family == "retention_year":
        year, years = p
        return year + years
    if family == "date_diff":
        y1, m1, d1, y2, m2, d2 = p
        return (dt.date(y2, m2, d2) - dt.date(y1, m1, d1)).days
    if family == "subtract":
        total, part = p
        return total - part
    if family == "due_overdue":
        last, interval, evaluated = p
        due = _date(last) + dt.timedelta(days=interval)
        return (_date(evaluated) - due).days
    if family == "abs_diff":
        measured, target = p
        return abs(measured - target)
    if family == "pct_error":
        measured, target = p
        return abs(measured - target) / target * 100.0
    if family == "product":
        a, b, c = p
        return a * b * c
    if family == "control_limit":
        mean, sd, k = p
        return mean + k * sd
    if family == "mean":
        values = p[0] if len(p) == 1 and isinstance(p[0], list) else p
        return sum(values) / len(values)
    if family == "sample_sd":
        values = p[0] if len(p) == 1 and isinstance(p[0], list) else p
        mean = sum(values) / len(values)
        return math.sqrt(sum((v - mean) ** 2 for v in values) / (len(values) - 1))
    if family == "z":
        value, mean, sd = p
        return (value - mean) / sd
    if family == "weighted":
        obs, quiz, blind = p
        return 0.4 * obs + 0.3 * quiz + 0.3 * blind
    if family == "relative_reduction":
        before_n, before_total, after_n, after_total = p
        before = before_n / before_total * 100.0
        after = after_n / after_total * 100.0
        return (before - after) / before * 100.0
    if family == "identity":
        (value,) = p
        return value
    if family == "copy_total":
        sites, per_site, master = p
        return sites * per_site + master
    raise AssertionError(f"Unknown family: {family}")


NUM_CASES = [
    (f"{CID}-1:record-elapsed", "elapsed_minutes", [8, 40, 9, 25]),
    (f"{CID}-1:late-entry-minutes", "elapsed_minutes", [13, 0, 15, 20]),
    (f"{CID}-2:retention-year", "retention_year", [2024, 7]),
    (f"{CID}-2:review-interval-days", "date_diff", [2026, 3, 1, 2026, 9, 1]),
    (f"{CID}-3:approval-to-effective", "date_diff", [2026, 2, 2, 2026, 2, 16]),
    (f"{CID}-3:obsolete-copies-outstanding", "subtract", [24, 21]),
    (f"{CID}-4:retraining-completion", "pct", [18, 24]),
    (f"{CID}-4:affected-staff", "subtract", [30, 6]),
    (f"{CID}-5:calibration-overdue-days", "due_overdue", ["2026-01-10", 180, "2026-07-20"]),
    (f"{CID}-5:maintenance-overdue-days", "due_overdue", ["2025-11-20", 180, "2026-05-25"]),
    (f"{CID}-6:percent-error", "pct_error", [103.5, 100.0]),
    (f"{CID}-6:affected-samples", "product", [6, 8, 1]),
    (f"{CID}-7:upper-control-limit", "control_limit", [100.0, 2.5, 2.0]),
    (f"{CID}-7:lower-control-limit", "control_limit", [50.0, 2.0, -3.0]),
    (f"{CID}-8:control-mean", "mean", [[20, 24, 20, 24, 22]]),
    (f"{CID}-8:z-score", "z", [26.0, 22.0, 2.0]),
    (f"{CID}-9:closure-days", "date_diff", [2026, 3, 2, 2026, 3, 12]),
    (f"{CID}-9:on-time-closure", "pct", [18, 20]),
    (f"{CID}-10:closure-evidence-pct", "pct", [7, 9]),
    (f"{CID}-10:recurrence-reduction", "subtract", [20.0, 5.0]),
    (f"{CID}-11:weighted-score", "weighted", [90.0, 80.0, 85.0]),
    (f"{CID}-11:file-completeness", "pct", [11, 12]),
    (f"{CID}-12:completion-percentage", "pct", [42, 50]),
    (f"{CID}-12:overdue-days", "date_diff", [2026, 6, 30, 2026, 7, 14]),
    (f"{CID}-13:mismatch-rate", "pct", [15, 120]),
    (f"{CID}-13:mismatch-percentage", "pct", [1, 4]),
    (f"{CID}-14:evidence-completeness", "pct", [26, 32]),
    (f"{CID}-14:open-gaps", "subtract", [9, 5]),
]

VARIANT_CASES = [
    (f"{CID}-1:record-elapsed", "v1", "elapsed_minutes", [9, 15, 10, 5]),
    (f"{CID}-2:retention-year", "v1", "retention_year", [2025, 10]),
    (f"{CID}-3:approval-to-effective", "v1", "date_diff", [2026, 5, 4, 2026, 5, 11]),
    (f"{CID}-4:retraining-completion", "v1", "pct", [21, 30]),
    (f"{CID}-6:percent-error", "v1", "pct_error", [204.2, 200.0]),
    (f"{CID}-8:control-mean", "v1", "mean", [[18, 22, 18, 22, 20]]),
    (f"{CID}-9:closure-days", "v1", "date_diff", [2026, 4, 1, 2026, 4, 8]),
    (f"{CID}-11:weighted-score", "v1", "weighted", [85.0, 75.0, 90.0]),
    (f"{CID}-12:completion-percentage", "v1", "pct", [51, 60]),
    (f"{CID}-14:evidence-completeness", "v1", "pct", [27, 30]),
]

DI_EXPECTED = {
    (f"{CID}-1:record-completeness", "elapsed"): ("elapsed_minutes", [9, 10, 10, 0]),
    (f"{CID}-1:record-completeness", "completeness"): ("pct", [18, 20]),
    (f"{CID}-2:version-history", "version_count"): ("identity", [3]),
    (f"{CID}-2:version-history", "elapsed_days"): ("date_diff", [2026, 1, 15, 2026, 7, 15]),
    (f"{CID}-3:sop-distribution-table", "total_copies"): ("copy_total", [5, 3, 1]),
    (f"{CID}-3:sop-distribution-table", "current_pct"): ("pct", [13, 16]),
    (f"{CID}-4:change-record", "completion_pct"): ("pct", [18, 24]),
    (f"{CID}-4:change-record", "remaining_staff"): ("subtract", [24, 18]),
    (f"{CID}-5:equipment-log", "deviation"): ("abs_diff", [506.5, 500.0]),
    (f"{CID}-5:equipment-log", "percent_error"): ("pct_error", [506.5, 500.0]),
    (f"{CID}-6:impact-table", "deviation"): ("abs_diff", [532.0, 500.0]),
    (f"{CID}-6:impact-table", "pct_error"): ("pct_error", [532.0, 500.0]),
    (f"{CID}-6:impact-table", "affected_samples"): ("product", [5, 4, 6]),
    (f"{CID}-6:due-date-triage", "days_until_first_due"): ("date_diff", [2026, 2, 10, 2027, 2, 1]),
    (f"{CID}-6:due-date-triage", "second_overdue_days"): ("date_diff", [2026, 4, 5, 2026, 4, 10]),
    (f"{CID}-7:batch-qc-run", "l1_z"): ("z", [104.5, 100.0, 2.0]),
    (f"{CID}-7:batch-qc-run", "l2_z"): ("z", [53.6, 50.0, 1.0]),
    (f"{CID}-8:z-score-run", "mean"): ("mean", [[20, 24, 20, 24, 22]]),
    (f"{CID}-8:z-score-run", "sd"): ("sample_sd", [20, 24, 20, 24, 22]),
    (f"{CID}-8:z-score-run", "z"): ("z", [26.0, 22.0, 2.0]),
    (f"{CID}-9:deviation-log", "closure_days"): ("date_diff", [2026, 3, 2, 2026, 3, 12]),
    (f"{CID}-9:deviation-log", "on_time_pct"): ("pct", [4, 5]),
    (f"{CID}-10:capa-recurrence", "before_pct"): ("pct", [8, 40]),
    (f"{CID}-10:capa-recurrence", "after_pct"): ("pct", [2, 40]),
    (f"{CID}-10:capa-recurrence", "relative_reduction"): ("relative_reduction", [8, 40, 2, 40]),
    (f"{CID}-11:training-file", "completeness_pct"): ("pct", [10, 12]),
    (f"{CID}-11:training-file", "weighted_score"): ("weighted", [90.0, 80.0, 85.0]),
    (f"{CID}-11:incomplete-competency-record", "missing_count"): ("identity", [2]),
    (f"{CID}-12:training-matrix", "completion_pct"): ("pct", [20, 24]),
    (f"{CID}-12:training-matrix", "overdue_count"): ("identity", [2]),
    (f"{CID}-13:claim-table", "mismatch_count"): ("identity", [2]),
    (f"{CID}-13:claim-table", "mismatch_pct"): ("pct", [2, 4]),
    (f"{CID}-14:integrated-evidence", "present"): ("identity", [18]),
    (f"{CID}-14:integrated-evidence", "required"): ("identity", [24]),
    (f"{CID}-14:integrated-evidence", "completeness"): ("pct", [18, 24]),
}


def test_package_inventory_provenance_sources_and_schema():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == (
        "Lab Quality Systems: Documentation, Equipment, QC, CAPA, Competency, "
        "and Test-System Categories"
    )
    assert MANIFEST["domain"] == "Life sciences laboratory"
    assert MANIFEST["level"] == "Year 3"
    assert MANIFEST["version"] == "0.1.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["workload"]["estimated_hours_per_week"] is None
    assert MANIFEST["content_origin"]["kind"] == "original"
    assert any("AI-assisted" in item for item in MANIFEST["content_origin"]["modifications"])
    assert set(MANIFEST["prerequisites"]["course_ids"]) == {
        "molecular-lab-practice",
        "lab-measurement",
        "lab-biosafety",
    }
    assert set(MANIFEST["prerequisites"]["recommended_course_ids"]) == {
        "cell-culture-practice",
        "statistics",
    }
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 14
    assert len(MANIFEST["outcomes"]) == 6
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
    assert len(list((COURSE / "modules").glob("*.md"))) == 14
    companion = (COURSE / "modules/14-integrated-quality-system-audit.md").read_text(
        encoding="utf-8"
    )
    assert len(re.findall(r"\w+", companion)) >= 400
    assert companion.count("$$") >= 2 and companion.count("$$") % 2 == 0
    assert "## Fully worked example" in companion and "## Limits" in companion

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
        "numeric": 28,
        "single_choice": 18,
        "multiple_select": 14,
        "data_interpretation": 16,
        "structured": 4,
        "symbolic": 2,
        "graph": 2,
    }
    assert len(BANK) == 84
    assert sum(q["points"] for q in BANK.values()) == 263
    assert sum("randomization" in q for q in BANK.values()) == 10
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 10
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
        assert sid in REGISTRY, sid
        source = REGISTRY[sid]
        assert source["reuse_mode"] in {"link-only-reference", "link-only-comparator"}, sid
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
    for term in (
        "unreviewed",
        "formative-only",
        "non-operational",
        "synthetic",
        "no physical wet-lab execution",
        "accreditation",
        "not legal advice",
        "no claim of clia, glp",
        "compliance",
    ):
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
    assert sum(a["points"] for a in question_assessments) == 263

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
        f"{CID}:project-m1-inventory",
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
            f"{CID}-2:record-review-structured",
            f"{CID}-7:qc-run-structured",
            f"{CID}-10:capa-structured",
            f"{CID}-14:final-audit-structured",
        ],
    )


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-3:controlled-copies-expression",
                "n_sites*c_per_site + c_master",
                "n_sites*c_per_site*c_master",
            ),
            (
                f"{CID}-12:gap-expression",
                "100*n_completed/n_required",
                "100*n_required/n_completed",
            ),
        ],
        [f"{CID}-5:calibration-drift-graph", f"{CID}-8:control-run-graph"],
        symbolic_points=3.0,
        graph_points=4.0,
    )


def test_synthetic_csv_labs_recalculate_and_preserve_missing_values():
    records = {row["record_id"]: row for row in load_csv("labs/record-integrity-log-synthetic.csv")}
    assert set(records) == {"R1", "R2", "R3", "R4", "R5", "R6"}
    assert calc("elapsed_minutes", [9, 10, 10, 0]) == 50
    assert float(records["R1"]["completed_fields"]) / float(records["R1"]["required_fields"]) * 100 == pytest.approx(90.0)
    assert records["R3"]["correction_reason"] == ""
    assert records["R3"]["audit_trail_event"] == "overwrite-no-reason"
    assert records["R4"]["signed_time"] < records["R4"]["edited_time"]

    equipment = {row["equipment_id"]: row for row in load_csv("labs/equipment-calibration-log-synthetic.csv")}
    e1 = equipment["E1"]
    assert (_date(e1["last_calibration"]) + dt.timedelta(days=int(e1["interval_days"]))).isoformat() == e1["calibration_due"]
    assert e1["calibration_due"] == "2026-07-09"
    e2 = equipment["E2"]
    deviation = abs(float(e2["measured"]) - float(e2["target"]))
    assert deviation == pytest.approx(6.5)
    assert deviation / float(e2["target"]) * 100 == pytest.approx(1.3)
    assert e2["status"] == "out-of-service"
    e4 = equipment["E4"]
    assert abs(float(e4["measured"]) - float(e4["target"])) / float(e4["target"]) * 100 == pytest.approx(7.0)
    assert float(e4["tolerance_pct"]) == 5.0

    qc = {row["run_id"]: row for row in load_csv("labs/qc-run-results-synthetic.csv")}
    q1_values = [float(qc["Q1"][f"rep{i}"]) for i in range(1, 6)]
    q1_mean = calc("mean", [q1_values])
    q1_sd = calc("sample_sd", q1_values)
    assert q1_mean == pytest.approx(22.0)
    assert q1_sd == pytest.approx(2.0)
    assert q1_mean + 2 * q1_sd == pytest.approx(26.0)
    assert qc["Q4"]["rep5"] == ""
    assert qc["Q4"]["batch_decision"] == "reject"

    competency = {row["staff_id"]: row for row in load_csv("labs/competency-training-matrix-synthetic.csv")}
    assert set(competency) == {f"S{i}" for i in range(1, 9)}
    s1 = competency["S1"]
    weighted = calc(
        "weighted",
        [float(s1["observer_score"]), float(s1["quiz_score"]), float(s1["blind_sample_score"])],
    )
    assert weighted == pytest.approx(85.5)
    assert competency["S3"]["blind_sample_score"] == ""
    assert competency["S3"]["assessor_independent"] == "no"
    completed = sum(int(row["completed"]) for row in competency.values())
    required = sum(int(row["required"]) for row in competency.values())
    assert (required, completed) == (8, 6)
    overdue_open = [
        row["staff_id"]
        for row in competency.values()
        if row["completed"] == "0" and row["due_date"] < "2026-07-14"
    ]
    assert overdue_open == ["S3", "S7"]


def audit_row(row: dict[str, str]) -> dict[str, float | str]:
    present = float(row["evidence_items_present"])
    required = float(row["evidence_items_required"])
    return {
        "record_completeness": float(row["record_completeness_pct"]),
        "sop": row["sop_effective_current"],
        "equipment": row["equipment_calibrated"],
        "qc": row["qc_batch_accepted"],
        "deviation": row["open_major_deviation"],
        "capa": row["capa_effectiveness_verified"],
        "competency": row["competency_current"],
        "evidence": present / required * 100.0,
    }


def failed_gates(values: dict[str, float | str]) -> set[str]:
    failures: set[str] = set()
    if float(values["record_completeness"]) < 90.0:
        failures.add("record_completeness")
    if values["sop"] != "yes":
        failures.add("sop")
    if values["equipment"] != "yes":
        failures.add("equipment")
    if values["qc"] != "yes":
        failures.add("qc")
    if values["deviation"] != "no":
        failures.add("open_major_deviation")
    if values["capa"] != "yes":
        failures.add("capa")
    if values["competency"] != "yes":
        failures.add("competency")
    if float(values["evidence"]) < 90.0:
        failures.add("evidence")
    return failures


def test_rehearsal_and_project_candidates_recalculate_and_screen():
    rehearsal = {
        row["candidate_id"]: audit_row(row)
        for row in load_csv("assignments/quality-audit-rehearsal.csv")
    }
    assert set(rehearsal) == {"R1", "R2"}
    assert rehearsal["R1"]["evidence"] == pytest.approx(100.0)
    assert failed_gates(rehearsal["R1"]) == set()
    assert rehearsal["R2"]["evidence"] == pytest.approx(81.25)
    assert failed_gates(rehearsal["R2"]) == {
        "record_completeness",
        "qc",
        "open_major_deviation",
        "capa",
        "evidence",
    }

    candidates = {
        row["candidate_id"]: audit_row(row)
        for row in load_csv("assignments/quality-audit-candidates.csv")
    }
    assert set(candidates) == {"P1", "P2", "P3", "P4"}
    assert candidates["P1"]["evidence"] == pytest.approx(93.75)
    assert failed_gates(candidates["P1"]) == set()
    assert candidates["P2"]["evidence"] == pytest.approx(100.0)
    assert failed_gates(candidates["P2"]) == {"open_major_deviation"}
    assert candidates["P3"]["evidence"] == pytest.approx(87.5)
    assert failed_gates(candidates["P3"]) == {"sop", "competency", "evidence"}
    assert candidates["P4"]["evidence"] == pytest.approx(100.0)
    assert failed_gates(candidates["P4"]) == {"equipment"}

    worked = (COURSE / "assignments/quality-audit-worked-example.md").read_text(encoding="utf-8")
    for number in ("95", "100", "85", "81.25", "92", "93.75", "96", "90", "87.5", "98", "14", "16"):
        assert number in worked, number


def test_sources_are_link_only_and_specific():
    for sid in SOURCE_IDS:
        source = REGISTRY[sid]
        assert source["url"].startswith("https://"), sid
        assert source["accessed_at"] == "2027-01-01", sid
        assert source["third_party_notes"], sid
        assert source["mapped_courses"] == [CID], sid
    assert REGISTRY["lqs-ascp-mb-content-guideline"]["reuse_mode"] == "link-only-comparator"
    assert REGISTRY["lqs-ecfr-21cfr58"]["reuse_mode"] == "link-only-reference"
    assert REGISTRY["lqs-ecfr-42cfr493"]["reuse_mode"] == "link-only-reference"
    assert REGISTRY["lqs-ecfr-21cfr11"]["reuse_mode"] == "link-only-reference"
    assert "WHO" in REGISTRY["lqs-who-lqms-handbook"]["license"]
    assert "https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-58" == (
        REGISTRY["lqs-ecfr-21cfr58"]["url"]
    )
    assert "https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-G/part-493" == (
        REGISTRY["lqs-ecfr-42cfr493"]["url"]
    )


def test_syllabus_scope_crosswalk_and_readings_state_limits():
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.1.0." in syllabus
    assert len(re.findall(r"\w+", syllabus)) >= 100
    assert "ASCP" in syllabus
    assert "https://www.ascp.org/boc/explore-credentials/view-all-credentials/MB" in syllabus
    assert "https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-58" in syllabus
    assert "https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-G/part-493" in syllabus
    assert len(re.findall(r"^\| [1-9]|^\| 1[0-4] ", syllabus, flags=re.MULTILINE)) >= 14
    for term in ("not legal advice", "no claim of CLIA, GLP", "non-operational", "synthetic"):
        assert term.casefold() in syllabus.casefold(), term

    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    for heading in ("## Covered", "## Shallow", "## Absent", "## Deferred"):
        assert heading in crosswalk
    for term in ("No physical", "not a substitute", "link-only", "synthetic", "not legal advice"):
        assert term.casefold() in crosswalk.casefold(), term

    for module in MANIFEST["modules"]:
        text = (COURSE / module["lessons"][0]["reading"]).read_text(encoding="utf-8")
        assert "synthetic" in text.casefold()
        assert "does not establish" in text.casefold() or "does not validate" in text.casefold()
        paragraphs = [
            " ".join(p.split())
            for p in re.split(r"\n\s*\n", text)
            if len(p.split()) >= 35
        ]
        assert len(paragraphs) == len(set(paragraphs)), module["lessons"][0]["reading"]
