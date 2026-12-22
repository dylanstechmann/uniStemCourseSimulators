"""Independent checks for the General Chemistry II entropy lesson."""

from __future__ import annotations

import json
import math
import re
from pathlib import Path

import pytest
from courselab.grading import grade
from courselab.schemas import AttemptRequest

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/general-chemistry-2"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads(
        (COURSE / "question-banks/practice.json").read_text(encoding="utf-8")
    )["questions"]
}
CARDS = json.loads(
    (COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8")
)["cards"]
LESSON_ID = "general-chemistry-2-22"
NUMERIC_KEYS = {
    "reversible-heat": 900 / 300,
    "surroundings-heat": 4000 / 320,
    "universe-sum": -9.0 + 14.0,
    "boltzmann-ratio": 1.380649e-23 * math.log(4),
    "microstates-three-boxes": 3**4,
    "uniform-probability": 6 / 16,
    "fusion-entropy": 7200 / 240,
    "standard-reaction-entropy": 188.0 + 130.0 - 210.0,
    "gibbs-to-universe": 6000 / 300,
}


def test_entropy_lesson_is_bounded_and_scheduled_before_free_energy():
    module = next(m for m in MANIFEST["modules"] if m["id"] == "general-chemistry-2-module-22")
    lesson = module["lessons"][0]
    assert MANIFEST["version"] == "0.8.0"
    assert lesson["id"] == LESSON_ID
    assert lesson["reading"] == "modules/22-entropy-second-and-third-laws.md"
    assert lesson["objectives"] == [
        "general-chemistry-2-22-objective-1",
        "general-chemistry-2-22-objective-2",
        "general-chemistry-2-22-objective-3",
    ]
    assert len(lesson["question_ids"]) == 12
    assert len(lesson["card_ids"]) == 4
    assert "general-chemistry-2-22-practice" in MANIFEST["duration"]["weeks"][1]["assessment_ids"]
    assert MANIFEST["duration"]["weeks"][1]["lesson_ids"] == [
        "general-chemistry-2-22",
        "general-chemistry-2-8",
    ]
    assessment = next(
        a for a in MANIFEST["assessments"] if a["id"] == "general-chemistry-2-22-practice"
    )
    assert assessment["points"] == 12
    assert assessment["question_ids"] == lesson["question_ids"]
    assert "general-chemistry-2-outcome-5" in assessment["objective_ids"]


@pytest.mark.parametrize("item, expected", NUMERIC_KEYS.items(), ids=list(NUMERIC_KEYS))
def test_entropy_numeric_keys_recompute_and_grader_rejects_perturbation(item, expected):
    question = BANK[f"{LESSON_ID}:{item}"]
    spec = question["solution_spec"]
    assert spec["answer"] == pytest.approx(expected, rel=1e-12, abs=1e-30)
    assert spec["unit_required"] is False
    assert grade(question, AttemptRequest(response=format(expected, ".10g"))).correct
    assert not grade(
        question, AttemptRequest(response=format(expected * 1.1 + 1e-30, ".10g"))
    ).correct


@pytest.mark.parametrize(
    "item, required_phrase",
    [
        ("system-negative", "surroundings gained more entropy"),
        ("positive-sign", "increases the number of gas molecules"),
        ("third-law-condition", "pure, perfect crystal at 0 K"),
    ],
)
def test_entropy_single_choice_keys_are_semantically_anchored(item, required_phrase):
    question = BANK[f"{LESSON_ID}:{item}"]
    answer = question["solution_spec"]["answer"]
    assert 0 <= answer < len(question["options"])
    assert required_phrase in question["options"][answer]
    assert grade(question, AttemptRequest(response=str(answer))).correct
    wrong = (answer + 1) % len(question["options"])
    assert not grade(question, AttemptRequest(response=str(wrong))).correct


def test_entropy_cards_objectives_and_sources_are_link_only():
    cards = [c for c in CARDS if c["lesson_id"] == LESSON_ID]
    assert len(cards) == 4
    assert {c["objective_ids"][0] for c in cards} == {
        "general-chemistry-2-22-objective-1",
        "general-chemistry-2-22-objective-2",
        "general-chemistry-2-22-objective-3",
    }
    source_map = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    entry = next(
        m for m in source_map["modules"] if m["module_id"] == "general-chemistry-2-module-22"
    )
    assert entry["relationship"] == "original-instruction-with-link-only-scope-comparators"
    assert entry["original_content"] is True
    registry = {
        s["id"]: s
        for s in json.loads(
            (ROOT / "content/sources/registry.json").read_text(encoding="utf-8")
        )["sources"]
    }
    for source_id in entry["source_ids"]:
        record = registry[source_id]
        assert record["permissions"]["linking"] is True
        assert record["permissions"]["adaptation"] is False
        assert record["imported_assets"] == []
        assert "general-chemistry-2-module-22" in record["mapped_modules"]


def test_entropy_reading_statements_match_the_model():
    text = (COURSE / "modules/22-entropy-second-and-third-laws.md").read_text(
        encoding="utf-8"
    )
    for fragment in [
        r"\Delta S = \frac{q_{\mathrm{rev}}}{T}",
        r"S &= k_{\mathrm{B}} \ln W",
        r"\Delta S_{\mathrm{univ}} &= \Delta S_{\mathrm{sys}} + \Delta S_{\mathrm{surr}}",
        r"= \Delta S_{\mathrm{sys}} - \frac{\Delta H_{\mathrm{sys}}}{T}",
        r"\Delta S^\circ = \sum_i \nu_i S^\circ(\text{products}) - \sum_j \nu_j S^\circ(\text{reactants})",
        "900 J",
        "3.00 J/K",
        "7.20 kJ/mol",
        "30.0 J/(mol·K)",
        "+108.0 J/(mol·K)",
        "+20.0 J/K",
        r"pure, perfect crystalline substance at $0\ \mathrm{K}$",
        "glasses",
    ]:
        assert fragment in text
    assert r"-\frac{\Delta G_{\mathrm{sys}}}{T}" in text and "constant temperature and pressure" in text
    assert "degrees Celsius" in text and "0.375" in text
    assert not re.search(r"!\[[^\]]*\]\(", text)
    assert len(text.split()) > 700


def test_free_energy_lesson_links_back_to_entropy():
    text = (COURSE / "modules/08-free-energy-and-equilibrium.md").read_text(
        encoding="utf-8"
    )
    assert "[entropy lesson](22-entropy-second-and-third-laws.md)" in text
