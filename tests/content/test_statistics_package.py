"""Statistics 0.11.0 package checks: new lessons 30-31, independent arithmetic and real grader.

These checks are agent-run content validation, not human or scientific review.
"""

from __future__ import annotations

import json
import math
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
    for q in json.loads(
        (COURSE / "question-banks/practice.json").read_text(encoding="utf-8")
    )["questions"]
}
CARDS = json.loads(
    (COURSE / "question-banks/retrieval-cards.json").read_text(encoding="utf-8")
)["cards"]
SOURCE_MAP = json.loads((COURSE / "source-map.json").read_text(encoding="utf-8"))
READING_30 = (
    COURSE
    / "modules/30-normal-normal-conjugate-updating-and-posterior-prediction.md"
).read_text(encoding="utf-8")
READING_31 = (
    COURSE / "modules/31-maximum-likelihood-and-fisher-information.md"
).read_text(encoding="utf-8")
NEW30 = {qid: q for qid, q in BANK.items() if qid.startswith("statistics-30:")}
NEW31 = {qid: q for qid, q in BANK.items() if qid.startswith("statistics-31:")}


def shown(value: float, significant_figures: int | None = 3) -> str:
    if not significant_figures:
        return str(int(value))
    decimals = max(0, significant_figures - 1 - math.floor(math.log10(abs(value))))
    return f"{value:.{decimals}f}"


def normal_reference(m0, v0, sigma2, n, ybar):
    prior_precision = F(1, v0)
    data_precision = F(n, sigma2)
    posterior_precision = prior_precision + data_precision
    posterior_variance = 1 / posterior_precision
    posterior_mean = (
        prior_precision * m0 + data_precision * ybar
    ) / posterior_precision
    predictive_variance = sigma2 + posterior_variance
    return {
        "precision": posterior_precision,
        "variance": posterior_variance,
        "mean": posterior_mean,
        "predictive_variance": predictive_variance,
    }


def bernoulli_reference(n, s):
    p = F(s, n)
    loglike = s * math.log(float(p)) + (n - s) * math.log(float(1 - p))
    observed = F(s, p * p) + F(n - s, (1 - p) * (1 - p))
    expected = F(n, p * (1 - p))
    se = 1 / math.sqrt(float(observed))
    return {
        "mle": p,
        "loglike": loglike,
        "observed": observed,
        "expected": expected,
        "se": se,
    }


def test_manifest_version_counts_and_new_lessons_are_wired():
    assert MANIFEST["version"] == "0.11.0"
    assert MANIFEST["history"][-1]["version"] == "0.11.0"
    assert MANIFEST["history"][-1]["date"] == "2027-01-01"
    assert MANIFEST["maturity"] == "partial"
    assert MANIFEST["review"]["status"] == "unreviewed"
    assert MANIFEST["grading_policy"]["mode"] == "formative-only"
    assert MANIFEST["workload"]["estimated_total_hours"] is None
    assert MANIFEST["workload"]["estimated_hours_per_week"] is None
    assert len(MANIFEST["modules"]) == 33
    assert len(MANIFEST["lesson_objectives"]) == 98
    assert len(MANIFEST["outcomes"]) == 12
    assert len(BANK) == 203 and len(CARDS) == 116

    repository = ContentRepository(ROOT / "content")
    for number, week, item_count, points in ((30, 13, 10, 21), (31, 4, 10, 23)):
        lesson_id = f"statistics-{number}"
        module = next(
            m for m in MANIFEST["modules"] if m["id"] == f"statistics-module-{number}"
        )
        lesson = module["lessons"][0]
        assert lesson["id"] == lesson_id
        assert len(lesson["objectives"]) == 3
        assert len(lesson["question_ids"]) == item_count
        assert len(lesson["card_ids"]) == 4
        assert set(lesson["question_ids"]) == {
            qid for qid in BANK if qid.startswith(f"{lesson_id}:")
        }
        assert set(lesson["card_ids"]) == {
            card["id"] for card in CARDS if card["lesson_id"] == lesson_id
        }
        objectives = {
            o["id"]: o
            for o in MANIFEST["lesson_objectives"]
            if o["id"].startswith(f"{lesson_id}-objective-")
        }
        assert set(objectives) == set(lesson["objectives"])
        outcome_ids = {o["id"] for o in MANIFEST["outcomes"]}
        assert all(
            o["course_outcome_ids"] and set(o["course_outcome_ids"]) <= outcome_ids
            for o in objectives.values()
        )
        for qid in lesson["question_ids"]:
            item = BANK[qid]
            assert item["visibility"] == "public-practice-authoring"
            assert len(item["objective_ids"]) == 1
            assert item["objective_ids"][0] in objectives
        assessment = next(
            a for a in MANIFEST["assessments"] if a["id"] == f"{lesson_id}-practice"
        )
        assert assessment["type"] == assessment["mode"] == "practice"
        assert assessment["week"] == week and assessment["points"] == points
        assert assessment["question_ids"] == lesson["question_ids"]
        assert set(lesson["objectives"]) <= set(assessment["objective_ids"])
        scheduled = next(w for w in MANIFEST["duration"]["weeks"] if w["week"] == week)
        assert scheduled["lesson_ids"].count(lesson_id) == 1
        assert scheduled["assessment_ids"].count(assessment["id"]) == 1
        loaded = repository.lesson("statistics", lesson_id)
        assert len(loaded.questions) == item_count
        assert len(loaded.retrieval_cards) == 4
    assert len([q for q in NEW30.values() if q["type"] == "structured"]) == 1
    assert len([q for q in list(NEW30.values()) + list(NEW31.values()) if q["type"] == "symbolic"]) == 2


def test_normal_normal_arithmetic_matches_worked_tables_and_keys():
    main = normal_reference(10, 4, 16, 4, 13)
    assert main == {
        "precision": F(1, 2),
        "variance": F(2),
        "mean": F(23, 2),
        "predictive_variance": F(18),
    }
    assert math.sqrt(float(main["predictive_variance"])) == pytest.approx(4.2426406871)
    assert 11.5 - 1.96 * math.sqrt(18) == pytest.approx(3.1844242532)
    assert 11.5 + 1.96 * math.sqrt(18) == pytest.approx(19.8155757468)
    for v0, mean, variance, share in (
        (1, F(53, 5), F(4, 5), F(4, 5)),
        (16, F(62, 5), F(16, 5), F(1, 5)),
    ):
        got = normal_reference(10, v0, 16, 4, 13)
        assert got["mean"] == mean and got["variance"] == variance
        assert F(1, v0) / (F(1, v0) + F(1, 4)) == share
    rehearsal = normal_reference(2, 9, 9, 9, 5)
    assert rehearsal == {
        "precision": F(10, 9),
        "variance": F(9, 10),
        "mean": F(47, 10),
        "predictive_variance": F(99, 10),
    }

    def check_fields(qid, values):
        item = BANK[qid]
        specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
        for fid, expected in values.items():
            spec = specs[fid]
            assert float(expected) == pytest.approx(spec["answer"], rel=1e-12, abs=1e-12)

    check_fields(
        "statistics-30:posterior-ledger",
        {"precision": main["precision"], "variance": main["variance"], "mean": main["mean"]},
    )
    check_fields(
        "statistics-30:posterior-predictive",
        {
            "predictive_variance": main["predictive_variance"],
            "predictive_sd": math.sqrt(float(main["predictive_variance"])),
            "predictive_upper": 11.5 + 1.96 * math.sqrt(18),
        },
    )
    check_fields(
        "statistics-30:prior-sensitivity-loose",
        {"mean": F(62, 5), "variance": F(16, 5)},
    )
    check_fields(
        "statistics-30:prior-sensitivity-tight",
        {"mean": F(53, 5), "prior_share": F(4, 5)},
    )
    check_fields(
        "statistics-30:rehearsal-ledger",
        {
            "variance": F(9, 10),
            "mean": F(47, 10),
            "predictive_variance": F(99, 10),
        },
    )
    for phrase in (
        r"\tau_n = \tau_0 + \tau_{\text{data}}",
        r"\frac{1}{4} + \frac{4}{16} = \frac{1}{2} = 0.5",
        "11.5",
        "4.24264",
        "10.6",
        "12.4",
        "Beta–Binomial",
        "known",
    ):
        assert phrase in READING_30


def test_maximum_likelihood_and_fisher_information_arithmetic():
    ref = bernoulli_reference(25, 17)
    assert ref["mle"] == F(17, 25)
    assert float(ref["mle"]) == pytest.approx(0.68)
    assert ref["loglike"] == pytest.approx(-15.6717364393)
    assert 17 * math.log(0.5) + 8 * math.log(0.5) == pytest.approx(-17.3286795140)
    assert ref["observed"] == ref["expected"] == F(15625, 136)
    assert float(ref["observed"]) == pytest.approx(114.8897058824)
    assert ref["se"] == pytest.approx(0.0932952303)
    assert 0.68 - 1.96 * ref["se"] == pytest.approx(0.4971413486)
    assert 0.68 + 1.96 * ref["se"] == pytest.approx(0.8628586514)
    observed_06 = F(17, F(6, 10) ** 2) + F(8, F(4, 10) ** 2)
    expected_06 = F(25, F(6, 10) * F(4, 10))
    assert float(observed_06) == pytest.approx(97.2222222222)
    assert float(expected_06) == pytest.approx(104.1666666667)
    small_se = math.sqrt(0.8 * 0.2 / 5)
    assert small_se == pytest.approx(0.1788854382)
    assert 0.8 - 1.96 * small_se == pytest.approx(0.4493845411)
    assert 0.8 + 1.96 * small_se == pytest.approx(1.1506154589)
    assert 16 / 9 == pytest.approx(1.7777777778)
    assert math.sqrt(9 / 16) == 0.75
    assert 7.2 - 1.96 * 0.75 == pytest.approx(5.73)
    assert 7.2 + 1.96 * 0.75 == pytest.approx(8.67)
    assert (2 + 17) / (2 + 2 + 25) == pytest.approx(0.6551724138)

    def check_fields(qid, values):
        item = BANK[qid]
        specs = {s["id"]: s for s in item["solution_spec"]["field_specs"]}
        for fid, expected in values.items():
            if specs[fid]["type"] == "single_choice":
                continue
            assert float(expected) == pytest.approx(specs[fid]["answer"], rel=1e-12, abs=1e-12)

    check_fields(
        "statistics-31:mle-and-loglikelihood",
        {
            "mle": 0.68,
            "loglike_mle": ref["loglike"],
            "loglike_half": 17 * math.log(0.5) + 8 * math.log(0.5),
        },
    )
    check_fields(
        "statistics-31:fisher-information",
        {
            "observed_information": ref["observed"],
            "expected_information": ref["expected"],
            "standard_error": ref["se"],
        },
    )
    check_fields(
        "statistics-31:observed-vs-expected",
        {"observed_information": observed_06, "expected_information": expected_06},
    )
    check_fields(
        "statistics-31:wald-interval",
        {
            "lower": 0.68 - 1.96 * ref["se"],
            "upper": 0.68 + 1.96 * ref["se"],
        },
    )
    check_fields(
        "statistics-31:small-sample-wald",
        {"mle": 0.8, "standard_error": small_se, "lower": 0.8 - 1.96 * small_se},
    )
    check_fields(
        "statistics-31:normal-mean-information",
        {"mle": 7.2, "information": 16 / 9, "standard_error": 0.75},
    )
    check_fields(
        "statistics-31:normal-wald",
        {"lower": 5.73, "upper": 8.67},
    )
    for phrase in (
        r"\hat{p} = \frac{17}{25} = 0.68",
        "15.672",
        "114.89",
        "0.09330",
        "[0.497",
        "0.863",
        "104.17",
        "97.22",
        "0.449",
        "1.151",
        "5.73",
        "8.67",
        "0.655",
    ):
        assert phrase in READING_31


def response_for(item):
    if item["type"] == "data_interpretation":
        result = {}
        for field, spec in zip(item["response_fields"], item["solution_spec"]["field_specs"]):
            assert field["id"] == spec["id"]
            result[field["id"]] = (
                str(spec["answer"])
                if field["type"] == "single_choice"
                else shown(spec["answer"], spec["significant_figures"])
            )
        return result
    if item["type"] == "structured":
        return {
            spec["id"]: str(spec["answer"])
            for spec in item["solution_spec"]["field_specs"]
        }
    if item["type"] == "single_choice":
        return item["solution_spec"]["answer"]
    if item["type"] == "multiple_select":
        return item["solution_spec"]["answer"]
    if item["type"] == "symbolic":
        return item["solution_spec"]["expression"]
    raise AssertionError(item["type"])


@pytest.mark.parametrize("qid", sorted([*NEW30, *NEW31]))
def test_new_items_grade_their_own_keys_and_reject_a_wrong_response(qid):
    item = BANK[qid]
    response = response_for(item)
    assert grade(item, AttemptRequest(response=response)).score == pytest.approx(
        item["points"]
    )
    if item["type"] == "single_choice":
        wrong = (item["solution_spec"]["answer"] + 1) % len(item["options"])
    elif item["type"] == "multiple_select":
        wrong = [i for i in range(len(item["options"])) if i not in item["solution_spec"]["answer"]][:1]
    elif item["type"] == "symbolic":
        wrong = f"({item['solution_spec']['expression']}) + 1"
    elif item["type"] == "data_interpretation":
        wrong = dict(response)
        first = next(
            s for s in item["solution_spec"]["field_specs"] if s["type"] == "numeric"
        )
        wrong[first["id"]] = shown(first["answer"] + 10 * max(first["tolerance"], 0.1))
    else:
        wrong = {field: str((int(value) + 1) % len(item["response_fields"][i]["options"]))
                 for i, (field, value) in enumerate(response.items())}
    assert not grade(item, AttemptRequest(response=wrong)).correct


def test_symbolic_and_structured_items_accept_equivalents_and_reject_alternatives():
    precision = BANK["statistics-30:symbolic-posterior-precision"]
    assert grade(precision, AttemptRequest(response="n / sigma2 + tau0")).correct
    assert not grade(precision, AttemptRequest(response="tau0 * n / sigma2")).correct
    information = BANK["statistics-31:symbolic-expected-information"]
    assert grade(information, AttemptRequest(response="n/(p - p*p)")).correct
    assert not grade(information, AttemptRequest(response="p * (1 - p) / n")).correct
    audit = BANK["statistics-30:updating-audit"]
    key = {s["id"]: s["answer"] for s in audit["solution_spec"]["field_specs"]}
    assert grade(audit, AttemptRequest(response={k: str(v) for k, v in key.items()})).correct
    for field in audit["response_fields"]:
        for option in range(len(field["options"])):
            if option == key[field["id"]]:
                continue
            altered = {k: str(v) for k, v in key.items()}
            altered[field["id"]] = str(option)
            assert not grade(audit, AttemptRequest(response=altered)).correct
    assert len(audit["solution_spec"]["rubric"]) == len(audit["response_fields"]) == 3
    assert {c["id"] for c in audit["solution_spec"]["rubric"]} == set(key)


def test_new_source_map_entries_and_syllabus_match_the_package():
    mapped = {m["module_id"]: m for m in SOURCE_MAP["modules"]}
    for module_id, lesson_id, source_id in (
        ("statistics-module-30", "statistics-30", "mit-ocw-statistics-continuous-priors"),
        ("statistics-module-31", "statistics-31", "mit-ocw-statistics-mle"),
    ):
        entry = mapped[module_id]
        assert entry["lesson_id"] == lesson_id
        assert entry["original_content"] is True
        assert entry["source_ids"] == [source_id]
    syllabus = (COURSE / "syllabus.md").read_text(encoding="utf-8")
    assert "Version: 0.11.0." in syllabus and "33 lesson/activity routes" in syllabus
    assert "203 public practice items" in syllabus and "116 retrieval cards" in syllabus
    crosswalk = (COURSE / "scope-crosswalk.md").read_text(encoding="utf-8")
    assert "version 0.11.0" in crosswalk and "What 0.11.0 changed" in crosswalk
    assert "30-normal-normal-conjugate-updating-and-posterior-prediction.md" in crosswalk
    assert "31-maximum-likelihood-and-fisher-information.md" in crosswalk
    assert len(READING_30.split()) >= 700 and len(READING_31.split()) >= 700
