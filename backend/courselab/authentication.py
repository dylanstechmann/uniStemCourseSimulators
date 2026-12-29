"""Cookie-backed learner sessions and account authentication routes."""

import asyncio
import logging
import secrets
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager
from datetime import timedelta
from weakref import WeakKeyDictionary

import anyio
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError
from fastapi import APIRouter, HTTPException, Request, Response
from fastapi.concurrency import run_in_threadpool
from sqlalchemy import select

from .db import SessionToken, User, now
from .dependencies import (
    COOKIE,
    DB,
    can_review,
    optional_identity,
    require_csrf,
    require_identity,
    token_hash,
)
from .logging_config import user_audit_ref
from .schemas import Credentials

PASSWORDS = PasswordHasher(time_cost=3, memory_cost=65536, parallelism=2)
ARGON2_MAX_CONCURRENCY = 4
ARGON2_ACQUIRE_TIMEOUT_SECONDS = 2.0
_ARGON2_EXECUTOR = ThreadPoolExecutor(
    max_workers=ARGON2_MAX_CONCURRENCY,
    thread_name_prefix="courselab-argon2",
)
# Per-event-loop async semaphores keep queued Argon2 callers off AnyIO's default
# worker thread pool while staying safe across independent TestClient event loops.
_ARGON2_LOOP_SEMAPHORES: WeakKeyDictionary[
    asyncio.AbstractEventLoop, tuple[int, anyio.Semaphore]
] = WeakKeyDictionary()
# Optional test/override hook; left None in normal operation so per-loop semaphores apply.
_ARGON2_SEMAPHORE: anyio.Semaphore | asyncio.Semaphore | threading.Semaphore | None = None
logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1/auth")


def _get_argon2_semaphore() -> anyio.Semaphore:
    loop = asyncio.get_running_loop()
    entry = _ARGON2_LOOP_SEMAPHORES.get(loop)
    if entry is None or entry[0] != ARGON2_MAX_CONCURRENCY:
        sem = anyio.Semaphore(max(0, ARGON2_MAX_CONCURRENCY))
        _ARGON2_LOOP_SEMAPHORES[loop] = (ARGON2_MAX_CONCURRENCY, sem)
        return sem
    return entry[1]


def _argon2_busy_exception(operation: str) -> HTTPException:
    logger.warning("auth_argon2_saturated operation=%s status=503", operation)
    return HTTPException(
        status_code=503,
        detail="Authentication service busy; try again shortly",
        headers={"Retry-After": "2"},
    )


@asynccontextmanager
async def _argon2_slot(operation: str):
    override = _ARGON2_SEMAPHORE
    if override is not None and isinstance(override, threading.Semaphore):
        deadline = time.monotonic() + ARGON2_ACQUIRE_TIMEOUT_SECONDS
        acquired = override.acquire(blocking=False)
        while not acquired:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise _argon2_busy_exception(operation)
            await asyncio.sleep(min(0.005, remaining))
            acquired = override.acquire(blocking=False)
        try:
            yield
        finally:
            override.release()
        return

    sem = override if override is not None else _get_argon2_semaphore()
    try:
        with anyio.fail_after(ARGON2_ACQUIRE_TIMEOUT_SECONDS):
            await sem.acquire()
    except TimeoutError:
        raise _argon2_busy_exception(operation) from None
    try:
        yield
    finally:
        sem.release()


async def _hash_password(password: str) -> str:
    async with _argon2_slot("hash"):
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(_ARGON2_EXECUTOR, PASSWORDS.hash, password)


async def _verify_password(
    password_hash: str, password: str, *, user_id: str | None = None
) -> bool:
    async with _argon2_slot("verify"):
        loop = asyncio.get_running_loop()
        try:
            return await loop.run_in_executor(
                _ARGON2_EXECUTOR, PASSWORDS.verify, password_hash, password
            )
        except InvalidHashError:
            logger.error(
                "auth_invalid_password_hash reason=invalid_hash user_id_hash=%s",
                user_audit_ref(user_id) if user_id else "dummy",
            )
            return False
        except (VerifyMismatchError, VerificationError):
            return False


def user_view(user: User) -> dict:
    return {"id": user.id, "email": user.email, "is_guest": user.is_guest}


def new_dummy_password_hash() -> str:
    return PASSWORDS.hash(secrets.token_urlsafe(24))


def start_session(db, user: User, response: Response, request: Request) -> dict:
    """Replace any current session and issue a new cookie and CSRF token."""
    old = optional_identity(request, db)
    if old:
        db.delete(old[1])
    raw, csrf = secrets.token_urlsafe(32), secrets.token_urlsafe(32)
    settings = request.app.state.settings
    hours = settings.guest_hours if user.is_guest else settings.session_hours
    db.add(
        SessionToken(
            token_hash=token_hash(raw),
            user_id=user.id,
            csrf_token=csrf,
            expires_at=now() + timedelta(hours=hours),
        )
    )
    db.commit()
    response.set_cookie(
        COOKIE,
        raw,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        max_age=hours * 3600,
        path="/api",
    )
    return {"user": user_view(user), "csrf_token": csrf, "can_review": can_review(user)}


@router.get("/session")
def session_info(request: Request, response: Response, db: DB):
    identity = optional_identity(request, db)
    if not identity:
        response.delete_cookie(COOKIE, path="/api")
        return {"user": None, "csrf_token": None, "can_review": False}
    user = identity[0]
    return {
        "user": user_view(user),
        "csrf_token": identity[1].csrf_token,
        "can_review": can_review(user),
    }


@router.post("/guest")
def guest(request: Request, response: Response, db: DB):
    identity = optional_identity(request, db)
    if identity:
        require_csrf(request, identity)
        user = identity[0]
        return {
            "user": user_view(user),
            "csrf_token": identity[1].csrf_token,
            "can_review": can_review(user),
        }
    user = User(is_guest=True)
    db.add(user)
    db.flush()
    return start_session(db, user, response, request)


def _prepare_register(body: Credentials, request: Request, db) -> str | None:
    identity = optional_identity(request, db)
    existing_user_id: str | None = None
    if identity:
        require_csrf(request, identity)
        if not identity[0].is_guest:
            raise HTTPException(409, "Sign out before registering another account")
        existing_user_id = identity[0].id
    if db.scalar(select(User.id).where(User.email == body.email)):
        raise HTTPException(409, "Account unavailable")
    # End the read transaction before CPU-heavy Argon2id hashing so no database
    # transaction or write lock stays open during password derivation.
    db.rollback()
    return existing_user_id


def _complete_register(
    body: Credentials,
    existing_user_id: str | None,
    password_hash: str,
    request: Request,
    response: Response,
    db,
) -> dict:
    if existing_user_id is not None:
        user = db.get(User, existing_user_id)
        if user is None or not user.is_guest:
            raise HTTPException(409, "Account unavailable")
    else:
        user = User()
        db.add(user)
    user.email = body.email
    user.password_hash = password_hash
    user.is_guest = False
    db.flush()
    return start_session(db, user, response, request)


@router.post("/register", status_code=201)
async def register(body: Credentials, request: Request, response: Response, db: DB):
    existing_user_id = await run_in_threadpool(_prepare_register, body, request, db)
    password_hash = await _hash_password(body.password)
    return await run_in_threadpool(
        _complete_register,
        body,
        existing_user_id,
        password_hash,
        request,
        response,
        db,
    )


def _prepare_login(body: Credentials, request: Request, db) -> tuple[str | None, bool, str]:
    identity = optional_identity(request, db)
    if identity:
        require_csrf(request, identity)
    user = db.scalar(select(User).where(User.email == body.email, User.is_guest.is_(False)))
    user_id = user.id if user else None
    missing_stored_hash = user is not None and user.password_hash is None
    if missing_stored_hash and user_id is not None:
        logger.error(
            "auth_invalid_password_hash reason=missing_hash user_id_hash=%s",
            user_audit_ref(user_id),
        )
    # Keep hash verification work similar for unknown accounts.
    candidate = (
        user.password_hash
        if user is not None and user.password_hash is not None
        else request.app.state.dummy_password_hash
    )
    # End the read transaction before CPU-heavy Argon2id verification.
    db.rollback()
    return user_id, missing_stored_hash, candidate


def _complete_login(user_id: str, request: Request, response: Response, db) -> dict:
    verified_user = db.get(User, user_id)
    if verified_user is None or verified_user.is_guest:
        logger.warning("auth_login_failed reason=invalid_credentials status=401")
        raise HTTPException(401, "Email or password incorrect")
    return start_session(db, verified_user, response, request)


@router.post("/login")
async def login(body: Credentials, request: Request, response: Response, db: DB):
    user_id, missing_stored_hash, candidate = await run_in_threadpool(
        _prepare_login, body, request, db
    )
    valid = await _verify_password(
        candidate,
        body.password,
        user_id=None if missing_stored_hash else user_id,
    )
    if not user_id or missing_stored_hash or not valid:
        logger.warning("auth_login_failed reason=invalid_credentials status=401")
        raise HTTPException(401, "Email or password incorrect")
    return await run_in_threadpool(_complete_login, user_id, request, response, db)


@router.post("/logout", status_code=204)
def logout(request: Request, response: Response, db: DB):
    identity = require_identity(request, db)
    require_csrf(request, identity)
    db.delete(identity[1])
    db.commit()
    response.delete_cookie(COOKIE, path="/api")
