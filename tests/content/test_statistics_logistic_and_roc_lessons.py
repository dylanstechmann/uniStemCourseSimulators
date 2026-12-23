"""Statistics 0.9.0 logistic/ROC lessons: independent arithmetic and real-grader checks.

Raw inline tables are recomputed with independent scalar loops and exact pair
fractions. These are agent-run content checks, not scientific or human review.
"""
from __future__ import annotations

import json
import math
from collections import Counter
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

import pytest

from courselab.content import ContentRepository
from courselab.grading import grade
from courselab.schemas import AttemptRequest

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "content/courses/statistics"
MANIFEST = json.loads((COURSE / "course.json").read_text(encoding="utf-8"))
BANK = {
    q["id"]: q
    for q in json.loads((COURSE / "question-banks/practice.json").read_text(encoding="utf-8"))["questions"]
}
CARDS = json.loads((COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8"))["cards"]
LOGISTIC_READING = (COURSE / "modules/28-logistic-regression-and-binary-outcome-likelihood.md").read_text(encoding="utf-8")
ROC_READING = (COURSE / "modules/29-roc-auc-and-held-out-decision-evaluation.md").read_text(encoding="utf-8")
LOGISTIC_ROWS = [(-1, 0), (0, 0), (0, 1), (1, 1), (2, 1), (2, 0)]
ROC_ROWS = [("a", 1, F(9, 10)), ("b", 0, F(8, 10)), ("c", 1, F(8, 10)),
            ("d", 1, F(6, 10)), ("e", 0, F(6, 10)), ("f", 0, F(4, 10)),
            ("g", 1, F(4, 10)), ("h", 0, F(2, 10))]


def logistic_state(rows, intercept, slope):
    probabilities = [1 / (1 + math.exp(-(intercept + slope * x))) for x, _ in rows]
    log_likelihood = sum(
        y * (intercept + slope * x) - math.log1p(math.exp(intercept + slope * x))
        for x, y in rows
    )
    score = [sum(y - p for (_, y), p in zip(rows, probabilities)),
             sum(x * (y - p) for (x, y), p in zip(rows, probabilities))]
    information = [[sum(p * (1 - p) for p in probabilities),
                    sum(x * p * (1 - p) for (x, _), p in zip(rows, probabilities))],
                   [sum(x * p * (1 - p) for (x, _), p in zip(rows, probabilities)),
                    sum(x * x * p * (1 - p) for (x, _), p in zip(rows, probabilities))]]
    return log_likelihood, score, information


def logistic_answers():
    start_ll, score, info = logistic_state(LOGISTIC_ROWS, 0, 0)
    determinant = info[0][0] * info[1][1] - info[0][1] ** 2
    intercept = (info[1][1] * score[0] - info[0][1] * score[1]) / determinant
    slope = (-info[1][0] * score[0] + info[0][0] * score[1]) / determinant
    updated_ll, _, _ = logistic_state(LOGISTIC_ROWS, intercept, slope)
    return {
        "statistics-28:log-likelihood-start": start_ll,
        "statistics-28:probability-from-logit": 1 / (1 + math.exp(-0.25)),
        "statistics-28:odds-from-probability": 0.8 / 0.2,
        "statistics-28:score-slope": score[1],
        "statistics-28:hessian-xx": -info[1][1],
        "statistics-28:newton-intercept": intercept,
        "statistics-28:newton-slope": slope,
        "statistics-28:newton-log-likelihood": updated_ll,
        "statistics-28:one-unit-odds-ratio": math.exp(slope),
    }


def pair_auc(rows):
    positives = [score for _, y, score in rows if y == 1]
    negatives = [score for _, y, score in rows if y == 0]
    credit = sum(F(1) if p > n else F(0) if p < n else F(1, 2)
                 for p in positives for n in negatives)
    return credit, credit / (len(positives) * len(negatives))


def roc_geometry(rows):
    positives = sum(y for _, y, _ in rows)
    negatives = len(rows) - positives
    grouped = defaultdict(lambda: [0, 0])
    for _, y, score in rows:
        grouped[score][y] += 1
    tp = fp = 0
    points = [(F(0), F(0))]
    for score in sorted(grouped, reverse=True):
        fp += grouped[score][0]
        tp += grouped[score][1]
        points.append((F(fp, negatives), F(tp, positives)))
    area = sum((right[0] - left[0]) * (left[1] + right[1]) / 2
               for left, right in zip(points, points[1:]))
    return points, area


def roc_answers():
    credit, auc = pair_auc(ROC_ROWS)
    points, geometric = roc_geometry(ROC_ROWS)
    assert auc == geometric
    tpr = next(y for x, y in points if (x, y) == (F(1, 4), F(1, 2)))
    return {
        "statistics-29:auc": auc,
        "statistics-29:pair-credit": credit,
        "statistics-29:reversed-auc": pair_auc([(name, y, -score) for name, y, score in ROC_ROWS])[1],
        "statistics-29:tpr-at-0-8": tpr,
        "statistics-29:fpr-at-0-8": F(1, 4),
        "statistics-29:ppv-at-0-8": F(2, 3),
    }


NUMERIC = {**logistic_answers(), **roc_answers()}


def shown(value, significant_figures):
    value = float(value)
    if not significant_figures:
        return str(int(value))
    decimals = max(0, significant_figures - 1 - math.floor(math.log10(abs(value))))
    return f"{value:.{decimals}f}"


@pytest.mark.parametrize("qid", sorted(NUMERIC))
def test_every_new_numeric_key_is_recomputed_and_real_grader_rejects_an_error(qid):
    question = BANK[qid]
    spec = question["solution_spec"]
    expected = NUMERIC[qid]
    response = shown(expected, spec["significant_figures"])
    assert float(response) == pytest.approx(spec["answer"], rel=0, abs=1e-14)
    assert grade(question, AttemptRequest(response=response)).correct
    wrong = shown(float(expected) + (1 if expected >= 0 else -1), spec["significant_figures"])
    assert not grade(question, AttemptRequest(response=wrong)).correct


@pytest.mark.parametrize("qid", sorted(qid for qid, q in BANK.items() if qid.startswith(("statistics-28:", "statistics-29:")) and q["type"] == "single_choice"))
def test_every_new_choice_has_one_real_grader_key_and_rejects_every_alternative(qid):
    question = BANK[qid]
    key = question["solution_spec"]["answer"]
    assert grade(question, AttemptRequest(response=key)).correct
    for alternative in range(len(question["options"])):
        if alternative != key:
            assert not grade(question, AttemptRequest(response=alternative)).correct


def test_new_choice_keys_are_distributed_across_both_lessons():
    choices = {
        lesson: [
            q["solution_spec"]["answer"]
            for qid, q in BANK.items()
            if qid.startswith(f"{lesson}:") and q["type"] == "single_choice"
        ]
        for lesson in ("statistics-28", "statistics-29")
    }
    assert [len(keys) for keys in choices.values()] == [3, 6]
    assert all(len(set(keys)) >= 3 for keys in choices.values())
    assert Counter(key for keys in choices.values() for key in keys) == {
        0: 2,
        1: 3,
        2: 2,
        3: 2,
    }


def test_logistic_raw_table_score_hessian_newton_and_likelihood_increase():
    for row in ("| a | −1 | 0 |", "| b | 0 | 0 |", "| c | 0 | 1 |",
                "| d | 1 | 1 |", "| e | 2 | 1 |", "| f | 2 | 0 |"):
        assert row in LOGISTIC_READING
    start, score, info = logistic_state(LOGISTIC_ROWS, 0, 0)
    assert start == pytest.approx(6 * math.log(0.5))
    assert score == pytest.approx([0, 1])
    assert all(row == pytest.approx(expected) for row, expected in zip(info, [[1.5, 1], [1, 2.5]]))
    answers = logistic_answers()
    assert answers["statistics-28:newton-intercept"] == pytest.approx(-1 / 2.75)
    assert answers["statistics-28:newton-slope"] == pytest.approx(1.5 / 2.75)
    assert answers["statistics-28:newton-log-likelihood"] > start
    for phrase in ("-4.159", "-3.880", "1.725", "2.977"):
        assert phrase in LOGISTIC_READING


def test_roc_geometry_equals_exhaustive_pairs_with_ties_reversal_and_boundaries():
    for row in ("| a | 1 | 0.9 |", "| b | 0 | 0.8 |", "| c | 1 | 0.8 |",
                "| d | 1 | 0.6 |", "| e | 0 | 0.6 |", "| f | 0 | 0.4 |",
                "| g | 1 | 0.4 |", "| h | 0 | 0.2 |"):
        assert row in ROC_READING
    points, area = roc_geometry(ROC_ROWS)
    assert points == [(F(0), F(0)), (F(0), F(1, 4)), (F(1, 4), F(1, 2)),
                      (F(1, 2), F(3, 4)), (F(3, 4), F(1)), (F(1), F(1))]
    credit, paired = pair_auc(ROC_ROWS)
    assert (credit, paired, area) == (F(23, 2), F(23, 32), F(23, 32))
    assert pair_auc(list(reversed(ROC_ROWS))) == (credit, paired)
    _, reversed_area = roc_geometry([(name, y, -score) for name, y, score in ROC_ROWS])
    assert reversed_area == 1 - area == F(9, 32)
    # Above the largest score no record is positive; below the smallest all are.
    assert sum(y == 1 and score > F(9, 10) for _, y, score in ROC_ROWS) == 0
    assert sum(score >= F(2, 10) for _, _, score in ROC_ROWS) == len(ROC_ROWS)
    for phrase in ("0.71875", r"\frac{11.5}{16}", "0.28125", r"\frac{2}{3} \approx 0.667"):
        assert phrase in ROC_READING


def test_complete_separation_has_an_unattained_zero_log_likelihood_supremum():
    separated = [(0, 0), (0, 0), (1, 1), (1, 1)]
    values = []
    for k in (2, 10, 50, 200):
        # At x=0, eta=-k/2; at x=1, eta=k/2.
        ll = -4 * math.log1p(math.exp(-k / 2))
        direct, _, _ = logistic_state(separated, -k / 2, k)
        assert direct == pytest.approx(ll)
        assert ll < 0
        values.append(ll)
    assert values == sorted(values)
    assert values[-1] == pytest.approx(0, abs=1e-42)
    # Every finite fit has at least one nondegenerate probability, hence ell < 0.
    finite, _, _ = logistic_state(separated, 0, 0)
    assert finite < 0
    assert "No finite coefficient pair attains it" in LOGISTIC_READING


def test_exact_objectives_inventory_assessments_and_formative_boundaries():
    repository = ContentRepository(ROOT / "content")
    for lesson_number, week in ((28, 9), (29, 13)):
        lesson_id = f"statistics-{lesson_number}"
        module = next(m for m in MANIFEST["modules"] if m["id"] == f"statistics-module-{lesson_number}")
        assert module["id"] == f"statistics-module-{lesson_number}"
        lesson = module["lessons"][0]
        assert lesson["id"] == lesson_id
        assert len(lesson["objectives"]) == 3
        assert len(lesson["question_ids"]) == 12
        assert len(lesson["card_ids"]) == 4
        assert set(lesson["question_ids"]) == {qid for qid in BANK if qid.startswith(f"{lesson_id}:")}
        assert set(lesson["card_ids"]) == {c["id"] for c in CARDS if c["lesson_id"] == lesson_id}
        objectives = {o["id"]: o for o in MANIFEST["lesson_objectives"] if o["id"].startswith(f"{lesson_id}-objective-")}
        assert set(objectives) == set(lesson["objectives"])
        outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
        assert all(o["course_outcome_ids"] and set(o["course_outcome_ids"]) <= outcome_ids for o in objectives.values())
        for qid in lesson["question_ids"]:
            assert BANK[qid]["visibility"] == "public-practice-authoring"
            assert len(BANK[qid]["objective_ids"]) == 1
            assert BANK[qid]["objective_ids"][0] in objectives
        assessment = next(a for a in MANIFEST["assessments"] if a["id"] == f"{lesson_id}-practice")
        assert assessment["type"] == assessment["mode"] == "practice"
        assert assessment["points"] == 12 and assessment["week"] == week
        assert assessment["question_ids"] == lesson["question_ids"]
        assert set(lesson["objectives"]) <= set(assessment["objective_ids"])
        scheduled = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == week)
        assert scheduled["lesson_ids"].count(lesson_id) == 1
        assert scheduled["assessment_ids"].count(assessment["id"]) == 1
        loaded = repository.lesson("statistics", lesson_id)
        assert len(loaded.questions) == 12 and len(loaded.retrieval_cards) == 4
    assert MANIFEST["version"] == MANIFEST["history"][-1]["version"] == "0.10.0"
    assert MANIFEST["maturity"] == "partial" and MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["review"]["reviewed_version"] is None and MANIFEST["review"]["reviewers"] == []
    assert MANIFEST["grading_policy"] == {**MANIFEST["grading_policy"], "mode": "formative-only", "categories": []}
    assert all(a["mode"] in {"practice", "self-assessment"} for a in MANIFEST["assessments"])
    assert len([a for a in MANIFEST["assessments"] if a["type"] == "case"]) == 1
    assert (ROOT / "docs/STATISTICS_REVIEW_SNAPSHOT-0.8.0.md").is_file()
    assert "`statistics` 0.8.0" in (ROOT / "docs/STATISTICS_REVIEW_SNAPSHOT-0.8.0.md").read_text(encoding="utf-8")


def test_link_only_comparator_mappings_and_no_duplicate_confusion_primer():
    source_map = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
    registry = json.loads((ROOT / "content/sources/registry.json").read_text(encoding="utf-8"))
    sources = {s["id"]: s for s in registry["sources"]}
    for lesson_number in (28, 29):
        mapped = next(m for m in source_map["modules"] if m["lesson_id"] == f"statistics-{lesson_number}")
        assert mapped["original_content"] is True
        assert set(mapped["source_ids"]) == {"statistics-usc-stat205", "statistics-semester-calendar", "statistics-semester-syllabus"}
        for source_id in mapped["source_ids"]:
            source = sources[source_id]
            assert source["accessed_at"] == "2026-11-28"
            assert source["reuse_mode"] == "link-only-comparator"
            assert source["imported_assets"] == []
            assert source["permissions"]["linking"] is True
            assert not any(source["permissions"][k] for k in ("quotation", "adaptation", "redistribution"))
            assert f"statistics-module-{lesson_number}" in source["mapped_modules"]
    assert "../../programming/modules/13-grouped-validation-thresholds-and-reproducibility.md" in ROC_READING
    assert "#/course/programming/lesson/programming-13" in ROC_READING
    assert "09-variability-technical-error-and-pseudoreplication.md" in ROC_READING
    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "freshly re-read on 2026-11-28" in crosswalk
    assert "- Logistic regression and ROC curves" not in crosswalk
