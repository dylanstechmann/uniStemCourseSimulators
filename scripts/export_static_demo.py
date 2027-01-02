#!/usr/bin/env python3
"""Export uniStemCourseSimulators content/ into compact, lazy-loaded static JSON chunks.

Pure Python standard library only. Produces deterministic output under
``frontend/public/demo-data/`` (gitignored; generated fresh in CI for GitHub Pages)
so initial load fetches only a compact catalog (~200-400 KB) while individual
courses, bench protocols, and CSV resources load on demand.

Usage:
    python3 scripts/export_static_demo.py
    python3 scripts/export_static_demo.py --check
    python3 scripts/export_static_demo.py --content-root content --output frontend/public/demo-data
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import posixpath
import re
import sys
import types
from pathlib import Path
from typing import Any
from urllib.parse import quote, unquote, urlsplit

SCHEMA_VERSION = "static-demo-v1"
DEMO_RESOURCE_PREFIX = "__DEMO_RESOURCE__/"
DEDICATED_BENCH_ENGINES = frozenset(
    {
        "micropipette-gravimetric-verification",
        "aseptic-medium-change-with-hidden-contamination",
        "hemocytometer-cell-count-viability",
    }
)
# Must stay aligned with tools/check_security.py inspect_bundle markers.
FORBIDDEN_BUNDLE_MARKERS = (
    "solution_spec",
    "PRIVATE_TEST_SENTINEL",
    "question-banks/practice.json",
    "lattice-academy:v1",
)
COURSE_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _compact_json_bytes(payload: Any) -> bytes:
    return (
        json.dumps(
            payload,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
        )
        + "\n"
    ).encode("utf-8")


def _pretty_json_bytes(payload: Any) -> bytes:
    return (
        json.dumps(
            payload,
            sort_keys=True,
            indent=2,
            ensure_ascii=False,
        )
        + "\n"
    ).encode("utf-8")


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _safe_course_file(course_dir: Path, relative: str) -> Path:
    if (
        not isinstance(relative, str)
        or not relative
        or relative.startswith("/")
        or "\\" in relative
        or ":" in relative
        or any(part in {"", ".", ".."} for part in relative.split("/"))
    ):
        raise ValueError(f"Unsafe relative content path: {relative!r}")
    resolved_dir = course_dir.resolve()
    candidate = (resolved_dir / relative).resolve()
    if not candidate.is_relative_to(resolved_dir):
        raise ValueError(f"Escaping relative content path: {relative!r}")
    if not candidate.is_file():
        raise FileNotFoundError(f"Missing content file: {candidate}")
    return candidate


def _card_digest(course_id: str, card: dict[str, Any]) -> str:
    """Match backend/courselab/retrieval.py card_digest() byte-for-byte."""
    canonical = json.dumps(
        {
            "course_id": course_id,
            "card_id": card["id"],
            "lesson_id": card.get("lesson_id"),
            "front": card["front"],
            "back": card["back"],
        },
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _load_manifests(content_root: Path) -> dict[str, dict[str, Any]]:
    courses_dir = content_root / "courses"
    if not courses_dir.is_dir():
        raise FileNotFoundError(f"Courses directory not found: {courses_dir}")
    manifests: dict[str, dict[str, Any]] = {}
    for path in sorted(courses_dir.glob("*/course.json")):
        if not path.is_file():
            continue
        course_id = path.parent.name
        if not COURSE_ID_RE.match(course_id):
            continue
        manifest = json.loads(path.read_text(encoding="utf-8"))
        if manifest.get("id") != course_id:
            raise ValueError(f"{path}: manifest id mismatch ({manifest.get('id')!r} != {course_id!r})")
        manifests[course_id] = manifest
    return manifests


def _course_summary(manifest: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": manifest["id"],
        "title": manifest["title"],
        "description": manifest["description"],
        "domain": manifest["domain"],
        "level": manifest["level"],
        "maturity": manifest["maturity"],
        "version": manifest["version"],
        "lesson_count": sum(len(module["lessons"]) for module in manifest["modules"]),
        "limitations": list(manifest.get("limitations", [])),
    }


def _learner_resource_paths(course_dir: Path, manifest: dict[str, Any]) -> list[str]:
    refs = manifest.get("learner_resources", [])
    if not isinstance(refs, list):
        return []
    out: list[str] = []
    seen: set[str] = set()
    for ref in refs:
        if not isinstance(ref, str) or not ref.lower().endswith(".csv") or ref in seen:
            continue
        _safe_course_file(course_dir, ref)
        seen.add(ref)
        out.append(ref)
    return sorted(out)


def _rewrite_markdown(
    course_id: str,
    source_path: str,
    markdown: str,
    manifests: dict[str, dict[str, Any]],
    learner_resources: set[str],
) -> str:
    manifest = manifests[course_id]
    reading_to_id = {
        posixpath.normpath(item["reading"]): item["id"]
        for module in manifest["modules"]
        for item in module["lessons"]
    }
    route_prefix = f"#/course/{quote(course_id, safe='')}"

    def cross_course_route(target_path: str) -> str | None:
        parts = target_path.split("/")
        if len(parts) < 3 or parts[0] != ".." or ".." in parts[1:]:
            return None
        other_id, other_reading = parts[1], "/".join(parts[2:])
        if other_id == course_id or other_id not in manifests:
            return None
        other = manifests[other_id]
        for module in other.get("modules", []):
            for item in module.get("lessons", []):
                if posixpath.normpath(item.get("reading", "")) == other_reading:
                    return f"#/course/{quote(other_id, safe='')}/lesson/{quote(item['id'], safe='')}"
        return None

    def rewrite_link(match: re.Match[str]) -> str:
        raw_destination = match.group(1)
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
            return f"]({route_prefix}/lesson/{quote(target_id, safe='')}{suffix})"
        other_course_lesson = cross_course_route(target_path)
        if other_course_lesson is not None:
            return f"]({other_course_lesson}{suffix})"
        if target_path not in learner_resources:
            return match.group(0)
        resource_url = (
            f"{DEMO_RESOURCE_PREFIX}{quote(course_id, safe='')}/{quote(target_path, safe='/')}"
        )
        return f"]({resource_url}{suffix})"

    def unlink_unserved(match: re.Match[str]) -> str:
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
    return re.sub(r"(?<!!)\]\(([^)]+)\)", rewrite_link, markdown)


def _public_question(question: dict[str, Any]) -> dict[str, Any]:
    """Match backend/courselab/content.py ContentRepository.public_question()."""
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

    def field_precision(field: dict[str, Any]) -> int | None:
        if field["type"] != "numeric":
            return None
        if field.get("significant_figures") is not None:
            return field.get("significant_figures")
        return spec_by_id.get(field["id"], {}).get("significant_figures")

    unit = spec.get("unit")
    unit_required = (
        bool(spec.get("unit_required", False))
        if question["type"] == "numeric" and isinstance(unit, str) and bool(unit.strip())
        else None
    )

    qtype = question["type"]
    graph_spec = None
    if qtype == "graph":
        raw_graph = question["graph_spec"]
        graph_spec = {
            "x_axis": {
                "label": raw_graph["x_axis"]["label"],
                "minimum": raw_graph["x_axis"]["minimum"],
                "maximum": raw_graph["x_axis"]["maximum"],
            },
            "y_axis": {
                "label": raw_graph["y_axis"]["label"],
                "minimum": raw_graph["y_axis"]["minimum"],
                "maximum": raw_graph["y_axis"]["maximum"],
            },
            "points": [
                {"id": point["id"], "label": point["label"]}
                for point in raw_graph["points"]
            ],
            "observations": [
                {"id": obs["id"], "x": obs["x"], "values": obs["values"]}
                for obs in raw_graph["observations"]
            ],
        }

    return {
        "id": question["id"],
        "type": qtype,
        "prompt": question["prompt"],
        "options": list(question.get("options", [])),
        "unit": unit,
        "unit_required": unit_required,
        "significant_figures": spec.get("significant_figures"),
        "points": question.get("points", 1),
        "learning_objective_ids": list(question.get("objective_ids", [])),
        "selection": "multiple" if qtype == "multiple_select" else "single",
        "partial_credit_policy": (
            spec.get("partial_credit") if qtype == "multiple_select" else None
        ),
        "response_fields": [
            {
                "id": field["id"],
                "type": field["type"],
                "prompt": field["prompt"],
                "options": list(field.get("options", [])),
                "unit": field.get("unit"),
                "points": field["points"],
                "significant_figures": field_precision(field),
            }
            for field in question.get("response_fields", [])
        ],
        "graph_spec": graph_spec,
        "accepted_media_types": (
            list(spec.get("accepted_media_types", [])) if qtype == "file_upload" else []
        ),
        "max_upload_bytes": spec.get("max_bytes") if qtype == "file_upload" else None,
        "symbolic_variables": (
            [str(v) for v in spec.get("variables", [])] if qtype == "symbolic" else []
        ),
        "variant_id": "base" if question.get("randomization") else None,
        "variant_token": None,
        "assessment_role": "formative",
    }


def _static_grading_key(question: dict[str, Any]) -> dict[str, Any]:
    """Extract formative check metadata using safe keys (no forbidden bundle markers)."""
    raw_spec = question.get("solution_spec") or {}
    raw_feedback = question.get("feedback") or {}
    feedback: dict[str, Any] = {
        "hint": raw_feedback.get("hint"),
        "misconception": raw_feedback.get("misconception"),
        "lesson_ids": list(raw_feedback.get("lesson_ids", [])),
    }
    entry: dict[str, Any] = {
        "id": question["id"],
        "type": question["type"],
        "points": float(question.get("points", 1)),
        "objective_ids": list(question.get("objective_ids", [])),
        "options": list(question.get("options", [])),
        "check": raw_spec,
        "feedback": feedback,
    }
    if question.get("response_fields"):
        entry["response_fields"] = [
            {
                "id": field["id"],
                "type": field["type"],
                "prompt": field["prompt"],
                "options": list(field.get("options", [])),
                "unit": field.get("unit"),
                "points": field["points"],
            }
            for field in question["response_fields"]
        ]
    if question.get("graph_spec"):
        raw_graph = question["graph_spec"]
        entry["graph_spec"] = {
            "x_axis": raw_graph["x_axis"],
            "y_axis": raw_graph["y_axis"],
            "points": [
                {"id": point["id"], "label": point["label"]}
                for point in raw_graph["points"]
            ],
        }
    return entry


def _case_studies(course_dir: Path, course_id: str, manifest: dict[str, Any]) -> list[dict[str, Any]]:
    source_path = manifest.get("case_rubrics")
    if not source_path:
        return []
    raw = json.loads(_safe_course_file(course_dir, source_path).read_text(encoding="utf-8"))
    if raw.get("course_id") != course_id or not isinstance(raw.get("cases"), list):
        raise ValueError(f"{course_id}: invalid case studio package")
    cases: list[dict[str, Any]] = []
    for item in raw["cases"]:
        visible = {
            "id": item["id"],
            "prompt": item["prompt"],
            "mode": item["mode"],
            "objective_ids": list(item.get("objective_ids", [])),
            "criteria": [
                {"id": criterion["id"], "criterion": criterion["criterion"]}
                for criterion in item["rubric"]
            ],
            "limitations": list(item.get("limitations", [])),
        }
        digest = hashlib.sha256(
            json.dumps(
                {"course_id": course_id, **visible},
                sort_keys=True,
                separators=(",", ":"),
                ensure_ascii=False,
            ).encode("utf-8")
        ).hexdigest()
        cases.append({**visible, "case_sha256": digest})
    return cases


def _load_pure_stdlib_bench_models(bench_models_dir: Path | None) -> tuple[Any | None, dict[str, type]]:
    """Dynamically load pure-stdlib bench ProtocolModel classes without importing pydantic."""
    if bench_models_dir is None or not (bench_models_dir / "engine.py").is_file():
        return None, {}

    pkg_name = "_unistem_static_bench_pkg"
    pkg = types.ModuleType(pkg_name)
    pkg.__path__ = [str(bench_models_dir.resolve())]
    sys.modules[pkg_name] = pkg

    engine_spec = importlib.util.spec_from_file_location(
        f"{pkg_name}.engine", bench_models_dir / "engine.py"
    )
    if engine_spec is None or engine_spec.loader is None:
        return None, {}
    engine_mod = importlib.util.module_from_spec(engine_spec)
    sys.modules[f"{pkg_name}.engine"] = engine_mod
    engine_spec.loader.exec_module(engine_mod)

    protocol_model_cls = engine_mod.ProtocolModel
    models: dict[str, type] = {}
    for py_path in sorted(bench_models_dir.glob("*.py")):
        if py_path.name in {"__init__.py", "engine.py"}:
            continue
        mod_name = f"{pkg_name}.{py_path.stem}"
        spec = importlib.util.spec_from_file_location(mod_name, py_path)
        if spec is None or spec.loader is None:
            continue
        mod = importlib.util.module_from_spec(spec)
        sys.modules[mod_name] = mod
        try:
            spec.loader.exec_module(mod)
        except Exception:
            continue
        for obj in vars(mod).values():
            if (
                isinstance(obj, type)
                and issubclass(obj, protocol_model_cls)
                and obj is not protocol_model_cls
                and isinstance(getattr(obj, "protocol_id", None), str)
            ):
                models[obj.protocol_id] = obj
    return engine_mod, models


def _fallback_initial_panels(raw_protocol: dict[str, Any]) -> list[dict[str, Any]]:
    rows = [
        [
            param.get("label") or param["name"],
            f"{param['value']} {param['unit']}".strip()
            if param.get("unit")
            else str(param["value"]),
        ]
        for param in raw_protocol.get("parameters", [])[:8]
    ]
    return [
        {
            "title": "Protocol reference parameters",
            "rows": rows or [["Status", "Ready to start run"]],
        }
    ]


def _check_no_forbidden_markers(rel_path: str, payload: bytes) -> None:
    text = payload.decode("utf-8", errors="ignore")
    for marker in FORBIDDEN_BUNDLE_MARKERS:
        if marker in text:
            raise ValueError(
                f"Exported artifact {rel_path!r} contains forbidden security-boundary marker {marker!r}"
            )


def build_export_artifacts(
    content_root: Path,
    bench_models_dir: Path | None = None,
) -> dict[str, bytes]:
    """Build all deterministic static demo artifacts in memory as {rel_path: bytes}."""
    content_root = content_root.resolve()
    manifests = _load_manifests(content_root)
    files: dict[str, bytes] = {}

    # 1. Curriculum map
    curriculum_path = content_root / "curriculum-map.json"
    if not curriculum_path.is_file():
        raise FileNotFoundError(f"Curriculum map not found: {curriculum_path}")
    raw_curriculum = json.loads(curriculum_path.read_text(encoding="utf-8"))
    nodes: list[dict[str, Any]] = []
    courses_summary: list[dict[str, Any]] = []
    for course_id, manifest in manifests.items():
        courses_summary.append(_course_summary(manifest))
        nodes.append(
            {
                "id": manifest["id"],
                "title": manifest["title"],
                "domain": manifest["domain"],
                "level": manifest["level"],
                "maturity": manifest["maturity"],
                "description": manifest["description"],
                "prerequisites": manifest["prerequisites"],
                "package_id": manifest["id"],
                "related_package_ids": [],
                "relation_note": None,
            }
        )
    for item in raw_curriculum.get("catalog_only", []):
        nodes.append({**item, "package_id": None})

    curriculum = {
        "schema_version": raw_curriculum["schema_version"],
        "description": raw_curriculum["description"],
        "nodes": nodes,
        "pathways": raw_curriculum.get("pathways", []),
        "alignment_maps": raw_curriculum.get("alignment_maps", []),
        "degree_tracks": raw_curriculum.get("degree_tracks", []),
    }

    # 2. Sources registry
    sources_path = content_root / "sources" / "registry.json"
    sources: list[dict[str, Any]] = []
    if sources_path.is_file():
        raw_sources = json.loads(sources_path.read_text(encoding="utf-8"))
        entries = raw_sources if isinstance(raw_sources, list) else raw_sources.get("sources", [])
        sources = [
            {
                key: entry.get(key)
                for key in ("id", "title", "url", "institution", "license")
            }
            for entry in entries
        ]
    sources_bytes = _compact_json_bytes(sources)
    _check_no_forbidden_markers("sources.json", sources_bytes)
    files["sources.json"] = sources_bytes

    # 3. Per-course lazy chunks + learner CSV resources
    total_lessons = 0
    total_questions = 0
    total_cards = 0
    total_assessments = 0
    total_cases = 0
    total_resources = 0
    course_meta: dict[str, dict[str, Any]] = {}

    for course_id, manifest in manifests.items():
        course_dir = content_root / "courses" / course_id
        learner_resources = _learner_resource_paths(course_dir, manifest)
        learner_resource_set = set(learner_resources)
        for rel_csv in learner_resources:
            csv_bytes = _safe_course_file(course_dir, rel_csv).read_bytes()
            rel_out = f"resources/{course_id}/{rel_csv}"
            _check_no_forbidden_markers(rel_out, csv_bytes)
            files[rel_out] = csv_bytes
            total_resources += 1

        # Public practice questions
        qb_ref = manifest.get("practice_question_bank", "question-banks/practice.json")
        raw_qb = json.loads(_safe_course_file(course_dir, qb_ref).read_text(encoding="utf-8"))
        raw_questions = [
            q
            for q in raw_qb.get("questions", [])
            if isinstance(q, dict) and q.get("visibility") == "public-practice-authoring"
        ]
        questions_by_id = {q["id"]: q for q in raw_questions}
        public_questions = {q["id"]: _public_question(q) for q in raw_questions}
        grading_keys = {q["id"]: _static_grading_key(q) for q in raw_questions}
        total_questions += len(raw_questions)

        # Retrieval cards
        cards_by_id: dict[str, dict[str, Any]] = {}
        rc_ref = manifest.get("retrieval_cards")
        if rc_ref:
            raw_rc = json.loads(_safe_course_file(course_dir, rc_ref).read_text(encoding="utf-8"))
            for card in raw_rc.get("cards", []):
                cards_by_id[card["id"]] = card

        # Modules, lessons, weeks
        modules_out: list[dict[str, Any]] = []
        lessons_by_id_meta: dict[str, dict[str, Any]] = {}
        lessons_out: dict[str, dict[str, Any]] = {}
        card_digests: dict[str, str] = {}
        ordered_lesson_ids: list[str] = []
        first_lesson_id: str | None = None
        first_lesson_title: str | None = None
        course_card_count = 0

        for module in manifest["modules"]:
            lesson_summaries = []
            for lesson in module["lessons"]:
                lid = lesson["id"]
                ltitle = lesson["title"]
                ordered_lesson_ids.append(lid)
                if first_lesson_id is None:
                    first_lesson_id = lid
                    first_lesson_title = ltitle
                lessons_by_id_meta[lid] = lesson
                lesson_summaries.append(
                    {
                        "id": lid,
                        "title": ltitle,
                        "learning_objective_ids": list(lesson.get("objectives", [])),
                    }
                )
                reading_path = lesson["reading"]
                raw_md = _safe_course_file(course_dir, reading_path).read_text(encoding="utf-8")
                linked_md = _rewrite_markdown(
                    course_id, reading_path, raw_md, manifests, learner_resource_set
                )
                lesson_cards = []
                for cid in lesson.get("card_ids", []):
                    card = cards_by_id.get(cid)
                    if card is None:
                        continue
                    lesson_cards.append(
                        {
                            "id": card["id"],
                            "front": card["front"],
                            "back": card["back"],
                            "learning_objective_ids": list(card.get("objective_ids", [])),
                        }
                    )
                    card_digests[card["id"]] = _card_digest(
                        course_id,
                        {
                            "id": card["id"],
                            "lesson_id": lid,
                            "front": card["front"],
                            "back": card["back"],
                        },
                    )
                    course_card_count += 1
                lesson_qids = [
                    qid for qid in lesson.get("question_ids", []) if qid in questions_by_id
                ]
                lessons_out[lid] = {
                    "id": lid,
                    "title": ltitle,
                    "markdown": linked_md,
                    "learning_objective_ids": list(lesson.get("objectives", [])),
                    "source_ids": list(module.get("source_ids", [])),
                    "worked_example": lesson.get("worked_example") or "",
                    "question_ids": lesson_qids,
                    "retrieval_cards": lesson_cards,
                }
            modules_out.append(
                {
                    "id": module["id"],
                    "title": module["title"],
                    "source_ids": list(module.get("source_ids", [])),
                    "lessons": lesson_summaries,
                }
            )

        total_lessons += len(lessons_out)
        total_cards += course_card_count

        assessments_raw = manifest.get("assessments", [])
        assessments_by_id = {item["id"]: item for item in assessments_raw}
        total_assessments += len(assessments_raw)

        weeks_out: list[dict[str, Any]] = []
        for week in (manifest.get("duration") or {}).get("weeks", []):
            weeks_out.append(
                {
                    "week": week["week"],
                    "title": week["title"],
                    "lessons": [
                        {"id": lid, "title": lessons_by_id_meta[lid]["title"]}
                        for lid in week.get("lesson_ids", [])
                        if lid in lessons_by_id_meta
                    ],
                    "assessments": [
                        {
                            "id": aid,
                            "title": assessments_by_id[aid].get("title") or aid,
                            "type": assessments_by_id[aid]["type"],
                            "mode": assessments_by_id[aid]["mode"],
                        }
                        for aid in week.get("assessment_ids", [])
                        if aid in assessments_by_id
                    ],
                }
            )

        cases = _case_studies(course_dir, course_id, manifest)
        total_cases += len(cases)

        syllabus_path = manifest["syllabus"]
        raw_syllabus = _safe_course_file(course_dir, syllabus_path).read_text(encoding="utf-8")
        syllabus_md = _rewrite_markdown(
            course_id, syllabus_path, raw_syllabus, manifests, learner_resource_set
        )

        public_course = {
            **_course_summary(manifest),
            "prerequisites": manifest["prerequisites"],
            "outcomes": manifest.get("outcomes", []),
            "lesson_objectives": manifest.get("lesson_objectives", []),
            "modules": modules_out,
            "weeks": weeks_out,
            "case_studies": cases,
            "syllabus_markdown": syllabus_md,
            "license": manifest["license"],
            "review_status": manifest.get("review", {}).get("status"),
            "assessment_policy": manifest.get("assessment_policy"),
        }

        policy = dict(manifest.get("grading_policy") or {})
        policy.setdefault("mode", "formative-only")
        policy.setdefault("categories", [])
        policy.setdefault("category_aggregation", "points")
        policy.setdefault("attempt_policy", "No course grade is configured.")
        policy.setdefault("solution_release", "Not specified.")
        policy.setdefault("late_policy", "No course grade is configured.")
        policy.setdefault("appeals", "Use the supported formative attempt review workflow.")

        plan_assessments: list[dict[str, Any]] = []
        practice_assessments: dict[str, dict[str, Any]] = {}
        for item in assessments_raw:
            aid = item["id"]
            qids = [qid for qid in item.get("question_ids", []) if qid in questions_by_id]
            mode = item.get("mode", "practice")
            plan_assessments.append(
                {
                    "id": aid,
                    "title": item.get("title") or aid,
                    "type": item["type"],
                    "mode": mode,
                    "category_id": item.get("category_id"),
                    "week": item.get("week"),
                    "points": float(item.get("points", 0)),
                    "item_count": len(qids),
                    "objective_count": len(item.get("objective_ids", [])),
                    "release_at": item.get("release_at"),
                    "due_at": item.get("due_at"),
                    "attempt_limit": item.get("attempt_limit"),
                    "attempt_scoring": item.get("attempt_scoring", "highest"),
                    "schedule_status": "practice" if mode != "graded" else "closed",
                }
            )
            if mode == "practice":
                practice_assessments[aid] = {
                    "course_id": course_id,
                    "assessment_id": aid,
                    "title": item.get("title") or aid,
                    "content_version": manifest["version"],
                    "points": float(item.get("points", 0)),
                    "question_ids": qids,
                }

        assessment_plan = {
            "course_id": course_id,
            "content_version": manifest["version"],
            "grading_mode": policy["mode"],
            "course_grade_status": "not_configured",
            "categories": policy["categories"],
            "category_aggregation": policy["category_aggregation"],
            "attempt_policy": policy["attempt_policy"],
            "solution_release": policy["solution_release"],
            "late_policy": policy["late_policy"],
            "appeals": policy["appeals"],
            "assessment_protection": "open",
            "assessments": plan_assessments,
        }

        course_chunk = {
            "schema_version": SCHEMA_VERSION,
            "course": public_course,
            "lessons": lessons_out,
            "questions": public_questions,
            "grading_keys": grading_keys,
            "card_digests": card_digests,
            "assessment_plan": assessment_plan,
            "practice_assessments": practice_assessments,
        }
        rel_course = f"courses/{course_id}.json"
        course_bytes = _compact_json_bytes(course_chunk)
        _check_no_forbidden_markers(rel_course, course_bytes)
        files[rel_course] = course_bytes

        course_meta[course_id] = {
            "version": manifest["version"],
            "title": manifest["title"],
            "lesson_count": len(lessons_out),
            "question_count": len(raw_questions),
            "card_count": course_card_count,
            "objective_count": len(manifest.get("lesson_objectives", [])),
            "first_lesson_id": first_lesson_id,
            "first_lesson_title": first_lesson_title,
            "lesson_ids": ordered_lesson_ids,
        }

    # 4. Bench protocols (compact index + lazy per-protocol definitions + initial panels)
    engine_mod, bench_models = _load_pure_stdlib_bench_models(bench_models_dir)
    bench_dir = content_root / "bench" / "protocols"
    bench_summaries: list[dict[str, Any]] = []
    if bench_dir.is_dir():
        for proto_path in sorted(bench_dir.glob("*.json")):
            raw_proto = json.loads(proto_path.read_text(encoding="utf-8"))
            pid = raw_proto["id"]
            summary = {
                "id": pid,
                "version": raw_proto["version"],
                "title": raw_proto["title"],
                "layer": raw_proto["layer"],
                "summary": raw_proto["summary"],
            }
            bench_summaries.append(summary)

            initial_panels: list[dict[str, Any]] | None = None
            model_cls = bench_models.get(pid)
            if engine_mod is not None and model_cls is not None:
                try:
                    model_inst = model_cls(raw_proto)
                    view = engine_mod.replay(model_inst, 1001, "guided", []).view()
                    initial_panels = view.get("panels")
                except Exception:
                    initial_panels = None
            if not initial_panels:
                initial_panels = _fallback_initial_panels(raw_proto)

            proto_payload = {
                "schema_version": SCHEMA_VERSION,
                "protocol": {
                    **summary,
                    "scenario": raw_proto["scenario"],
                    "actions": raw_proto["actions"],
                    "limitations": raw_proto["limitations"],
                    "sources": raw_proto["sources"],
                },
                "guided_steps": list(raw_proto.get("guided_steps", [])),
                "parameters": {
                    item["name"]: item["value"]
                    for item in raw_proto.get("parameters", [])
                },
                "parameter_specs": [
                    {
                        "name": item["name"],
                        "label": item.get("label") or item["name"],
                        "value": item["value"],
                        "unit": item.get("unit", ""),
                    }
                    for item in raw_proto.get("parameters", [])
                ],
                "checkpoints": list(raw_proto.get("checkpoints", [])),
                "initial_panels": initial_panels,
                "has_dedicated_engine": pid in DEDICATED_BENCH_ENGINES,
            }
            rel_proto = f"bench/protocols/{pid}.json"
            proto_bytes = _compact_json_bytes(proto_payload)
            _check_no_forbidden_markers(rel_proto, proto_bytes)
            files[rel_proto] = proto_bytes

    bench_index_bytes = _compact_json_bytes(bench_summaries)
    _check_no_forbidden_markers("bench/protocols.json", bench_index_bytes)
    files["bench/protocols.json"] = bench_index_bytes

    counts = {
        "courses": len(courses_summary),
        "lessons": total_lessons,
        "questions": total_questions,
        "retrieval_cards": total_cards,
        "assessments": total_assessments,
        "case_studies": total_cases,
        "bench_protocols": len(bench_summaries),
        "sources": len(sources),
        "resources": total_resources,
    }

    catalog_payload = {
        "schema_version": SCHEMA_VERSION,
        "counts": counts,
        "courses": courses_summary,
        "curriculum": curriculum,
        "course_meta": course_meta,
    }
    catalog_bytes = _compact_json_bytes(catalog_payload)
    _check_no_forbidden_markers("catalog.json", catalog_bytes)
    files["catalog.json"] = catalog_bytes

    file_hashes = {rel: _sha256_bytes(data) for rel, data in sorted(files.items())}
    content_sha256 = _sha256_bytes(_compact_json_bytes(file_hashes))
    manifest_payload = {
        "schema_version": SCHEMA_VERSION,
        "counts": counts,
        "content_sha256": content_sha256,
        "catalog_sha256": file_hashes["catalog.json"],
        "sources_sha256": file_hashes["sources.json"],
        "bench_index_sha256": file_hashes["bench/protocols.json"],
        "file_count": len(file_hashes),
        "files": file_hashes,
    }
    manifest_bytes = _pretty_json_bytes(manifest_payload)
    _check_no_forbidden_markers("manifest.json", manifest_bytes)
    files["manifest.json"] = manifest_bytes

    return files


def write_export(output_dir: Path, files: dict[str, bytes]) -> None:
    output_dir = output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    expected = set(files.keys())

    # Remove stale files so repeated exports stay deterministic.
    for existing in sorted(output_dir.rglob("*")):
        if existing.is_file():
            rel = existing.relative_to(output_dir).as_posix()
            if rel not in expected:
                existing.unlink()
    for existing in sorted(output_dir.rglob("*"), reverse=True):
        if existing.is_dir():
            try:
                existing.rmdir()
            except OSError:
                pass

    for rel, data in sorted(files.items()):
        target = output_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.is_file() or target.read_bytes() != data:
            target.write_bytes(data)


def check_export(output_dir: Path, expected_files: dict[str, bytes]) -> list[str]:
    output_dir = output_dir.resolve()
    issues: list[str] = []
    if not output_dir.is_dir():
        return [f"Output directory does not exist: {output_dir}"]

    actual_files = {
        p.relative_to(output_dir).as_posix(): p
        for p in sorted(output_dir.rglob("*"))
        if p.is_file()
    }
    missing = sorted(set(expected_files) - set(actual_files))
    extra = sorted(set(actual_files) - set(expected_files))
    for rel in missing:
        issues.append(f"Missing exported file: {rel}")
    for rel in extra:
        issues.append(f"Unexpected extra file: {rel}")
    for rel in sorted(set(expected_files) & set(actual_files)):
        actual_bytes = actual_files[rel].read_bytes()
        if actual_bytes != expected_files[rel]:
            issues.append(f"Content mismatch: {rel}")
    return issues


def main(argv: list[str] | None = None) -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--content-root",
        type=Path,
        default=repo_root / "content",
        help="Path to the course content root (default: content/)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=repo_root / "frontend" / "public" / "demo-data",
        help="Output directory for generated static demo JSON chunks",
    )
    parser.add_argument(
        "--bench-models-dir",
        type=Path,
        default=repo_root / "backend" / "courselab" / "bench",
        help="Optional directory of pure-stdlib bench ProtocolModel modules for authentic initial panels",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify that --output matches a fresh deterministic export without writing",
    )
    args = parser.parse_args(argv)

    bench_dir = args.bench_models_dir if args.bench_models_dir.is_dir() else None
    files = build_export_artifacts(args.content_root, bench_models_dir=bench_dir)
    manifest = json.loads(files["manifest.json"].decode("utf-8"))

    if args.check:
        issues = check_export(args.output, files)
        if issues:
            print(f"Static demo export check FAILED ({len(issues)} issue(s)):", file=sys.stderr)
            for item in issues[:25]:
                print(f"  - {item}", file=sys.stderr)
            if len(issues) > 25:
                print(f"  ... and {len(issues) - 25} more", file=sys.stderr)
            return 1
        print(
            f"Static demo export check PASSED: {manifest['counts']['courses']} courses, "
            f"{manifest['counts']['bench_protocols']} bench protocols, "
            f"{manifest['file_count']} files (sha256={manifest['content_sha256'][:16]})."
        )
        return 0

    write_export(args.output, files)
    catalog_kb = len(files["catalog.json"]) / 1024
    total_mb = sum(len(b) for b in files.values()) / (1024 * 1024)
    print(
        f"Exported static demo data to {args.output}: "
        f"{manifest['counts']['courses']} courses, "
        f"{manifest['counts']['lessons']} lessons, "
        f"{manifest['counts']['questions']} questions, "
        f"{manifest['counts']['bench_protocols']} bench protocols "
        f"(catalog={catalog_kb:.1f} KB, total={total_mb:.2f} MB, "
        f"sha256={manifest['content_sha256'][:16]})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
