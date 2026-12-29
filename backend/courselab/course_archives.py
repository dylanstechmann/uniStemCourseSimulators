"""Versioned, digest-verified snapshots of public course packages."""

import hashlib
import io
import json
import re
import stat
import threading
import zipfile
from collections import OrderedDict
from contextlib import contextmanager
from typing import Iterator

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .assessment import digests_equal
from .content import ContentInvalid, ContentMissing, ContentRepository
from .db import CourseContentArchive

MAX_ARCHIVE_BYTES = 64 * 1024 * 1024


class CourseContentArchiveService:
    _MAX_ENSURE_CACHE_ENTRIES = 256
    _MAX_READ_CACHE_ENTRIES = 8
    _MAX_READ_CACHE_BYTES = 64 * 1024 * 1024

    def __init__(self, content: ContentRepository):
        self.content = content
        self._cache_lock = threading.RLock()
        self._ensure_cache: OrderedDict[
            tuple[str, str], tuple[tuple[tuple[str, int, int, int, int], ...], str]
        ] = OrderedDict()
        self._read_cache: OrderedDict[tuple[str, str, str], dict[str, bytes]] = OrderedDict()
        self._read_cache_entry_bytes: dict[tuple[str, str, str], int] = {}
        self._read_cache_bytes: int = 0

    @staticmethod
    def build_archive(files: dict[str, bytes]) -> tuple[bytes, dict[str, str]]:
        if not files or "course.json" not in files:
            raise ContentInvalid("Course package is missing its manifest")
        if len(files) > 10_000 or sum(map(len, files.values())) > MAX_ARCHIVE_BYTES:
            raise ContentInvalid("Course package exceeds the archive limit")
        file_hashes = {
            name: hashlib.sha256(payload).hexdigest()
            for name, payload in sorted(files.items())
        }
        output = io.BytesIO()
        with zipfile.ZipFile(output, mode="w", compression=zipfile.ZIP_STORED) as archive:
            for name, payload in sorted(files.items()):
                CourseContentArchiveService._validate_name(name)
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_STORED
                info.create_system = 3
                info.external_attr = (stat.S_IFREG | 0o644) << 16
                info.flag_bits = 0
                archive.writestr(info, payload)
        archive_bytes = output.getvalue()
        if len(archive_bytes) > MAX_ARCHIVE_BYTES:
            raise ContentInvalid("Course package exceeds the archive limit")
        return archive_bytes, file_hashes

    @staticmethod
    def _validate_name(name: str) -> None:
        parts = name.split("/")
        if (
            not name
            or name.startswith("/")
            or "\\" in name
            or ":" in name
            or any(part in {"", ".", ".."} for part in parts)
        ):
            raise ContentInvalid("Unsafe path in course content archive")

    @classmethod
    def verify_archive(
        cls,
        course_id: str,
        archive_bytes: bytes,
        expected_archive_sha256: str,
        expected_file_hashes: dict,
    ) -> dict[str, bytes]:
        if not digests_equal(hashlib.sha256(archive_bytes).hexdigest(), expected_archive_sha256):
            raise ContentInvalid("Course content archive digest mismatch")
        if not isinstance(expected_file_hashes, dict):
            raise ContentInvalid("Course content archive manifest is invalid")
        try:
            with zipfile.ZipFile(io.BytesIO(archive_bytes), mode="r") as archive:
                infos = archive.infolist()
                names = [info.filename for info in infos]
                if len(names) != len(set(names)) or len(names) != len(expected_file_hashes):
                    raise ContentInvalid("Course content archive file list mismatch")
                files = {}
                total_bytes = 0
                for info in infos:
                    cls._validate_name(info.filename)
                    mode = (info.external_attr >> 16) & 0xFFFF
                    if (
                        info.is_dir()
                        or stat.S_ISLNK(mode)
                        or stat.S_IFMT(mode) not in {0, stat.S_IFREG}
                        or info.compress_type != zipfile.ZIP_STORED
                        or info.file_size > MAX_ARCHIVE_BYTES
                    ):
                        raise ContentInvalid("Unsupported entry in course content archive")
                    payload = archive.read(info)
                    total_bytes += len(payload)
                    if total_bytes > MAX_ARCHIVE_BYTES:
                        raise ContentInvalid("Course content archive exceeds the size limit")
                    files[info.filename] = payload
        except (OSError, zipfile.BadZipFile, RuntimeError) as exc:
            raise ContentInvalid("Course content archive is unreadable") from exc
        actual_hashes = {
            name: hashlib.sha256(payload).hexdigest()
            for name, payload in sorted(files.items())
        }
        if actual_hashes != expected_file_hashes:
            raise ContentInvalid("Course content file digest mismatch")
        try:
            manifest = json.loads(files["course.json"].decode("utf-8"))
        except (KeyError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ContentInvalid("Archived course manifest is invalid") from exc
        if manifest.get("id") != course_id:
            raise ContentInvalid("Archived course manifest ID mismatch")
        return files

    def _package_stat_signature(self, course_id: str) -> tuple[tuple[str, int, int, int, int], ...]:
        return self.content.package_stat_signature(course_id)

    def _remember_ensure_cache(
        self,
        course_id: str,
        content_version: str,
        stat_sig: tuple[tuple[str, int, int, int, int], ...],
        archive_sha256: str,
    ) -> None:
        key = (course_id, content_version)
        with self._cache_lock:
            self._ensure_cache[key] = (stat_sig, archive_sha256)
            self._ensure_cache.move_to_end(key)
            while len(self._ensure_cache) > self._MAX_ENSURE_CACHE_ENTRIES:
                self._ensure_cache.popitem(last=False)

    def _evict_ensure_cache(self, course_id: str, content_version: str) -> None:
        with self._cache_lock:
            self._ensure_cache.pop((course_id, content_version), None)

    def read_archived_course(
        self, db: Session, course_id: str, content_version: str
    ) -> dict[str, bytes]:
        archive_sha256 = db.scalar(
            select(CourseContentArchive.archive_sha256).where(
                CourseContentArchive.course_id == course_id,
                CourseContentArchive.content_version == content_version,
            )
        )
        if archive_sha256 is None:
            raise HTTPException(404, "Course content archive not found")
        cache_key = (course_id, content_version, archive_sha256)
        with self._cache_lock:
            cached = self._read_cache.get(cache_key)
            if cached is not None:
                self._read_cache.move_to_end(cache_key)
                return dict(cached)
        archived = db.scalar(
            select(CourseContentArchive).where(
                CourseContentArchive.course_id == course_id,
                CourseContentArchive.content_version == content_version,
            )
        )
        if archived is None:
            raise HTTPException(404, "Course content archive not found")
        try:
            files = self.verify_archive(
                course_id,
                bytes(archived.archive_bytes),
                archived.archive_sha256,
                archived.files_sha256_json,
            )
        except ContentInvalid as exc:
            raise HTTPException(409, "The archived course content failed its integrity check") from exc
        verified_key = (course_id, content_version, archived.archive_sha256)
        entry_bytes = sum(len(payload) for payload in files.values())
        with self._cache_lock:
            if (
                self._MAX_READ_CACHE_ENTRIES > 0
                and entry_bytes <= self._MAX_READ_CACHE_BYTES
            ):
                if verified_key in self._read_cache:
                    self._read_cache.pop(verified_key, None)
                    self._read_cache_bytes -= self._read_cache_entry_bytes.pop(verified_key, 0)
                while self._read_cache and (
                    len(self._read_cache) >= self._MAX_READ_CACHE_ENTRIES
                    or self._read_cache_bytes + entry_bytes > self._MAX_READ_CACHE_BYTES
                ):
                    evicted_key, _ = self._read_cache.popitem(last=False)
                    self._read_cache_bytes -= self._read_cache_entry_bytes.pop(evicted_key, 0)
                self._read_cache[verified_key] = dict(files)
                self._read_cache_entry_bytes[verified_key] = entry_bytes
                self._read_cache_bytes += entry_bytes
                self._read_cache.move_to_end(verified_key)
        return dict(files)

    @staticmethod
    def list_versions(db: Session, course_id: str) -> list[str]:
        """List snapshot versions without returning archive bytes or file metadata."""
        return list(
            db.scalars(
                select(CourseContentArchive.content_version)
                .where(CourseContentArchive.course_id == course_id)
                .order_by(
                    CourseContentArchive.created_at.desc(),
                    CourseContentArchive.content_version.desc(),
                )
            ).all()
        )

    @contextmanager
    def archived_repository(
        self, db: Session, course_id: str, content_version: str
    ) -> Iterator[ContentRepository]:
        """Materialize one verified public snapshot for existing DTO readers."""
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", course_id):
            raise HTTPException(404, "Course content archive not found")
        files = self.read_archived_course(db, course_id, content_version)
        # Rendering consumes only a verified in-memory public package snapshot;
        # private answer-source configuration is intentionally not provided.
        yield ContentRepository(
            self.content.root,
            package_snapshot=(course_id, files),
            archived_version=content_version,
        )

    def ensure_archive(
        self, db: Session, course_id: str, content_version: str
    ) -> str:
        try:
            stat_sig_before = self._package_stat_signature(course_id)
        except (ContentInvalid, ContentMissing, OSError) as exc:
            self._evict_ensure_cache(course_id, content_version)
            raise HTTPException(409, "The course package cannot be archived") from exc

        cache_key = (course_id, content_version)
        with self._cache_lock:
            cached = self._ensure_cache.get(cache_key)
            if cached is not None and cached[0] == stat_sig_before:
                self._ensure_cache.move_to_end(cache_key)
            else:
                cached = None

        if cached is not None:
            existing_sha256 = db.scalar(
                select(CourseContentArchive.archive_sha256).where(
                    CourseContentArchive.course_id == course_id,
                    CourseContentArchive.content_version == content_version,
                )
            )
            if existing_sha256 is not None and digests_equal(existing_sha256, cached[1]):
                return cached[1]
            self._evict_ensure_cache(course_id, content_version)

        try:
            files = self.content.package_files(course_id)
            archive_bytes, file_hashes = self.build_archive(files)
            stat_sig_after = self._package_stat_signature(course_id)
        except (ContentInvalid, ContentMissing, OSError) as exc:
            self._evict_ensure_cache(course_id, content_version)
            raise HTTPException(409, "The course package cannot be archived") from exc
        archive_sha256 = hashlib.sha256(archive_bytes).hexdigest()
        existing = db.scalar(
            select(CourseContentArchive).where(
                CourseContentArchive.course_id == course_id,
                CourseContentArchive.content_version == content_version,
            )
        )
        if existing is not None:
            try:
                archived_files = self.verify_archive(
                    course_id,
                    bytes(existing.archive_bytes),
                    existing.archive_sha256,
                    existing.files_sha256_json,
                )
            except ContentInvalid as exc:
                self._evict_ensure_cache(course_id, content_version)
                raise HTTPException(
                    409, "The archived course content failed its integrity check"
                ) from exc
            if (
                not digests_equal(existing.archive_sha256, archive_sha256)
                or bytes(existing.archive_bytes) != archive_bytes
                or existing.files_sha256_json != file_hashes
                or archived_files != files
            ):
                self._evict_ensure_cache(course_id, content_version)
                raise HTTPException(
                    409, "Course content changed without a course-version update"
                )
            if stat_sig_before == stat_sig_after:
                self._remember_ensure_cache(
                    course_id, content_version, stat_sig_after, archive_sha256
                )
            return archive_sha256
        try:
            with db.begin_nested():
                db.add(
                    CourseContentArchive(
                        course_id=course_id,
                        content_version=content_version,
                        archive_sha256=archive_sha256,
                        archive_bytes=archive_bytes,
                        files_sha256_json=file_hashes,
                    )
                )
                db.flush()
        except IntegrityError:
            archived = db.scalar(
                select(CourseContentArchive).where(
                    CourseContentArchive.course_id == course_id,
                    CourseContentArchive.content_version == content_version,
                )
            )
            if archived is None:
                self._evict_ensure_cache(course_id, content_version)
                raise HTTPException(409, "The course content archive could not be verified")
            try:
                archived_files = self.verify_archive(
                    course_id,
                    bytes(archived.archive_bytes),
                    archived.archive_sha256,
                    archived.files_sha256_json,
                )
            except ContentInvalid as exc:
                self._evict_ensure_cache(course_id, content_version)
                raise HTTPException(
                    409, "The archived course content failed its integrity check"
                ) from exc
            if (
                not digests_equal(archived.archive_sha256, archive_sha256)
                or bytes(archived.archive_bytes) != archive_bytes
                or archived.files_sha256_json != file_hashes
                or archived_files != files
            ):
                self._evict_ensure_cache(course_id, content_version)
                raise HTTPException(
                    409, "Course content changed without a course-version update"
                )
        if stat_sig_before == stat_sig_after:
            self._remember_ensure_cache(
                course_id, content_version, stat_sig_after, archive_sha256
            )
        return archive_sha256
