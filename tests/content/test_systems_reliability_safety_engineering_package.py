"""Systems Reliability and Safety Engineering 0.1.0 package validation, provenance, CSV checks, and independent recalculations."""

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
COURSE = ROOT / "content/courses/systems-reliability-safety-engineering"
CID = "systems-reliability-safety-engineering"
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
FRAGMENT_PATH = Path("/tmp/wave25/fragments/systems-reliability-safety-engineering-sources.json")


def _load_source_records() -> dict[str, dict]:
    records = {
        source["id"]: source
        for source in json.loads(
            (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
        )["sources"]
    }
    if FRAGMENT_PATH.is_file():
        fragment = json.loads(FRAGMENT_PATH.read_text(encoding="utf-8"))
        for source in fragment["sources"] if isinstance(fragment, dict) else fragment:
            records.setdefault(source["id"], source)
    return records


REGISTRY = _load_source_records()

SOURCE_IDS = {
    f"{CID}-ref-nist-apr",
    f"{CID}-ref-nist-basic-reliability",
    f"{CID}-ref-nist-pmc",
    f"{CID}-ref-mit-16-842",
    f"{CID}-ref-mit-18-05",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def fmt(value: float, unit: str = "") -> str:
    return f"{value:.12g}" + (f" {unit}" if unit else "")


def calc(family: str, p: list) -> float:
    if family == "exp_rel":
        lam, t = p
        return math.exp(-lam * t)
    if family == "exp_unrel":
        lam, t = p
        return 1.0 - math.exp(-lam * t)
    if family == "mttf":
        (lam,) = p
        return 1.0 / lam
    if family == "weibull_r":
        t, eta, beta = p
        return math.exp(-((t / eta) ** beta))
    if family == "weibull_haz":
        beta, eta, t = p
        return (beta / eta) * ((t / eta) ** (beta - 1.0))
    if family == "series":
        values = p[0] if len(p) == 1 and isinstance(p[0], list) else p
        result = 1.0
        for value in values:
            result *= value
        return result
    if family == "parallel":
        values = p[0] if len(p) == 1 and isinstance(p[0], list) else p
        result = 1.0
        for value in values:
            result *= 1.0 - value
        return 1.0 - result
    if family == "kofn":
        n, k, r = p
        return sum(
            math.comb(n, i) * (r ** i) * ((1.0 - r) ** (n - i))
            for i in range(k, n + 1)
        )
    if family == "product":
        a, b, c = p
        return a * b * c
    if family == "mul2":
        a, b = p
        return a * b
    if family == "or_gate":
        values = p[0] if len(p) == 1 and isinstance(p[0], list) else p
        result = 1.0
        for value in values:
            result *= 1.0 - value
        return 1.0 - result
    if family == "ccf_unrel":
        q_ind, beta = p
        return (1.0 - beta) * (q_ind ** 2) + beta * q_ind
    if family == "q_squared":
        (q_ind,) = p
        return q_ind ** 2
    if family == "pct":
        value, total = p
        return value / total * 100.0
    if family == "availability":
        lam, mu = p
        return mu / (lam + mu)
    if family == "mttr":
        (mu,) = p
        return 1.0 / mu
    if family == "delay_failures":
        lam, t = p
        return lam * t
    if family == "threshold":
        baseline, rate, interval = p
        return baseline + rate * interval
    if family == "rpn":
        s, o, d = p
        return s * o * d
    if family == "criticality":
        lam, t, s = p
        return lam * t * s
    if family == "lopa_pfd":
        values = p[0] if len(p) == 1 and isinstance(p[0], list) else p
        result = 1.0
        for value in values:
            result *= value
        return result
    if family == "rrf":
        values = p[0] if len(p) == 1 and isinstance(p[0], list) else p
        result = 1.0
        for value in values:
            result *= value
        return 1.0 / result
    if family == "hep_combined":
        h1, h2 = p
        return 1.0 - (1.0 - h1) * (1.0 - h2)
    if family == "hep_recovery":
        hep, p_rec = p
        return hep * (1.0 - p_rec)
    if family == "poisson_cdf":
        s, mean = p
        return sum(math.exp(-mean) * mean ** k / math.factorial(k) for k in range(s + 1))
    if family == "poisson_pmf":
        k, mean = p
        return math.exp(-mean) * mean ** k / math.factorial(k)
    if family == "safety_stock":
        s, rate, lead = p
        return s - rate * lead
    if family == "maint_downtime":
        a, b, c, d = p
        return a * b + c * d
    if family == "subtract":
        total, part = p
        return total - part
    if family == "sum2":
        a, b = p
        return a + b
    if family == "mean":
        values = p[0] if len(p) == 1 and isinstance(p[0], list) else p
        return sum(values) / len(values)
    raise AssertionError(f"Unknown family: {family}")


NUM_CASES = [
    (f"{CID}-1:exponential-reliability", "exp_rel", [0.002, 250]),
    (f"{CID}-1:mttf-constant-rate", "mttf", [0.0025]),
    (f"{CID}-2:weibull-reliability", "weibull_r", [600, 1200, 2.0]),
    (f"{CID}-2:weibull-hazard", "weibull_haz", [2.0, 500, 1000]),
    (f"{CID}-3:series-reliability", "series", [[0.98, 0.95, 0.99]]),
    (f"{CID}-3:kofn-reliability", "kofn", [3, 2, 0.9]),
    (f"{CID}-4:and-gate-probability", "product", [0.1, 0.2, 0.4]),
    (f"{CID}-4:or-gate-probability", "or_gate", [[0.05, 0.08]]),
    (f"{CID}-5:beta-factor-unreliability", "ccf_unrel", [0.05, 0.1]),
    (f"{CID}-5:alpha-factor-share", "pct", [10, 50]),
    (f"{CID}-6:steady-state-availability", "availability", [0.002, 0.1]),
    (f"{CID}-6:mttr-hours", "mttr", [0.08]),
    (f"{CID}-7:expected-failures-interval", "delay_failures", [0.005, 400]),
    (f"{CID}-7:condition-threshold", "threshold", [1.5, 0.02, 60]),
    (f"{CID}-8:rpn-score", "rpn", [9, 4, 5]),
    (f"{CID}-8:criticality-score", "criticality", [0.0005, 1000, 8]),
    (f"{CID}-9:lopa-pfd-total", "lopa_pfd", [[0.05, 0.02]]),
    (f"{CID}-9:lopa-rrf", "rrf", [[0.1, 0.02]]),
    (f"{CID}-10:combined-hep", "hep_combined", [0.01, 0.02]),
    (f"{CID}-10:recovery-adjusted-hep", "hep_recovery", [0.02, 0.4]),
    (f"{CID}-11:poisson-fill-rate", "poisson_cdf", [3, 2.0]),
    (f"{CID}-11:safety-stock", "safety_stock", [4, 5, 0.6]),
    (f"{CID}-12:evidence-completeness", "pct", [18, 24]),
    (f"{CID}-12:missing-evidence-items", "subtract", [20, 14]),
    (f"{CID}-13:supported-claim-share", "pct", [9, 12]),
    (f"{CID}-13:unsupported-evidence-items", "sum2", [4, 3]),
    (f"{CID}-14:integrated-completeness", "pct", [26, 32]),
    (f"{CID}-14:joint-readiness-product", "mul2", [0.90, 0.95]),
]

VARIANT_CASES = [
    (f"{CID}-1:exponential-reliability", "v1", "exp_rel", [0.0015, 400]),
    (f"{CID}-1:exponential-reliability", "v2", "exp_rel", [0.003, 100]),
    (f"{CID}-2:weibull-reliability", "v1", "weibull_r", [500, 1000, 3.0]),
    (f"{CID}-2:weibull-reliability", "v2", "weibull_r", [600, 800, 2.0]),
    (f"{CID}-3:series-reliability", "v1", "series", [[0.99, 0.97, 0.98]]),
    (f"{CID}-3:series-reliability", "v2", "series", [[0.95, 0.92, 0.97]]),
    (f"{CID}-4:and-gate-probability", "v1", "product", [0.2, 0.3, 0.5]),
    (f"{CID}-4:and-gate-probability", "v2", "product", [0.05, 0.4, 0.5]),
    (f"{CID}-5:beta-factor-unreliability", "v1", "ccf_unrel", [0.10, 0.1]),
    (f"{CID}-5:beta-factor-unreliability", "v2", "ccf_unrel", [0.04, 0.2]),
    (f"{CID}-6:steady-state-availability", "v1", "availability", [0.005, 0.1]),
    (f"{CID}-6:steady-state-availability", "v2", "availability", [0.01, 0.09]),
    (f"{CID}-7:expected-failures-interval", "v1", "delay_failures", [0.002, 750]),
    (f"{CID}-7:expected-failures-interval", "v2", "delay_failures", [0.0008, 500]),
    (f"{CID}-8:rpn-score", "v1", "rpn", [8, 5, 4]),
    (f"{CID}-8:rpn-score", "v2", "rpn", [7, 4, 3]),
    (f"{CID}-9:lopa-pfd-total", "v1", "lopa_pfd", [[0.04, 0.05]]),
    (f"{CID}-9:lopa-pfd-total", "v2", "lopa_pfd", [[0.02, 0.04]]),
    (f"{CID}-10:combined-hep", "v1", "hep_combined", [0.02, 0.03]),
    (f"{CID}-10:combined-hep", "v2", "hep_combined", [0.005, 0.01]),
    (f"{CID}-11:poisson-fill-rate", "v1", "poisson_cdf", [2, 1.5]),
    (f"{CID}-11:poisson-fill-rate", "v2", "poisson_cdf", [4, 3.0]),
    (f"{CID}-12:evidence-completeness", "v1", "pct", [17, 25]),
    (f"{CID}-12:evidence-completeness", "v2", "pct", [19, 20]),
    (f"{CID}-13:supported-claim-share", "v1", "pct", [8, 10]),
    (f"{CID}-13:supported-claim-share", "v2", "pct", [14, 20]),
    (f"{CID}-14:integrated-completeness", "v1", "pct", [28, 35]),
    (f"{CID}-14:integrated-completeness", "v2", "pct", [22, 25]),
]

DI_EXPECTED = {
    (f"{CID}-1:field-log", "reliability"): ("exp_rel", [0.003, 200]),
    (f"{CID}-1:field-log", "unreliability"): ("exp_unrel", [0.003, 200]),
    (f"{CID}-2:life-test", "failed_fraction"): ("pct", [4, 6]),
    (f"{CID}-2:life-test", "censored_fraction"): ("pct", [2, 6]),
    (f"{CID}-3:rbd-subsystem", "pair_reliability"): ("parallel", [[0.8, 0.8]]),
    (f"{CID}-3:rbd-subsystem", "system_reliability"): ("mul2", [0.95, 0.96]),
    (f"{CID}-4:fault-tree-simple", "and_top"): ("mul2", [0.02, 0.05]),
    (f"{CID}-4:fault-tree-simple", "or_top"): ("or_gate", [[0.01, 0.01, 0.01]]),
    (f"{CID}-5:ccf-pair", "ccf_unreliability"): ("ccf_unrel", [0.02, 0.15]),
    (f"{CID}-5:ccf-pair", "independent_unreliability"): ("q_squared", [0.02]),
    (f"{CID}-6:availability-state", "availability"): ("availability", [0.01, 0.04]),
    (f"{CID}-6:availability-state", "mttr"): ("mttr", [0.04]),
    (f"{CID}-7:maintenance-compare", "downtime_a"): ("mul2", [14, 6]),
    (f"{CID}-7:maintenance-compare", "downtime_b"): ("maint_downtime", [4, 3, 3, 6]),
    (f"{CID}-8:fmea-table", "rpn_a"): ("rpn", [9, 4, 5]),
    (f"{CID}-8:fmea-table", "rpn_b"): ("rpn", [7, 8, 5]),
    (f"{CID}-9:lopa-case", "mitigated_frequency"): ("product", [0.2, 0.1, 0.05]),
    (f"{CID}-9:lopa-case", "rrf"): ("rrf", [[0.1, 0.05]]),
    (f"{CID}-10:human-steps", "combined_hep"): ("hep_combined", [0.02, 0.05]),
    (f"{CID}-10:human-steps", "effective_hep_b"): ("hep_recovery", [0.05, 0.5]),
    (f"{CID}-11:spares-demand", "pmf_at_2"): ("poisson_pmf", [2, 2]),
    (f"{CID}-11:spares-demand", "fill_rate"): ("poisson_cdf", [3, 2]),
    (f"{CID}-11:ss-safety-stock", "mean_demand"): ("mean", [[2, 3, 5, 2]]),
    (f"{CID}-11:ss-safety-stock", "safety_stock"): ("safety_stock", [3, 3, 0.5]),
    (f"{CID}-12:software-register", "trace_pct"): ("pct", [15, 20]),
    (f"{CID}-12:software-register", "verified_pct"): ("pct", [4, 6]),
    (f"{CID}-13:assurance-map", "linked_pct"): ("pct", [18, 24]),
    (f"{CID}-13:assurance-map", "unresolved"): ("subtract", [24, 18]),
    (f"{CID}-14:integrated-audit", "completeness"): ("pct", [24, 30]),
    (f"{CID}-14:integrated-audit", "open_gaps"): ("subtract", [30, 24]),
    (f"{CID}-14:candidate-screen", "p1_pct"): ("pct", [18, 20]),
    (f"{CID}-14:candidate-screen", "p2_pct"): ("pct", [24, 30]),
}


def test_package_inventory_provenance_sources_and_schema():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "Systems Reliability and Safety Engineering"
    assert MANIFEST["domain"] == "Systems and industrial engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.1.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["schema_version"] == "1.0"
    assert len(MANIFEST) == 29
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["workload"]["estimated_hours_per_week"] is None
    assert MANIFEST["content_origin"]["kind"] == "original"
    assert any("AI-assisted" in item for item in MANIFEST["content_origin"]["modifications"])
    assert set(MANIFEST["prerequisites"]["course_ids"]) == {
        "statistics",
        "engineering-design-experimental-methods",
    }
    assert set(MANIFEST["prerequisites"]["recommended_course_ids"]) == {
        "feedback-control",
        "nuclear-engineering",
    }
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert len(MANIFEST["modules"]) == 7
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 42
    assert len(MANIFEST["assessments"]) == 16

    all_lessons = []
    for module_index, module in enumerate(MANIFEST["modules"], start=1):
        assert module["id"] == f"{CID}-module-{module_index}"
        assert len(module["lessons"]) == 2
        assert set(module["source_ids"]) <= SOURCE_IDS
        for lesson in module["lessons"]:
            all_lessons.append(lesson)
            lesson_number = lesson["id"].rsplit("-", 1)[-1]
            assert lesson["id"] == f"{CID}-{lesson_number}"
            assert len(lesson["objectives"]) == 3
            assert len(lesson["card_ids"]) == 4
            assert lesson["reading"].startswith("modules/")
            text = (COURSE / lesson["reading"]).read_text(encoding="utf-8")
            assert len(re.findall(r"\w+", text)) >= 400, lesson["reading"]
            assert text.count("$$") >= 2 and text.count("$$") % 2 == 0, lesson["reading"]
            assert "## Fully worked example" in text, lesson["reading"]
            assert "## Limits" in text, lesson["reading"]
            assert "## Sources" in text, lesson["reading"]
            assert "## Learning objectives" in text, lesson["reading"]
    assert len(all_lessons) == 14
    assert len({lesson["id"] for lesson in all_lessons}) == 14
    assert sorted(lesson["id"] for lesson in all_lessons) == sorted(
        f"{CID}-{n}" for n in range(1, 15)
    )
    module_files = sorted((COURSE / "modules").glob("*.md"))
    assert len(module_files) == 14
    assert all(re.match(r"^\d{2}-[a-z0-9-]+\.md$", path.name) for path in module_files)

    guide_path = COURSE / "assignments/systems-reliability-audit-project-guide.md"
    guide_text = guide_path.read_text(encoding="utf-8")
    assert "## Project deliverables" in guide_text
    assert all(f"## Milestone M{n}:" in guide_text for n in range(1, 6))
    assert "## Fully worked example" in guide_text
    assert "## Limits" in guide_text
    assert "## Project self-assessment milestones" in guide_text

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
    assert sum(q["points"] for q in BANK.values()) == 264
    assert sum("randomization" in q for q in BANK.values()) == 14
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 28

    for q in BANK.values():
        if q["type"] == "multiple_select":
            assert 1 <= len(q["solution_spec"]["answer"]) < len(q["options"]), q["id"]
        if q["type"] == "numeric":
            parse_unit(q["solution_spec"]["unit"])
            assert 0 < q["solution_spec"]["tolerance"] < abs(q["solution_spec"]["answer"]), q["id"]
    for qid in BANK:
        if "randomization" in BANK[qid]:
            forms = assignment_form_ids([BANK[qid]])
            assert forms == ["base", "v1", "v2"], qid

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
        assert card["objective_ids"]

    assert len(CASES) == 6
    milestone_ids = {c["id"] for c in CASES if ":project-m" in c["id"]}
    assert len(milestone_ids) == 5
    assert f"{CID}:case" in {c["id"] for c in CASES}
    for case in CASES:
        assert case["mode"] == "self-assessment"
        assert len(case["rubric"]) >= 3
        assert sum(criterion["points"] for criterion in case["rubric"]) == 0
        assert all(criterion["levels"] == [] for criterion in case["rubric"])

    assert len(SOURCE_MAP["modules"]) == 7
    source_map_modules = {
        entry["module_id"]: set(entry["source_ids"]) for entry in SOURCE_MAP["modules"]
    }
    assert source_map_modules == {
        module["id"]: set(module["source_ids"]) for module in MANIFEST["modules"]
    }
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
        "certification",
        "sil",
        "not legal",
        "does not validate a real system",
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
    assert sum(a["points"] for a in question_assessments) == 264
    referenced = {qid for a in question_assessments for qid in a["question_ids"]}
    assert referenced == set(BANK)

    project = assessments[f"{CID}-integrative-project"]
    assert project["type"] == "project"
    assert (project["mode"], project["points"], project["question_ids"]) == ("self-assessment", 0, [])
    case = assessments[f"{CID}-case"]
    assert case["type"] == "case"
    assert (case["mode"], case["points"], case["question_ids"]) == ("self-assessment", 0, [])

    weeks = {week["week"]: week for week in MANIFEST["duration"]["weeks"]}
    assert sorted(weeks) == list(range(1, 15))
    for week in range(1, 15):
        assert weeks[week]["lesson_ids"] == [f"{CID}-{week}"]
    assert weeks[13]["assessment_ids"] == [f"{CID}-13-lab"]
    assert weeks[14]["assessment_ids"] == [
        f"{CID}-project-rehearsal-practice",
        project["id"],
        case["id"],
    ]
    rehearsal = assessments[f"{CID}-project-rehearsal-practice"]
    assert set(next(
        lesson["question_ids"]
        for module in MANIFEST["modules"]
        for lesson in module["lessons"]
        if lesson["id"] == f"{CID}-14"
    )) <= set(rehearsal["question_ids"])

    milestone_ids = {c["id"] for c in CASES if ":project-m" in c["id"]}
    assert milestone_ids == {
        f"{CID}:project-m1-inventory",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
    }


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
            f"{CID}-2:life-data-review",
            f"{CID}-4:fault-tree-review",
            f"{CID}-10:human-review",
            f"{CID}-12:software-review",
        ],
    )


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (
                f"{CID}-3:parallel-pair-expression",
                "2*r-r**2",
                "r**2",
            ),
            (
                f"{CID}-7:expected-failures-expression",
                "T*lam",
                "lam/T",
            ),
        ],
        [f"{CID}-5:beta-review-graph", f"{CID}-8:criticality-review-graph"],
        symbolic_points=3.0,
        graph_points=4.0,
    )


def test_synthetic_csv_labs_recalculate_and_preserve_missing_values():
    failure_rows = load_csv("labs/failure-repair-log-synthetic.csv")
    assets = {row["asset_id"]: row for row in failure_rows}
    assert set(assets) == {f"U{i}" for i in range(1, 7)}
    failures = [row for row in failure_rows if row["event_type"] == "failure"]
    censored = [row for row in failure_rows if row["censored"] == "yes"]
    assert len(failures) == 4 and len(censored) == 2
    assert sum(float(row["operating_hours"]) for row in failure_rows) == pytest.approx(2100.0)
    assert sum(float(row["repair_hours"]) for row in failures) == pytest.approx(15.0)
    assert sum(float(row["downtime_hours"]) for row in failures) == pytest.approx(22.0)
    assert 22.0 / 4 == pytest.approx(5.5)
    assert all(row["repair_hours"] == "" and row["downtime_hours"] == "" for row in censored)

    fmea_rows = load_csv("labs/fmea-worksheet-synthetic.csv")
    modes = {row["failure_mode"]: row for row in fmea_rows}
    assert set(modes) == {
        "FM1 bearing wear",
        "FM2 seal leak",
        "FM3 sensor drift",
        "FM4 pump seizure",
        "FM5 coupling fatigue",
    }
    for row in fmea_rows:
        expected_rpn = int(row["severity"]) * int(row["occurrence"]) * int(row["detection"])
        assert int(row["rpn"]) == expected_rpn
        assert calc("rpn", [int(row["severity"]), int(row["occurrence"]), int(row["detection"])]) == expected_rpn
    assert int(modes["FM1 bearing wear"]["severity"]) > int(modes["FM2 seal leak"]["severity"])
    assert int(modes["FM1 bearing wear"]["rpn"]) < int(modes["FM2 seal leak"]["rpn"])

    spares_rows = load_csv("labs/spares-demand-history-synthetic.csv")
    assert len(spares_rows) == 6
    assert sum(int(row["demand_units"]) for row in spares_rows) == 15
    assert 15 / 6 == pytest.approx(2.5)
    assert sum(int(row["replenishment_units"]) for row in spares_rows) == 11
    stockout_periods = []
    for row in spares_rows:
        before = int(row["stock_before"])
        demand = int(row["demand_units"])
        replenishment = int(row["replenishment_units"])
        after = int(row["stock_after"])
        assert before - demand + replenishment == after, row["period"]
        if before < demand:
            stockout_periods.append(row["period"])
    assert stockout_periods == ["P3", "P5"]

    assurance_rows = load_csv("labs/assurance-evidence-register-synthetic.csv")
    assert len(assurance_rows) == 8
    statuses = [row["status"] for row in assurance_rows]
    assert statuses.count("accepted") == 5
    assert statuses.count("partial") == 2
    assert statuses.count("missing") == 1
    assert sum(row["independent_review"] == "yes" for row in assurance_rows) == 5
    assert sum(row["open_defeater"] == "yes" for row in assurance_rows) == 3
    assert 5 / 8 * 100 == pytest.approx(62.5)


def audit_row(row: dict[str, str]) -> dict[str, float | str]:
    present = float(row["evidence_items_present"])
    required = float(row["evidence_items_required"])
    return {
        "evidence": present / required * 100.0,
        "reliability": row["reliability_screen_pass"],
        "safety": row["safety_screen_pass"],
        "maintenance": row["maintenance_screen_pass"],
        "spares": row["spares_screen_pass"],
        "software": row["software_evidence_pass"],
        "open_defeater": row["open_defeater"],
    }


def failed_gates(values: dict[str, float | str]) -> set[str]:
    failures: set[str] = set()
    if float(values["evidence"]) < 85.0:
        failures.add("evidence")
    if values["reliability"] != "yes":
        failures.add("reliability")
    if values["safety"] != "yes":
        failures.add("safety")
    if values["maintenance"] != "yes":
        failures.add("maintenance")
    if values["spares"] != "yes":
        failures.add("spares")
    if values["software"] != "yes":
        failures.add("software")
    if values["open_defeater"] != "no":
        failures.add("open_defeater")
    return failures


def test_rehearsal_and_project_candidates_recalculate_and_screen():
    rehearsal = {
        row["candidate_id"]: audit_row(row)
        for row in load_csv("assignments/reliability-audit-rehearsal.csv")
    }
    assert set(rehearsal) == {"R1", "R2"}
    assert rehearsal["R1"]["evidence"] == pytest.approx(93.75)
    assert failed_gates(rehearsal["R1"]) == set()
    assert rehearsal["R2"]["evidence"] == pytest.approx(75.0)
    assert failed_gates(rehearsal["R2"]) == {
        "evidence",
        "reliability",
        "maintenance",
        "software",
        "open_defeater",
    }

    candidates = {
        row["candidate_id"]: audit_row(row)
        for row in load_csv("assignments/reliability-audit-candidates.csv")
    }
    assert set(candidates) == {"P1", "P2", "P3", "P4"}
    assert candidates["P1"]["evidence"] == pytest.approx(90.0)
    assert failed_gates(candidates["P1"]) == set()
    assert candidates["P2"]["evidence"] == pytest.approx(100.0)
    assert failed_gates(candidates["P2"]) == {"safety", "open_defeater"}
    assert candidates["P3"]["evidence"] == pytest.approx(80.0)
    assert failed_gates(candidates["P3"]) == {"maintenance", "evidence"}
    assert candidates["P4"]["evidence"] == pytest.approx(100.0)
    assert failed_gates(candidates["P4"]) == {"reliability"}

    worked = (COURSE / "assignments/systems-reliability-audit-project-guide.md").read_text(encoding="utf-8")
    for number in ("15", "16", "93.75", "12", "75", "18", "20", "90", "80", "100"):
        assert number in worked, number


def test_sources_are_link_only_and_specific():
    expected_urls = {
        f"{CID}-ref-nist-apr": "https://www.itl.nist.gov/div898/handbook/apr/apr.htm",
        f"{CID}-ref-nist-basic-reliability": "https://www.itl.nist.gov/div898/handbook/apr/section1/apr12.htm",
        f"{CID}-ref-nist-pmc": "https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm",
        f"{CID}-ref-mit-16-842": "https://ocw.mit.edu/courses/16-842-fundamentals-of-systems-engineering-fall-2015/pages/syllabus/",
        f"{CID}-ref-mit-18-05": "https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/",
    }
    for sid, url in expected_urls.items():
        source = REGISTRY[sid]
        assert source["url"] == url, sid
        assert source["url"].startswith("https://"), sid
        assert source["accessed_at"] == "2027-01-01", sid
        assert source["third_party_notes"], sid
        assert source["mapped_courses"] == [CID], sid
        assert source["reuse_mode"] in {"link-only-reference", "link-only-comparator"}, sid
    assert REGISTRY[f"{CID}-ref-nist-apr"]["reuse_mode"] == "link-only-reference"
    assert REGISTRY[f"{CID}-ref-mit-16-842"]["reuse_mode"] == "link-only-comparator"


def test_syllabus_scope_crosswalk_and_readings_state_limits():
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.1.0." in syllabus
    assert len(re.findall(r"\w+", syllabus)) >= 100
    for url in (
        "https://www.itl.nist.gov/div898/handbook/apr/apr.htm",
        "https://www.itl.nist.gov/div898/handbook/apr/section1/apr12.htm",
        "https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm",
        "https://ocw.mit.edu/courses/16-842-fundamentals-of-systems-engineering-fall-2015/pages/syllabus/",
        "https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/",
    ):
        assert url in syllabus, url
    assert len(re.findall(r"^\| [1-9]|^\| 1[0-4] ", syllabus, flags=re.MULTILINE)) >= 14
    for term in ("unreviewed", "formative-only", "non-operational", "synthetic", "not legal", "no claim of sil"):
        assert term.casefold() in syllabus.casefold(), term

    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    for heading in ("## Covered", "## Shallow", "## Absent", "## Deferred", "## Comparator note"):
        assert heading in crosswalk
    for term in ("dry-lab", "not a substitute", "link-only", "synthetic", "does not validate a real system"):
        assert term.casefold() in crosswalk.casefold(), term

    for module in MANIFEST["modules"]:
        for lesson in module["lessons"]:
            text = (COURSE / lesson["reading"]).read_text(encoding="utf-8")
            assert "synthetic" in text.casefold()
            assert "does not establish" in text.casefold() or "does not validate" in text.casefold()
            paragraphs = [
                " ".join(p.split())
                for p in re.split(r"\n\s*\n", text)
                if len(p.split()) >= 35
            ]
            assert len(paragraphs) == len(set(paragraphs)), lesson["reading"]
