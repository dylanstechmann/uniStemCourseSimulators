"""Security, rate-limiting, caching, configuration, and logging hardening tests."""

from __future__ import annotations

import asyncio
import logging
import re
import threading
import time
from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

import courselab.authentication as auth_module
import courselab.main as main_module
from courselab.config import Settings
from courselab.db import Base, User, database
from courselab.grading import grade
from courselab.logging_config import configure_logging, user_audit_ref
from courselab.main import create_app
from courselab.manage_instructor import set_instructor_role
from courselab.schemas import AttemptRequest
from courselab.symbolic import (
    MAX_COEFFICIENT_BITS,
    SymbolicExpressionError,
    equivalent,
    parse_expression,
)

ORIGIN = "http://localhost:8080"
REPO_ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------------------
# [C1] SymPy constant exponentiation & coefficient bit-length ceiling
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "expression",
    [
        "((((2**8)**8)**8)**8)",
        "(((((((((((2**8)**8)**8)**8)**8)**8)**8)**8)**8)**8)**8)",
        "((2**8)**8)**8",
        "((x + 256)**8)**8",
        "(1e-12)**8",
        "999999999999999999 * 999999999999999999 * 999999999999999999 * 999999999999999999 * 999999999999999999",
        "1 / (((10**8)**8)**2)",
    ],
)
def test_symbolic_rejects_oversized_constant_powers_and_coefficients(expression):
    import sympy as sp

    symbols = {"x": sp.Symbol("x", real=True)}
    with pytest.raises(SymbolicExpressionError):
        parse_expression(expression, symbols)


def test_symbolic_allows_bounded_powers_within_coefficient_limit():
    assert MAX_COEFFICIENT_BITS == 256
    assert equivalent("((2**8)**8) + x", "65536**4 + x", ["x"], {"x": {"real": True}})
    assert equivalent("(x + 2)^3", "x^3 + 6*x^2 + 12*x + 8", ["x"], {"x": {"real": True}})
    assert equivalent("(1/2)^8 * x", "x / 256", ["x"], {"x": {"real": True}})


def test_symbolic_grader_fails_closed_on_nested_constant_power():
    item = {
        "type": "symbolic",
        "points": 2,
        "solution_spec": {
            "expression": "x + 1",
            "variables": ["x"],
            "assumptions": {"x": {"real": True}},
        },
        "feedback": {"hint": "Simplify."},
    }
    result = grade(item, AttemptRequest(response="((((2**8)**8)**8)**8)"))
    assert not result.correct
    assert result.score == 0
    assert result.feedback.diagnosis == "malformed_response"


def test_symbolic_six_variable_rational_non_equivalence_completes_quickly():
    variables = ["a", "b", "c", "d", "e", "f"]
    assumptions = {name: {"real": True} for name in variables}
    # 54 AST nodes (<= 64), 90 terms (<= 128), degree 8 — previously held sp.cancel for ~7-10s.
    learner_expr = "((a+b+c)**8 + (d+e+f)**8) / ((a+b+d)**8 + (c+e+f)**8)"
    expected_expr = "((a+b+c)**8 + (d+e+f)**8) / ((a+b+e)**8 + (c+d+f)**8)"

    started = time.perf_counter()
    result = equivalent(learner_expr, expected_expr, variables, assumptions)
    elapsed = time.perf_counter() - started

    assert result is False
    assert elapsed < 0.5, f"6-variable rational non-equivalence took {elapsed:.3f}s"

    started_eq = time.perf_counter()
    eq_result = equivalent(
        "((a+b+c)**8 + (d+e+f)**8) / ((a+b+d)**8 + (c+e+f)**8)",
        "((c+b+a)**8 + (f+e+d)**8) / ((d+b+a)**8 + (f+e+c)**8)",
        variables,
        assumptions,
    )
    elapsed_eq = time.perf_counter() - started_eq
    assert eq_result is True
    assert elapsed_eq < 0.5, f"6-variable rational equivalence took {elapsed_eq:.3f}s"


def test_symbolic_cancelled_equivalences_and_scaled_hidden_zero_denominators():
    """Forward relative-error tracking prevents float64 cancellation false negatives and zero-den misclassifications."""
    cases = [
        ("1 / (1/x - 1/(x + 1e-10))", "x * (x + 1e-10) / 1e-10"),
        ("1 / ((x + 1e-5)**2 - x**2 - 2e-5*x)", "1e10"),
        ("1000000 / ((x + 100000)**2 - x**2 - 200000*x - 10000000000 + x)", "1000000 / x"),
        ("x * 1e8 * ((x + 1e6)**2 - x**2 - 2e6*x - 1e12 + x/100)", "1e6 * x**2"),
    ]
    for learner_expr, expected_expr in cases:
        assert equivalent(learner_expr, expected_expr, ["x"], {}) is True, (
            f"Expected equivalence for {learner_expr} == {expected_expr}"
        )

    for scale in ("1e4", "1e6", "1e8", "1e10"):
        with pytest.raises(SymbolicExpressionError):
            equivalent(f"1 / ({scale} * ((x + 1)**2 - x**2 - 2*x - 1))", "x", ["x"], {})


# ---------------------------------------------------------------------------
# [C2] Rate limiting, empty-key eviction, bounded keys, CORS & security headers
# ---------------------------------------------------------------------------


def _make_limited_app(tmp_path, content_root, *, rate_limit=2, auth_rate_limit=2):
    application = create_app(
        Settings(
            database_url=f"sqlite:///{tmp_path}/ratelimit.db",
            content_root=content_root,
            private_assessments_root=tmp_path / "private-assessments",
            cookie_secure=False,
            rate_limit=rate_limit,
            auth_rate_limit=auth_rate_limit,
        )
    )
    Base.metadata.create_all(application.state.engine)
    return application


def test_rate_limit_429_and_early_rejections_carry_cors_and_security_headers(
    tmp_path, content_root
):
    application = _make_limited_app(tmp_path, content_root, rate_limit=2, auth_rate_limit=2)
    try:
        with TestClient(application, headers={"Origin": ORIGIN}) as client:
            assert client.post("/api/v1/auth/guest", json={}).status_code == 200
            csrf = client.get("/api/v1/auth/session").json()["csrf_token"]
            client.headers["X-CSRF-Token"] = csrf
            assert client.post("/api/v1/auth/guest", json={}).status_code == 200

            limited = client.post("/api/v1/auth/guest", json={})
            assert limited.status_code == 429
            assert limited.headers["retry-after"] == "60"
            assert limited.headers["access-control-allow-origin"] == ORIGIN
            assert limited.headers["access-control-allow-credentials"] == "true"
            assert limited.headers["x-content-type-options"] == "nosniff"
            assert limited.headers["referrer-policy"] == "no-referrer"
            assert limited.headers["cache-control"] == "no-store"

            too_large = client.post(
                "/api/v1/enrollments",
                content=b"x" * 70_000,
                headers={"Content-Type": "application/json"},
            )
            assert too_large.status_code == 413
            assert too_large.headers["access-control-allow-origin"] == ORIGIN
            assert too_large.headers["x-content-type-options"] == "nosniff"
            assert too_large.headers["referrer-policy"] == "no-referrer"
            assert too_large.headers["cache-control"] == "no-store"

            malformed_len = client.post(
                "/api/v1/enrollments",
                content=b"{}",
                headers={"Content-Type": "application/json", "Content-Length": "not-an-int"},
            )
            assert malformed_len.status_code == 400
            assert malformed_len.headers["access-control-allow-origin"] == ORIGIN
            assert malformed_len.headers["x-content-type-options"] == "nosniff"
            assert malformed_len.headers["cache-control"] == "no-store"

            hostile = client.post(
                "/api/v1/enrollments",
                json={"course_id": "test-course"},
                headers={"Origin": "https://hostile.example"},
            )
            assert hostile.status_code == 403
            assert "access-control-allow-origin" not in hostile.headers
            assert hostile.headers["x-content-type-options"] == "nosniff"
            assert hostile.headers["referrer-policy"] == "no-referrer"
            assert hostile.headers["cache-control"] == "no-store"
    finally:
        application.state.engine.dispose()


def test_rate_limit_evicts_expired_keys_and_enforces_max_key_cap(
    tmp_path, content_root, monkeypatch
):
    clock = [1000.0]
    monkeypatch.setattr(main_module.time, "monotonic", lambda: clock[0])
    monkeypatch.setattr(main_module, "MAX_RATE_LIMIT_KEYS", 3)

    application = _make_limited_app(tmp_path, content_root, rate_limit=10, auth_rate_limit=10)
    wrapped = ProxyHeadersMiddleware(
        application,
        trusted_hosts="127.0.0.1,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16",
    )
    try:
        with TestClient(wrapped, client=("172.18.0.3", 50000), headers={"Origin": ORIGIN}) as client:
            for idx in range(5):
                client.cookies.clear()
                resp = client.post(
                    "/api/v1/auth/guest",
                    json={},
                    headers={"X-Forwarded-For": f"198.51.100.{idx + 1}"},
                )
                assert resp.status_code == 200
                clock[0] += 1.0
            # Map size must stay bounded at MAX_RATE_LIMIT_KEYS (3).
            assert len(application.state.rate_limit_buckets) == 3
            assert ("198.51.100.1", "auth") not in application.state.rate_limit_buckets
            assert ("198.51.100.2", "auth") not in application.state.rate_limit_buckets

            # Advance past the 60s rolling window; next request sweeps all stale keys.
            clock[0] += 120.0
            client.cookies.clear()
            resp = client.post(
                "/api/v1/auth/guest",
                json={},
                headers={"X-Forwarded-For": "203.0.113.99"},
            )
            assert resp.status_code == 200
            assert list(application.state.rate_limit_buckets.keys()) == [("203.0.113.99", "auth")]
    finally:
        application.state.engine.dispose()


def test_proxy_headers_isolate_rate_limits_per_client_and_ignore_untrusted_spoofing(
    tmp_path, content_root
):
    application = _make_limited_app(tmp_path, content_root, rate_limit=1, auth_rate_limit=1)
    wrapped = ProxyHeadersMiddleware(
        application,
        trusted_hosts="127.0.0.1,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16",
    )
    try:
        # Behind trusted RFC1918 proxy: distinct client IPs receive independent buckets.
        with TestClient(wrapped, client=("172.18.0.3", 50000), headers={"Origin": ORIGIN}) as proxied:
            assert proxied.post(
                "/api/v1/auth/guest", json={}, headers={"X-Forwarded-For": "203.0.113.10"}
            ).status_code == 200
            proxied.cookies.clear()
            assert proxied.post(
                "/api/v1/auth/guest", json={}, headers={"X-Forwarded-For": "203.0.113.10"}
            ).status_code == 429
            proxied.cookies.clear()
            assert proxied.post(
                "/api/v1/auth/guest", json={}, headers={"X-Forwarded-For": "203.0.113.11"}
            ).status_code == 200

        # Direct untrusted peer cannot bypass its bucket by spoofing X-Forwarded-For.
        with TestClient(wrapped, client=("198.51.100.77", 50000), headers={"Origin": ORIGIN}) as direct:
            assert direct.post(
                "/api/v1/auth/guest", json={}, headers={"X-Forwarded-For": "203.0.113.200"}
            ).status_code == 200
            direct.cookies.clear()
            assert direct.post(
                "/api/v1/auth/guest", json={}, headers={"X-Forwarded-For": "203.0.113.201"}
            ).status_code == 429
    finally:
        application.state.engine.dispose()


# ---------------------------------------------------------------------------
# [C3] Bounded Argon2id concurrency & register check ordering
# ---------------------------------------------------------------------------


def test_argon2_semaphore_saturation_returns_503_with_retry_after(
    app, client, monkeypatch, caplog
):
    # Register an account first before saturating the Argon2 concurrency slots.
    reg = client.post(
        "/api/v1/auth/register",
        json={"email": "busy-test@example.org", "password": "correct-horse-battery-staple"},
    )
    assert reg.status_code == 201
    client.headers["X-CSRF-Token"] = reg.json()["csrf_token"]
    assert client.post("/api/v1/auth/logout").status_code == 204
    client.headers.pop("X-CSRF-Token", None)

    concurrency = auth_module.ARGON2_MAX_CONCURRENCY
    entered = 0
    entered_lock = threading.Lock()
    all_saturated = threading.Event()
    release_workers = threading.Event()
    real_passwords = auth_module.PASSWORDS

    class _BlockingPasswords:
        def hash(self, password: str) -> str:
            return real_passwords.hash(password)

        def verify(self, password_hash: str, password: str) -> bool:
            nonlocal entered
            with entered_lock:
                entered += 1
                if entered >= concurrency:
                    all_saturated.set()
            release_workers.wait(timeout=5.0)
            return False

    monkeypatch.setattr(auth_module, "PASSWORDS", _BlockingPasswords())
    monkeypatch.setattr(auth_module, "ARGON2_ACQUIRE_TIMEOUT_SECONDS", 0.05)

    async def _exercise():
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(
            transport=transport,
            base_url="http://testserver",
            headers={"Origin": ORIGIN},
        ) as async_client:
            holders = [
                asyncio.create_task(
                    async_client.post(
                        "/api/v1/auth/login",
                        json={"email": "busy-test@example.org", "password": "wrong-password-12345"},
                    )
                )
                for _ in range(concurrency)
            ]
            try:
                deadline = time.monotonic() + 5.0
                while not all_saturated.is_set() and time.monotonic() < deadline:
                    await asyncio.sleep(0.01)
                assert all_saturated.is_set(), "Argon2 concurrency slots did not saturate in time"

                login_resp = await async_client.post(
                    "/api/v1/auth/login",
                    json={"email": "busy-test@example.org", "password": "correct-horse-battery-staple"},
                )
                reg_resp = await async_client.post(
                    "/api/v1/auth/register",
                    json={"email": "new-busy@example.org", "password": "correct-horse-battery-staple"},
                )
                health_resp = await async_client.get("/api/v1/health")
                return login_resp, reg_resp, health_resp
            finally:
                release_workers.set()
                await asyncio.gather(*holders, return_exceptions=True)

    with caplog.at_level(logging.WARNING, logger="courselab.authentication"):
        login_resp, reg_resp, health_resp = asyncio.run(_exercise())

    assert login_resp.status_code == 503
    assert login_resp.headers["retry-after"] == "2"
    assert reg_resp.status_code == 503
    assert reg_resp.headers["retry-after"] == "2"
    assert health_resp.status_code == 200
    messages = "\n".join(record.getMessage() for record in caplog.records)
    assert "auth_argon2_saturated operation=verify" in messages
    assert "auth_argon2_saturated operation=hash" in messages
    assert "busy-test@example.org" not in messages
    assert "correct-horse-battery-staple" not in messages


def test_register_checks_csrf_and_signed_in_state_before_email_lookup(app):
    # Seed an existing registered account.
    with TestClient(app, headers={"Origin": ORIGIN}) as alice:
        resp = alice.post(
            "/api/v1/auth/register",
            json={"email": "existing@example.org", "password": "alice-long-password"},
        )
        assert resp.status_code == 201

    # Signed-in registered user B gets identical responses for existing vs non-existing target emails.
    with TestClient(app, headers={"Origin": ORIGIN}) as bob:
        reg_bob = bob.post(
            "/api/v1/auth/register",
            json={"email": "bob@example.org", "password": "bob-long-password-123"},
        )
        assert reg_bob.status_code == 201
        csrf = reg_bob.json()["csrf_token"]

        # Without CSRF: both existing and unknown emails fail identically with 403.
        no_csrf_existing = bob.post(
            "/api/v1/auth/register",
            json={"email": "existing@example.org", "password": "another-long-password"},
        )
        no_csrf_unknown = bob.post(
            "/api/v1/auth/register",
            json={"email": "unknown@example.org", "password": "another-long-password"},
        )
        assert no_csrf_existing.status_code == 403
        assert no_csrf_unknown.status_code == 403
        assert no_csrf_existing.json() == no_csrf_unknown.json()

        # With valid CSRF: both existing and unknown emails fail identically with 409 "Sign out...".
        bob.headers["X-CSRF-Token"] = csrf
        signed_in_existing = bob.post(
            "/api/v1/auth/register",
            json={"email": "existing@example.org", "password": "another-long-password"},
        )
        signed_in_unknown = bob.post(
            "/api/v1/auth/register",
            json={"email": "unknown@example.org", "password": "another-long-password"},
        )
        assert signed_in_existing.status_code == 409
        assert signed_in_unknown.status_code == 409
        assert signed_in_existing.json() == signed_in_unknown.json()
        assert "Sign out" in signed_in_existing.json()["detail"]

    # Guest without CSRF also fails with 403 BEFORE email lookup.
    with TestClient(app, headers={"Origin": ORIGIN}) as guest_client:
        assert guest_client.post("/api/v1/auth/guest", json={}).status_code == 200
        guest_existing = guest_client.post(
            "/api/v1/auth/register",
            json={"email": "existing@example.org", "password": "guest-long-password"},
        )
        assert guest_existing.status_code == 403


# ---------------------------------------------------------------------------
# [H11] Configuration validation & Compose/env hardening
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "placeholder",
    [
        "replace-with-a-random-value-at-least-32-bytes",
        "REPLACE-WITH-SOMETHING-SUPER-LONG-32-BYTES",
        "prefix-changeme-012345678901234567890123",
        "my-Example-Secret-0123456789012345678901",
    ],
)
def test_variant_token_secret_rejects_placeholders(monkeypatch, placeholder):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///./x.db")
    monkeypatch.setenv("VARIANT_TOKEN_SECRET", placeholder)
    with pytest.raises(ValueError, match="placeholder"):
        Settings.from_environment()


@pytest.mark.parametrize("raw_value", ["", "yes", "no", "1", "0", "ture", "off"])
def test_cookie_secure_rejects_invalid_values(monkeypatch, raw_value):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///./x.db")
    monkeypatch.setenv("COOKIE_SECURE", raw_value)
    with pytest.raises(ValueError, match="COOKIE_SECURE"):
        Settings.from_environment()


def test_cookie_secure_defaults_true_and_parses_exact_booleans(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///./x.db")
    monkeypatch.delenv("COOKIE_SECURE", raising=False)
    assert Settings.from_environment().cookie_secure is True
    monkeypatch.setenv("COOKIE_SECURE", "False")
    assert Settings.from_environment().cookie_secure is False
    monkeypatch.setenv("COOKIE_SECURE", "TRUE")
    assert Settings.from_environment().cookie_secure is True


def test_compose_and_env_example_harden_assessment_protection_and_secrets():
    compose_dev = (REPO_ROOT / "compose.yaml").read_text(encoding="utf-8")
    compose_prod = (REPO_ROOT / "compose.production.yaml").read_text(encoding="utf-8")
    env_example = (REPO_ROOT / ".env.example").read_text(encoding="utf-8")

    assert "ASSESSMENT_PROTECTION: ${ASSESSMENT_PROTECTION:-course}" in compose_dev
    assert "ASSESSMENT_PROTECTION: ${ASSESSMENT_PROTECTION:-course}" in compose_prod
    assert not re.search(r"^\s*VARIANT_TOKEN_SECRET\s*=", env_example, flags=re.MULTILINE)
    assert "ASSESSMENT_PROTECTION" in env_example


# ---------------------------------------------------------------------------
# [H18] ETag / 304 Not Modified / Cache-Control on 5 public catalog routes
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "public_path",
    [
        "/api/v1/courses",
        "/api/v1/curriculum",
        "/api/v1/sources",
        "/api/v1/bench/protocols",
        "/api/v1/courses/test-course",
    ],
)
def test_public_catalog_routes_emit_etag_public_cache_and_304(client, public_path):
    first = client.get(public_path)
    assert first.status_code == 200
    assert first.headers["cache-control"] == "public, max-age=300"
    assert first.headers["x-content-type-options"] == "nosniff"
    assert first.headers["referrer-policy"] == "no-referrer"
    etag = first.headers.get("etag")
    assert etag is not None
    assert re.fullmatch(r'"[0-9a-f]{32}"', etag)

    # Exact ETag match returns 304 with empty body.
    not_modified = client.get(public_path, headers={"If-None-Match": etag})
    assert not_modified.status_code == 304
    assert not_modified.content == b""
    assert not_modified.headers["etag"] == etag
    assert not_modified.headers["cache-control"] == "public, max-age=300"

    # Weak or multi-tag If-None-Match also returns 304.
    weak_match = client.get(public_path, headers={"If-None-Match": f'"deadbeef", W/{etag}'})
    assert weak_match.status_code == 304

    # Non-matching ETag returns 200 with full body.
    mismatch = client.get(public_path, headers={"If-None-Match": '"00000000000000000000000000000000"'})
    assert mismatch.status_code == 200
    assert mismatch.content == first.content


def test_non_catalog_and_authenticated_routes_stay_no_store_without_etag(enrolled):
    for path in (
        "/api/v1/health",
        "/api/v1/auth/session",
        "/api/v1/enrollments",
        "/api/v1/notes",
        "/api/v1/courses/test-course/lessons/lesson-one",
        "/api/v1/gradebook/test-course",
        "/api/v1/courses/test-course/versions",
    ):
        response = enrolled.get(path)
        assert response.status_code == 200, f"unexpected status on {path}: {response.status_code}"
        assert response.headers["cache-control"] == "no-store"
        assert "etag" not in response.headers


# ---------------------------------------------------------------------------
# [H13 & H14] PII-free structured logging, query-string redaction & SQL config
# ---------------------------------------------------------------------------


def test_configure_logging_is_idempotent_and_preserves_propagation():
    logger_first = configure_logging("INFO")
    count_after_first = sum(
        1 for handler in logger_first.handlers if getattr(handler, "_courselab_handler", False)
    )
    logger_second = configure_logging("INFO")
    count_after_second = sum(
        1 for handler in logger_second.handlers if getattr(handler, "_courselab_handler", False)
    )
    assert logger_first is logger_second
    assert count_after_first == 1
    assert count_after_second == 1
    assert logger_first.propagate is True


def test_structured_logs_never_leak_notebook_query_strings_or_account_pii(
    app, client, caplog, tmp_path
):
    secret_email = "audit-pii-sentinel@example.org"
    secret_password = "super-secret-password-value"
    secret_query = "PRIVATE_NOTEBOOK_QUERY_SENTINEL_9876"

    with caplog.at_level(logging.INFO, logger="courselab"):
        reg = client.post(
            "/api/v1/auth/register",
            json={"email": secret_email, "password": secret_password},
        )
        assert reg.status_code == 201
        user_id = reg.json()["user"]["id"]
        client.headers["X-CSRF-Token"] = reg.json()["csrf_token"]
        assert client.post("/api/v1/enrollments", json={"course_id": "test-course"}).status_code == 201

        # Query private notes with a sensitive ?q=... parameter.
        resp = client.get(f"/api/v1/notes?q={secret_query}")
        assert resp.status_code == 200

        # Failed login + invalid stored hash logging.
        with TestClient(app, headers={"Origin": ORIGIN}) as anon:
            assert anon.post(
                "/api/v1/auth/login",
                json={"email": secret_email, "password": "wrong-password-12345"},
            ).status_code == 401

        # Operator role grant/revoke audit logging.
        set_instructor_role(app.state.sessions, user_id, True)
        set_instructor_role(app.state.sessions, user_id, False)

        # Learner account deletion audit logging.
        assert client.delete("/api/v1/learner").status_code == 204

    all_logs = "\n".join(record.getMessage() for record in caplog.records)
    assert "http_request method=GET path=/api/v1/notes status=200" in all_logs
    assert "auth_login_failed reason=invalid_credentials status=401" in all_logs
    assert f"instructor_role_change action=grant user_id_hash={user_audit_ref(user_id)} changed=true" in all_logs
    assert f"instructor_role_change action=revoke user_id_hash={user_audit_ref(user_id)} changed=true" in all_logs
    assert f"learner_account_deleted user_id_hash={user_audit_ref(user_id)} is_guest=False" in all_logs

    # None of the sensitive query strings, emails, passwords, or raw user IDs may appear.
    for sensitive in (secret_query, "?q=", secret_email, secret_password, user_id):
        assert sensitive not in all_logs


def test_invalid_stored_password_hash_logs_error_without_pii(tmp_path, content_root, caplog):
    engine, session_factory = database(f"sqlite:///{tmp_path}/badhash.db")
    Base.metadata.create_all(engine)
    engine.dispose()
    application = create_app(
        Settings(
            database_url=f"sqlite:///{tmp_path}/badhash.db",
            content_root=content_root,
            private_assessments_root=tmp_path / "private-assessments",
            cookie_secure=False,
            rate_limit=1000,
            auth_rate_limit=1000,
        )
    )
    try:
        with application.state.sessions() as db:
            db.add(User(email="corrupt@example.org", password_hash="not-a-valid-argon2-hash", is_guest=False))
            db.commit()
        with (
            caplog.at_level(logging.WARNING, logger="courselab.authentication"),
            TestClient(application, headers={"Origin": ORIGIN}) as client,
        ):
            resp = client.post(
                "/api/v1/auth/login",
                json={"email": "corrupt@example.org", "password": "candidate-password-123"},
            )
        assert resp.status_code == 401
        messages = "\n".join(record.getMessage() for record in caplog.records)
        assert "auth_invalid_password_hash" in messages
        assert "corrupt@example.org" not in messages
        assert "candidate-password-123" not in messages
    finally:
        application.state.engine.dispose()


def test_proxy_dockerfile_and_restore_sql_hardening_invariants():
    dockerfile = (REPO_ROOT / "backend" / "Dockerfile").read_text(encoding="utf-8")
    assert '"--proxy-headers"' in dockerfile
    assert '"--forwarded-allow-ips=127.0.0.1,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16"' in dockerfile
    assert '"--no-access-log"' in dockerfile
    assert "--forwarded-allow-ips=*" not in dockerfile

    nginx_conf = (REPO_ROOT / "frontend" / "nginx.conf").read_text(encoding="utf-8")
    assert "log_format courselab_no_query" in nginx_conf
    assert "access_log /var/log/nginx/access.log courselab_no_query;" in nginx_conf
    assert '"$request_method $uri $server_protocol"' in nginx_conf
    assert "$request_uri" not in nginx_conf
    assert "set_real_ip_from 172.16.0.0/12;" in nginx_conf
    assert "real_ip_header X-Forwarded-For;" in nginx_conf

    caddyfile = (REPO_ROOT / "deploy" / "Caddyfile").read_text(encoding="utf-8")
    assert "request>uri regexp" in caddyfile
    assert "request>raw_uri delete" in caddyfile

    role_sql = (REPO_ROOT / "deploy" / "provision-runtime-role.sql").read_text(encoding="utf-8")
    assert r"\getenv db_name DB_NAME" in role_sql
    assert r"\getenv admin_user DB_ADMIN_USER" in role_sql
    assert 'GRANT CONNECT ON DATABASE :"db_name" TO :"runtime_user";' in role_sql
    assert 'ALTER DEFAULT PRIVILEGES FOR ROLE :"admin_user" IN SCHEMA public' in role_sql
    assert "DATABASE courselab" not in role_sql
    assert "FOR ROLE courselab" not in role_sql


def test_log_injection_in_request_path_is_sanitized(client, caplog):
    with caplog.at_level(logging.INFO, logger="courselab"):
        resp = client.get("/api/v1/courses/abc%0A2026-12-29T00:00:00Z%20level=INFO%20fake=1")
    assert resp.status_code == 404
    messages = [record.getMessage() for record in caplog.records if record.name.startswith("courselab")]
    assert any("http_request" in msg for msg in messages)
    for msg in messages:
        assert "\n" not in msg
        assert "\r" not in msg
        assert "level=INFO fake=1" not in msg


def test_cors_preflight_allows_if_none_match_and_exposes_etag_and_retry_after(client):
    preflight = client.options(
        "/api/v1/courses",
        headers={
            "Origin": ORIGIN,
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "If-None-Match",
        },
    )
    assert preflight.status_code == 200
    assert preflight.headers["access-control-allow-origin"] == ORIGIN
    allowed_headers = {
        h.strip().lower()
        for h in preflight.headers.get("access-control-allow-headers", "").split(",")
        if h.strip()
    }
    assert "if-none-match" in allowed_headers

    response = client.get("/api/v1/courses", headers={"Origin": ORIGIN})
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == ORIGIN
    exposed_headers = {
        h.strip().lower()
        for h in response.headers.get("access-control-expose-headers", "").split(",")
        if h.strip()
    }
    assert "etag" in exposed_headers
    assert "retry-after" in exposed_headers


def _extract_brace_block(text: str, open_brace_index: int) -> tuple[str, int]:
    depth = 0
    for idx in range(open_brace_index, len(text)):
        ch = text[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[open_brace_index + 1 : idx], idx + 1
    raise AssertionError("Unbalanced braces in Caddyfile")


def test_caddyfile_applies_format_filter_to_global_and_site_log_blocks():
    caddyfile = (REPO_ROOT / "deploy" / "Caddyfile").read_text(encoding="utf-8")

    # Enforce Caddy v2 single-pass top-down rules: global options `{ ... }` must come first,
    # and any `import <snippet>` must only reference a snippet already defined earlier in the file.
    first_non_comment = re.search(r"(?m)^[ \t]*(?!#|$)\S", caddyfile)
    assert first_non_comment is not None
    assert caddyfile[first_non_comment.start() :].lstrip().startswith("{"), (
        "Global options block `{ ... }` must be the first block in deploy/Caddyfile"
    )

    snippets: dict[str, tuple[int, str]] = {}
    cleaned_parts: list[str] = []
    pos = 0
    for match in re.finditer(r"(?m)^[ \t]*\(([A-Za-z0-9_-]+)\)[ \t]*\{", caddyfile):
        cleaned_parts.append(caddyfile[pos : match.start()])
        body, end = _extract_brace_block(caddyfile, match.end() - 1)
        snippets[match.group(1)] = (match.start(), body)
        pos = end
    cleaned_parts.append(caddyfile[pos:])

    for imp in re.finditer(r"(?m)^[ \t]*import[ \t]+([A-Za-z0-9_-]+)[ \t]*$", caddyfile):
        name = imp.group(1)
        assert name in snippets, f"Undefined Caddyfile snippet import: {name}"
        defined_at, _ = snippets[name]
        assert defined_at < imp.start(), (
            f"Caddyfile forward-references snippet ({name}) before its declaration"
        )

    stripped = "".join(cleaned_parts)
    expanded = re.sub(
        r"(?m)^[ \t]*import[ \t]+([A-Za-z0-9_-]+)[ \t]*$",
        lambda m: snippets[m.group(1)][1],
        stripped,
    )

    global_match = re.search(r"(?m)^[ \t]*\{[ \t]*(?:#[^\n]*)?(?:\n|$)", expanded)
    assert global_match is not None, "Global options block `{ ... }` missing from deploy/Caddyfile"
    global_block, _ = _extract_brace_block(expanded, expanded.index("{", global_match.start()))
    global_log_match = re.search(r"(?m)^[ \t]*log[ \t]+default[ \t]*\{", global_block)
    assert global_log_match is not None, "Global `log default { ... }` block missing from deploy/Caddyfile"
    global_log_block, _ = _extract_brace_block(global_block, global_log_match.end() - 1)

    site_match = re.search(r"(?m)^[ \t]*\{\$COURSELAB_DOMAIN\}[ \t]*\{", expanded)
    assert site_match is not None, "Site block `{$COURSELAB_DOMAIN} { ... }` missing from deploy/Caddyfile"
    site_block, _ = _extract_brace_block(expanded, site_match.end() - 1)
    site_log_match = re.search(r"(?m)^[ \t]*log(?:[ \t]+[A-Za-z0-9_-]+)?[ \t]*\{", site_block)
    assert site_log_match is not None, "Site `log { ... }` block missing from deploy/Caddyfile"
    site_log_block, _ = _extract_brace_block(site_block, site_log_match.end() - 1)

    for label, block in (("global log default", global_log_block), ("site log", site_log_block)):
        assert "format filter" in block, f"`format filter` missing from {label}"
        assert "request>uri regexp" in block, f"`request>uri regexp` missing from {label}"
        assert "request>raw_uri delete" in block, f"`request>raw_uri delete` missing from {label}"
        assert "request>headers>Cookie delete" in block, f"Cookie filter missing from {label}"
        assert "request>headers>Authorization delete" in block, f"Authorization filter missing from {label}"
        assert "request>headers>X-Csrf-Token delete" in block, f"CSRF header filter missing from {label}"
