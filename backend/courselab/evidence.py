"""Transparent, conservative objective-level practice evidence aggregation."""

from collections import defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

POLICY_VERSION = "practice-evidence-v1"
MIN_DISTINCT_ITEMS = 3
MIN_ITEM_COVERAGE = 0.8
MIN_PERFORMANCE = 0.8


@dataclass(frozen=True, slots=True)
class BestQuestionAttempt:
    effective_score: float
    max_score: float
    objective_ids: tuple[str, ...]


def _classify_objective_status(
    attempted_items: int,
    item_count: int,
    performance: float | None,
) -> str:
    if item_count == 0:
        return "no_items"
    if attempted_items == 0:
        return "no_evidence"
    coverage = attempted_items / item_count
    if attempted_items < MIN_DISTINCT_ITEMS or coverage < MIN_ITEM_COVERAGE:
        return "insufficient_evidence"
    if performance is not None and performance >= MIN_PERFORMANCE:
        return "provisional_practice_mastery"
    return "needs_practice"


def objective_statuses_from_best_scores(
    question_objectives: Sequence[tuple[str, Sequence[str]]],
    best_attempts_by_question: Mapping[str, Sequence[BestQuestionAttempt]],
    authored_objective_ids: Sequence[str] | None = None,
) -> dict[str, str]:
    """Classify each objective's provisional status from SQL-collapsed best scores per question.

    Expects each question's ``BestQuestionAttempt`` sequence to be ordered by
    ``(effective_score DESC, created_at ASC, id ASC)`` so the first entry tagged with
    ``objective_id`` shares exact thresholds, ``attempt.objective_ids`` intersection rules,
    and uncovered ``authored_objective_ids`` handling with ``objective_evidence()``.
    """
    items_by_objective: dict[str, set[str]] = defaultdict(set)
    for question_id, obj_ids in question_objectives:
        for objective_id in set(obj_ids):
            items_by_objective[objective_id].add(question_id)

    statuses: dict[str, str] = {}
    for objective_id, authored_items in items_by_objective.items():
        attempted_items = 0
        best_score = 0.0
        possible_attempted = 0.0
        for question_id in authored_items:
            candidates = best_attempts_by_question.get(question_id)
            if not candidates:
                continue
            best = next(
                (item for item in candidates if objective_id in item.objective_ids),
                None,
            )
            if best is None:
                continue
            attempted_items += 1
            best_score += best.effective_score
            possible_attempted += best.max_score
        performance = best_score / possible_attempted if possible_attempted else None
        statuses[objective_id] = _classify_objective_status(
            attempted_items,
            len(authored_items),
            performance,
        )

    for objective_id in authored_objective_ids or ():
        statuses.setdefault(objective_id, "no_items")
    return statuses


def objective_evidence(
    questions: list[dict],
    attempts: list,
    score_overrides: dict[str, float] | None = None,
    authored_objective_ids: list[str] | None = None,
) -> dict[str, dict]:
    """Aggregate best points per distinct item without counting retries as breadth.

    Authored objectives that no question is tagged to are reported as ``no_items`` so
    uncovered objectives stay visible instead of silently disappearing.
    """
    score_overrides = score_overrides or {}
    items_by_objective: dict[str, dict[str, float]] = defaultdict(dict)
    for question in questions:
        question_id = question["id"]
        points = float(question.get("points", 1))
        for objective_id in set(question.get("objective_ids", [])):
            items_by_objective[objective_id][question_id] = points

    attempts_by_objective: dict[str, list] = defaultdict(list)
    for attempt in attempts:
        for objective_id in set(attempt.objective_ids or []):
            if attempt.question_id in items_by_objective.get(objective_id, {}):
                attempts_by_objective[objective_id].append(attempt)

    result = {}
    for objective_id, authored_items in items_by_objective.items():
        rows = attempts_by_objective.get(objective_id, [])
        best_by_question = {}
        correct_results = 0
        for attempt in rows:
            correct_results += int(bool(attempt.result.get("correct")))
            question_id = attempt.question_id
            current = best_by_question.get(question_id)
            effective_score = score_overrides.get(attempt.id, float(attempt.score))
            if current is None or effective_score > current[0]:
                best_by_question[question_id] = (effective_score, float(attempt.max_score))

        attempted_items = len(best_by_question)
        best_score = sum(score for score, _ in best_by_question.values())
        possible_attempted = sum(max_score for _, max_score in best_by_question.values())
        performance = best_score / possible_attempted if possible_attempted else None
        status = _classify_objective_status(attempted_items, len(authored_items), performance)

        result[objective_id] = {
            "attempts": len(rows),
            "correct_results": correct_results,
            "attempted_items": attempted_items,
            "item_count": len(authored_items),
            "best_score": round(best_score, 4),
            "best_possible_score": round(possible_attempted, 4),
            "performance": round(performance, 4) if performance is not None else None,
            "status": status,
        }
    for objective_id in authored_objective_ids or []:
        result.setdefault(objective_id, {
            "attempts": 0,
            "correct_results": 0,
            "attempted_items": 0,
            "item_count": 0,
            "best_score": 0.0,
            "best_possible_score": 0.0,
            "performance": None,
            "status": "no_items",
        })
    return result
