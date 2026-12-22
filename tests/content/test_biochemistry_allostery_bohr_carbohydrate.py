"""Biochemistry 0.8.0 lessons 35 (allostery), 36 (Bohr/BPG/CO2), and 37 (carbohydrates).

Independently recomputes all worked-example values, numeric items, and data-interpretation
fields, tests courselab.grading.grade() on exact answers, named misconceptions, unit rules,
and significant-figure enforcement, and verifies schedule, source-map, and R4 boundaries.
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
COURSE = ROOT / "content/courses/biochemistry"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))["questions"]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
CROSSWALK = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
SYLLABUS = (COURSE / "syllabus.md").read_text(encoding="utf-8")

R35 = (COURSE / "modules/35-allosteric-models-and-hemoglobin-cooperativity.md").read_text(encoding="utf-8")
R36 = (COURSE / "modules/36-bohr-effect-bpg-and-co2-transport.md").read_text(encoding="utf-8")
R37 = (COURSE / "modules/37-carbohydrate-structure-stereochemistry-and-polysaccharides.md").read_text(encoding="utf-8")


def stated(text: str, *phrases: str) -> None:
    missing = [phrase for phrase in phrases if phrase not in text]
    assert not missing, missing


def mwc_r_fraction(n: int, allosteric_l: float, c: float, alpha: float) -> float:
    r_term = (1 + alpha) ** n
    t_term = allosteric_l * (1 + c * alpha) ** n
    return r_term / (t_term + r_term)


def mwc_y_saturation(n: int, allosteric_l: float, c: float, alpha: float) -> float:
    denom = allosteric_l * (1 + c * alpha) ** n + (1 + alpha) ** n
    numer = allosteric_l * c * alpha * (1 + c * alpha) ** (n - 1) + alpha * (1 + alpha) ** (n - 1)
    return numer / denom


def knf_dimer_y(ka: float, ligand: float, sigma: float) -> float:
    x = ka * ligand
    return (x + sigma * x ** 2) / (1 + 2 * x + sigma * x ** 2)


def hill_y(p: float, p50: float, n: float = 2.8) -> float:
    return p ** n / (p50 ** n + p ** n)


def three_sig_figs(value: float) -> str:
    if value == 0:
        return "0.00"
    decimals = max(0, 2 - math.floor(math.log10(abs(value))))
    return f"{value:.{decimals}f}"


def test_lesson_35_worked_example_numbers_recompute():
    alpha = 10.0 / 2.0
    r_bar = mwc_r_fraction(4, 1000.0, 0.020, alpha)
    y_bar = mwc_y_saturation(4, 1000.0, 0.020, alpha)
    y_knf = knf_dimer_y(1.0, 1.0, 0.25)
    assert r_bar > y_bar
    assert round(r_bar, 3) == 0.470
    assert round(y_bar, 3) == 0.440
    assert round(y_knf, 3) == 0.385
    stated(R35, "1296.0", "1464.1", "2760.1", "0.4695", "0.4395", "0.3846")


def test_lesson_36_worked_example_numbers_recompute():
    f_t_74 = 1 / (1 + 10 ** (7.4 - 8.0))
    f_r_74 = 1 / (1 + 10 ** (7.4 - 6.5))
    assert round(f_t_74 - f_r_74, 4) == 0.6874
    p50_72 = 26.0 * 10 ** (-0.48 * (7.2 - 7.4))
    assert round(p50_72, 2) == 32.43
    unload_74 = 100 * (hill_y(100.0, 26.0) - hill_y(30.0, 26.0))
    unload_72 = 100 * (hill_y(100.0, 26.0) - hill_y(30.0, p50_72))
    assert round(unload_74, 2) == 37.87
    assert round(unload_72, 2) == 53.19
    l_eff = 250 * (1 + 4.95 / 0.050)
    assert l_eff == 25000
    assert round(0.75 * (2.00 - 0.14 - 0.26), 2) == 1.20
    stated(R36, "0.7992", "0.1118", "32.43", "37.87%", "53.19%", "25{,}000", "1.20")


def test_lesson_37_worked_example_numbers_recompute():
    f_alpha = (52.7 - 18.7) / (112.2 - 18.7)
    f_beta = 1 - f_alpha
    k_eq = f_beta / f_alpha
    dg = -2.479 * math.log(k_eq)
    assert round(f_alpha, 4) == 0.3636
    assert round(f_beta, 4) == 0.6364
    assert round(k_eq, 3) == 1.750
    assert round(dg, 3) == -1.387
    assert 1200 // 12 + 1 == 101
    assert 30 * 2 == 60
    stated(R37, "0.3636", "0.6364", "1.750", "-1.387", "101", "60")


def test_lessons_35_to_37_manifest_schedule_cards_and_links():
    assert (
        MANIFEST["version"],
        MANIFEST["maturity"],
        MANIFEST["review"]["status"],
        MANIFEST["grading_policy"]["mode"],
    ) == ("0.8.1", "partial", "unreviewed", "formative-only")
    assert MANIFEST["version"] == MANIFEST["history"][-1]["version"]
    assert "Version: 0.8.1." in SYLLABUS

    weeks = {w["week"]: w for w in MANIFEST["duration"]["weeks"]}
    assert "biochemistry-35" in weeks[4]["lesson_ids"]
    assert "biochemistry-36" in weeks[4]["lesson_ids"]
    assert "biochemistry-37" in weeks[9]["lesson_ids"]
    assert "biochemistry-35-practice" in weeks[4]["assessment_ids"]
    assert "biochemistry-36-practice" in weeks[4]["assessment_ids"]
    assert "biochemistry-37-practice" in weeks[9]["assessment_ids"]
    assert weeks[4]["lesson_ids"].index("biochemistry-7") < weeks[4]["lesson_ids"].index("biochemistry-35")
    assert weeks[4]["lesson_ids"].index("biochemistry-35") < weeks[4]["lesson_ids"].index("biochemistry-36")
    # Week 9 carbohydrate lesson precedes Week 10 glycolysis.
    assert "biochemistry-10" in weeks[10]["lesson_ids"]

    objectives = {o["id"]: o for o in MANIFEST["lesson_objectives"]}
    outcomes = {o["id"] for o in MANIFEST["outcomes"]}
    lessons = {lesson["id"]: lesson for m in MANIFEST["modules"] for lesson in m["lessons"]}
    assessments = {a["id"]: a for a in MANIFEST["assessments"]}
    smap = {m["module_id"]: m for m in SOURCE_MAP["modules"]}

    for num, text in ((35, R35), (36, R36), (37, R37)):
        lid = f"biochemistry-{num}"
        lesson = lessons[lid]
        assert len(text.split()) >= 1200
        assert len(lesson["question_ids"]) == 9
        assert len(lesson["card_ids"]) == 4
        assert {c["id"] for c in CARDS if c["lesson_id"] == lid} == set(lesson["card_ids"])
        covered = {oid for qid in lesson["question_ids"] for oid in BANK[qid]["objective_ids"]}
        assert covered == set(lesson["objectives"])
        for oid in lesson["objectives"]:
            assert objectives[oid]["description"] in text
            assert set(objectives[oid]["course_outcome_ids"]) <= outcomes
        assessment = assessments[f"{lid}-practice"]
        assert assessment["question_ids"] == lesson["question_ids"]
        assert assessment["points"] == sum(BANK[qid]["points"] for qid in lesson["question_ids"]) == 11
        assert f"biochemistry-module-{num}" in smap
        assert smap[f"biochemistry-module-{num}"]["original_content"] is True
        stated(text, "link-only", "partial, unreviewed and formative-only", "no laboratory protocol", "substantial AI assistance")

    # Crosswalk marks the 3 primary gaps as Covered in 0.8.0 while preserving secondary gaps.
    stated(
        CROSSWALK,
        "Covered in 0.8.0",
        "modules/35-allosteric-models-and-hemoglobin-cooperativity.md",
        "modules/36-bohr-effect-bpg-and-co2-transport.md",
        "modules/37-carbohydrate-structure-stereochemistry-and-polysaccharides.md",
        "Covered in 0.8.0; previously shallow",
        "| Proteolytic activation of enzymes | — | Part B | — | Absent; named only by Guelph |",
        "| Reading a research article and writing a lay summary |",
        "Gating mechanisms of ion channels",
    )


def test_r4_exclusions_and_absent_terms():
    forbidden_r4 = (
        r"\bhuman dosing\b",
        r"\bclinical trial\b",
        r"\bfda\b",
        r"\bdiagnostic cutoff\b",
        r"\bcommercialization\b",
        r"\bdose recommendation\b",
    )
    for text in (R35, R36, R37):
        for pat in forbidden_r4:
            assert not re.search(pat, text, re.IGNORECASE), pat
        assert "medical advice" in text

    absent_terms = (r"\bzymogen", r"proteolytic activation", r"\blay summary\b")
    for module in MANIFEST["modules"]:
        for lesson in module["lessons"]:
            text = (COURSE / lesson["reading"]).read_text(encoding="utf-8")
            for term in absent_terms:
                assert not re.search(term, text, re.IGNORECASE), (lesson["id"], term)


NUMERIC_EXPECTED_AND_MISCONCEPTIONS = {
    "biochemistry-35:mwc-r-fraction": (
        mwc_r_fraction(4, 500.0, 0.0, 4.0),
        (1 + 4.0) / (500 + 1 + 4.0),  # forgetting the exponent n = 4
    ),
    "biochemistry-35:mwc-y-saturation": (
        mwc_y_saturation(4, 1000.0, 0.050, 20.0 / 4.0),
        mwc_r_fraction(4, 1000.0, 0.050, 20.0 / 4.0),  # confusing R_bar with Y_bar
    ),
    "biochemistry-35:mwc-l-effective-inhibitor": (
        210.0 * (1 + 10.0 / 10.0) ** 4,
        210.0 * (1 + 10.0 / 10.0),  # forgetting the site exponent m = 4
    ),
    "biochemistry-35:knf-dimer-saturation": (
        knf_dimer_y(0.50, 2.0, 4.0),
        knf_dimer_y(0.50, 2.0, 1.0),  # setting sigma = 1 (independent sites)
    ),
    "biochemistry-35:knf-negative-cooperativity": (
        knf_dimer_y(2.0, 1.0, 0.20),
        knf_dimer_y(2.0, 1.0, 1.0),  # ignoring negative coupling sigma = 0.20
    ),
    "biochemistry-36:his146-protonation-shift": (
        1 / (1 + 10 ** (7.3 - 8.0)) - 1 / (1 + 10 ** (7.3 - 6.5)),
        1 / (1 + 10 ** (8.0 - 7.3)) - 1 / (1 + 10 ** (6.5 - 7.3)),  # acid vs base formula inverted
    ),
    "biochemistry-36:bohr-p50-shift": (
        26.0 * 10 ** (-0.45 * (7.15 - 7.40)),
        26.0 * 10 ** (0.45 * (7.15 - 7.40)),  # wrong sign of Bohr coefficient
    ),
    "biochemistry-36:bohr-unloading-gain": (
        100.0 * (hill_y(100.0, 26.0) - hill_y(30.0, 32.0)),
        100.0 * (hill_y(100.0, 26.0) - hill_y(30.0, 26.0)),  # omitting tissue Bohr P50 shift
    ),
    "biochemistry-36:bpg-leff-scaling": (
        350.0 * (1 + 4.36 / 0.040),
        350.0 / (1 + 4.36 / 0.040),  # dividing instead of multiplying L0
    ),
    "biochemistry-36:co2-bicarbonate-fraction": (
        (2.40 - 0.18 - 0.36) / 2.40 * 100.0,
        (0.18 + 0.36) / 2.40 * 100.0,  # reporting non-bicarbonate fraction
    ),
    "biochemistry-37:aldohexose-stereoisomers": (
        2 ** 4,
        2 ** 5,  # counting C1 or C6 as chiral
    ),
    "biochemistry-37:mutarotation-alpha-fraction": (
        (55.0 - 20.0) / (120.0 - 20.0),
        (120.0 - 55.0) / (120.0 - 20.0),  # solving for beta instead of alpha
    ),
    "biochemistry-37:anomer-delta-g": (
        -2.479 * math.log(0.70 / 0.30),
        2.479 * math.log(0.70 / 0.30),  # sign flip (+2.10 instead of -2.10)
    ),
    "biochemistry-37:glycogen-nonreducing-ends": (
        1800 // 12 + 1,
        1800 // 12,  # forgetting the original chain's non-reducing end (+1)
    ),
    "biochemistry-37:gag-negative-charge": (
        45 * 3,
        45 * 2,  # counting only one sulfate instead of two
    ),
}


def test_every_new_numeric_item_matches_recalculation_and_grader():
    numeric = {qid for qid, q in BANK.items() if q["type"] == "numeric" and re.match(r"biochemistry-3[567]:", qid)}
    assert numeric == set(NUMERIC_EXPECTED_AND_MISCONCEPTIONS)
    for qid, (expected, wrong) in NUMERIC_EXPECTED_AND_MISCONCEPTIONS.items():
        item = BANK[qid]
        spec = item["solution_spec"]
        allowed = spec["tolerance"] + (spec.get("relative_tolerance") or 0) * abs(spec["answer"])
        assert abs(spec["answer"] - expected) <= allowed, qid
        unit_suffix = f" {spec['unit']}" if spec["unit_required"] else ""
        if spec["significant_figures"] == 3:
            assert item["prompt"].endswith("to three significant figures."), qid
            shown = three_sig_figs(expected) + unit_suffix
            wrong_shown = three_sig_figs(wrong) + unit_suffix
            four_figs = three_sig_figs(expected) + "0" + unit_suffix
            assert grade(item, AttemptRequest(response=shown)).correct, (qid, shown)
            assert not grade(item, AttemptRequest(response=wrong_shown)).correct, (qid, wrong_shown)
            assert not grade(item, AttemptRequest(response=four_figs)).correct, (qid, four_figs)
            if spec["unit_required"]:
                assert not grade(item, AttemptRequest(response=three_sig_figs(expected))).correct, qid
        else:
            shown = f"{expected:.0f}" + unit_suffix
            wrong_shown = f"{wrong:.0f}" + unit_suffix
            assert grade(item, AttemptRequest(response=shown)).correct, qid
            assert not grade(item, AttemptRequest(response=wrong_shown)).correct, qid


def test_data_interpretation_items_recompute_and_grade():
    di_cases = [
        ("biochemistry-35:mwc-vs-knf-comparison", "r_state_exclusive", mwc_r_fraction(4, 256.0, 0.0, 3.0), "model_discrimination"),
        ("biochemistry-36:bohr-and-haldane-ledger", "chloride_imported", 1.80 * 0.80, "haldane_interpretation"),
        ("biochemistry-37:anomeric-equilibrium-and-epimers", "keq_beta_over_alpha", 0.75 / 0.25, "chair_stability_interpretation"),
    ]
    for qid, num_id, expected, choice_id in di_cases:
        item = BANK[qid]
        specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
        assert specs[num_id]["answer"] == pytest.approx(expected, rel=1e-9)
        ok_resp = {num_id: three_sig_figs(expected), choice_id: str(specs[choice_id]["answer"])}
        assert grade(item, AttemptRequest(response=ok_resp)).correct, qid
        bad_num = {num_id: three_sig_figs(expected * 1.5), choice_id: str(specs[choice_id]["answer"])}
        assert not grade(item, AttemptRequest(response=bad_num)).correct, qid
        bad_choice = {num_id: three_sig_figs(expected), choice_id: str((specs[choice_id]["answer"] + 1) % 4)}
        assert not grade(item, AttemptRequest(response=bad_choice)).correct, qid


@pytest.mark.parametrize(
    "qid",
    [
        "biochemistry-35:tr-transition-structure",
        "biochemistry-35:k-versus-v-type-effectors",
        "biochemistry-36:bpg-hbf-structural-basis",
        "biochemistry-36:chloride-shift-mechanism",
        "biochemistry-37:reducing-sugar-classification",
        "biochemistry-37:cellulose-vs-amylose-geometry",
    ],
)
def test_single_choice_items_accept_only_the_key(qid):
    item = BANK[qid]
    key = item["solution_spec"]["answer"]
    accepted = [i for i in range(len(item["options"])) if grade(item, AttemptRequest(response=str(i))).correct]
    assert accepted == [key]


@pytest.mark.parametrize(
    "qid",
    [
        "biochemistry-35:allostery-claims",
        "biochemistry-36:co2-bohr-claims",
        "biochemistry-37:carbohydrate-claims",
    ],
)
def test_multiple_select_items_grade_with_partial_credit(qid):
    item = BANK[qid]
    assert item["solution_spec"]["answer"] == [0, 2, 3] or item["solution_spec"]["answer"] == [0, 1, 2]
    key = item["solution_spec"]["answer"]
    wrong = [i for i in range(len(item["options"])) if i not in key]
    assert grade(item, AttemptRequest(response=key)).score == pytest.approx(2.0)
    assert grade(item, AttemptRequest(response=key[:2])).score == pytest.approx(4 / 3)
    assert grade(item, AttemptRequest(response=key + [wrong[0]])).score == pytest.approx(4 / 3)
    assert grade(item, AttemptRequest(response=wrong)).score == pytest.approx(0.0)
