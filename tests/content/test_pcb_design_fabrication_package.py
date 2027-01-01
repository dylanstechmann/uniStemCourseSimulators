"""PCB Design, Fabrication and Hardware Bring-Up 0.1.0 package, provenance, CSV, and recalculations."""

from __future__ import annotations

import csv
import json
import math
import re
from collections import Counter
from pathlib import Path

import jsonschema
import pytest
from referencing import Registry, Resource

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.units import parse_unit
from courselab.variants import resolve_variant
from tests.content._symbolic_graph_helpers import (
    assert_structured_rubric_items,
    assert_symbolic_and_graph_items,
)

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/pcb-design-fabrication"
CID = "pcb-design-fabrication"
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

SOURCE_IDS = {
    "pcbdf-mit-ocw-6-002",
    "pcbdf-mit-ocw-6-071j",
    "pcbdf-mit-ocw-6-111",
    "pcbdf-kicad-docs",
    "pcbdf-ucamco-gerber",
    "pcbdf-ipc-standards",
    "pcbdf-oshwa",
    "pcbdf-cern-ohl",
    "pcbdf-nist-sematech-mpc",
    "pcbdf-ecfr-fcc-part-15",
}


def load_csv(relative: str) -> list[dict[str, str]]:
    with (COURSE / relative).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def fmt(value: float, unit: str = "") -> str:
    return f"{value:.12g}" + (f" {unit}" if unit else "")


def z0_microstrip(er: float, h: float, w: float, t: float) -> float:
    return (87 / math.sqrt(er + 1.41)) * math.log(5.98 * h / (0.8 * w + t))


def z0_stripline(er: float, b: float, w: float) -> float:
    return (60 / math.sqrt(er)) * math.log(4 * b / (0.67 * math.pi * w))


def er_eff(er: float, h: float, w: float) -> float:
    return (er + 1) / 2 + (er - 1) / 2 / math.sqrt(1 + 12 * h / w)


def tpd(er: float) -> float:
    return 3.3356 * math.sqrt(er)


def copper_width_mm(current_a: float, rise_k: float, thickness_mil: float = 1.378) -> float:
    area_mil2 = (current_a / (0.048 * rise_k ** 0.44)) ** (1 / 0.725)
    return area_mil2 / thickness_mil * 0.0254


def skin_depth_um(frequency_hz: float) -> float:
    return math.sqrt(1 / (math.pi * frequency_hz * 4 * math.pi * 1e-7 * 5.8e7)) * 1e6


def test_package_inventory_provenance_and_schema():
    assert MANIFEST["id"] == CID
    assert MANIFEST["title"] == "PCB Design, Fabrication and Hardware Bring-Up"
    assert MANIFEST["domain"] == "Electrical and computer engineering"
    assert MANIFEST["level"] == "Year 4"
    assert MANIFEST["version"] == "0.1.0"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["license"] == "CC-BY-4.0"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["review"]["reviewed_version"] is None
    assert MANIFEST["review"]["reviewers"] == []
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["content_origin"]["kind"] == "original"
    assert any("AI-assisted" in item for item in MANIFEST["content_origin"]["modifications"])

    assert MANIFEST["prerequisites"]["course_ids"] == ["circuits-1", "analog-electronics"]
    assert MANIFEST["prerequisites"]["recommended_course_ids"] == [
        "instrumentation-and-sensors",
        "materials-engineering-fabrication",
    ]
    assert MANIFEST["prerequisites"]["concurrent_course_ids"] == []
    assert len(MANIFEST["prerequisites"]["knowledge"]) >= 3

    assert MANIFEST["duration"]["instructional_weeks"] == 14
    assert len(MANIFEST["duration"]["weeks"]) == 14
    assert [week["week"] for week in MANIFEST["duration"]["weeks"]] == list(range(1, 15))
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["workload"]["estimated_hours_per_week"] is None

    assert len(MANIFEST["modules"]) == 14
    assert len(MANIFEST["outcomes"]) == 6
    assert len(MANIFEST["lesson_objectives"]) == 42
    assert len(MANIFEST["assessments"]) == 16
    assert len(MANIFEST["limitations"]) >= 5
    assert len(MANIFEST["intentionally_omitted"]) >= 4

    lessons = []
    guide = None
    for module in MANIFEST["modules"]:
        assert len(module["lessons"]) == 1
        lesson = module["lessons"][0]
        lessons.append(lesson)
        assert lesson["id"] == f"{CID}-{module['id'].rsplit('-', 1)[-1]}"
        assert len(lesson["objectives"]) == 3
        assert len(lesson["card_ids"]) == 4
        assert 5 <= len(lesson["question_ids"]) <= 7
        assert len(re.findall(r"\w+", lesson["worked_example"])) >= 35
        reading = COURSE / lesson["reading"]
        assert reading.is_file(), lesson["reading"]
        text = reading.read_text(encoding="utf-8")
        assert len(re.findall(r"\w+", text)) >= 700, lesson["reading"]
        assert text.count("$$") >= 4 and text.count("$$") % 2 == 0, lesson["reading"]
        assert re.search(r"^## Derivation", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Fully worked example", text, re.MULTILINE), lesson["reading"]
        assert re.search(r"^## Limits", text, re.MULTILINE), lesson["reading"]
        assert "## References" in text
        for source_id in module["source_ids"]:
            assert source_id in text, (module["id"], source_id)
        if lesson["reading"].startswith("assignments/"):
            guide = lesson
    assert len(lessons) == 14
    assert len({lesson["id"] for lesson in lessons}) == 14
    assert guide is not None and guide["id"] == f"{CID}-14"

    assert len(BANK) == 82
    assert Counter(q["type"] for q in BANK.values()) == {
        "numeric": 43,
        "single_choice": 14,
        "multiple_select": 14,
        "data_interpretation": 5,
        "structured": 2,
        "symbolic": 2,
        "graph": 2,
    }
    assert sum(len(q.get("randomization", {}).get("variants", [])) for q in BANK.values()) == 12
    assert sum("randomization" in q for q in BANK.values()) == 6
    assert len(CARDS) == 56
    assert len({card["id"] for card in CARDS}) == 56
    assert len(CASES) == 6
    assert len(SOURCE_MAP["modules"]) == 14

    for question in BANK.values():
        assert set(question["objective_ids"]) <= {
            objective["id"] for objective in MANIFEST["lesson_objectives"]
        }
        assert question["points"] > 0
        assert question["visibility"] == "public-practice-authoring"

    q_schema = json.loads(
        (ROOT / "content/schemas/question.schema.json").read_text(encoding="utf-8")
    )
    reg = Registry().with_resource(
        "urn:uni-stem-course-simulators:schema:question:1.1", Resource.from_contents(q_schema)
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
    ]:
        jsonschema.Draft202012Validator(
            json.loads((ROOT / "content/schemas" / schema_name).read_text(encoding="utf-8")),
            registry=reg,
        ).validate(document)


def test_objectives_cards_and_assessments_are_fully_wired():
    objective_ids = {objective["id"] for objective in MANIFEST["lesson_objectives"]}
    outcome_ids = {outcome["id"] for outcome in MANIFEST["outcomes"]}
    assert all(objective["course_outcome_ids"] for objective in MANIFEST["lesson_objectives"])
    assert all(
        set(objective["course_outcome_ids"]) <= outcome_ids
        for objective in MANIFEST["lesson_objectives"]
    )

    practiced = {oid for question in BANK.values() for oid in question["objective_ids"]}
    assert objective_ids <= practiced

    card_ids = {card["id"] for card in CARDS}
    for card in CARDS:
        assert card["lesson_id"] in {lesson["id"] for m in MANIFEST["modules"] for lesson in m["lessons"]}
        assert set(card["objective_ids"]) <= objective_ids
        assert len(card["front"]) >= 20 and len(card["back"]) >= 40
    for module in MANIFEST["modules"]:
        lesson = module["lessons"][0]
        assert set(lesson["card_ids"]) <= card_ids
        assert set(lesson["question_ids"]) <= set(BANK)
    for number in range(1, 15):
        assert len([c for c in CARDS if c["lesson_id"] == f"{CID}-{number}"]) == 4

    outcomes_covered = set()
    for assessment in MANIFEST["assessments"]:
        assert assessment["path"] in {
            "question-banks/practice.json",
            "rubrics/case-studio.json",
        }
        assert set(assessment["objective_ids"]) <= objective_ids | outcome_ids
        if assessment["question_ids"]:
            assert set(assessment["question_ids"]) <= set(BANK)
            assert assessment["points"] == sum(
                BANK[qid]["points"] for qid in assessment["question_ids"]
            ), assessment["id"]
        else:
            assert assessment["type"] in {"project", "case"}
            assert assessment["points"] == 0
        outcomes_covered |= set(assessment["objective_ids"]) & outcome_ids
    assert outcomes_covered == outcome_ids


def test_guided_project_route_and_case_milestones():
    assessments = {a["id"]: a for a in MANIFEST["assessments"]}
    project = assessments[f"{CID}-integrative-project"]
    assert project["type"] == "project"
    assert (project["mode"], project["points"], project["question_ids"]) == (
        "self-assessment",
        0,
        [],
    )
    case = assessments[f"{CID}-case"]
    assert case["type"] == "case" and case["points"] == 0

    guide = next(
        lesson
        for module in MANIFEST["modules"]
        for lesson in module["lessons"]
        if lesson["reading"].startswith("assignments/")
    )
    rehearsal = assessments[f"{CID}-project-rehearsal-practice"]
    assert rehearsal["mode"] == "practice"
    assert set(guide["question_ids"]) == set(rehearsal["question_ids"])
    assert rehearsal["points"] == sum(BANK[qid]["points"] for qid in guide["question_ids"])

    weeks = {week["week"]: week for week in MANIFEST["duration"]["weeks"]}
    assert guide["id"] in weeks[14]["lesson_ids"]
    assert {project["id"], case["id"], rehearsal["id"]} <= set(weeks[14]["assessment_ids"])

    milestones = {c["id"] for c in CASES if ":project-m" in c["id"]}
    assert milestones == {
        f"{CID}:project-m1-pipeline",
        f"{CID}:project-m2-rehearsal",
        f"{CID}:project-m3-candidates",
        f"{CID}:project-m4-sensitivity",
        f"{CID}:project-m5-scope",
    }
    for entry in CASES:
        assert entry["mode"] == "self-assessment"
        assert entry["objective_ids"]
        assert set(entry["objective_ids"]) <= {
            objective["id"] for objective in MANIFEST["lesson_objectives"]
        }
        assert len(entry["rubric"]) >= 3
        assert all(criterion["points"] == 0 for criterion in entry["rubric"])

    guide_text = (COURSE / guide["reading"]).read_text(encoding="utf-8")
    for milestone in ("M1", "M2", "M3", "M4", "M5"):
        assert f"**{milestone} " in guide_text
    assert "/api/v1/courses/pcb-design-fabrication/resources/assignments/bring-up-audit-rehearsal.csv" in guide_text
    assert "/api/v1/courses/pcb-design-fabrication/resources/assignments/bring-up-audit-candidates.csv" in guide_text


def test_source_provenance_is_link_only_and_current():
    used = {sid for module in MANIFEST["modules"] for sid in module["source_ids"]}
    assert used == SOURCE_IDS
    mapped = {sid for entry in SOURCE_MAP["modules"] for sid in entry["source_ids"]}
    assert mapped == SOURCE_IDS

    for module in MANIFEST["modules"]:
        entry = next(e for e in SOURCE_MAP["modules"] if e["module_id"] == module["id"])
        assert set(entry["source_ids"]) == set(module["source_ids"])
        assert entry["lesson_id"] == module["lessons"][0]["id"]
        assert entry["license"] == "CC-BY-4.0"
        assert entry["original_content"] is True
        assert entry["modifications"]

    for source_id in sorted(SOURCE_IDS):
        source = REGISTRY[source_id]
        assert source["reuse_mode"] in {"link-only-reference", "link-only-comparator"}
        assert source["permissions"] == {
            "linking": True,
            "quotation": False,
            "adaptation": False,
            "redistribution": False,
        }
        assert source["imported_assets"] == [] and source["checksum"] is None
        assert source["url"].startswith("https://")
        assert list(source["mapped_courses"]) == [CID]
        expected_modules = {
            module["id"] for module in MANIFEST["modules"] if source_id in module["source_ids"]
        }
        assert set(source["mapped_modules"]) == expected_modules, source_id

    assert "CC-BY-NC-SA-4.0" in REGISTRY["pcbdf-mit-ocw-6-002"]["license"]
    assert REGISTRY["pcbdf-ecfr-fcc-part-15"]["url"].startswith("https://www.ecfr.gov/")
    assert REGISTRY["pcbdf-nist-sematech-mpc"]["url"] == (
        "https://www.itl.nist.gov/div898/handbook/mpc/mpc.htm"
    )


def test_syllabus_and_scope_disclosure():
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.1.0." in syllabus
    assert len(re.findall(r"\w+", syllabus)) >= 500
    assert "6.002 Circuits and Electronics, Spring 2007" in syllabus
    assert "https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/" in syllabus
    assert "6.071J Introduction to Electronics, Signals and Measurement, Spring 2006" in syllabus
    assert "6.111 Introductory Digital Systems Laboratory, Spring 2006" in syllabus
    assert len(re.findall(r"^\| \d+ \|", syllabus, flags=re.MULTILINE)) == 14
    for term in ("Covered", "Shallow", "Absent", "Deferred"):
        assert term in syllabus

    scope = (
        " ".join(MANIFEST["limitations"] + MANIFEST["intentionally_omitted"])
        + "\n"
        + syllabus
        + "\n"
        + (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    ).casefold()
    for term in (
        "unreviewed",
        "formative-only",
        "synthetic",
        "electromagnetic-compatibility compliance",
        "electrical safety",
        "production release",
    ):
        assert term in scope, term
    assert MANIFEST["accessibility"]["review_status"] == "unreviewed"

    raw_e = re.compile(r"(?<![\w.`])\d+(?:\.\d+)?[eE][-+]?\d+\b")
    for path in sorted(COURSE.rglob("*")):
        if path.is_file():
            assert b"\r" not in path.read_bytes(), path
            if path.suffix in {".md", ".csv"}:
                text = path.read_text(encoding="utf-8")
                assert not raw_e.search(text), f"Raw E-notation in {path}: {raw_e.findall(text)}"


NUMERIC_CASES = [
    (f"{CID}-1:divider-output", 3.30 * 4700 / 14700, "V"),
    (f"{CID}-1:divider-worst-case", 3.30 * (0.99 * 4700) / ((1.01 * 10000) + (0.99 * 4700)), "V"),
    (f"{CID}-1:sense-power", 2.50**2 * 0.0100, "W"),
    (f"{CID}-2:microstrip-z0", z0_microstrip(4.20, 0.200, 0.350, 0.035), "Ω"),
    (f"{CID}-2:stripline-z0", z0_stripline(4.20, 0.400, 0.200), "Ω"),
    (f"{CID}-2:microstrip-delay", 0.120 * tpd(er_eff(4.20, 0.200, 0.350)), ""),
    (f"{CID}-3:skew-ps", 4.00 * tpd(3.60), ""),
    (f"{CID}-3:length-budget-mm", 0.024 / tpd(3.60) * 1000, "mm"),
    (f"{CID}-3:ipc2221-width", copper_width_mm(3.00, 10.0), "mm"),
    (f"{CID}-4:loop-pickup-uv", 2 * math.pi * 50 * 3.0e-6 * 1.5e-3 * 1e6, ""),
    (f"{CID}-4:ground-bounce-v", 1.5e-9 * 0.30 / 1e-9, "V"),
    (f"{CID}-4:skin-depth-um", skin_depth_um(100e6), "μm"),
    (f"{CID}-4:shielding-db", 8.686 * 35e-6 / (skin_depth_um(100e6) * 1e-6), ""),
    (f"{CID}-5:ztarget-mohm", 1.20 * 0.030 / 1.50, "Ω"),
    (f"{CID}-5:srf-mhz", 1 / (2 * math.pi * math.sqrt(0.90e-9 * 100e-9)) / 1e3, "kHz"),
    (f"{CID}-5:cmin-uf", 1.50 * 80e-9 / 0.030 * 1e6, ""),
    (f"{CID}-5:esr-droop-mv", 1.50 * 0.004 * 1000, "mV"),
    (f"{CID}-6:annular-ring", (0.60 - 0.30) / 2, "mm"),
    (f"{CID}-6:guaranteed-ring", (0.60 - 0.30) / 2 - 0.050 - 0.025, "mm"),
    (f"{CID}-6:mask-web", 0.50 - 0.25 - 2 * 0.05, "mm"),
    (f"{CID}-7:area-ratio", (0.45 * 0.25) / (2 * (0.45 + 0.25) * 0.120), "ratio"),
    (f"{CID}-7:pad-length", 0.60 + 0.25 + 0.15, "mm"),
    (f"{CID}-8:bom-per-board", (500 * 0.0420 + 300 * 0.3800 + 1000 * 0.0075) / 250, ""),
    (f"{CID}-8:copper-um-2oz", 2 * 34.8, "μm"),
    (f"{CID}-8:panel-count", 9.0, ""),
    (f"{CID}-9:preheat-rate", (150 - 25) / 60, "K/s"),
    (f"{CID}-9:tj-estimate", 25 + 1.20 * 45, ""),
    (f"{CID}-9:paste-volume", 0.60 * 4.00 * 0.120, "mm^3"),
    (f"{CID}-10:expected-current-ma", 0.75 / 5.00 * 1000, "mA"),
    (f"{CID}-10:cable-droop-v", 0.50 * 0.35, "V"),
    (f"{CID}-10:inrush-mj", 0.5 * 1000e-6 * 144, "J"),
    (f"{CID}-11:scope-bw-mhz", 0.35 / 1.0e-9, "Hz"),
    (f"{CID}-11:displayed-rise-ns", math.sqrt(2), "ratio"),
    (f"{CID}-11:tdr-impedance", 50 * (1.20 / 0.80), "Ω"),
    (f"{CID}-11:probe-ratio", 8.0 / (8.0 + 2.0), "ratio"),
    (f"{CID}-12:connector-derate-a", 3.0 * (105 - 85) / (105 - 25), "A"),
    (f"{CID}-12:enclosure-internal-c", 25 + 4.0 * 3.5, ""),
    (f"{CID}-12:airflow-l-min", 4.0 / (1.2 * 1005 * 8.0) * 60000, "L/min"),
    (f"{CID}-13:completeness-frac", 9 / 12, "ratio"),
    (f"{CID}-13:provenance-pct", 46 / 58 * 100, "%"),
    (f"{CID}-14:rehearsal-r1-ztarget", 1.20 * 0.030 / 1.50, "Ω"),
    (f"{CID}-14:rehearsal-r1-skew", 2.50 * tpd(4.00), ""),
    (f"{CID}-14:rehearsal-r2-tj", 30 + 1.80 * 55, ""),
]


@pytest.mark.parametrize("qid,expected,unit", NUMERIC_CASES)
def test_numeric_items_recompute_and_grade(qid: str, expected: float, unit: str):
    raw = BANK[qid]
    item = resolve_variant(raw, "base") if "randomization" in raw else resolve_variant(raw, None)
    spec = item["solution_spec"]
    assert spec["unit"] == unit, qid
    parse_unit(spec["unit"])
    assert 0 < spec["tolerance"] < abs(spec["answer"]), qid
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), qid
    assert grade(item, AttemptRequest(response=fmt(expected, unit))).correct, qid
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(item, AttemptRequest(response=fmt(wrong, unit))).correct, qid


VARIANT_CASES = [
    (f"{CID}-1:divider-output", "v1", 5.00 * 6800 / 28800, "V"),
    (f"{CID}-1:divider-output", "v2", 2.50 * 3300 / 18300, "V"),
    (f"{CID}-2:microstrip-z0", "v1", z0_microstrip(4.20, 0.200, 0.250, 0.035), "Ω"),
    (f"{CID}-2:microstrip-z0", "v2", z0_microstrip(4.60, 0.100, 0.150, 0.070), "Ω"),
    (f"{CID}-3:skew-ps", "v1", 6.00 * tpd(4.20), ""),
    (f"{CID}-3:skew-ps", "v2", 3.00 * tpd(3.20), ""),
    (f"{CID}-5:ztarget-mohm", "v1", 1.00 * 0.050 / 2.00, "Ω"),
    (f"{CID}-5:ztarget-mohm", "v2", 1.80 * 0.040 / 3.00, "Ω"),
    (f"{CID}-6:annular-ring", "v1", (0.65 - 0.30) / 2, "mm"),
    (f"{CID}-6:annular-ring", "v2", (0.70 - 0.35) / 2, "mm"),
    (f"{CID}-10:expected-current-ma", "v1", 2.40 / 12.0 * 1000, "mA"),
    (f"{CID}-10:expected-current-ma", "v2", 3.60 / 1.20 * 1000, "mA"),
]


@pytest.mark.parametrize("qid,vid,expected,unit", VARIANT_CASES)
def test_seeded_variants_resolve_recompute_and_grade(
    qid: str, vid: str, expected: float, unit: str
):
    resolved = resolve_variant(BANK[qid], vid)
    spec = resolved["solution_spec"]
    assert spec["unit"] == unit, (qid, vid)
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, vid)
    assert grade(resolved, AttemptRequest(response=fmt(expected, unit))).correct, (qid, vid)
    wrong = expected * 1.25 + spec["tolerance"] * 3.0 + 1.0
    assert not grade(resolved, AttemptRequest(response=fmt(wrong, unit))).correct, (qid, vid)


def test_seeded_variant_inventory_matches_parametrized_cases():
    actual = {
        (qid, variant["id"])
        for qid, item in BANK.items()
        for variant in item.get("randomization", {}).get("variants", [])
    }
    assert actual == {(qid, vid) for qid, vid, _, _ in VARIANT_CASES}


DI_CASES = [
    (f"{CID}-1:regulator-candidate-table", "eff_a", (0.60 * 3.30) / (0.60 * 3.30 + 0.45)),
    (f"{CID}-5:pdn-candidate-table", "z_target", 1.20 * 0.030 / 1.50),
    (f"{CID}-5:pdn-candidate-table", "droop1", 1.50 * 0.004 / 4 * 1000),
    (f"{CID}-7:footprint-audit-table", "ar_a", (0.45 * 0.25) / (2 * (0.45 + 0.25) * 0.120)),
    (f"{CID}-7:footprint-audit-table", "len_b", 1.00),
    (f"{CID}-13:documentation-audit-table", "complete", 0.75),
    (f"{CID}-13:documentation-audit-table", "prov", 46 / 58 * 100),
    (f"{CID}-14:rehearsal-full-reconcile", "r1_ring", 0.100),
    (f"{CID}-14:rehearsal-full-reconcile", "r2_skew", 6.00 * tpd(4.20)),
]


@pytest.mark.parametrize("qid,fid,expected", DI_CASES)
def test_data_interpretation_numeric_fields_recompute_and_grade(
    qid: str, fid: str, expected: float
):
    item = BANK[qid]
    specs = {spec["id"]: spec for spec in item["solution_spec"]["field_specs"]}
    spec = specs[fid]
    assert spec["type"] == "numeric"
    assert spec["answer"] == pytest.approx(expected, abs=spec["tolerance"]), (qid, fid)
    response = {
        key: (fmt(specs[key]["answer"]) if specs[key]["type"] == "numeric" else str(specs[key]["answer"]))
        for key in specs
    }
    assert grade(item, AttemptRequest(response=response)).correct, qid


def test_choice_and_structured_items_grade():
    for qid, item in sorted(BANK.items()):
        if item["type"] == "single_choice":
            answer = item["solution_spec"]["answer"]
            assert grade(item, AttemptRequest(response=answer)).correct, qid
            assert not grade(
                item, AttemptRequest(response=(answer + 1) % len(item["options"]))
            ).correct, qid
        elif item["type"] == "multiple_select":
            answer = item["solution_spec"]["answer"]
            assert 1 <= len(answer) < len(item["options"]), qid
            assert grade(item, AttemptRequest(response=answer)).correct, qid
            wrong = [i for i in range(len(item["options"])) if i not in answer]
            assert not grade(item, AttemptRequest(response=wrong)).correct, qid

    assert_structured_rubric_items(BANK, [f"{CID}-6:dfm-review", f"{CID}-10:bring-up-triage"])


def test_symbolic_and_graph_items_grade():
    assert_symbolic_and_graph_items(
        BANK,
        [
            (f"{CID}-3:symbolic-zdiff", "(2 * Z0) - (2 * Z0 * k)", "2 * Z0 * (1 + k)"),
            (f"{CID}-11:symbolic-reflection", "(ZL - Z0) / (Z0 + ZL)", "(ZL + Z0) / (ZL - Z0)"),
        ],
        [f"{CID}-2:graph-microstrip-z0-vs-width", f"{CID}-9:graph-reflow-profile"],
        graph_points=3.0,
    )


def test_lab_csvs_recalculate_and_preserve_missing_rows():
    impedance = {row["run_id"]: row for row in load_csv("labs/impedance-and-trace-budget-synthetic.csv")}
    assert set(impedance) == {"L1", "L2", "L3", "L4", "L5"}
    assert all(row["data_status"] == "synthetic-original" for row in impedance.values())
    assert impedance["L4"]["z0_ohm"] == "" and impedance["L4"]["delay_ns"] == ""
    for run_id in ("L1", "L2", "L3", "L5"):
        row = impedance[run_id]
        er = float(row["er"])
        h = float(row["dielectric_mm"])
        w = float(row["width_mm"])
        t = float(row["copper_mm"])
        z0 = z0_microstrip(er, h, w, t)
        delay = float(row["length_mm"]) / 1000 * tpd(er_eff(er, h, w))
        width = copper_width_mm(float(row["current_A"]), float(row["temp_rise_K"]), t / 0.0254)
        assert float(row["z0_ohm"]) == pytest.approx(z0, abs=0.0005), run_id
        assert float(row["delay_ns"]) == pytest.approx(delay, abs=0.0005), run_id
        assert float(row["required_width_mm"]) == pytest.approx(width, abs=0.0005), run_id
    assert float(impedance["L1"]["z0_ohm"]) == pytest.approx(49.0058, abs=0.001)
    assert float(impedance["L3"]["required_width_mm"]) == pytest.approx(1.3670, abs=0.001)

    bring_up = {row["board_id"]: row for row in load_csv("labs/bring-up-log-synthetic.csv")}
    assert set(bring_up) == {"B1", "B2", "B3", "B4", "B5"}
    assert all(row["data_status"] == "synthetic-original" for row in bring_up.values())
    assert bring_up["B4"]["rail_measured_V"] == "" and bring_up["B4"]["junction_C"] == ""
    for board_id in ("B1", "B2", "B3", "B5"):
        row = bring_up[board_id]
        vn = float(row["rail_nominal_V"])
        power = float(row["load_W"])
        expected_current = power / vn * 1000
        droop = expected_current / 1000 * float(row["cable_loop_ohm"]) * 1000
        inrush = 0.5 * float(row["bulk_uF"]) * 1e-6 * vn**2 * 1000
        junction = float(row["ambient_C"]) + power * float(row["theta_ja_K_W"])
        assert float(row["expected_current_mA"]) == pytest.approx(expected_current, abs=0.005)
        assert float(row["droop_mV"]) == pytest.approx(droop, abs=0.001)
        assert float(row["inrush_mJ"]) == pytest.approx(inrush, abs=0.001)
        assert float(row["junction_C"]) == pytest.approx(junction, abs=0.005), board_id
    assert float(bring_up["B5"]["droop_mV"]) > 0.10 * 1.20 * 1000


def screen_candidate(row: dict[str, str]) -> tuple[dict[str, float], set[str]]:
    rail = float(row["rail_V"])
    ripple = float(row["ripple_frac"])
    transient = float(row["i_transient_A"])
    pad = float(row["pad_mm"])
    hole = float(row["hole_mm"])
    drill = float(row["drill_tol_mm"])
    registration = float(row["reg_tol_mm"])
    mismatch = float(row["length_mismatch_mm"])
    er = float(row["er_eff"])
    power = float(row["power_W"])
    theta = float(row["theta_ja_K_W"])
    ambient = float(row["ambient_C"])
    rated = float(row["conn_rated_A"])
    ref = float(row["conn_ref_C"])
    tmax = float(row["conn_max_C"])
    box = float(row["ambient_box_C"])
    current = float(row["current_A"])

    z_target = rail * ripple / transient
    ring = (pad - hole) / 2 - drill - registration
    skew = mismatch * tpd(er)
    junction = ambient + power * theta
    derated = rated * (tmax - box) / (tmax - ref)
    values = {
        "z_target": z_target,
        "ring": ring,
        "skew": skew,
        "junction": junction,
        "derated": derated,
        "margin": derated / current,
    }
    fails = set()
    if z_target > 0.025:
        fails.add("pdn")
    if ring < 0.075:
        fails.add("annular")
    if skew > 25.0:
        fails.add("skew")
    if junction > 100.0:
        fails.add("thermal")
    if values["margin"] < 1.25:
        fails.add("connector")
    return values, fails


def test_project_rehearsal_and_candidates_match_the_worked_example():
    rehearsal = {row["candidate_id"]: row for row in load_csv("assignments/bring-up-audit-rehearsal.csv")}
    assert set(rehearsal) == {"R1", "R2"}
    r1, r1_fails = screen_candidate(rehearsal["R1"])
    assert r1_fails == set()
    assert r1["z_target"] == pytest.approx(0.024, abs=1e-9)
    assert r1["ring"] == pytest.approx(0.100, abs=1e-9)
    assert r1["skew"] == pytest.approx(16.678, abs=0.001)
    assert r1["junction"] == pytest.approx(74.5, abs=1e-9)
    assert r1["margin"] == pytest.approx(1.3125, abs=1e-9)

    r2, r2_fails = screen_candidate(rehearsal["R2"])
    assert r2_fails == {"skew", "thermal"}
    assert r2["skew"] == pytest.approx(41.0157, abs=0.001)
    assert r2["junction"] == pytest.approx(129.0, abs=1e-9)

    candidates = {row["candidate_id"]: row for row in load_csv("assignments/bring-up-audit-candidates.csv")}
    assert set(candidates) == {"P1", "P2", "P3", "P4"}
    expected = {
        "P1": {"annular"},
        "P2": {"pdn", "skew"},
        "P3": {"thermal"},
        "P4": {"connector"},
    }
    for candidate_id, fails in expected.items():
        _, actual = screen_candidate(candidates[candidate_id])
        assert actual == fails, candidate_id

    guide = (COURSE / "assignments/pcb-bring-up-audit-project-guide.md").read_text(encoding="utf-8")
    for number in ("24.0", "0.100", "16.7", "74.5", "1.31", "41.0", "129"):
        assert number in guide, number


def test_readings_state_scope_boundaries():
    for module in MANIFEST["modules"]:
        text = (COURSE / module["lessons"][0]["reading"]).read_text(encoding="utf-8")
        assert "teach" in text.lower() or "synthetic" in text.lower()
        assert "out of scope" in text.lower() or "does not" in text.lower()
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "unreviewed" in syllabus.lower()
    assert "formative-only" in syllabus.lower()
    assert "Workload is unmeasured" in syllabus or "unmeasured" in syllabus
