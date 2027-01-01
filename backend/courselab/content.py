"""Read authoring packages on the server, publish only explicit learner DTOs.

The legacy practice specifications are intentionally open authoring resources.
They are not restricted production examinations. They still never ship as a
frontend static asset or through a learner content response.
"""

import copy
import hashlib
import json
import posixpath
import re
import threading
from collections import OrderedDict
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import TypeVar
from urllib.parse import quote, unquote, urlsplit

from pydantic import ValidationError

from .grading import numeric_unit_required
from .retrieval import card_digest
from .schemas import (
    CourseSummary,
    CourseWeek,
    LessonSummary,
    ModuleSummary,
    Objective,
    Prerequisites,
    PublicCaseStudy,
    PublicCourse,
    PublicCurriculum,
    PublicLesson,
    PublicQuestion,
    PublicRetrievalCard,
)


class ContentMissing(LookupError):
    pass


class ContentInvalid(ValueError):
    pass


_CacheValueT = TypeVar("_CacheValueT")


@dataclass(frozen=True)
class CachedRetrievalCard:
    id: str
    lesson_id: str
    lesson_title: str
    front: str
    back: str
    learning_objective_ids: tuple[str, ...]
    digest: str


@dataclass(frozen=True)
class CourseRetrievalDeck:
    version: str
    title: str
    cards: tuple[CachedRetrievalCard, ...]


@dataclass(frozen=True)
class CourseManifestMetadata:
    version: str
    title: str
    lessons: tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class CourseSummaryMetadata:
    version: str
    title: str
    lessons: tuple[tuple[str, str], ...]
    authored_lesson_ids: frozenset[str]
    card_digests: tuple[tuple[str, str], ...]
    published_question_ids: frozenset[str]
    authored_objective_ids: tuple[str, ...] = ()
    question_objective_specs: tuple[tuple[str, float, tuple[str, ...]], ...] = ()


class ContentRepository:
    _MAX_QUESTION_CACHE_ENTRIES = 256

    def __init__(
        self,
        root: Path,
        private_assessments_root: Path | None = None,
        *,
        package_snapshot: tuple[str, dict[str, bytes]] | None = None,
        archived_version: str | None = None,
    ):
        self.root = root.resolve()
        self.package_snapshot = package_snapshot
        self.archived_version = archived_version
        self.private_assessments_root = (
            private_assessments_root.resolve() if private_assessments_root else None
        )
        self._cache_lock = threading.RLock()
        self._question_cache: OrderedDict[tuple, list[dict]] = OrderedDict()
        self._manifest_cache: dict[str, tuple[tuple[int, int], dict]] = {}
        self._manifest_metadata_cache: dict[
            str,
            tuple[tuple[tuple[str, int, int], ...], CourseManifestMetadata],
        ] = {}
        self._retrieval_deck_cache: dict[
            str,
            tuple[tuple[tuple[str, int, int], ...], CourseRetrievalDeck],
        ] = {}
        self._summary_cache: dict[
            str,
            tuple[tuple[tuple[str, int, int], ...], CourseSummaryMetadata],
        ] = {}
        self._catalog_cache: tuple[tuple[tuple[str, int, int], ...], list[CourseSummary]] | None = None
        self._curriculum_cache: (
            tuple[tuple[tuple[tuple[str, int, int], ...], int, int], PublicCurriculum] | None
        ) = None
        self._sources_cache: tuple[tuple[int, int], list[dict]] | None = None
        if package_snapshot is not None and self.private_assessments_root is not None:
            raise ValueError("Archived public content cannot access private assessment sources")
        if self.private_assessments_root and (
            self.private_assessments_root == self.root
            or self.private_assessments_root.is_relative_to(self.root)
            or self.root.is_relative_to(self.private_assessments_root)
        ):
            raise ValueError("Private assessments and public course content must use separate roots")

    def _file(self, course_id: str, relative: str) -> Path:
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", course_id):
            raise ContentMissing("Course not found")
        directory = (self.root / "courses" / course_id).resolve()
        course_root = (self.root / "courses").resolve()
        if not directory.is_relative_to(course_root):
            raise ContentInvalid("Unsafe content directory")
        candidate = (directory / relative).resolve()
        if not candidate.is_relative_to(directory):
            raise ContentInvalid("Unsafe content reference")
        if not candidate.is_file():
            raise ContentMissing("Content not found")
        return candidate

    def _manifest_readonly(self, course_id: str) -> dict:
        """Return the cached course manifest without copying.

        Internal callers must treat the returned dict and its nested objects as read-only.
        """
        if self.package_snapshot is not None:
            try:
                item = json.loads(self._read(course_id, "course.json"))
            except json.JSONDecodeError as exc:
                raise ContentInvalid("Course manifest is invalid JSON") from exc
            if not isinstance(item, dict) or item.get("id") != course_id:
                raise ContentInvalid("Manifest ID mismatch")
            return item
        path = self._file(course_id, "course.json")
        stat = path.stat()
        sig = (stat.st_mtime_ns, stat.st_size)
        with self._cache_lock:
            cached = self._manifest_cache.get(course_id)
            if cached is not None and cached[0] == sig:
                return cached[1]
        try:
            item = json.loads(self._read(course_id, "course.json"))
        except json.JSONDecodeError as exc:
            raise ContentInvalid("Course manifest is invalid JSON") from exc
        if not isinstance(item, dict) or item.get("id") != course_id:
            raise ContentInvalid("Manifest ID mismatch")
        with self._cache_lock:
            self._manifest_cache[course_id] = (sig, item)
        return item

    def manifest(self, course_id: str) -> dict:
        item = self._manifest_readonly(course_id)
        if self.package_snapshot is not None:
            return item
        return copy.deepcopy(item)

    def package_stat_signature(self, course_id: str) -> tuple[tuple[str, int, int, int, int], ...]:
        """Compute a lightweight sorted (relative_path, size, mtime_ns, ctime_ns, ino) tuple."""
        directory = self._file(course_id, "course.json").parent
        entries: list[tuple[str, int, int, int, int]] = []
        total_bytes = 0
        has_manifest = False
        for path in sorted(directory.rglob("*")):
            if path.is_symlink():
                raise ContentInvalid("Course packages cannot contain symbolic links")
            if not path.is_file():
                continue
            resolved = path.resolve()
            if not resolved.is_relative_to(directory):
                raise ContentInvalid("Unsafe content package path")
            relative = path.relative_to(directory).as_posix()
            parts = relative.split("/")
            if (
                not relative
                or "\\" in relative
                or ":" in relative
                or any(part in {"", ".", ".."} for part in parts)
            ):
                raise ContentInvalid("Unsafe content package path")
            if "__pycache__" in parts or path.suffix == ".pyc":
                continue
            file_stat = path.stat()
            total_bytes += file_stat.st_size
            if len(entries) >= 10_000 or total_bytes > 64 * 1024 * 1024:
                raise ContentInvalid("Course package exceeds the archive limit")
            if relative == "course.json":
                has_manifest = True
            entries.append(
                (
                    relative,
                    file_stat.st_size,
                    file_stat.st_mtime_ns,
                    file_stat.st_ctime_ns,
                    file_stat.st_ino,
                )
            )
        if not has_manifest:
            raise ContentMissing("Course manifest not found")
        return tuple(entries)

    def package_files(self, course_id: str) -> dict[str, bytes]:
        """Read every regular file in one public package without following links."""
        directory = self._file(course_id, "course.json").parent
        files: dict[str, bytes] = {}
        total_bytes = 0
        for path in sorted(directory.rglob("*")):
            if path.is_symlink():
                raise ContentInvalid("Course packages cannot contain symbolic links")
            if not path.is_file():
                continue
            resolved = path.resolve()
            if not resolved.is_relative_to(directory):
                raise ContentInvalid("Unsafe content package path")
            relative = path.relative_to(directory).as_posix()
            parts = relative.split("/")
            if (
                not relative
                or "\\" in relative
                or ":" in relative
                or any(part in {"", ".", ".."} for part in parts)
            ):
                raise ContentInvalid("Unsafe content package path")
            if "__pycache__" in parts or path.suffix == ".pyc":
                # Interpreter caches are local build output, never course content.
                continue
            payload = path.read_bytes()
            total_bytes += len(payload)
            if len(files) >= 10_000 or total_bytes > 64 * 1024 * 1024:
                raise ContentInvalid("Course package exceeds the archive limit")
            files[relative] = payload
        if "course.json" not in files:
            raise ContentMissing("Course manifest not found")
        return files

    def _read(self, course_id: str, relative: str) -> str:
        if self.package_snapshot is not None:
            snapshot_course_id, files = self.package_snapshot
            if (
                course_id != snapshot_course_id
                or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", course_id)
                or not isinstance(relative, str)
                or not relative
                or relative.startswith("/")
                or "\\" in relative
                or ":" in relative
                or any(part in {"", ".", ".."} for part in relative.split("/"))
            ):
                raise ContentInvalid("Unsafe archived content reference")
            try:
                return files[relative].decode("utf-8")
            except KeyError as exc:
                raise ContentMissing("Archived content not found") from exc
            except UnicodeDecodeError as exc:
                raise ContentInvalid("Archived text content is not UTF-8") from exc
        return self._file(course_id, relative).read_text(encoding="utf-8")

    def assessment_source_file(self, course_id: str, relative: str) -> Path:
        """Resolve public package sources or keys from a separate private mount.

        A `private://` source maps below
        `<private-root>/courses/<course-id>/...`; it can never fall back to the
        public content directory. Missing private configuration or files fail
        closed when the assessment plan is created or checked.
        """
        if relative.startswith("private://"):
            if self.private_assessments_root is None:
                raise ContentMissing("Private assessment content is unavailable")
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", course_id):
                raise ContentMissing("Course not found")
            private_relative = relative.removeprefix("private://")
            parts = private_relative.split("/")
            if (
                not private_relative
                or private_relative.startswith("/")
                or "\\" in private_relative
                or ":" in private_relative
                or any(part in {"", ".", ".."} for part in parts)
            ):
                raise ContentInvalid("Unsafe private assessment reference")
            courses_root = (self.private_assessments_root / "courses").resolve()
            if not courses_root.is_relative_to(self.private_assessments_root):
                raise ContentInvalid("Unsafe private assessment reference")
            directory = (courses_root / course_id).resolve()
            if not directory.is_relative_to(courses_root):
                raise ContentInvalid("Unsafe private assessment reference")
            candidate = (directory / Path(*parts)).resolve()
            if not candidate.is_relative_to(directory):
                raise ContentInvalid("Unsafe private assessment reference")
            if not candidate.is_file():
                raise ContentMissing("Private assessment content not found")
            return candidate
        return self._file(course_id, relative)

    def _summary(self, manifest: dict) -> CourseSummary:
        return CourseSummary(
            **{name: manifest[name] for name in (
                "id", "title", "description", "domain", "level", "maturity", "version", "limitations"
            )},
            lesson_count=sum(len(module["lessons"]) for module in manifest["modules"]),
        )

    def _courses_signature(self) -> tuple[tuple[str, int, int], ...]:
        courses_dir = self.root / "courses"
        if not courses_dir.is_dir():
            return ()
        sig: list[tuple[str, int, int]] = []
        for path in sorted(courses_dir.glob("*/course.json")):
            if path.is_file():
                stat = path.stat()
                sig.append((path.parent.name, stat.st_mtime_ns, stat.st_size))
        return tuple(sig)

    def catalog(self) -> list[CourseSummary]:
        if self.package_snapshot is not None:
            items = []
            for path in sorted((self.root / "courses").glob("*/course.json")):
                if path.is_file():
                    items.append(self._summary(self._manifest_readonly(path.parent.name)))
            return items
        sig = self._courses_signature()
        with self._cache_lock:
            if self._catalog_cache is not None and self._catalog_cache[0] == sig:
                return [item.model_copy(deep=True) for item in self._catalog_cache[1]]
        items = [self._summary(self._manifest_readonly(course_id)) for course_id, _, _ in sig]
        with self._cache_lock:
            self._catalog_cache = (sig, [item.model_copy(deep=True) for item in items])
        return items

    def curriculum(self) -> PublicCurriculum:
        """Return a prerequisite/pathway map with explicit course maturity."""
        map_path = self.root / "curriculum-map.json"
        if not map_path.is_file():
            raise ContentInvalid("Curriculum map is unavailable")
        if self.package_snapshot is not None:
            source = json.loads(map_path.read_text(encoding="utf-8"))
            nodes = []
            for path in sorted((self.root / "courses").glob("*/course.json")):
                if not path.is_file():
                    continue
                manifest = self._manifest_readonly(path.parent.name)
                nodes.append({
                    "id": manifest["id"], "title": manifest["title"],
                    "domain": manifest["domain"], "level": manifest["level"],
                    "maturity": manifest["maturity"], "description": manifest["description"],
                    "prerequisites": manifest["prerequisites"], "package_id": manifest["id"],
                    "related_package_ids": [], "relation_note": None,
                })
            for item in source["catalog_only"]:
                nodes.append({
                    **item, "package_id": None,
                })
            return PublicCurriculum(
                schema_version=source["schema_version"], description=source["description"],
                nodes=nodes, pathways=source["pathways"], alignment_maps=source["alignment_maps"],
                degree_tracks=source.get("degree_tracks", []),
            )
        map_stat = map_path.stat()
        courses_sig = self._courses_signature()
        cache_key = (courses_sig, map_stat.st_mtime_ns, map_stat.st_size)
        with self._cache_lock:
            if self._curriculum_cache is not None and self._curriculum_cache[0] == cache_key:
                return self._curriculum_cache[1].model_copy(deep=True)
        source = json.loads(map_path.read_text(encoding="utf-8"))
        nodes = []
        for course_id, _, _ in courses_sig:
            manifest = self._manifest_readonly(course_id)
            nodes.append({
                "id": manifest["id"], "title": manifest["title"],
                "domain": manifest["domain"], "level": manifest["level"],
                "maturity": manifest["maturity"], "description": manifest["description"],
                "prerequisites": manifest["prerequisites"], "package_id": manifest["id"],
                "related_package_ids": [], "relation_note": None,
            })
        for item in source["catalog_only"]:
            nodes.append({
                **item, "package_id": None,
            })
        result = PublicCurriculum(
            schema_version=source["schema_version"], description=source["description"],
            nodes=nodes, pathways=source["pathways"], alignment_maps=source["alignment_maps"],
            degree_tracks=source.get("degree_tracks", []),
        )
        with self._cache_lock:
            self._curriculum_cache = (cache_key, result.model_copy(deep=True))
        return result

    def sources(self) -> list[dict]:
        registry = self.root / "sources" / "registry.json"
        if not registry.is_file():
            with self._cache_lock:
                self._sources_cache = None
            return []
        if self.package_snapshot is not None:
            data = json.loads(registry.read_text(encoding="utf-8"))
            entries = data if isinstance(data, list) else data.get("sources", [])
            return [{key: entry.get(key) for key in ("id", "title", "url", "institution", "license")}
                    for entry in entries]
        stat = registry.stat()
        sig = (stat.st_mtime_ns, stat.st_size)
        with self._cache_lock:
            if self._sources_cache is not None and self._sources_cache[0] == sig:
                return [dict(item) for item in self._sources_cache[1]]
        data = json.loads(registry.read_text(encoding="utf-8"))
        entries = data if isinstance(data, list) else data.get("sources", [])
        items = [{key: entry.get(key) for key in ("id", "title", "url", "institution", "license")}
                 for entry in entries]
        with self._cache_lock:
            self._sources_cache = (sig, [dict(item) for item in items])
        return items

    def course(self, course_id: str) -> PublicCourse:
        manifest = self._manifest_readonly(course_id)
        modules = [ModuleSummary(
            id=module["id"], title=module["title"], source_ids=module.get("source_ids", []),
            lessons=[LessonSummary(id=lesson["id"], title=lesson["title"],
                                   learning_objective_ids=lesson.get("objectives", []))
                     for lesson in module["lessons"]],
        ) for module in manifest["modules"]]
        lessons_by_id = {
            lesson["id"]: lesson
            for module in manifest["modules"]
            for lesson in module["lessons"]
        }
        assessments_by_id = {
            assessment["id"]: assessment
            for assessment in manifest.get("assessments", [])
        }
        duration = manifest.get("duration") or {}
        if not isinstance(duration, dict):
            raise ContentInvalid("Course duration must be an object")
        authored_weeks = duration.get("weeks", [])
        if not isinstance(authored_weeks, list):
            raise ContentInvalid("Course week schedule must be a list")
        weeks = []
        previous_week = 0
        for item in authored_weeks:
            if not isinstance(item, dict):
                raise ContentInvalid("Course week schedule entry is invalid")
            week_number = item.get("week")
            title = item.get("title")
            lesson_ids = item.get("lesson_ids", [])
            assessment_ids = item.get("assessment_ids", [])
            if (
                not isinstance(week_number, int)
                or isinstance(week_number, bool)
                or not 1 <= week_number <= 52
                or not isinstance(title, str)
                or not title.strip()
            ):
                raise ContentInvalid("Course week schedule entry is invalid")
            if week_number <= previous_week:
                raise ContentInvalid("Course week numbers must be strictly increasing")
            if not isinstance(lesson_ids, list) or not isinstance(assessment_ids, list):
                raise ContentInvalid("Course week content IDs must be lists")
            if any(not isinstance(lesson_id, str) for lesson_id in lesson_ids) or any(
                not isinstance(assessment_id, str) for assessment_id in assessment_ids
            ):
                raise ContentInvalid("Course week content IDs must be strings")
            if len(set(lesson_ids)) != len(lesson_ids) or len(set(assessment_ids)) != len(assessment_ids):
                raise ContentInvalid("Course week schedule cannot repeat a lesson or activity")
            if any(lesson_id not in lessons_by_id for lesson_id in lesson_ids) or any(
                assessment_id not in assessments_by_id for assessment_id in assessment_ids
            ):
                raise ContentInvalid("Course week schedule references unknown content")
            previous_week = week_number
            weeks.append(CourseWeek(
                week=week_number, title=title,
                lessons=[{"id": lesson_id, "title": lessons_by_id[lesson_id]["title"]}
                         for lesson_id in lesson_ids],
                assessments=[{
                    "id": assessment_id,
                    "title": assessments_by_id[assessment_id].get("title") or assessment_id,
                    "type": assessments_by_id[assessment_id]["type"],
                    "mode": assessments_by_id[assessment_id]["mode"],
                } for assessment_id in assessment_ids],
            ))
        return PublicCourse(
            **self._summary(manifest).model_dump(),
            prerequisites=Prerequisites.model_validate(manifest["prerequisites"]),
            outcomes=[Objective.model_validate(item) for item in manifest["outcomes"]],
            lesson_objectives=[Objective.model_validate(item) for item in manifest.get("lesson_objectives", [])],
            modules=modules, weeks=weeks, case_studies=self.case_studies(course_id),
            syllabus_markdown=self._linked_markdown(
                course_id, manifest["syllabus"], self._read(course_id, manifest["syllabus"])
            ),
            license=manifest["license"], review_status=manifest["review"]["status"],
        )

    def case_studies(self, course_id: str) -> list[PublicCaseStudy]:
        """Expose only authored, zero-point self-assessment prompts and checklists."""
        manifest = self._manifest_readonly(course_id)
        source_path = manifest.get("case_rubrics")
        if not source_path:
            return []
        try:
            source = json.loads(self._read(course_id, source_path))
            if source["course_id"] != course_id or not isinstance(source["cases"], list):
                raise ContentInvalid("Invalid case-studio package")
            cases = []
            for item in source["cases"]:
                if item["mode"] != "self-assessment" or any(
                    criterion["points"] != 0 for criterion in item["rubric"]
                ):
                    raise ContentInvalid("Case studio supports ungraded self-assessment only")
                visible = {
                    "id": item["id"], "prompt": item["prompt"], "mode": item["mode"],
                    "objective_ids": item.get("objective_ids", []),
                    "criteria": [{"id": criterion["id"], "criterion": criterion["criterion"]}
                                 for criterion in item["rubric"]],
                    "limitations": item.get("limitations", []),
                }
                digest = hashlib.sha256(json.dumps(
                    {"course_id": course_id, **visible}, sort_keys=True, separators=(",", ":"),
                    ensure_ascii=False,
                ).encode()).hexdigest()
                case = PublicCaseStudy.model_validate({**visible, "case_sha256": digest})
                if len({criterion.id for criterion in case.criteria}) != len(case.criteria):
                    raise ContentInvalid("Duplicate case criterion ID")
                cases.append(case)
            if len({case.id for case in cases}) != len(cases):
                raise ContentInvalid("Duplicate case ID")
            return cases
        except (KeyError, TypeError, ValueError, ValidationError) as exc:
            raise ContentInvalid("Invalid case-studio package") from exc

    def lesson_record(self, course_id: str, lesson_id: str) -> tuple[dict, dict]:
        for module in self.manifest(course_id)["modules"]:
            for lesson in module["lessons"]:
                if lesson["id"] == lesson_id:
                    return module, lesson
        raise ContentMissing("Lesson not found")

    def _linked_markdown(self, course_id: str, source_path: str, markdown: str) -> str:
        manifest = self._manifest_readonly(course_id)
        learner_resources = self._learner_resource_paths(course_id, manifest)
        reading_to_id = {
            posixpath.normpath(item["reading"]): item["id"]
            for module in manifest["modules"]
            for item in module["lessons"]
        }
        route_prefix = f"#/course/{quote(course_id, safe='')}"
        if self.archived_version:
            route_prefix += f"/version/{quote(self.archived_version, safe='')}"

        def cross_course_route(target_path: str) -> str | None:
            # A reading may link a lesson in another course package, such as
            # ../../linear-algebra/modules/02-x.md. That works on GitHub; in the app it becomes the other
            # course's current lesson route. Archived single-package snapshots cannot see other courses.
            parts = target_path.split("/")
            if self.package_snapshot is not None or len(parts) < 3 or parts[0] != ".." or ".." in parts[1:]:
                return None
            other_id, other_reading = parts[1], "/".join(parts[2:])
            if other_id == course_id:
                return None
            try:
                other = self._manifest_readonly(other_id)
            except (ContentMissing, ContentInvalid, OSError, ValueError):
                return None
            for module in other.get("modules", []):
                for item in module.get("lessons", []):
                    if posixpath.normpath(item.get("reading", "")) == other_reading:
                        return f"#/course/{quote(other_id, safe='')}/lesson/{quote(item['id'], safe='')}"
            return None

        def rewrite_link(match: re.Match[str]) -> str:
            label = match.group(1)
            raw_destination = match.group(2)
            destination_match = re.match(r"^(?:<([^>]*)>|([^\s]+))(.*)$", raw_destination)
            if destination_match is None:
                return match.group(0)
            destination = destination_match.group(1) or destination_match.group(2)
            suffix = destination_match.group(3)
            parsed = urlsplit(destination)
            path_extension = posixpath.splitext(parsed.path.lower())[1]
            if (
                parsed.scheme
                or parsed.netloc
                or parsed.path.startswith("/")
                or path_extension not in {".md", ".csv"}
                or parsed.query
                or parsed.fragment
            ):
                return match.group(0)
            target_path = posixpath.normpath(
                posixpath.join(posixpath.dirname(source_path), unquote(parsed.path))
            )
            target_id = reading_to_id.get(target_path)
            if target_id is not None:
                target = f"{route_prefix}/lesson/{quote(target_id, safe='')}"
                return f"[{label}]({target}{suffix})"
            other_course_lesson = cross_course_route(target_path)
            if other_course_lesson is not None:
                return f"[{label}]({other_course_lesson}{suffix})"
            if target_path not in learner_resources:
                return match.group(0)
            resource_prefix = f"/api/v1/courses/{quote(course_id, safe='')}"
            if self.archived_version:
                resource_prefix += (
                    f"/versions/{quote(self.archived_version, safe='')}"
                )
            target = f"{resource_prefix}/resources/{quote(target_path, safe='/')}"
            return f"[{label}]({target}{suffix})"

        def unlink_unserved(match: re.Match[str]) -> str:
            # A link to a repository file that the application does not serve (a JSON source map, a
            # compact reading that is no longer a lesson) works on GitHub but is dead in the app, so the
            # app shows its text instead. Destinations without a file extension are left alone, so code
            # such as handlers[name](event) is never rewritten.
            text, destination = match.group(1), match.group(2)
            parsed = urlsplit(destination)
            if (
                parsed.scheme
                or parsed.netloc
                or parsed.query
                or parsed.fragment
                or parsed.path.startswith("/")
                or not posixpath.splitext(parsed.path)[1]
            ):
                return match.group(0)
            target_path = posixpath.normpath(
                posixpath.join(posixpath.dirname(source_path), unquote(parsed.path))
            )
            if (
                target_path in reading_to_id
                or target_path in learner_resources
                or cross_course_route(target_path) is not None
            ):
                return match.group(0)
            return text

        markdown = re.sub(r"(?<![!\\])\[([^\[\]\n]*)\]\(([^()\s]+)\)", unlink_unserved, markdown)
        return re.sub(r"(?<![!\\])\[([^\[\]\n]+)\]\(([^()\n]+)\)", rewrite_link, markdown)

    def _learner_resource_paths(
        self, course_id: str, manifest: dict | None = None
    ) -> set[str]:
        manifest = manifest or self._manifest_readonly(course_id)
        references = manifest.get("learner_resources", [])
        if (
            not isinstance(references, list)
            or any(not isinstance(reference, str) for reference in references)
            or len(set(references)) != len(references)
        ):
            raise ContentInvalid("Learner resource references must be a unique list")
        resources: set[str] = set()
        for relative in references:
            if (
                not isinstance(relative, str)
                or not relative
                or relative.startswith("/")
                or "\\" in relative
                or ":" in relative
                or not relative.lower().endswith(".csv")
                or any(part in {"", ".", ".."} for part in relative.split("/"))
            ):
                raise ContentInvalid("Unsafe learner resource reference")
            if self.package_snapshot is not None:
                snapshot_course_id, files = self.package_snapshot
                if course_id != snapshot_course_id or relative not in files:
                    raise ContentMissing("Archived learner resource not found")
            else:
                self._file(course_id, relative)
            resources.add(relative)
        return resources

    def learner_resource(self, course_id: str, relative: str) -> bytes:
        """Return CSV files explicitly exposed as learner resources."""
        manifest = self._manifest_readonly(course_id)
        if (
            not relative.lower().endswith(".csv")
            or relative not in self._learner_resource_paths(course_id, manifest)
        ):
            raise ContentMissing("Learner resource not found")
        if self.package_snapshot is not None:
            snapshot_course_id, files = self.package_snapshot
            if course_id != snapshot_course_id:
                raise ContentMissing("Learner resource not found")
            try:
                return files[relative]
            except KeyError as exc:
                raise ContentMissing("Learner resource not found") from exc
        return self._file(course_id, relative).read_bytes()

    def _lesson_markdown(self, course_id: str, lesson: dict) -> str:
        source_path = lesson["reading"]
        return self._linked_markdown(
            course_id, source_path, self._read(course_id, source_path)
        )

    def questions(self, course_id: str) -> list[dict]:
        manifest = self._manifest_readonly(course_id)
        reference = manifest.get("practice_question_bank", "question-banks/practice.json")
        if not isinstance(reference, str) or not reference or "\\" in reference:
            raise ContentInvalid("Unsafe practice question-bank reference")
        if self.package_snapshot is not None:
            key = (course_id, reference, "snapshot", id(self.package_snapshot[1]))
        else:
            path = self._file(course_id, reference)
            stat = path.stat()
            key = (course_id, reference, stat.st_mtime_ns, stat.st_size)
        with self._cache_lock:
            cached = self._question_cache.get(key)
            if cached is not None:
                self._question_cache.move_to_end(key)
                return list(cached)
        try:
            package = json.loads(self._read(course_id, reference))
        except json.JSONDecodeError as exc:
            raise ContentInvalid("Question-bank package is invalid JSON") from exc
        if not isinstance(package, dict) or package.get("course_id") != course_id:
            raise ContentInvalid("Question-bank course mismatch")
        raw_questions = package.get("questions")
        if not isinstance(raw_questions, list):
            raise ContentInvalid("Question-bank package is invalid")
        # Fail closed: the unrestricted retry route only serves the explicitly
        # public seed practice bank. Restricted/untagged records are not gradeable
        # or readable through this repository interface.
        questions = [question for question in raw_questions
                     if isinstance(question, dict)
                     and question.get("visibility") == "public-practice-authoring"]
        with self._cache_lock:
            stale_keys = [
                existing_key
                for existing_key in self._question_cache
                if existing_key[:2] == (course_id, reference) and existing_key != key
            ]
            for stale_key in stale_keys:
                self._question_cache.pop(stale_key, None)
            self._question_cache[key] = questions
            self._question_cache.move_to_end(key)
            while len(self._question_cache) > self._MAX_QUESTION_CACHE_ENTRIES:
                self._question_cache.popitem(last=False)
        return list(questions)

    def question(self, course_id: str, question_id: str) -> dict:
        for item in self.questions(course_id):
            if item["id"] == question_id:
                return item
        raise ContentMissing("Question not found")

    def _cards_by_id(self, course_id: str, manifest: dict) -> dict[str, dict]:
        reference = manifest.get("retrieval_cards")
        if not reference:
            return {}
        if not isinstance(reference, str):
            raise ContentInvalid("Unsafe retrieval-card reference")
        try:
            raw_text = self._read(course_id, reference)
        except ContentMissing as exc:
            raise ContentInvalid("Retrieval-card package is missing") from exc
        try:
            package = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            raise ContentInvalid("Retrieval-card package is invalid JSON") from exc
        if not isinstance(package, dict) or package.get("course_id") != course_id:
            raise ContentInvalid("Retrieval-card course mismatch")
        raw_cards = package.get("cards")
        if not isinstance(raw_cards, list):
            raise ContentInvalid("Retrieval-card package is invalid")
        cards_by_id = {}
        for card in raw_cards:
            if not isinstance(card, dict) or "id" not in card:
                raise ContentInvalid("Retrieval-card entry is invalid")
            if card["id"] in cards_by_id:
                raise ContentInvalid("Retrieval-card IDs must be unique")
            cards_by_id[card["id"]] = card
        return cards_by_id

    @staticmethod
    def _assigned_card(cards_by_id: dict[str, dict], card_id: str, lesson_id: str) -> dict:
        card = cards_by_id.get(card_id)
        if card is None or card.get("lesson_id") != lesson_id:
            raise ContentInvalid("Lesson retrieval-card reference is invalid")
        return card

    def _course_retrieval_cards_from_manifest(
        self, course_id: str, manifest: dict
    ) -> list[dict]:
        cards_by_id = self._cards_by_id(course_id, manifest)
        published = []
        seen = set()
        for module in manifest["modules"]:
            for lesson in module["lessons"]:
                for card_id in lesson.get("card_ids", []):
                    card = self._assigned_card(cards_by_id, card_id, lesson["id"])
                    if card_id in seen:
                        raise ContentInvalid("A retrieval card is assigned to more than one lesson")
                    seen.add(card_id)
                    published.append({
                        "id": card["id"], "lesson_id": lesson["id"], "lesson_title": lesson["title"],
                        "front": card["front"], "back": card["back"],
                        "learning_objective_ids": card.get("objective_ids", []),
                    })
        return published

    def _build_cached_retrieval_cards(
        self, course_id: str, manifest: dict
    ) -> tuple[CachedRetrievalCard, ...]:
        raw_cards = self._course_retrieval_cards_from_manifest(course_id, manifest)
        return tuple(
            CachedRetrievalCard(
                id=card["id"],
                lesson_id=card["lesson_id"],
                lesson_title=card["lesson_title"],
                front=card["front"],
                back=card["back"],
                learning_objective_ids=tuple(card["learning_objective_ids"]),
                digest=card_digest(course_id, card),
            )
            for card in raw_cards
        )

    def _stat_signature_matches(
        self, course_id: str, manifest_entry: tuple[str, int, int], cached_sig: tuple[tuple[str, int, int], ...]
    ) -> bool:
        if not cached_sig or cached_sig[0] != manifest_entry:
            return False
        for rel_path, expected_mtime_ns, expected_size in cached_sig[1:]:
            try:
                dep_stat = self._file(course_id, rel_path).stat()
            except (ContentMissing, ContentInvalid, OSError):
                return False
            if (dep_stat.st_mtime_ns, dep_stat.st_size) != (expected_mtime_ns, expected_size):
                return False
        return True

    @staticmethod
    def _validated_manifest_identity(manifest: dict) -> tuple[str, str]:
        version = manifest["version"]
        if not isinstance(version, str) or not version:
            raise ContentInvalid("Course manifest version is invalid")
        title = manifest["title"]
        if not isinstance(title, str) or not title:
            raise ContentInvalid("Course manifest title is invalid")
        return version, title

    @staticmethod
    def _validated_manifest_lessons(manifest: dict) -> tuple[tuple[str, str], ...]:
        modules = manifest["modules"]
        if not isinstance(modules, list):
            raise ContentInvalid("Course manifest modules are invalid")
        lessons_list: list[tuple[str, str]] = []
        for module in modules:
            for lesson in module["lessons"]:
                lesson_id = lesson["id"]
                lesson_title = lesson["title"]
                if not isinstance(lesson_id, str) or not isinstance(lesson_title, str):
                    raise ContentInvalid("Course lesson metadata is invalid")
                lessons_list.append((lesson_id, lesson_title))
        return tuple(lessons_list)

    def _build_manifest_metadata(self, manifest: dict) -> CourseManifestMetadata:
        try:
            version, title = self._validated_manifest_identity(manifest)
            lessons = self._validated_manifest_lessons(manifest)
        except (KeyError, TypeError) as exc:
            raise ContentInvalid("Course manifest metadata is invalid") from exc
        return CourseManifestMetadata(version=version, title=title, lessons=lessons)

    def course_manifest_metadata(self, course_id: str) -> CourseManifestMetadata:
        """Return immutable version, title, and lesson titles backed strictly by ``course.json``.

        Uses a stat-keyed cache over ``course.json`` via ``_manifest_readonly`` without reading
        ``retrieval-cards.json``, ``practice.json``, or touching ``_question_cache``. Bypasses
        the cache in ``package_snapshot`` mode.
        """
        if self.package_snapshot is not None:
            return self._build_manifest_metadata(self._manifest_readonly(course_id))

        manifest_entry, cached_metadata = self._lookup_stat_cache(
            course_id, self._manifest_metadata_cache
        )
        if cached_metadata is not None:
            return cached_metadata

        manifest = self._manifest_readonly(course_id)
        metadata = self._build_manifest_metadata(manifest)
        with self._cache_lock:
            self._manifest_metadata_cache[course_id] = ((manifest_entry,), metadata)
        return metadata

    def _lookup_stat_cache(
        self,
        course_id: str,
        cache: dict[str, tuple[tuple[tuple[str, int, int], ...], _CacheValueT]],
    ) -> tuple[tuple[str, int, int], _CacheValueT | None]:
        manifest_stat = self._file(course_id, "course.json").stat()
        manifest_entry = ("course.json", manifest_stat.st_mtime_ns, manifest_stat.st_size)
        with self._cache_lock:
            cached = cache.get(course_id)
        if cached is not None and self._stat_signature_matches(course_id, manifest_entry, cached[0]):
            return manifest_entry, cached[1]
        return manifest_entry, None

    def _stat_manifest_dependency(
        self,
        course_id: str,
        manifest: dict,
        key: str,
        missing_message: str,
        *,
        default: str | None = None,
        unsafe_message: str | None = None,
    ) -> tuple[str, int, int] | None:
        ref = manifest.get(key) if default is None else manifest.get(key, default)
        if default is None and not ref:
            return None
        if not isinstance(ref, str) or not ref or "\\" in ref:
            raise ContentInvalid(unsafe_message or f"Unsafe {key} reference")
        try:
            dep_stat = self._file(course_id, ref).stat()
        except ContentMissing as exc:
            raise ContentInvalid(missing_message) from exc
        return (ref, dep_stat.st_mtime_ns, dep_stat.st_size)

    def _build_course_retrieval_deck(
        self, course_id: str, manifest: dict
    ) -> CourseRetrievalDeck:
        try:
            version, title = self._validated_manifest_identity(manifest)
            cards = self._build_cached_retrieval_cards(course_id, manifest)
        except (KeyError, TypeError) as exc:
            raise ContentInvalid("Course retrieval deck metadata is invalid") from exc
        return CourseRetrievalDeck(version=version, title=title, cards=cards)

    def course_retrieval_deck(self, course_id: str) -> CourseRetrievalDeck:
        """Return an immutable deck (version, title, cached cards) keyed only on manifest + cards.

        Backed by a stat-keyed cache over ``course.json`` and ``retrieval_cards`` without ever
        reading ``practice.json`` or touching ``_question_cache``. Bypasses the cache in
        ``package_snapshot`` mode.
        """
        if self.package_snapshot is not None:
            return self._build_course_retrieval_deck(course_id, self._manifest_readonly(course_id))

        manifest_entry, cached_deck = self._lookup_stat_cache(course_id, self._retrieval_deck_cache)
        if cached_deck is not None:
            return cached_deck

        manifest = self._manifest_readonly(course_id)
        sig_entries: list[tuple[str, int, int]] = [manifest_entry]
        cards_entry = self._stat_manifest_dependency(
            course_id,
            manifest,
            "retrieval_cards",
            "Retrieval-card package is missing",
            unsafe_message="Unsafe retrieval-card reference",
        )
        if cards_entry is not None:
            sig_entries.append(cards_entry)

        deck = self._build_course_retrieval_deck(course_id, manifest)
        with self._cache_lock:
            self._retrieval_deck_cache[course_id] = (tuple(sig_entries), deck)
        return deck

    def course_retrieval_cards_cached(self, course_id: str) -> tuple[CachedRetrievalCard, ...]:
        """Return an immutable tuple of lesson-assigned retrieval cards with precomputed digests.

        Backed by the ``course_retrieval_deck`` stat-keyed cache over ``course.json`` and
        ``retrieval_cards`` so cache hits perform zero JSON parses, zero copies, and zero
        SHA-256 recomputations. Bypasses the cache in ``package_snapshot`` mode.
        """
        return self.course_retrieval_deck(course_id).cards

    def _build_summary_metadata(
        self, course_id: str, manifest: dict
    ) -> CourseSummaryMetadata:
        try:
            version, title = self._validated_manifest_identity(manifest)
            lessons = self._validated_manifest_lessons(manifest)
            authored_lesson_ids = frozenset(lesson_id for lesson_id, _ in lessons)
            cards = (
                self._build_cached_retrieval_cards(course_id, manifest)
                if self.package_snapshot is not None
                else self.course_retrieval_cards_cached(course_id)
            )
            card_digests = tuple((card.id, card.digest) for card in cards)
            try:
                published_questions = self.questions(course_id)
            except ContentMissing as exc:
                raise ContentInvalid("Practice question-bank package is missing") from exc
            published_question_ids = frozenset(
                question["id"]
                for question in published_questions
                if isinstance(question.get("id"), str)
            )
            raw_objectives = manifest.get("lesson_objectives", [])
            if not isinstance(raw_objectives, list):
                raise ContentInvalid("Course manifest lesson_objectives are invalid")
            authored_objective_ids_list: list[str] = []
            for item in raw_objectives:
                if not isinstance(item, dict) or not isinstance(item.get("id"), str):
                    raise ContentInvalid("Course lesson objective metadata is invalid")
                authored_objective_ids_list.append(item["id"])
            authored_objective_ids = tuple(authored_objective_ids_list)
            question_objective_specs = tuple(
                (
                    question["id"],
                    float(question.get("points", 1)),
                    tuple(
                        obj_id
                        for obj_id in question.get("objective_ids", [])
                        if isinstance(obj_id, str)
                    ),
                )
                for question in published_questions
                if isinstance(question.get("id"), str)
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise ContentInvalid("Course summary metadata is invalid") from exc
        return CourseSummaryMetadata(
            version=version,
            title=title,
            lessons=lessons,
            authored_lesson_ids=authored_lesson_ids,
            card_digests=card_digests,
            published_question_ids=published_question_ids,
            authored_objective_ids=authored_objective_ids,
            question_objective_specs=question_objective_specs,
        )

    def course_summary_metadata(self, course_id: str) -> CourseSummaryMetadata:
        """Return immutable version, title, lessons, card digests, and published question IDs.

        Backed by a stat-keyed cache over ``course.json``, ``retrieval_cards``, and the
        practice question bank so cache hits perform zero JSON parses, zero
        ``copy.deepcopy`` calls, and zero SHA-256 recomputations.
        """
        if self.package_snapshot is not None:
            return self._build_summary_metadata(course_id, self._manifest_readonly(course_id))

        manifest_entry, cached_metadata = self._lookup_stat_cache(course_id, self._summary_cache)
        if cached_metadata is not None:
            return cached_metadata

        manifest = self._manifest_readonly(course_id)
        sig_entries: list[tuple[str, int, int]] = [manifest_entry]
        cards_entry = self._stat_manifest_dependency(
            course_id,
            manifest,
            "retrieval_cards",
            "Retrieval-card package is missing",
            unsafe_message="Unsafe retrieval-card reference",
        )
        if cards_entry is not None:
            sig_entries.append(cards_entry)

        practice_entry = self._stat_manifest_dependency(
            course_id,
            manifest,
            "practice_question_bank",
            "Practice question-bank package is missing",
            default="question-banks/practice.json",
            unsafe_message="Unsafe practice question-bank reference",
        )
        if practice_entry is not None:
            sig_entries.append(practice_entry)

        metadata = self._build_summary_metadata(course_id, manifest)
        with self._cache_lock:
            self._summary_cache[course_id] = (tuple(sig_entries), metadata)
        return metadata

    def retrieval_cards(self, course_id: str, lesson_id: str) -> list[PublicRetrievalCard]:
        """Publish only the learner-facing fields for cards assigned to this lesson."""
        self.lesson_record(course_id, lesson_id)
        return [
            PublicRetrievalCard(
                id=card.id,
                front=card.front,
                back=card.back,
                learning_objective_ids=list(card.learning_objective_ids),
            )
            for card in self.course_retrieval_cards_cached(course_id)
            if card.lesson_id == lesson_id
        ]

    def public_question(
        self, question: dict, variant_id: str | None = None, variant_token: str | None = None
    ) -> PublicQuestion:
        """Build a whitelisted learner DTO; never return the authored grader spec."""
        spec = question.get("solution_spec") or {}
        raw_field_specs = spec.get("field_specs")
        spec_by_id = (
            {
                item["id"]: item
                for item in raw_field_specs
                if isinstance(item, dict) and isinstance(item.get("id"), str)
            }
            if isinstance(raw_field_specs, list)
            else {}
        )

        def field_precision(field: dict) -> int | None:
            if field["type"] != "numeric":
                return None
            if field.get("significant_figures") is not None:
                return field.get("significant_figures")
            field_spec = spec_by_id.get(field["id"], {})
            return field_spec.get("significant_figures")

        def field_unit_required(field: dict) -> bool | None:
            field_unit = field.get("unit")
            if field["type"] != "numeric" or not isinstance(field_unit, str) or not field_unit.strip():
                return None
            field_spec = spec_by_id.get(field["id"], {})
            return numeric_unit_required(field_spec)

        unit = spec.get("unit")
        unit_required = (
            numeric_unit_required(spec)
            if question["type"] == "numeric" and isinstance(unit, str) and bool(unit.strip())
            else None
        )

        return PublicQuestion(
            id=question["id"], type=question["type"], prompt=question["prompt"],
            options=question.get("options", []), unit=unit, unit_required=unit_required,
            significant_figures=spec.get("significant_figures"),
            points=question.get("points", 1), learning_objective_ids=question.get("objective_ids", []),
            selection="multiple" if question["type"] == "multiple_select" else "single",
            partial_credit_policy=(spec.get("partial_credit")
                                   if question["type"] == "multiple_select" else None),
            response_fields=[
                {
                    "id": field["id"], "type": field["type"], "prompt": field["prompt"],
                    "options": field.get("options", []), "unit": field.get("unit"),
                    "unit_required": field_unit_required(field),
                    "points": field["points"], "significant_figures": field_precision(field),
                }
                for field in question.get("response_fields", [])
            ],
            graph_spec=(
                {
                    "x_axis": {
                        "label": question["graph_spec"]["x_axis"]["label"],
                        "minimum": question["graph_spec"]["x_axis"]["minimum"],
                        "maximum": question["graph_spec"]["x_axis"]["maximum"],
                    },
                    "y_axis": {
                        "label": question["graph_spec"]["y_axis"]["label"],
                        "minimum": question["graph_spec"]["y_axis"]["minimum"],
                        "maximum": question["graph_spec"]["y_axis"]["maximum"],
                    },
                    "points": [
                        {"id": point["id"], "label": point["label"]}
                        for point in question["graph_spec"]["points"]
                    ],
                    "observations": [
                        {
                            "id": observation["id"],
                            "x": observation["x"],
                            "values": observation["values"],
                        }
                        for observation in question["graph_spec"]["observations"]
                    ],
                }
                if question["type"] == "graph" else None
            ),
            accepted_media_types=(
                question.get("solution_spec", {}).get("accepted_media_types", [])
                if question["type"] == "file_upload" else []
            ),
            max_upload_bytes=(
                question.get("solution_spec", {}).get("max_bytes")
                if question["type"] == "file_upload" else None
            ),
            symbolic_variables=(
                [str(v) for v in (question.get("solution_spec") or {}).get("variables", [])]
                if question["type"] == "symbolic" else []
            ),
            variant_id=variant_id, variant_token=variant_token,
        )

    def lesson(
        self, course_id: str, lesson_id: str,
        public_question_factory: Callable[[dict], PublicQuestion] | None = None,
    ) -> PublicLesson:
        module, lesson = self.lesson_record(course_id, lesson_id)
        available = {question["id"]: question for question in self.questions(course_id)}
        questions = [available[question_id] for question_id in lesson.get("question_ids", [])
                     if question_id in available]
        return PublicLesson(
            id=lesson["id"], title=lesson["title"], markdown=self._lesson_markdown(course_id, lesson),
            learning_objective_ids=lesson.get("objectives", []), worked_example=lesson.get("worked_example"),
            source_ids=module.get("source_ids", []),
            retrieval_cards=self.retrieval_cards(course_id, lesson["id"]),
            questions=[public_question_factory(question) if public_question_factory else
                       self.public_question(question, "base" if question.get("randomization") else None)
                       for question in questions],
        )
