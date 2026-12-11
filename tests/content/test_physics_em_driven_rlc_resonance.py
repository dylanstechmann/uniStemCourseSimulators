"""Physics II: E&M 0.8.0 driven series-RLC steady-state lesson.

Keys are recomputed from the numbers stated in each prompt, not read from the bank.
The reading, schedule, source map and production grader are checked here. Same-AI checks.
"""

from __future__ import annotations

import cmath
import json
import math
import re
from pathlib import Path

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/physics-em"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
RAW_BANK = json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))["questions"]
BANK = {q["id"]: q for q in RAW_BANK}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {s["id"]: s for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))["sources"]}
READING = (COURSE / "modules/26-driven-series-rlc-steady-state.md").read_text(encoding="utf-8")
LESSON = "physics-em-26"
OBJECTIVES = [f"{LESSON}-objective-{n}" for n in range(1, 4)]
QUESTIONS = [
    f"{LESSON}:resonant-angular-frequency",
    f"{LESSON}:resonant-frequency-hertz",
    f"{LESSON}:quality-factor",
    f"{LESSON}:bandwidth",
    f"{LESSON}:half-power-pair",
    f"{LESSON}:off-resonance-impedance",
    f"{LESSON}:off-resonance-peak-current",
    f"{LESSON}:off-resonance-phase",
    f"{LESSON}:average-resonance-power",
    f"{LESSON}:resonance-rms-current",
    f"{LESSON}:resonance-condition",
    f"{LESSON}:driven-limits-claims",
]
EXPECTED_OBJECTIVES = {
    "resonant-angular-frequency": 1,
    "resonant-frequency-hertz": 1,
    "quality-factor": 2,
    "bandwidth": 2,
    "half-power-pair": 2,
    "off-resonance-impedance": 1,
    "off-resonance-peak-current": 1,
    "off-resonance-phase": 1,
    "average-resonance-power": 3,
    "resonance-rms-current": 3,
    "resonance-condition": 2,
    "driven-limits-claims": 3,
}
L = 0.040
C = 2.5e-7
R = 50.0
VPEAK = 20.0
OFF = 8000.0
OMEGA0 = 1 / math.sqrt(L * C)
ALPHA = R / (2 * L)
ROOT_TERM = math.sqrt(ALPHA**2 + OMEGA0**2)
OMEGA_LOW = -ALPHA + ROOT_TERM
OMEGA_HIGH = ALPHA + ROOT_TERM


def shown(value: float) -> str:
    if abs(value) >= 100:
        return f"{value:.2e}"
    return f"{value:.{max(0, 2 - math.floor(math.log10(abs(value))))}f}"


def impedance(omega: float) -> complex:
    return complex(R, omega * L - 1 / (omega * C))


def bisect(function, low, high):
    sign = function(low)
    assert sign * function(high) <= 0
    for _ in range(90):
        middle = (low + high) / 2
        value = function(middle)
        if sign * value <= 0:
            high = middle
        else:
            low, sign = middle, value
    return (low + high) / 2


def test_lesson_is_scheduled_once_in_week_thirteen_after_lesson_thirteen():
    week = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 13)
    assert week["title"] == "Phasors, driven series-RLC steady state and measurement inference; optional series-resonance project"
    assert week["lesson_ids"] == ["physics-em-13", LESSON, "physics-em-project-guide", "physics-em-22"]
    assert week["assessment_ids"] == [
        "physics-em-13-practice",
        f"{LESSON}-practice",
        "physics-em-project-rehearsal-practice",
        "physics-em-22-practice",
    ]
    scheduled = [lesson for w in MANIFEST["duration"]["weeks"] for lesson in w["lesson_ids"]]
    assert len(scheduled) == len(set(scheduled)) == 28
    assert [m["id"] for m in MANIFEST["modules"]].count("physics-em-module-26") == 1
    index = next(i for i, m in enumerate(MANIFEST["modules"]) if m["id"] == "physics-em-module-26")
    assert MANIFEST["modules"][index - 1]["id"] == "physics-em-module-13"
    assert MANIFEST["modules"][index + 1]["id"] == "physics-em-module-lab-01"
    assert MANIFEST["modules"][index + 2]["id"] == "physics-em-module-project"


def test_module_lesson_objectives_and_practice_are_complete():
    module = next(m for m in MANIFEST["modules"] if m["id"] == "physics-em-module-26")
    lesson = module["lessons"][0]
    assert lesson["id"] == LESSON
    assert lesson["reading"] == "modules/26-driven-series-rlc-steady-state.md"
    assert lesson["objectives"] == OBJECTIVES
    assert lesson["question_ids"] == QUESTIONS
    assert len(lesson["card_ids"]) == 4
    objectives = {o["id"]: o for o in MANIFEST["lesson_objectives"]}
    assert [objectives[oid]["bloom"] for oid in OBJECTIVES] == ["apply", "apply", "analyze"]
    assert [objectives[oid]["course_outcome_ids"] for oid in OBJECTIVES] == [
        ["physics-em-outcome-2"],
        ["physics-em-outcome-2"],
        ["physics-em-outcome-2"],
    ]
    assert all(objectives[oid]["description"] in READING for oid in OBJECTIVES)
    assert set(BANK) >= set(QUESTIONS)
    assert sum(BANK[qid]["points"] for qid in QUESTIONS) == 14
    covered = {o for qid in QUESTIONS for o in BANK[qid]["objective_ids"]}
    assert covered == set(OBJECTIVES)
    cards = [c for c in CARDS if c["lesson_id"] == LESSON]
    assert len(cards) == 4 and {c["id"] for c in cards} == set(lesson["card_ids"])
    assert {o for c in cards for o in c["objective_ids"]} == set(OBJECTIVES)
    practice = next(a for a in MANIFEST["assessments"] if a["id"] == f"{LESSON}-practice")
    assert practice["week"] == 13
    assert practice["question_ids"] == QUESTIONS
    assert practice["points"] == sum(BANK[qid]["points"] for qid in QUESTIONS) == 14


def test_numeric_answers_recompute_independently():
    omega0 = 1 / math.sqrt(L * C)
    assert omega0 == pytest.approx(1.00e4)
    assert float(f"{omega0 / (2 * math.pi):.3g}") == 1.59e3
    q = math.sqrt(L / C) / R
    assert q == pytest.approx(8.00)
    assert R / L == pytest.approx(1.25e3)
    assert -R / L == pytest.approx(-1.25e3)

    z_off = impedance(OFF)
    assert abs(z_off) == pytest.approx(186.815, abs=1e-3)
    current_off = VPEAK / abs(z_off)
    assert current_off == pytest.approx(0.107058, abs=1e-6)
    phase_off = cmath.phase(z_off)
    assert phase_off == pytest.approx(-1.29985, abs=1e-5)
    assert abs(z_off) == pytest.approx(math.hypot(R, OFF * L - 1 / (OFF * C)))

    current_res = VPEAK / R
    assert current_res == pytest.approx(0.400)
    assert current_res / math.sqrt(2) == pytest.approx(0.282843, abs=1e-6)
    assert (current_res / math.sqrt(2)) ** 2 * R == pytest.approx(4.00)
    assert q * VPEAK == pytest.approx(160.0)
    assert q * VPEAK == pytest.approx(current_res * OMEGA0 * L)

    lower = bisect(lambda w: abs(impedance(w)) - math.sqrt(2) * R, 7000, OMEGA0)
    upper = bisect(lambda w: abs(impedance(w)) - math.sqrt(2) * R, OMEGA0, 12000)
    assert lower == pytest.approx(OMEGA_LOW, rel=1e-9)
    assert upper == pytest.approx(OMEGA_HIGH, rel=1e-9)
    assert lower * upper == pytest.approx(OMEGA0**2)
    assert upper - lower == pytest.approx(R / L)
    assert math.sqrt(lower * upper) == pytest.approx(OMEGA0)
    assert lower != pytest.approx((lower + upper) / 2, rel=1e-4)
    assert abs(impedance(lower)) == pytest.approx(math.sqrt(2) * R)
    assert abs(impedance(upper)) == pytest.approx(math.sqrt(2) * R)


def prompt_number(pattern: str, prompt: str, slug: str) -> float:
    match = re.search(pattern, prompt)
    assert match, (slug, pattern)
    return float(match.group(1))


def test_prompts_state_the_test_local_synthetic_constants():
    for slug in QUESTIONS:
        prompt = BANK[slug]["prompt"]
        if slug == "resonance-condition":
            assert "R = 50 Ω" in prompt
            continue
        if slug == "driven-limits-claims":
            continue
        if "L = " in prompt:
            assert prompt_number(r"L = ([\d.]+) H", prompt, slug) == L
            assert prompt_number(r"C = ([\d.]+) × 10⁻⁷ F", prompt, slug) * 1e-7 == C
        if "R = " in prompt:
            assert prompt_number(r"R = (\d+) Ω", prompt, slug) == R
        if "ω = 8000 rad/s" in prompt:
            assert prompt_number(r"ω = (\d+) rad/s", prompt, slug) == OFF
        if "V_peak = " in prompt:
            assert prompt_number(r"V_peak = ([\d.]+) V", prompt, slug) == VPEAK


def test_angular_frequency_fields_reject_hertz_in_either_direction():
    for slug, wrong in (
        ("resonant-angular-frequency", "Hz"),
        ("resonant-frequency-hertz", "rad/s"),
        ("bandwidth", "Hz"),
    ):
        item = BANK[f"{LESSON}:{slug}"]
        response = f"{shown(item['solution_spec']['answer'])} {wrong}"
        result = grade(item, AttemptRequest(response=response))
        assert not result.correct, (slug, response)
        assert result.feedback.diagnosis == "unit_mistake", (slug, response)

    angular = BANK[f"{LESSON}:resonant-angular-frequency"]
    assert grade(angular, AttemptRequest(response="10.0 rad/ms")).correct
    conflict = grade(angular, AttemptRequest(response="1.00e4 Hz", unit="rad/s"))
    assert not conflict.correct and conflict.feedback.diagnosis == "unit_mistake"

    half = BANK[f"{LESSON}:half-power-pair"]
    correct = {"omega_low": "9.39e3 rad/s", "omega_high": "1.06e4 rad/s"}
    for field, wrong_value in (("omega_low", "9.39e3 Hz"), ("omega_high", "1.06e4 Hz")):
        result = grade(half, AttemptRequest(response={**correct, field: wrong_value}))
        assert not result.correct, field
        diagnoses = {component.field_id: component.diagnosis for component in result.feedback.components}
        assert diagnoses[field] == "unit_mistake", diagnoses


def test_keys_match_computed_values_and_traps_are_rejected():
    exact = {
        "resonant-angular-frequency": OMEGA0,
        "resonant-frequency-hertz": OMEGA0 / (2 * math.pi),
        "quality-factor": math.sqrt(L / C) / R,
        "bandwidth": R / L,
        "off-resonance-impedance": abs(impedance(OFF)),
        "off-resonance-peak-current": VPEAK / abs(impedance(OFF)),
        "off-resonance-phase": cmath.phase(impedance(OFF)),
        "average-resonance-power": VPEAK**2 / (2 * R),
        "resonance-rms-current": VPEAK / R / math.sqrt(2),
    }
    traps = {
        "resonant-angular-frequency": 1.59e3,
        "resonant-frequency-hertz": 1.00e4,
        "quality-factor": 0.125,
        "bandwidth": 2500.0,
        "off-resonance-impedance": 230.0,
        "off-resonance-peak-current": 0.0757,
        "off-resonance-phase": 1.29985,
        "average-resonance-power": 8.00,
        "resonance-rms-current": 0.400,
    }
    for slug, value in exact.items():
        item = BANK[f"{LESSON}:{slug}"]
        key = item["solution_spec"]["answer"]
        assert key == float(f"{value:.3g}"), slug
        assert item["points"] == 1 and item["solution_spec"]["significant_figures"] == 3
        assert item["solution_spec"]["unit_required"] is True
        assert item["solution_spec"]["dimensions"] is None
        response = f"{shown(key)} {item['solution_spec']['unit']}"
        assert grade(item, AttemptRequest(response=response)).correct, (slug, response)
        trap = traps[slug]
        assert not grade(item, AttemptRequest(response=f"{shown(trap)} {item['solution_spec']['unit']}")).correct, slug


def test_units_and_precision_are_enforced():
    for slug in (
        "resonant-angular-frequency",
        "resonant-frequency-hertz",
        "quality-factor",
        "bandwidth",
        "off-resonance-impedance",
        "off-resonance-peak-current",
        "off-resonance-phase",
        "average-resonance-power",
        "resonance-rms-current",
    ):
        item = BANK[f"{LESSON}:{slug}"]
        value = shown(item["solution_spec"]["answer"])
        assert not grade(item, AttemptRequest(response=value)).correct, slug
        assert not grade(item, AttemptRequest(response=f"{value} V")).correct, slug
    item = BANK[f"{LESSON}:resonant-angular-frequency"]
    too_precise = grade(item, AttemptRequest(response="1.0000e4 rad/s"))
    assert not too_precise.correct
    assert too_precise.feedback.diagnosis == "significant_figures_mistake"


def test_half_power_data_interpretation_fields():
    item = BANK[f"{LESSON}:half-power-pair"]
    assert item["type"] == "data_interpretation" and item["points"] == 2
    fields = {f["id"]: f for f in item["response_fields"]}
    specs = {f["id"]: f for f in item["solution_spec"]["field_specs"]}
    assert set(fields) == set(specs) == {"omega_low", "omega_high"}
    assert specs["omega_low"]["answer"] == float(f"{OMEGA_LOW:.3g}") == 9.39e3
    assert specs["omega_high"]["answer"] == float(f"{OMEGA_HIGH:.3g}") == 1.06e4
    response = {"omega_low": "9.39e3 rad/s", "omega_high": "1.06e4 rad/s"}
    assert grade(item, AttemptRequest(response=response)).correct
    for field, wrong in (("omega_low", "9.40e3 rad/s"), ("omega_high", "9.99e3 rad/s")):
        assert not grade(item, AttemptRequest(response={**response, field: wrong})).correct, field
    bare = {**response, "omega_low": "9.39e3"}
    assert not grade(item, AttemptRequest(response=bare)).correct


def test_choice_items_and_partial_credit():
    condition = BANK[f"{LESSON}:resonance-condition"]
    assert condition["solution_spec"]["answer"] == 0
    assert "Z = R" in condition["options"][0]
    assert grade(condition, AttemptRequest(response=0)).correct
    for wrong in (1, 2, 3):
        assert not grade(condition, AttemptRequest(response=wrong)).correct

    claims = BANK[f"{LESSON}:driven-limits-claims"]
    key = [0, 1, 2, 3, 4, 7]
    assert claims["points"] == 2 and claims["solution_spec"]["answer"] == key
    assert claims["solution_spec"]["partial_credit"] == "correct-minus-incorrect-clamped-v1"
    full = grade(claims, AttemptRequest(response=key)).score
    partial = grade(claims, AttemptRequest(response=[0, 1])).score
    partial_with_wrong = grade(claims, AttemptRequest(response=[0, 1, 5])).score
    assert full == pytest.approx(2.0)
    assert 0 < partial_with_wrong < partial < full
    assert grade(claims, AttemptRequest(response=[5, 6])).score == 0
    assert grade(claims, AttemptRequest(response=[0, 1, 2, 3, 4, 5, 6, 7])).score < full
    assert "average resistor power is largest" in claims["options"][5]
    assert "independent of R" in claims["options"][6]


def test_every_item_has_a_unique_misconception_and_intended_objective():
    misconceptions = []
    for qid in QUESTIONS:
        ids = BANK[qid]["feedback"]["misconception_ids"]
        assert ids, qid
        misconceptions.extend(ids)
        slug = qid.split(":", 1)[1]
        assert BANK[qid]["objective_ids"] == [f"{LESSON}-objective-{EXPECTED_OBJECTIVES[slug]}"]
    assert len(misconceptions) == len(set(misconceptions)) == 12


def test_reading_floor_required_concepts_and_formatting():
    words = len(READING.split())
    assert 1200 <= words <= 1500, words
    assert READING.count("\n## ") >= 10
    required = [
        "V_{\\text{peak}}\\cos\\omega t",
        "\\exp(j\\omega t)",
        "R+j\\left(",
        "\\phi=\\arg Z",
        "current leads",
        "current lags",
        "\\omega_0=\\frac{1}{\\sqrt{LC}}",
        "Z(\\omega_0)=R",
        "QV_{\\text{peak}}",
        "geometric",
        "not zero",
        "I_{\\text{rms}}",
        "natural response",
        "\\omega_d",
        "exp(-Rt/(2L))",
        "Q<1/2",
        "not charge",
        "ideal lumped",
        "partial, unreviewed and formative-only",
    ]
    missing = [term for term in required if term not in READING]
    assert not missing, missing
    assert "link-only" in READING and "synthetic" in READING
    assert re.search(r"(?<![\w.`])\d(?:\.\d+)?e[-+]?\d+\b", READING) is None
    assert re.search(r"\d+\.\d{9,}", READING) is None
    assert re.search(r"no text, figure or problem is imported", READING)


def test_reading_links_all_four_new_comparators_and_existing_guide():
    expected = [
        "https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/summary_w12d2.pdf",
        "https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/solving09.pdf",
        "https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/cha12ac_circuits.pdf",
        "https://oyc.yale.edu/physics/phys-201/lecture-13",
    ]
    for url in expected:
        assert f"]({url})" in READING
    assert "[driven series-RLC steady-state lesson](26-driven-series-rlc-steady-state.md)" in (
        COURSE / "modules/13-phasors-loading-and-measurement-inference.md"
    ).read_text(encoding="utf-8")
    assert "[driven series-RLC steady-state lesson](26-driven-series-rlc-steady-state.md)" in (
        COURSE / "modules/25-lc-oscillation-and-the-undriven-series-rlc-circuit.md"
    ).read_text(encoding="utf-8")


def test_source_map_and_registry_are_link_only_and_complete():
    mapped = next(m for m in SOURCE_MAP["modules"] if m["module_id"] == "physics-em-module-26")
    assert mapped["relationship"] == "original-instruction-with-explicitly-synthetic-data-and-link-only-scientific-references"
    assert mapped["original_content"] and mapped["license"] == "CC-BY-4.0" and mapped["modifications"]
    expected = {
        "em-semester-calendar",
        "em-semester-syllabus",
        "em-yale-phys201",
        "em-802-session-28-summary",
        "em-802-session-29-solving",
        "em-802-chapter-12-ac-circuits",
        "em-yale-phys201-lecture-13",
    }
    assert set(mapped["source_ids"]) == expected
    module = next(m for m in MANIFEST["modules"] if m["id"] == "physics-em-module-26")
    assert set(module["source_ids"]) == expected
    for sid in expected:
        source = REGISTRY[sid]
        assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        assert source["imported_assets"] == []
        assert "physics-em-module-26" in source["mapped_modules"]
    for sid in expected - {"em-semester-calendar", "em-semester-syllabus", "em-yale-phys201"}:
        assert REGISTRY[sid]["accessed_at"] == "2026-12-11"
    assert REGISTRY["em-802-chapter-12-ac-circuits"]["url"].endswith("cha12ac_circuits.pdf")


def test_numeric_inventory_counts_match_the_authored_fields():
    numeric = 0
    units = 0
    sigfigs = 0
    for item in RAW_BANK:
        specs = []
        if item["type"] == "numeric":
            specs = [item["solution_spec"]]
        elif item["type"] == "data_interpretation":
            specs = [spec for spec in item["solution_spec"]["field_specs"] if spec["type"] == "numeric"]
        for spec in specs:
            numeric += 1
            units += bool(spec.get("unit_required"))
            sigfigs += bool(spec.get("significant_figures"))
    assert (numeric, units, sigfigs) == (170, 26, 74)


def test_version_counts_limitations_and_honesty():
    assert MANIFEST["version"] == "0.8.0"
    assert MANIFEST["maturity"] == "partial" and MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert len(MANIFEST["modules"]) == 28
    assert len(BANK) == 177
    assert len(CARDS) == 95
    inventory = next(x for x in MANIFEST["limitations"] if x.startswith("Of the "))
    assert "170 numerical answers" in inventory and "26 require units" in inventory
    assert "74 check significant figures" in inventory and "0 check dimensions" in inventory
    assert any("Q is a circuit sharpness measure" in x for x in MANIFEST["limitations"])
    assert any("no degree unit" in x.lower() for x in MANIFEST["limitations"])
    assert any("degree-based phase entry" in x for x in MANIFEST["intentionally_omitted"])
    assert "substantial AI assistance" in READING


def e2e_check_block(spec: str, question: str) -> str:
    marker = spec.index(question)
    search_end = marker
    while True:
        start = spec.rindex("{", 0, search_end)
        depth = 0
        quote = None
        escaped = False
        for index in range(start, len(spec)):
            character = spec[index]
            if quote is not None:
                if escaped:
                    escaped = False
                elif character == "\\":
                    escaped = True
                elif character == quote:
                    quote = None
                continue
            if character in "\"'`":
                quote = character
            elif character == "{":
                depth += 1
            elif character == "}":
                depth -= 1
                if depth == 0:
                    if start <= marker <= index:
                        return spec[start:index + 1]
                    break
        else:
            raise AssertionError("unterminated E2E check block")
        search_end = start


def e2e_test_block(spec: str, title: str) -> str:
    marker = spec.index(f'test("{title}"')
    start = spec.index("=> {", marker) + 3
    depth = 0
    quote = None
    escaped = False
    for index in range(start, len(spec)):
        character = spec[index]
        if quote is not None:
            if escaped:
                escaped = False
            elif character == "\\":
                escaped = True
            elif character == quote:
                quote = None
            continue
        if character in "\"'`":
            quote = character
        elif character == "{":
            depth += 1
        elif character == "}":
            depth -= 1
            if depth == 0:
                return spec[start:index + 1]
    raise AssertionError("unterminated E2E test block")


def test_e2e_lesson_26_check_block_pins_value_unit_and_counts():
    spec = (ROOT / "frontend/e2e/course-projects.spec.ts").read_text(encoding="utf-8")
    block = e2e_check_block(spec, 'question: "physics-em-26:resonant-angular-frequency"')
    assert "number: 26" in block
    assert 'value: "1.00e4"' in block
    assert 'unit: "rad/s"' in block
    assert "questions: 12" in block
    assert "points: 1" in block
    test_block = e2e_test_block(spec, "electromagnetism semester boundary packets deliver and grade")
    assert "physics-em-26:resonant-angular-frequency" in test_block
    assert "toHaveLength(8)" in test_block
