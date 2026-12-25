"""Shared symbolic and fixed-axis graph grading assertion helpers for package tests."""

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
