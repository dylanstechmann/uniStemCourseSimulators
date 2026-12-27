"""Shared symbolic, fixed-axis graph, and structured rubric grading helpers for package tests."""

from __future__ import annotations

from collections.abc import Iterable

import pytest

from courselab.grading import grade
from courselab.schemas import AttemptRequest
from courselab.symbolic import SymbolicExpressionError, equivalent


def assert_symbolic_and_graph_items(
    bank: dict[str, dict],
    symbolic_cases: Iterable[tuple[str, str, str]],
    graph_qids: Iterable[str],
    *,
    symbolic_points: float = 2.0,
    graph_points: float = 3.0,
    wrong_offset: float = 100.0,
) -> None:
    """Verify symbolic equivalence/rejection and graph full/partial/zero grading."""
    for qid, equiv_expr, wrong_expr in symbolic_cases:
        item = bank[qid]
        assert item["type"] == "symbolic" and item["points"] == symbolic_points, qid
        spec = item["solution_spec"]
        v0 = spec["variables"][0]

        assert equivalent(equiv_expr, spec["expression"], spec["variables"], spec["assumptions"])
        assert not equivalent(wrong_expr, spec["expression"], spec["variables"], spec["assumptions"])

        canonical_res = grade(item, AttemptRequest(response=spec["expression"]))
        assert canonical_res.correct is True
        assert canonical_res.score == pytest.approx(symbolic_points), qid

        equiv_res = grade(item, AttemptRequest(response=equiv_expr))
        assert equiv_res.correct is True
        assert equiv_res.score == pytest.approx(symbolic_points), qid

        wrong_res = grade(item, AttemptRequest(response=wrong_expr))
        assert wrong_res.correct is False and wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "symbolic_mismatch", qid

        disallowed_expr = f"sin({v0})"
        with pytest.raises(SymbolicExpressionError):
            equivalent(disallowed_expr, spec["expression"], spec["variables"], spec["assumptions"])
        disallowed_res = grade(item, AttemptRequest(response=disallowed_expr))
        assert disallowed_res.correct is False and disallowed_res.score == 0
        assert disallowed_res.feedback.diagnosis == "malformed_response", qid

    for qid in graph_qids:
        item = bank[qid]
        assert item["type"] == "graph" and item["points"] == graph_points, qid
        pts = item["solution_spec"]["points"]
        obs = {o["id"]: o for o in item["graph_spec"]["observations"]}
        for p in pts:
            assert p["x"] == pytest.approx(obs[p["id"]]["x"], abs=p["x_tolerance"]), (qid, p["id"])
            mean_y = sum(obs[p["id"]]["values"]) / len(obs[p["id"]]["values"])
            assert p["y"] == pytest.approx(mean_y, abs=max(p["y_tolerance"], 1e-9)), (qid, p["id"])

        full_resp = {
            **{f"{p['id']}_x": str(p["x"]) for p in pts},
            **{f"{p['id']}_y": str(p["y"]) for p in pts},
        }
        full_res = grade(item, AttemptRequest(response=full_resp))
        assert full_res.correct is True
        assert full_res.score == pytest.approx(graph_points)
        assert full_res.feedback.diagnosis == "graph_coordinates_complete"

        first = pts[0]
        one_wrong_resp = {
            **full_resp,
            f"{first['id']}_x": str(first["x"] + max(first["x_tolerance"], 1.0) * 10 + wrong_offset),
            f"{first['id']}_y": str(first["y"] + max(first["y_tolerance"], 1.0) * 10 + wrong_offset),
        }
        partial_res = grade(item, AttemptRequest(response=one_wrong_resp))
        assert partial_res.correct is False
        assert 0 < partial_res.score < item["points"]
        assert partial_res.feedback.diagnosis == "graph_coordinates_partial"

        wrong_resp = {
            **{
                f"{p['id']}_x": str(p["x"] + max(p["x_tolerance"], 1.0) * 10 + wrong_offset)
                for p in pts
            },
            **{
                f"{p['id']}_y": str(p["y"] + max(p["y_tolerance"], 1.0) * 10 + wrong_offset)
                for p in pts
            },
        }
        wrong_res = grade(item, AttemptRequest(response=wrong_resp))
        assert wrong_res.correct is False
        assert wrong_res.score == 0
        assert wrong_res.feedback.diagnosis == "graph_coordinates_incorrect"


def assert_structured_rubric_items(
    bank: dict[str, dict],
    qids: Iterable[str],
) -> None:
    """Verify structured single-choice rubric structure and full/partial/zero/malformed grading."""
    qid_list = list(qids)
    assert qid_list, "qids must not be empty"

    for qid in qid_list:
        item = bank[qid]
        assert item["type"] == "structured", qid

        fields = item.get("response_fields")
        assert isinstance(fields, list) and len(fields) >= 2, qid
        assert all(
            isinstance(field, dict)
            and field.get("type") == "single_choice"
            and isinstance(field.get("options"), list)
            and len(field["options"]) >= 2
            for field in fields
        ), qid

        solution_spec = item.get("solution_spec", {})
        field_specs = solution_spec.get("field_specs")
        rubric = solution_spec.get("rubric")
        assert isinstance(field_specs, list) and len(field_specs) == len(fields), qid
        assert isinstance(rubric, list) and len(rubric) == len(fields), qid

        field_ids = [field["id"] for field in fields]
        specs = {spec["id"]: spec for spec in field_specs}
        rubric_by_id = {criterion["id"]: criterion for criterion in rubric}
        assert len(set(field_ids)) == len(fields), qid
        assert set(field_ids) == set(specs) == set(rubric_by_id), qid
        for field in fields:
            fid = field["id"]
            spec = specs[fid]
            criterion = rubric_by_id[fid]
            assert spec.get("type") == "single_choice", (qid, fid)
            assert type(spec.get("answer")) is int, (qid, fid)
            assert 0 <= spec["answer"] < len(field["options"]), (qid, fid)
            assert criterion.get("criterion") and criterion.get("evidence"), (qid, fid)
            assert float(criterion["points"]) == pytest.approx(float(field["points"])), (qid, fid)

        total_points = float(item["points"])
        assert sum(float(field["points"]) for field in fields) == pytest.approx(total_points), qid

        full = {field["id"]: str(specs[field["id"]]["answer"]) for field in fields}
        wrong = {
            field["id"]: str((specs[field["id"]]["answer"] + 1) % len(field["options"]))
            for field in fields
        }
        half_idx = len(fields) // 2
        partial = {
            field["id"]: (full[field["id"]] if idx < half_idx else wrong[field["id"]])
            for idx, field in enumerate(fields)
        }
        expected_partial = sum(float(field["points"]) for field in fields[:half_idx])

        res_full = grade(item, AttemptRequest(response=full))
        assert res_full.correct is True, qid
        assert res_full.score == pytest.approx(total_points), qid
        assert res_full.feedback.diagnosis == "structured_rubric_complete", qid
        assert [c.score for c in res_full.feedback.components] == [
            float(field["points"]) for field in fields
        ], qid

        res_partial = grade(item, AttemptRequest(response=partial))
        assert res_partial.correct is False, qid
        assert 0 < res_partial.score < total_points, qid
        assert res_partial.score == pytest.approx(expected_partial), qid
        assert res_partial.feedback.diagnosis == "structured_rubric_partial", qid
        assert [c.score for c in res_partial.feedback.components] == [
            float(field["points"]) if idx < half_idx else 0.0 for idx, field in enumerate(fields)
        ], qid

        res_wrong = grade(item, AttemptRequest(response=wrong))
        assert res_wrong.correct is False, qid
        assert res_wrong.score == 0, qid
        assert res_wrong.feedback.diagnosis == "structured_rubric_incorrect", qid
        assert [c.score for c in res_wrong.feedback.components] == [0.0] * len(fields), qid

        res_malformed = grade(item, AttemptRequest(response="not-a-dict"))
        assert res_malformed.correct is False, qid
        assert res_malformed.score == 0, qid
        assert res_malformed.feedback.diagnosis == "malformed_response", qid
