"""Physiology 0.8.0 lesson 26: patch-clamp artifacts and multi-state gating.

Keys are recomputed here from the numbers stated in each prompt, not read from the bank.
The reading is checked for schedule, schema, source and limitation claims. Same-AI checks.
"""

from __future__ import annotations

import json
import math
import re
from pathlib import Path

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/physiology"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
RAW_BANK = json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))["questions"]
BANK = {q["id"]: q for q in RAW_BANK}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
REGISTRY = {s["id"]: s for s in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))["sources"]}
READING = (COURSE / "modules/26-patch-clamp-evidence-and-multistate-gating.md").read_text(encoding="utf-8")
LESSON = "physiology-26"
OBJECTIVES = [f"{LESSON}-objective-{n}" for n in range(1, 5)]
QUESTIONS = [
    f"{LESSON}:config-cytoplasmic-face",
    f"{LESSON}:config-preserve-cytosol",
    f"{LESSON}:seal-leak",
    f"{LESSON}:clamp-fidelity",
    f"{LESSON}:series-error-direction",
    f"{LESSON}:unitary-current",
    f"{LESSON}:macroscopic-current",
    f"{LESSON}:two-state-open",
    f"{LESSON}:two-state-tau",
    f"{LESSON}:three-state-open",
    f"{LESSON}:gating-charge",
    f"{LESSON}:model-evidence",
]
DIRECT = {
    "seal-leak": 30.0,
    "unitary-current": 1.40,
    "macroscopic-current": -140.0,
    "two-state-open": 0.400,
    "two-state-tau": 1.00,
    "three-state-open": 0.667,
}
DIRECT_UNITS = {
    "seal-leak": "pA",
    "unitary-current": "pA",
    "macroscopic-current": "pA",
    "two-state-open": "fraction",
    "two-state-tau": "ms",
    "three-state-open": "fraction",
}
CLAMP_UNITS = {"tau_ms": "ms", "ir_drop_mv": "mV", "vm_mv": "mV"}
EXPECTED_OBJECTIVES = {
    "config-cytoplasmic-face": 1,
    "config-preserve-cytosol": 1,
    "seal-leak": 2,
    "clamp-fidelity": 2,
    "series-error-direction": 2,
    "unitary-current": 3,
    "macroscopic-current": 3,
    "two-state-open": 3,
    "two-state-tau": 3,
    "three-state-open": 3,
    "gating-charge": 4,
    "model-evidence": 4,
}
TABLE_ROWS = {
    "Cell-attached": ("Extracellular", "Extracellular", "Yes; the cell stays intact"),
    "Whole-cell": ("Extracellular", "Intracellular after rupture", "No; pipette solution dialyzes the cell"),
    "Inside-out": ("Cytoplasmic", "Extracellular", "No; the bath becomes the cytoplasmic side"),
    "Outside-out": ("Extracellular", "Cytoplasmic", "No; the pipette interior is the cytoplasmic side"),
    "Perforated-patch": ("Extracellular", "Cytoplasmic via pores", "Yes, largely"),
}


def shown(value: float) -> str:
    if value == 0:
        return f"{0:.3f}"
    if abs(value) >= 100:
        return f"{value:.2e}"
    return f"{value:.{max(0, 2 - math.floor(math.log10(abs(value))))}f}"


def test_lesson_is_scheduled_once_in_week_three_after_lesson_16():
    week = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == 3)
    assert week["title"] == "Excitable cells: driving force, gating, channel measurement and the Hodgkin–Huxley action potential"
    assert week["lesson_ids"] == ["physiology-2", "physiology-16", LESSON]
    assert week["assessment_ids"] == ["physiology-2-practice", "physiology-16-practice", f"{LESSON}-practice"]
    scheduled = [lesson for w in MANIFEST["duration"]["weeks"] for lesson in w["lesson_ids"]]
    assert len(scheduled) == len(set(scheduled)) == 28
    assert [m["id"] for m in MANIFEST["modules"]].count("physiology-module-26") == 1
    assert MANIFEST["modules"][-1]["id"] == "physiology-module-26"


def test_module_lesson_objectives_and_practice_are_complete():
    module = MANIFEST["modules"][-1]
    assert module["lessons"][0]["id"] == LESSON
    assert module["lessons"][0]["reading"] == "modules/26-patch-clamp-evidence-and-multistate-gating.md"
    lesson = module["lessons"][0]
    assert lesson["objectives"] == OBJECTIVES
    assert lesson["question_ids"] == QUESTIONS
    assert len(lesson["card_ids"]) == 5
    objectives = {o["id"]: o for o in MANIFEST["lesson_objectives"]}
    assert [objectives[oid]["bloom"] for oid in OBJECTIVES] == ["understand", "apply", "apply", "analyze"]
    assert [objectives[oid]["course_outcome_ids"] for oid in OBJECTIVES] == [
        ["physiology-outcome-3"],
        ["physiology-outcome-3", "physiology-outcome-4"],
        ["physiology-outcome-3"],
        ["physiology-outcome-3", "physiology-outcome-4"],
    ]
    assert all(objectives[oid]["description"] in READING for oid in OBJECTIVES)
    assert set(BANK) >= set(QUESTIONS)
    assert sum(BANK[qid]["points"] for qid in QUESTIONS) == 15
    covered = {o for qid in QUESTIONS for o in BANK[qid]["objective_ids"]}
    assert covered == set(OBJECTIVES)
    cards = [c for c in CARDS if c["lesson_id"] == LESSON]
    assert len(cards) == 5 and {c["id"] for c in cards} == set(lesson["card_ids"])
    assert {o for c in cards for o in c["objective_ids"]} == set(OBJECTIVES)
    practice = next(a for a in MANIFEST["assessments"] if a["id"] == f"{LESSON}-practice")
    assert practice["week"] == 3
    assert practice["question_ids"] == QUESTIONS


def test_practice_points_equal_the_sum_of_item_points():
    practice = next(a for a in MANIFEST["assessments"] if a["id"] == f"{LESSON}-practice")
    assert sum(BANK[qid]["points"] for qid in QUESTIONS) == 15
    assert practice["points"] == sum(BANK[qid]["points"] for qid in QUESTIONS)


@pytest.mark.parametrize(("source_id", "anchor", "url", "title"), [
    (
        "neher-sakmann-1976-single-channel-currents",
        "[Neher & Sakmann 1976]",
        "https://doi.org/10.1038/260799a0",
        "Single-channel currents recorded from membrane of denervated frog muscle fibres",
    ),
    (
        "hamill-et-al-1981-patch-clamp-techniques",
        "[Hamill et al. 1981]",
        "https://doi.org/10.1007/BF00656997",
        "Improved patch-clamp techniques for high-resolution current recording from cells and cell-free membrane patches",
    ),
    (
        "armstrong-bezanilla-1974-gating-charge",
        "[Armstrong & Bezanilla 1974]",
        "https://doi.org/10.1085/jgp.63.5.533",
        "Charge movement associated with the opening and closing of the activation gates of the Na channels",
    ),
    (
        "colquhoun-hawkes-1982-burst-kinetics",
        "[Colquhoun & Hawkes 1982]",
        "https://doi.org/10.1098/rstb.1982.0156",
        "On the stochastic properties of bursts of single ion channel openings and of clusters of bursts",
    ),
    (
        "bezanilla-2000-voltage-sensor",
        "[Bezanilla 2000]",
        "https://doi.org/10.1152/physrev.2000.80.2.555",
        "The voltage sensor in voltage-dependent ion channels",
    ),
])
def test_reading_links_the_five_papers_inline(source_id, anchor, url, title):
    assert f"{anchor}({url})" in READING
    assert REGISTRY[source_id]["url"] == url
    assert REGISTRY[source_id]["title"] == title


def test_reading_floor_and_required_concepts():
    words = len(READING.split())
    assert 1500 <= words <= 1900, words
    required = [
        "Cell-attached", "Whole-cell", "Inside-out", "Outside-out", "Perforated-patch",
        r"R_{\mathrm{seal}}", "R_s", "C_m", "junction potential", "unitary current",
        "macroscopic current", r"P_{\mathrm{open}}", "Hodgkin–Huxley", "gating current",
        "dwell times", "state-dependent block", "lumped", "occupancy alone",
    ]
    missing = [term for term in required if term.lower() not in READING.lower()]
    assert not missing, missing
    assert "outward-positive" in READING.lower() or "Outward current is positive" in READING
    assert "signed" in READING and "I_m R_s" in READING
    assert "Lesson 16 introduced this gate as recall" in READING
    assert READING.count("## ") >= 10


def test_configuration_table_separates_bath_and_pipette_faces():
    header = "| Configuration | Membrane face at bath | Membrane face at pipette | Cytosol retained? | Measurement supported |"
    assert header in READING
    parsed = {}
    for line in READING.splitlines():
        if not line.startswith("| ") or line.startswith("| ---") or line.startswith("| Configuration"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if cells[0] in TABLE_ROWS:
            parsed[cells[0]] = tuple(cells[1:])
    assert set(parsed) == set(TABLE_ROWS)
    for name, expected in TABLE_ROWS.items():
        assert parsed[name][:3] == expected, name
        assert parsed[name][3], name
    assert parsed["Whole-cell"][0] == "Extracellular"
    assert parsed["Whole-cell"][1] == "Intracellular after rupture"
    assert "dialyzes" in parsed["Whole-cell"][2]


def test_bank_has_exactly_twelve_unique_lesson_items():
    lesson_items = [q for q in RAW_BANK if q["id"].startswith(f"{LESSON}:")]
    assert len(lesson_items) == 12
    assert [q["id"] for q in lesson_items] == QUESTIONS
    assert len({q["id"] for q in lesson_items}) == 12
    assert len({q["prompt"] for q in lesson_items}) == 12
    assert len({(q["prompt"], json.dumps(q["solution_spec"], sort_keys=True)) for q in lesson_items}) == 12
    numeric_answers = [q["solution_spec"]["answer"] for q in lesson_items if q["type"] == "numeric"]
    assert len(numeric_answers) == len(set(numeric_answers)) == 6


def test_numbers_recompute_and_each_named_misconception_is_rejected():
    wrong = {
        "seal-leak": 2.0 / 60.0 * 1000,
        "unitary-current": 20.0 / 70.0,
        "macroscopic-current": 140.0,
        "two-state-open": 0.600,
        "two-state-tau": 0.240,
        "three-state-open": 0.750,
    }
    for slug, expected in DIRECT.items():
        item = BANK[f"{LESSON}:{slug}"]
        assert item["solution_spec"]["answer"] == pytest.approx(expected, rel=1e-12, abs=1e-12)
        assert item["points"] == 1 and item["solution_spec"]["significant_figures"] == 3
        unit = item["solution_spec"]["unit"]
        response = f"{shown(expected)} {unit}"
        assert grade(item, AttemptRequest(response=response)).correct, (slug, response)
        assert not grade(item, AttemptRequest(response=f"{shown(wrong[slug])} {unit}")).correct, slug


def test_direct_numeric_units_are_declared_and_enforced():
    for slug, expected_unit in DIRECT_UNITS.items():
        item = BANK[f"{LESSON}:{slug}"]
        spec = item["solution_spec"]
        assert spec["unit"] == expected_unit
        assert spec["unit_required"] is True
        value = shown(DIRECT[slug])
        assert grade(item, AttemptRequest(response=f"{value} {expected_unit}")).correct, slug
        assert not grade(item, AttemptRequest(response=value)).correct, slug
        assert not grade(item, AttemptRequest(response=f"{value} nA/V")).correct, slug


def test_clamp_fields_recompute_signed_drop_and_reject_each_named_misconception():
    item = BANK[f"{LESSON}:clamp-fidelity"]
    specs = {field["id"]: field for field in item["solution_spec"]["field_specs"]}
    tau = 12e6 * 40e-12 * 1e3
    drop = -800e-12 * 12e6 * 1e3
    vm = -100 - drop
    assert specs["tau_ms"]["answer"] == pytest.approx(tau) == pytest.approx(0.480)
    assert specs["ir_drop_mv"]["answer"] == pytest.approx(drop) == pytest.approx(-9.60)
    assert specs["vm_mv"]["answer"] == pytest.approx(vm) == pytest.approx(-90.4)
    assert vm - (-100) == pytest.approx(9.60)
    response = {"tau_ms": "0.480 ms", "ir_drop_mv": "-9.60 mV", "vm_mv": "-90.4 mV"}
    assert grade(item, AttemptRequest(response=response)).correct
    for field, wrong in (("tau_ms", "2.08 ms"), ("ir_drop_mv", "9.60 mV"), ("vm_mv", "-109.6 mV")):
        assert not grade(item, AttemptRequest(response={**response, field: wrong})).correct, field


def test_clamp_field_units_and_significant_figures_are_declared_and_enforced():
    item = BANK[f"{LESSON}:clamp-fidelity"]
    fields = {field["id"]: field for field in item["response_fields"]}
    specs = {field["id"]: field for field in item["solution_spec"]["field_specs"]}
    response = {"tau_ms": "0.480 ms", "ir_drop_mv": "-9.60 mV", "vm_mv": "-90.4 mV"}
    for field, expected_unit in CLAMP_UNITS.items():
        assert fields[field]["unit"] == expected_unit
        assert fields[field]["significant_figures"] == 3
        assert specs[field]["unit"] == expected_unit
        assert specs[field]["unit_required"] is True
        bare = {**response, field: response[field].removesuffix(f" {expected_unit}")}
        assert not grade(item, AttemptRequest(response=bare)).correct, field
        wrong_unit = {**response, field: f"{bare[field]} nA/V"}
        assert not grade(item, AttemptRequest(response=wrong_unit)).correct, field


def test_key_prompts_solutions_and_worked_example_are_pinned():
    assert "Compute the clamp time constant, the signed I_m R_s voltage drop and the actual membrane potential at the peak. Report exactly three significant figures for each field." in BANK[f"{LESSON}:clamp-fidelity"]["prompt"]
    assert "A patch has a 2.0 GΩ seal with 60 mV across it. What leak current flows? Enter the value and unit to three significant figures." in BANK[f"{LESSON}:seal-leak"]["prompt"]
    assert "A two-state gate opens at α = 0.40 ms⁻¹ and closes at β = 0.60 ms⁻¹. What is its steady open fraction? Enter the value as a fraction, with the unit word `fraction`, to three significant figures." in BANK[f"{LESSON}:two-state-open"]["prompt"]
    assert "For the chain C1 ⇌ C2 ⇌ O with forward rates 2.0 and 3.0 s⁻¹ and reverse rates 1.0 and 1.0 s⁻¹, what is the steady P_open? Enter the value as a fraction, with the unit word `fraction`, to three significant figures." in BANK[f"{LESSON}:three-state-open"]["prompt"]
    assert "With ionic current blocked and the linear capacitive transient subtracted, what does the integral of the remaining current transient measure?" in BANK[f"{LESSON}:gating-charge"]["prompt"]
    assert "τ = 12 MΩ × 40 pF = 0.480 ms. I_m R_s = −800 pA × 12 MΩ = −9.60 mV, so V_m = −100 − (−9.60) = −90.4 mV." in BANK[f"{LESSON}:clamp-fidelity"]["feedback"]["solution"]
    assert "I = V/R_seal = 60 mV / 2.0 GΩ = 60 × 10⁻³ V / 2.0 × 10⁹ Ω = 30.0 pA." in BANK[f"{LESSON}:seal-leak"]["feedback"]["solution"]
    assert "P_open = α/(α + β) = 0.40/1.00 = 0.400 fraction." in BANK[f"{LESSON}:two-state-open"]["feedback"]["solution"]
    assert "C2 = 2 C1 and O = 3 C2 = 6 C1, so the parts are 1:2:6 and P_open = 6/9 = 0.667 fraction." in BANK[f"{LESSON}:three-state-open"]["feedback"]["solution"]
    assert "The integral Q = ∫I_g dt is the gating charge moved by the voltage sensors." in BANK[f"{LESSON}:gating-charge"]["feedback"]["solution"]
    assert r"\tau &= R_s C_m = \left(12 \times 10^6\;\Omega\right)\!\left(40 \times 10^{-12}\;\mathrm{F}\right) = 4.80 \times 10^{-4}\;\mathrm{s} = \mathbf{0.480\;\mathrm{ms}}" in READING


def test_clamp_field_wrong_precision_inside_tolerance_is_reported():
    item = BANK[f"{LESSON}:clamp-fidelity"]
    response = {"tau_ms": "0.480 ms", "ir_drop_mv": "-9.60 mV", "vm_mv": "-90.4 mV"}
    assert grade(item, AttemptRequest(response=response)).correct
    for field, wrong in (("tau_ms", "0.4800 ms"), ("ir_drop_mv", "-9.600 mV"), ("vm_mv", "-90.40 mV")):
        result = grade(item, AttemptRequest(response={**response, field: wrong}))
        assert not result.correct, field
        component = next(item for item in result.feedback.components if item.field_id == field)
        assert component.diagnosis == "significant_figures_mistake", field


def test_all_nine_numeric_specs_require_three_significant_figures():
    numeric_specs = [
        BANK[f"{LESSON}:{slug}"]["solution_spec"] for slug in DIRECT
    ] + BANK[f"{LESSON}:clamp-fidelity"]["solution_spec"]["field_specs"]
    response_fields = BANK[f"{LESSON}:clamp-fidelity"]["response_fields"]
    assert len(numeric_specs) == 9
    assert all(spec["significant_figures"] == 3 for spec in numeric_specs)
    assert all(field["significant_figures"] == 3 for field in response_fields)


PRECISION_SOLUTIONS = {
    "physiology-project:rehearsal-1": ["72.0", "36.0"],
    "physiology-project:rehearsal-2": ["72.0", "36.0", "2.88", "1.44", "0.500"],
    "physiology-project:rehearsal-3": ["108", "0.540", "1.50"],
    "physiology-project:rehearsal-4": ["216", "36.0", "2.50"],
    "physiology-17:depth-1": ["10.0", "0.0250", "0.00250"],
    "physiology-17:depth-2": ["0.800", "31.2"],
    "physiology-17:depth-3": ["4.00", "6.25", "0.0250"],
    "physiology-18:depth-1": ["0.100", "−0.100"],
    "physiology-18:depth-3": ["0.200", "−0.0500"],
    "physiology-21:depth-2": ["7.50", "0.200", "3.50", "5.90 × 10²"],
    "physiology-22:depth-1": ["10.8", "0.0270", "0.00250", "1.80", "15.0"],
    "physiology-22:depth-2": ["9.00", "3.00", "0.0270", "0.0540"],
    "physiology-23:depth-1": ["0.100", "−0.200", "−0.750", "0.968", "0.150"],
    "physiology-23:depth-2": ["0.200", "−0.100", "0.0667", "−0.233"],
    "physiology-26:clamp-fidelity": ["0.480", "−9.60", "−90.4"],
}

@pytest.mark.parametrize(("question_id", "keys"), PRECISION_SOLUTIONS.items())
def test_feedback_solutions_show_authored_precision(question_id, keys):
    solution = BANK[question_id]["feedback"]["solution"]
    for key in keys:
        searchable = re.sub(r"(?<=\d)\.(?=\s|$)", " ", solution)
        assert re.search(rf"(?<![\d.]){re.escape(key)}(?![\d.])", searchable), (question_id, key)


def test_macroscopic_current_requires_scientific_notation_at_three_figures():
    item = BANK[f"{LESSON}:macroscopic-current"]
    assert grade(item, AttemptRequest(response="-1.40e2 pA")).correct
    two_figures = grade(item, AttemptRequest(response="-140 pA"))
    assert not two_figures.correct
    assert two_figures.feedback.diagnosis == "significant_figures_mistake"


def test_second_clamp_current_recomputes_to_the_lesson_value():
    drop = -160e-12 * 12e6 * 1e3
    assert drop == pytest.approx(-1.92)
    assert -100 - drop == pytest.approx(-98.1, abs=0.05)


def test_three_state_occupancy_recomputes():
    c2 = 2.0 / 1.0
    open_fraction = 3.0 * c2
    total = 1 + c2 + open_fraction
    assert [1 / total, c2 / total, open_fraction / total] == pytest.approx([1 / 9, 2 / 9, 6 / 9])
    assert open_fraction / total == pytest.approx(0.667, abs=5e-4)


def test_multiple_select_partial_credit():
    item = BANK[f"{LESSON}:model-evidence"]
    key = [0, 1, 3]
    assert item["points"] == 2 and item["solution_spec"]["answer"] == key
    assert item["solution_spec"]["partial_credit"] == "correct-minus-incorrect-clamped-v1"
    full = grade(item, AttemptRequest(response=key)).score
    two_correct = grade(item, AttemptRequest(response=[0, 1])).score
    two_correct_one_wrong = grade(item, AttemptRequest(response=[0, 1, 2])).score
    assert full == pytest.approx(2.0)
    assert 0 < two_correct < full
    assert 0 < two_correct_one_wrong < two_correct < full
    assert grade(item, AttemptRequest(response=[2])).score == 0
    assert grade(item, AttemptRequest(response=[0, 1, 2, 3, 4])).score < full


def test_choice_keys_follow_the_reading_and_wrong_options_fail():
    assert BANK[f"{LESSON}:config-cytoplasmic-face"]["solution_spec"]["answer"] == 2
    assert "inside-out" in BANK[f"{LESSON}:config-cytoplasmic-face"]["options"][2].lower()
    assert BANK[f"{LESSON}:config-preserve-cytosol"]["solution_spec"]["answer"] == 1
    assert "perforated" in BANK[f"{LESSON}:config-preserve-cytosol"]["options"][1].lower()
    assert BANK[f"{LESSON}:series-error-direction"]["solution_spec"]["answer"] == 1
    assert BANK[f"{LESSON}:gating-charge"]["solution_spec"]["answer"] == 1
    for slug in ("config-cytoplasmic-face", "config-preserve-cytosol", "series-error-direction", "gating-charge"):
        item = BANK[f"{LESSON}:{slug}"]
        assert grade(item, AttemptRequest(response=item["solution_spec"]["answer"])).correct
        for wrong in range(len(item["options"])):
            if wrong != item["solution_spec"]["answer"]:
                assert not grade(item, AttemptRequest(response=wrong)).correct, (slug, wrong)
    evidence = BANK[f"{LESSON}:model-evidence"]
    for wrong in (2, 4):
        assert grade(evidence, AttemptRequest(response=[wrong])).score == 0


def test_every_item_has_nonempty_unique_misconception_ids():
    misconception_ids = []
    for qid in QUESTIONS:
        ids = BANK[qid]["feedback"]["misconception_ids"]
        assert ids, qid
        misconception_ids.extend(ids)
    assert len(misconception_ids) == len(set(misconception_ids))
    assert "series-error-sign" in BANK[f"{LESSON}:series-error-direction"]["feedback"]["misconception_ids"]


def test_objective_ids_map_to_the_intended_objective():
    for slug, number in EXPECTED_OBJECTIVES.items():
        item = BANK[f"{LESSON}:{slug}"]
        assert item["objective_ids"] == [f"{LESSON}-objective-{number}"], slug


def test_source_map_registry_and_licence_are_link_only():
    mapped = next(m for m in SOURCE_MAP["modules"] if m["module_id"] == "physiology-module-26")
    assert mapped["relationship"] == "original-instruction-with-explicitly-synthetic-data-and-link-only-scientific-references"
    assert mapped["original_content"] and mapped["license"] == "CC-BY-4.0" and mapped["modifications"]
    expected = {
        "mit-6-021j-cells-tissues-2004-readings",
        "mit-6-021j-cells-tissues-2004-assignments",
        "mit-6-021j-cells-tissues-2004-tools",
        "neher-sakmann-1976-single-channel-currents",
        "hamill-et-al-1981-patch-clamp-techniques",
        "armstrong-bezanilla-1974-gating-charge",
        "colquhoun-hawkes-1982-burst-kinetics",
        "bezanilla-2000-voltage-sensor",
        "mit-6-021j-cells-tissues-2004-calendar",
    }
    assert set(mapped["source_ids"]) == expected
    module = MANIFEST["modules"][-1]
    assert set(module["source_ids"]) == expected
    for sid in expected - {"mit-6-021j-cells-tissues-2004-calendar"}:
        source = REGISTRY[sid]
        assert source["accessed_at"] == "2026-12-08"
        assert source["permissions"] == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        assert source["imported_assets"] == []
        assert "physiology-module-26" in source["mapped_modules"]
    assert "physiology-module-26" in REGISTRY["mit-6-021j-cells-tissues-2004-calendar"]["mapped_modules"]
    assert "doi.org/10.1038/260799a0" in REGISTRY["neher-sakmann-1976-single-channel-currents"]["url"]
    assert "doi.org/10.1007/BF00656997" in REGISTRY["hamill-et-al-1981-patch-clamp-techniques"]["url"]
    assert "doi.org/10.1085/jgp.63.5.533" in REGISTRY["armstrong-bezanilla-1974-gating-charge"]["url"]
    assert "doi.org/10.1098/rstb.1982.0156" in REGISTRY["colquhoun-hawkes-1982-burst-kinetics"]["url"]
    assert "doi.org/10.1152/physrev.2000.80.2.555" in REGISTRY["bezanilla-2000-voltage-sensor"]["url"]


def test_version_counts_and_no_clinical_advice():
    assert MANIFEST["version"] == "0.9.0"
    assert MANIFEST["maturity"] == "partial" and MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert len(MANIFEST["modules"]) == 28
    assert len(BANK) == 175
    assert "gives no medical advice" in READING or "treatment recommendation" in READING
    assert "synthetic" in READING and "clinical measurement" in READING
    assert re.search(r"no value claimed for a person", READING)


def test_limitation_inventory_and_omissions_updated():
    inventory = next(x for x in MANIFEST["limitations"] if x.startswith("Of the "))
    assert "177 numerical answers" in inventory and "45 require units" in inventory
    assert "96 check significant figures" in inventory and "0 check dimensions" in inventory
    assert any("patch-clamp" in x.lower() for x in MANIFEST["limitations"])
    assert any("written topology-selection reasoning" in x for x in MANIFEST["limitations"])
    assert any("dwell" in x.lower() for x in MANIFEST["intentionally_omitted"])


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


def test_e2e_lesson_26_check_blocks_pin_units_and_metadata():
    spec = (ROOT / "frontend/e2e/course-projects.spec.ts").read_text(encoding="utf-8")
    clamp = e2e_check_block(spec, 'question: "physiology-26:clamp-fidelity"')
    assert "number: 26" in clamp
    assert 'tau_ms: "0.480 ms"' in clamp
    assert 'ir_drop_mv: "−9.60 mV"' in clamp
    assert 'vm_mv: "−90.4 mV"' in clamp
    assert "questions: 12" in clamp
    assert "points: 3" in clamp
    seal = e2e_check_block(spec, 'question: "physiology-26:seal-leak"')
    assert "number: 26" in seal
    assert 'value: "3.00e1"' in seal
    assert 'unit: "pA"' in seal
    assert "points: 1" in seal
