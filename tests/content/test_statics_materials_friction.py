"""Statics & Materials 0.9.0 friction: independent exact and transcendental key checks.

The calculations below use exact rational equilibrium for the horizontal/incline/counterweight
examples and math.atan/math.exp for friction-angle and capstan values. Real grader calls accept
correct responses and reject wrong values, directions and insufficient significant figures.
These are same-AI consistency checks, not engineering review or operational guidance.
"""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction as Fr
from pathlib import Path

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/statics-materials"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))["questions"]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
LESSONS = {lesson["id"]: lesson for module in MANIFEST["modules"] for lesson in module["lessons"]}
MODULES = {module["id"]: module for module in MANIFEST["modules"]}
ASSESSMENTS = {assessment["id"]: assessment for assessment in MANIFEST["assessments"]}
FRICTION = "statics-materials-23"
LESSON = LESSONS[FRICTION]
READING = (COURSE / LESSON["reading"]).read_text(encoding="utf-8")


def response(value) -> str:
    return f"{float(value):.3g}" if abs(value) >= 100 else f"{float(value):#.3g}"


def test_locked_horizontal_and_incline_calculations():
    # A: the actual sub-limit force is set by equilibrium, not by the static upper bound.
    weight, mu_s, pull = Fr(80), Fr(1, 4), Fr(12)
    normal = weight
    static_bound = mu_s * normal
    assert (normal, static_bound) == (80, 20)
    assert pull < static_bound and pull == 12

    # B: on an incline, |F|/N = tan(alpha) <= mu_s.
    critical_angle = math.atan(1.0)
    assert math.isclose(math.tan(critical_angle), 1.0, rel_tol=0.0, abs_tol=1e-15)
    assert math.degrees(critical_angle) == 45.0

    # C: F = W sin(alpha) - W0 and |F| <= mu_s W cos(alpha).
    weight, sine, cosine, mu_s = Fr(240), Fr(3, 5), Fr(4, 5), Fr(1, 4)
    normal = weight * cosine
    downhill = weight * sine
    bound = mu_s * normal
    lower = downhill - bound
    upper = downhill + bound
    interior_friction = downhill - Fr(108)
    assert (normal, downhill, bound) == (192, 144, 48)
    assert (lower, upper, interior_friction) == (96, 192, 36)
    assert lower < Fr(108) < upper and interior_friction < bound
    assert downhill - lower == bound  # lower endpoint: positive/uphill friction
    assert downhill - upper == -bound  # upper endpoint: negative/downhill friction


def test_locked_capstan_calculation():
    ratio = math.exp(0.25 * math.pi)
    holding = 200 * math.exp(-0.25 * math.pi)
    assert ratio == pytest.approx(2.1932800507380152, rel=1e-14)
    assert holding == pytest.approx(91.18762555319925, rel=1e-14)
    assert 200 / ratio == pytest.approx(holding, rel=1e-14)
    for phrase in ("2.193280…", "91.1876… N", "91.2 N", "β in radians"):
        assert phrase in READING


@pytest.mark.parametrize(
    "qid,expected,wrong",
    [
        ("horizontal-threshold", Fr(36), Fr(40)),
        ("friction-angle", math.degrees(math.atan(0.5)), 29.0),
        ("capstan-ratio", math.exp(0.4 * math.pi), 3.90),
        ("capstan-holding-force", 150 * math.exp(-0.4 * math.pi), 47.0),
    ],
)
def test_standalone_numeric_keys_recompute_and_grade(qid, expected, wrong):
    item = BANK[f"{FRICTION}:{qid}"]
    spec = item["solution_spec"]
    assert spec["answer"] == pytest.approx(float(expected), rel=1e-13)
    assert spec["significant_figures"] == 3
    assert spec["unit"] == "" and spec["unit_required"] is False and spec["dimensions"] is None
    assert spec["tolerance"] > 0
    assert grade(item, AttemptRequest(response=response(expected))).correct
    assert not grade(item, AttemptRequest(response=response(wrong))).correct


def test_significant_figure_rules_are_enforced():
    threshold = BANK[f"{FRICTION}:horizontal-threshold"]
    ratio = BANK[f"{FRICTION}:capstan-ratio"]
    assert not grade(threshold, AttemptRequest(response="36")).correct  # two significant figures
    wrong_precision = grade(ratio, AttemptRequest(response="3.5136"))
    assert not wrong_precision.correct  # five significant figures, within numeric tolerance
    assert wrong_precision.feedback.diagnosis == "significant_figures_mistake"
    for qid in LESSON["question_ids"]:
        item = BANK[qid]
        specs = item["solution_spec"].get("field_specs", [item["solution_spec"]])
        for spec in specs:
            if spec.get("type", item["type"]) == "numeric":
                assert spec["significant_figures"] == 3, qid
                assert spec["unit"] == "" and spec["unit_required"] is False and spec["dimensions"] is None, qid


def test_incline_contact_fields_and_direction_grade():
    item = BANK[f"{FRICTION}:incline-contact"]
    correct = {"normal": "192", "friction": "36.0"}
    assert grade(item, AttemptRequest(response=correct)).correct
    assert not grade(item, AttemptRequest(response={**correct, "friction": "-36.0"})).correct
    assert not grade(item, AttemptRequest(response={**correct, "normal": "190"})).correct


def test_counterweight_interval_fields_and_wrong_order_grade():
    item = BANK[f"{FRICTION}:counterweight-range"]
    correct = {"minimum": "96.0", "maximum": "192"}
    assert grade(item, AttemptRequest(response=correct)).correct
    assert not grade(item, AttemptRequest(response={"minimum": "192", "maximum": "96.0"})).correct
    assert not grade(item, AttemptRequest(response={**correct, "minimum": "95.0"})).correct


def test_choice_items_accept_only_the_key():
    for qid in (f"{FRICTION}:sub-limit-friction", f"{FRICTION}:impending-directions"):
        item = BANK[qid]
        accepted = [index for index in range(len(item["options"])) if grade(item, AttemptRequest(response=str(index))).correct]
        assert accepted == [item["solution_spec"]["answer"]]


def test_schedule_assessment_and_objective_mappings():
    assert MANIFEST["version"] == "0.10.0" and MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed" and MANIFEST["grading_policy"]["mode"] == "formative-only"
    weeks = MANIFEST["duration"]["weeks"]
    assert len(weeks) == 14
    week1 = weeks[0]
    assert week1["lesson_ids"][2:5] == ["statics-materials-20", FRICTION, "statics-materials-22"]
    assert week1["assessment_ids"][2:5] == ["statics-materials-20-practice", "statics-materials-23-practice", "statics-materials-22-practice"]
    scheduled = [lesson_id for week in weeks for lesson_id in week["lesson_ids"]]
    assert len(scheduled) == len(set(scheduled)) == 25

    assert MODULES["statics-materials-module-23"]["lessons"] == [LESSON]
    assert LESSON["title"] == "Friction: impending slip, inclined planes and the capstan effect"
    assert LESSON["reading"] == "modules/19-friction-impending-slip-and-capstan.md"
    assert len(LESSON["question_ids"]) == 8 and len(LESSON["card_ids"]) == 4
    assessment = ASSESSMENTS["statics-materials-23-practice"]
    assert assessment["question_ids"] == LESSON["question_ids"]
    assert assessment["points"] == sum(BANK[qid]["points"] for qid in LESSON["question_ids"]) == 10
    assert {objective for qid in LESSON["question_ids"] for objective in BANK[qid]["objective_ids"]} == set(LESSON["objectives"])
    objectives = {objective["id"]: objective for objective in MANIFEST["lesson_objectives"]}
    assert len(LESSON["objectives"]) == 4
    assert all(objectives[oid]["course_outcome_ids"] == ["statics-materials-outcome-1"] for oid in LESSON["objectives"])
    assert len([card for card in CARDS if card["lesson_id"] == FRICTION]) == 4
    assert not any("Friction (2.001 lecture 4)" in item for item in MANIFEST["intentionally_omitted"])


def test_source_permissions_and_provenance():
    registry = {
        source["id"]: source
        for source in json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))["sources"]
    }
    source = registry["mit-2001-friction"]
    assert source["url"].endswith("95f00a0577d6a6d1dd5c953188ae62e7_lec4.pdf")
    assert "resources/lec4/" in source["third_party_notes"]
    assert source["checksum"] is None and source["imported_assets"] == []
    for source_id in MODULES["statics-materials-module-23"]["source_ids"]:
        permissions = registry[source_id]["permissions"]
        assert permissions == {"linking": True, "quotation": False, "adaptation": False, "redistribution": False}
        assert "statics-materials-module-23" in registry[source_id]["mapped_modules"]
    source_map = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    mapped = next(item for item in source_map["modules"] if item["lesson_id"] == FRICTION)
    assert mapped["original_content"] is True
    assert mapped["source_ids"] == ["mit-2001-syllabus", "mit-2001-readings", "mit-2001-friction"]
    assert all(item["provenance"]["kind"] == "original" for item in (BANK[qid] for qid in LESSON["question_ids"]))


def test_reading_scope_status_and_locked_values():
    assert 900 <= len(READING.split()) <= 1200
    for phrase in (
        "substantially AI-assisted",
        "ungraded and unreviewed",
        "N = W cos α",
        "45.0°",
        "192 N",
        "96.0 N ≤ W₀ ≤ 192 N",
        "36.0 N uphill",
        "normal-resultant shifting",
        "not design or operation",
        "wedges, ladders",
        "physical test protocols",
        "Lecture 4 PDF",
    ):
        assert phrase in READING, phrase


def test_archived_080_snapshot_is_verbatim_and_pins_old_package():
    archive = ROOT / "docs/STATICS_MATERIALS_REVIEW_SNAPSHOT-0.8.0.md"
    current = ROOT / "docs/STATICS_MATERIALS_REVIEW_SNAPSHOT.md"
    text = archive.read_text(encoding="utf-8")
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == "e90b6899ad1f111f23374af830f34d8d6dcca1da1b91541e9fd3df0336777781"
    assert "`statics-materials` 0.8.0" in text
    assert "8ee9bcfe709b032aa660d571275c2b12d6c8ec584c1fe4f4b7fcdf3abcb419ec" in text
    assert "0cfc9fb255e7ab9c7c54fd38d0517a28602fdb2d032706df5da5d157feebe256" in text
    assert "34 files, 576,331 bytes" in text
    current_text = current.read_text(encoding="utf-8")
    assert "`statics-materials` 0.10.0" in current_text
    assert current_text != text
