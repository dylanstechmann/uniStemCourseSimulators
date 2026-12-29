"""Bench-procedure practice runs: stateless, replayed from a seed and an action list."""

import json
import logging
import re

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import Field

from .bench import ActionRejected, ProtocolInvalid, replay
from .bench import public_protocol as public_view
from .bench.engine import MAX_ACTIONS, ProtocolModel
from .schemas import StrictModel

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1/bench")
_CONTROL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f-\x9f\u2028\u2029]+")


def _sanitize_log_text(value: str, max_len: int = 160) -> str:
    cleaned = _CONTROL_CHARS_RE.sub(" ", value)
    return " ".join(cleaned.split())[:max_len]


def _safe_rejection_reason(model: ProtocolModel, actions: list[dict], exc: ActionRejected) -> str:
    """Return a bounded, single-line rejection reason that never echoes client-supplied names."""
    raw_msg = str(exc)
    rejected_index = getattr(exc, "index", None)
    if isinstance(rejected_index, int) and 0 <= rejected_index < len(actions):
        raw_action = actions[rejected_index].get("name")
        if not isinstance(raw_action, str) or raw_action not in model.action_specs:
            if "This run has finished" in raw_msg:
                return "run_finished"
            if "Unknown action" in raw_msg:
                return "unknown_action"
            return "invalid_action"
        known_action = raw_action
        if f"Unknown parameter for {known_action}:" in raw_msg:
            return f"Action {rejected_index + 1} ({known_action}): unknown parameter"
        if ": There is no bottle " in raw_msg or " holds only " in raw_msg:
            return f"Action {rejected_index + 1} ({known_action}): invalid container"
        limit = model.expensive_action_limits.get(known_action)
        if limit is not None and "exceeded maximum of " in raw_msg:
            return f"Action {rejected_index + 1} ({known_action}): exceeded maximum of {limit} calls per run"
    return _sanitize_log_text(raw_msg)


class BenchAction(StrictModel):
    name: str = Field(min_length=1, max_length=60)
    params: dict[str, bool | int | float | str] = Field(default_factory=dict, max_length=12)


class ReplayRequest(StrictModel):
    seed: int = Field(ge=0, le=2**31 - 1)
    mode: str = Field(pattern=r"^(guided|practice)$")
    actions: list[BenchAction] = Field(default_factory=list, max_length=MAX_ACTIONS)


def library(request: Request):
    try:
        request.app.state.bench.models()
    except ProtocolInvalid as exc:
        raise HTTPException(503, "Bench protocols are unavailable") from exc
    return request.app.state.bench


@router.get("/protocols")
def protocols(request: Request):
    return library(request).summaries()


@router.get("/protocols/{protocol_id}")
def protocol(protocol_id: str, request: Request):
    model = library(request).get(protocol_id)
    if model is None:
        raise HTTPException(404, "Protocol not found")
    return public_view(model.definition)


@router.post("/protocols/{protocol_id}/replay")
def replay_run(protocol_id: str, body: ReplayRequest, request: Request):
    model = library(request).get(protocol_id)
    if model is None:
        raise HTTPException(404, "Protocol not found")
    actions = [action.model_dump() for action in body.actions]
    try:
        return replay(model, body.seed, body.mode, actions).view()
    except ActionRejected as exc:
        safe_protocol_id = _sanitize_log_text(model.protocol_id, max_len=80)
        safe_reason = _safe_rejection_reason(model, actions, exc)
        logger.warning(
            "Bench replay rejected: protocol_id=%s rejected_index=%s action_count=%d reason=%s",
            safe_protocol_id,
            getattr(exc, "index", None),
            len(actions),
            json.dumps(safe_reason),
        )
        return JSONResponse({"detail": str(exc), "rejected_index": getattr(exc, "index", None)}, status_code=422)
