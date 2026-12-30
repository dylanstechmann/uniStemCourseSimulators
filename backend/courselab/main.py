"""FastAPI learner service with server-owned records and versioned assessment."""

import hashlib
import logging
import time
from collections import OrderedDict, deque

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from .assessment_plans import AssessmentPlanService
from .authentication import new_dummy_password_hash
from .authentication import router as auth_router
from .bench import BenchLibrary
from .bench_routes import router as bench_router
from .case_studio import router as case_studio_router
from .catalog import router as catalog_router
from .config import Settings
from .content import ContentInvalid, ContentMissing, ContentRepository
from .course_archives import CourseContentArchiveService
from .db import database_from_settings
from .dependencies import DB
from .enrollments import router as enrollments_router
from .gradebook import router as gradebook_router
from .graded_appeals import router as graded_appeals_router
from .graded_assessments import GradedAssessmentService
from .graded_routes import router as graded_routes_router
from .graded_views import GradedSubmissionViews
from .grading import GradingUnavailable
from .instructor_appeals import router as instructor_appeals_router
from .learner_account import router as learner_account_router
from .learner_state import router as learner_state_router
from .learning import router as learning_router
from .logging_config import configure_logging, sanitize_log_path, sanitize_log_value
from .practice_attempts import router as practice_attempts_router
from .retrieval_routes import router as retrieval_router

MAX_RATE_LIMIT_KEYS = 10_000
PUBLIC_CATALOG_CACHE_CONTROL = "public, max-age=300"
_PUBLIC_CATALOG_EXACT_PATHS = frozenset({
    "/api/v1/courses",
    "/api/v1/curriculum",
    "/api/v1/sources",
    "/api/v1/bench/protocols",
})
logger = logging.getLogger(__name__)


def _is_public_catalog_path(path: str) -> bool:
    if path in _PUBLIC_CATALOG_EXACT_PATHS:
        return True
    if not path.startswith("/api/v1/courses/"):
        return False
    segments = path.split("/")
    return len(segments) == 5 and all(segments[1:])


def _etag_matches(if_none_match: str | None, etag: str) -> bool:
    if not if_none_match:
        return False
    for raw_tag in if_none_match.split(","):
        tag = raw_tag.strip()
        if tag == "*":
            return True
        if tag.startswith("W/"):
            tag = tag[2:].strip()
        if tag == etag:
            return True
    return False


def _apply_security_headers(response: Response, *, cache_control: str = "no-store") -> Response:
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = cache_control
    return response


def create_app(settings: Settings | None = None) -> FastAPI:
    configure_logging()
    settings = settings or Settings.from_environment()
    app = FastAPI(title="uniStemCourseSimulators API", version="0.2.0", docs_url=None, redoc_url=None)
    engine, session_factory = database_from_settings(settings)
    content = ContentRepository(settings.content_root, settings.private_assessments_root)
    assessment_plans = AssessmentPlanService(settings, content)
    course_archives = CourseContentArchiveService(content)
    graded_assessments = GradedAssessmentService(settings, content, assessment_plans)
    app.state.engine = engine
    app.state.sessions = session_factory
    app.state.content = content
    app.state.bench = BenchLibrary(settings.content_root)
    app.state.assessment_plans = assessment_plans
    app.state.course_archives = course_archives
    app.state.graded_assessments = graded_assessments
    graded_views = GradedSubmissionViews(content)
    app.state.graded_views = graded_views
    app.state.settings = settings
    app.state.dummy_password_hash = new_dummy_password_hash()
    app.include_router(catalog_router)
    app.include_router(auth_router)
    app.include_router(learning_router)
    app.include_router(learner_state_router)
    app.include_router(case_studio_router)
    app.include_router(bench_router)
    app.include_router(practice_attempts_router)
    app.include_router(retrieval_router)
    app.include_router(instructor_appeals_router)
    app.include_router(gradebook_router)
    app.include_router(graded_routes_router)
    app.include_router(graded_appeals_router)
    app.include_router(learner_account_router)
    app.include_router(enrollments_router)
    # In-memory per-client throttling for single-worker deployment. Keys are evicted
    # once expired and capped at MAX_RATE_LIMIT_KEYS; multi-worker deployments must
    # also enforce shared rate limiting at the reverse proxy.
    requests: OrderedDict[tuple[str, str], deque[float]] = OrderedDict()
    app.state.rate_limit_buckets = requests

    @app.middleware("http")
    async def boundaries(request: Request, call_next):
        started = time.monotonic()
        # Security-sensitive path decisions and access logs use the raw ASGI path only,
        # never query strings (?q=...) or caller-controlled Host values.
        path = request.scope["path"]
        safe_path = sanitize_log_path(path)
        unsafe = request.method not in {"GET", "HEAD", "OPTIONS"}
        if unsafe:
            origin = request.headers.get("origin")
            if origin not in settings.allowed_origins:
                logger.warning(
                    "boundary_rejected reason=origin_not_allowed method=%s path=%s status=403",
                    request.method,
                    safe_path,
                )
                return _apply_security_headers(
                    JSONResponse({"detail": "A permitted Origin is required for mutations"}, status_code=403)
                )
            try:
                if int(request.headers.get("content-length", "0")) > settings.body_limit:
                    logger.warning(
                        "boundary_rejected reason=body_too_large method=%s path=%s status=413",
                        request.method,
                        safe_path,
                    )
                    return _apply_security_headers(
                        JSONResponse({"detail": "Submission too large"}, status_code=413)
                    )
            except ValueError:
                logger.warning(
                    "boundary_rejected reason=malformed_content_length method=%s path=%s status=400",
                    request.method,
                    safe_path,
                )
                return _apply_security_headers(
                    JSONResponse({"detail": "Malformed content length"}, status_code=400)
                )
            category = "auth" if path.startswith("/api/v1/auth") else "write"
            key = (request.client.host if request.client else "unknown", category)
            instant = time.monotonic()
            # Buckets stay ordered by most-recent timestamp, so fully expired keys
            # sit at the front and can be swept in amortized O(1) time.
            while requests:
                _, oldest_bucket = next(iter(requests.items()))
                if not oldest_bucket or instant - oldest_bucket[-1] >= 60:
                    requests.popitem(last=False)
                else:
                    break
            bucket = requests.get(key)
            if bucket is not None:
                while bucket and instant - bucket[0] >= 60:
                    bucket.popleft()
                if not bucket:
                    requests.pop(key, None)
                    bucket = None
            limit = settings.auth_rate_limit if category == "auth" else settings.rate_limit
            if limit <= 0 or (bucket is not None and len(bucket) >= limit):
                logger.warning(
                    "rate_limit_exceeded method=%s path=%s category=%s status=429",
                    request.method,
                    safe_path,
                    category,
                )
                return _apply_security_headers(
                    JSONResponse({"detail": "Try again later"}, status_code=429, headers={"Retry-After": "60"})
                )
            if bucket is None:
                while len(requests) >= MAX_RATE_LIMIT_KEYS:
                    requests.popitem(last=False)
                bucket = deque()
                requests[key] = bucket
            bucket.append(instant)
            requests.move_to_end(key)
            # Stream only up to the ceiling and replay the cached body to FastAPI.
            chunks, size = [], 0
            async for chunk in request.stream():
                size += len(chunk)
                if size > settings.body_limit:
                    logger.warning(
                        "boundary_rejected reason=body_too_large method=%s path=%s status=413",
                        request.method,
                        safe_path,
                    )
                    return _apply_security_headers(
                        JSONResponse({"detail": "Submission too large"}, status_code=413)
                    )
                chunks.append(chunk)
            request._body = b"".join(chunks)

        try:
            response = await call_next(request)
        except Exception as exc:
            duration_ms = (time.monotonic() - started) * 1000.0
            logger.error(
                "http_request method=%s path=%s status=500 duration_ms=%.1f error_type=%s",
                request.method,
                safe_path,
                duration_ms,
                type(exc).__name__,
            )
            raise
        if (
            request.method == "GET"
            and response.status_code == 200
            and _is_public_catalog_path(path)
            and "set-cookie" not in response.headers
            and "authorization" not in request.headers
        ):
            body = b"".join([chunk async for chunk in response.body_iterator])
            etag = f'"{hashlib.sha256(body).hexdigest()[:32]}"'
            if _etag_matches(request.headers.get("if-none-match"), etag):
                response = _apply_security_headers(
                    Response(status_code=304, headers={"ETag": etag}),
                    cache_control=PUBLIC_CATALOG_CACHE_CONTROL,
                )
            else:
                headers = {
                    name: value
                    for name, value in response.headers.items()
                    if name.lower() != "content-length"
                }
                headers["ETag"] = etag
                response = _apply_security_headers(
                    Response(content=body, status_code=response.status_code, headers=headers),
                    cache_control=PUBLIC_CATALOG_CACHE_CONTROL,
                )
        else:
            _apply_security_headers(response, cache_control="no-store")
        duration_ms = (time.monotonic() - started) * 1000.0
        if response.status_code >= 500:
            log_fn = logger.error
        elif path == "/api/v1/health":
            log_fn = logger.debug if response.status_code == 200 else logger.warning
        else:
            log_fn = logger.info
        log_fn(
            "http_request method=%s path=%s status=%d duration_ms=%.1f",
            request.method,
            safe_path,
            response.status_code,
            duration_ms,
        )
        return response

    # Register CORSMiddleware after `boundaries` so Starlette places it OUTSIDE
    # `boundaries`, ensuring early 400/413/429 responses carry permitted CORS headers.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(settings.allowed_origins),
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
        allow_headers=["Content-Type", "X-CSRF-Token", "If-None-Match"],
        expose_headers=["ETag", "Retry-After"],
    )

    @app.exception_handler(ContentMissing)
    async def missing(_, exception):
        return JSONResponse({"detail": str(exception)}, status_code=404)

    @app.exception_handler(ContentInvalid)
    async def invalid(request: Request, exception):
        logger.error(
            "content_invalid method=%s path=%s detail=%s",
            request.method,
            sanitize_log_path(request.scope["path"]),
            sanitize_log_value(str(exception)),
        )
        return JSONResponse(
            {"detail": f"Invalid server content package: {exception}"}, status_code=503
        )

    @app.exception_handler(GradingUnavailable)
    async def grading_unavailable(request: Request, exception):
        logger.warning(
            "grading_unavailable method=%s path=%s detail=%s",
            request.method,
            sanitize_log_path(request.scope["path"]),
            sanitize_log_value(str(exception)),
        )
        return JSONResponse({"detail": str(exception), "capability": "unavailable"}, status_code=422)

    @app.exception_handler(IntegrityError)
    async def conflict(request: Request, __):
        # The yielded session is closed/rolled back after the request. Never return
        # or log SQL, parameter values, database connection strings or driver tracebacks.
        logger.warning(
            "db_integrity_conflict method=%s path=%s status=409",
            request.method,
            sanitize_log_path(request.scope["path"]),
        )
        return JSONResponse({"detail": "Conflicting or concurrent update; reload and retry"}, status_code=409)

    @app.exception_handler(SQLAlchemyError)
    async def database_error(request: Request, exception: SQLAlchemyError):
        # Never return or log SQL, parameter values, connection strings, or driver tracebacks.
        logger.error(
            "db_service_error method=%s path=%s status=500 error_type=%s",
            request.method,
            sanitize_log_path(request.scope["path"]),
            type(exception).__name__,
        )
        return JSONResponse({"detail": "Database service error; retry later"}, status_code=500)

    @app.get("/api/v1/health")
    def health(request: Request, db: DB):
        try:
            bind = getattr(db, "bind", None)
            if bind is not None and bind.dialect.name == "postgresql":
                in_tx = getattr(db, "in_transaction", None)
                if callable(in_tx) and in_tx():
                    with db.begin_nested() as nested_tx:
                        db.execute(text("SET LOCAL statement_timeout = '1500ms'"))
                        db.execute(select(1))
                        if hasattr(nested_tx, "rollback"):
                            nested_tx.rollback()
                else:
                    with db.begin():
                        db.execute(text("SET LOCAL statement_timeout = '1500ms'"))
                        db.execute(select(1))
            else:
                db.execute(select(1))
        except SQLAlchemyError as exc:
            logger.error(
                "health_check_failed reason=database_unavailable status=503 error_type=%s",
                type(exc).__name__,
            )
            return JSONResponse({"status": "unavailable"}, status_code=503)
        try:
            content_ready = request.app.state.content.root.is_dir()
        except OSError as exc:
            logger.error(
                "health_check_failed reason=content_root_unavailable status=503 error_type=%s",
                type(exc).__name__,
            )
            return JSONResponse({"status": "unavailable"}, status_code=503)
        if not content_ready:
            logger.error("health_check_failed reason=content_root_unavailable status=503")
            return JSONResponse({"status": "unavailable"}, status_code=503)
        return {"status": "ok", "programming_runner": "disabled", "llm_feedback": "disabled"}

    return app


app = create_app()
