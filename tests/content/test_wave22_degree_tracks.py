"""Wave 22 canonical structural, coverage, prerequisite, safety, and documentation tests.

Wave 22 added four frontier `0.1.0` partial course packages (`molecular-oncology`,
`pcb-design-fabrication`, `metallurgy-materials-processing`, and `molecular-lab-practice`),
structured analytic-rubric items in the last eleven zero-structured packages (`369` across
`113`, with the pinned `agriculture-construction-habitats` package still zero), `91`
deterministic Study Tools across `9` lazy chunks, and `53` Bench Practice protocols across
`15` lazy schematic chunks. These checks bind the merged catalog state to the degree-track
and pathway maps and to the counts published in `docs/DEGREE_TRACKS.md`.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import jsonschema

from tools.validate_content import validate_repository

ROOT = Path(__file__).resolve().parents[2]
CURRICULUM_PATH = ROOT / "content/curriculum-map.json"
SCHEMA_PATH = ROOT / "content/schemas/curriculum-map.schema.json"
REGISTRY_PATH = ROOT / "content/sources/registry.json"
DEGREE_TRACKS_DOC_PATH = ROOT / "docs/DEGREE_TRACKS.md"
SCOPE_AUDIT_DOC_PATH = ROOT / "docs/COURSE_SCOPE_AUDIT.md"
COMPLETION_DOC_PATH = ROOT / "docs/COURSE_PLAN_COMPLETION.md"
STUDY_TOOL_CATALOG_PATH = ROOT / "frontend/src/studyToolCatalog.ts"
STUDY_TOOL_LOADER_PATH = ROOT / "frontend/src/studyTools/categoryLoader.ts"
BENCH_SCHEMATIC_REGISTRY_PATH = ROOT / "frontend/src/components/benchSchematics/registry.ts"

WAVE22_NEW_COURSES = {
    "molecular-oncology",
    "pcb-design-fabrication",
    "metallurgy-materials-processing",
    "molecular-lab-practice",
}

EXPECTED_TRACK_MEMBERSHIP = {
    "molecular-oncology": (
        "track-molecular-drug-discovery-pharmacology",
        "track-geroscience-epigenetics-longevity-systems",
        "track-regenerative-medicine-bioengineering",
        "track-bioanalytical-proteomics-cryopreservation",
    ),
    "pcb-design-fabrication": (
        "track-electrical-computer-engineering",
        "track-materials-manufacturing-open-hardware",
        "track-semiconductors-photonics-microsystems",
    ),
    "metallurgy-materials-processing": (
        "track-mechanical-thermal-materials-engineering",
        "track-materials-manufacturing-open-hardware",
        "track-chemistry-analytical-materials-science",
    ),
    "molecular-lab-practice": (
        "track-bioanalytical-proteomics-cryopreservation",
        "track-synthetic-biology-biomanufacturing",
        "track-molecular-drug-discovery-pharmacology",
    ),
}

# The snapshot-pinned agriculture survey intentionally keeps zero structured items.
PINNED_ZERO_STRUCTURED = {"agriculture-construction-habitats"}

EXPECTED_COURSE_COUNT = 114
EXPECTED_STUDY_TOOL_COUNT = 91
EXPECTED_STUDY_TOOL_CHUNK_COUNT = 9
EXPECTED_BENCH_PROTOCOL_COUNT = 53
EXPECTED_BENCH_CHUNK_COUNT = 15
EXPECTED_STRUCTURED_TOTAL = 369
EXPECTED_STRUCTURED_COURSES = 113


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_courses() -> dict[str, dict]:
    return {
        path.parent.name: _read_json(path)
        for path in sorted((ROOT / "content/courses").glob("*/course.json"))
    }


def _track_course_set(track: dict) -> set[str]:
    return set(
        track["foundation_course_ids"]
        + track["core_course_ids"]
        + track["advanced_or_queued_course_ids"]
    )


def _questions(course_id: str) -> list[dict]:
    base = ROOT / "content/courses" / course_id
    manifest = _read_json(base / "course.json")
    reference = manifest.get("practice_question_bank", "question-banks/practice.json")
    return _read_json(base / reference)["questions"]


def _study_tool_ids() -> list[str]:
    source = STUDY_TOOL_CATALOG_PATH.read_text(encoding="utf-8")
    union = source[source.index("export type StudyToolId") :]
    union = union[: union.index(";")]
    return re.findall(r'\| "([a-z0-9-]+)"', union)


def _study_tool_chunks() -> list[str]:
    source = STUDY_TOOL_LOADER_PATH.read_text(encoding="utf-8")
    block = re.search(r"CHUNK_MODULE_NAMES[^{]*\{(.*?)\n\};", source, re.S)
    assert block, "CHUNK_MODULE_NAMES not found"
    return re.findall(r'^\s*"([a-z0-9-]+)":', block.group(1), re.M)


def _bench_schematic_groups() -> list[str]:
    source = BENCH_SCHEMATIC_REGISTRY_PATH.read_text(encoding="utf-8")
    block = re.search(r"export type SchematicGroup\s*=(.*?);", source, re.S)
    assert block, "SchematicGroup union not found"
    return re.findall(r'\| "([a-z0-9-]+)"', block.group(1))


def test_wave22_curriculum_map_schema_and_track_partition_are_preserved():
    curriculum = _read_json(CURRICULUM_PATH)
    schema = _read_json(SCHEMA_PATH)
    jsonschema.Draft202012Validator(schema).validate(curriculum)

    tracks = curriculum["degree_tracks"]
    assert len(tracks) == 28
    missions = [t for t in tracks if t.get("track_group") == "mission"]
    disciplines = [t for t in tracks if t.get("track_group") == "discipline"]
    assert len(missions) == 4
    assert len(disciplines) == 24

    mission_projects = sum(len(t["hands_on_projects"]) for t in missions)
    discipline_projects = sum(len(t["hands_on_projects"]) for t in disciplines)
    assert mission_projects == 11
    assert discipline_projects == 72
    assert mission_projects + discipline_projects == 83


def test_wave22_four_new_courses_exist_with_expected_shape():
    courses = _load_courses()
    assert len(courses) == EXPECTED_COURSE_COUNT
    assert WAVE22_NEW_COURSES <= set(courses)

    for cid in sorted(WAVE22_NEW_COURSES):
        course = courses[cid]
        assert course["version"] == "0.1.0", (cid, course["version"])
        assert course["maturity"] == "partial", cid
        assert course["review"]["status"] == "unreviewed", cid
        assert course["grading_policy"]["mode"] == "formative-only", cid
        lessons = [lesson for module in course["modules"] for lesson in module["lessons"]]
        assert len(lessons) == 14, (cid, len(lessons))
        cases = _read_json(ROOT / "content/courses" / cid / course["case_rubrics"])["cases"]
        assert len(cases) == 6, (cid, len(cases))
        cards = _read_json(
            ROOT / "content/courses" / cid / "question-banks/retrieval-cards.json"
        )["cards"]
        assert len(cards) == 56, (cid, len(cards))
        assert (ROOT / "content/courses" / cid / "scope-crosswalk.md").is_file(), cid


def test_wave22_new_courses_join_expected_tracks_and_every_course_has_two_tracks():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()
    tracks_by_id = {track["id"]: track for track in curriculum["degree_tracks"]}

    membership: Counter[str] = Counter()
    for track in curriculum["degree_tracks"]:
        staged = (
            track["foundation_course_ids"]
            + track["core_course_ids"]
            + track["advanced_or_queued_course_ids"]
        )
        assert len(staged) == len(set(staged)), track["id"]
        assert set(staged) <= set(courses), track["id"]
        membership.update(staged)

    assert set(membership) == set(courses)
    under_covered = {cid: count for cid, count in membership.items() if count < 2}
    assert not under_covered, f"Courses belonging to fewer than 2 tracks: {under_covered}"

    for course_id, required_tracks in EXPECTED_TRACK_MEMBERSHIP.items():
        assert membership[course_id] >= 2, (course_id, membership[course_id])
        for track_id in required_tracks:
            assert course_id in _track_course_set(tracks_by_id[track_id]), (course_id, track_id)


def test_wave22_new_course_prerequisites_resolve_without_cycles_or_inversions():
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()

    for course_id in sorted(WAVE22_NEW_COURSES):
        prerequisites = courses[course_id]["prerequisites"]
        for field in ("course_ids", "recommended_course_ids", "concurrent_course_ids"):
            for reference in prerequisites.get(field, []):
                assert reference in courses, (course_id, field, reference)

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(course_id: str) -> None:
        assert course_id not in visiting, f"Cycle detected at {course_id}"
        if course_id in visited:
            return
        visiting.add(course_id)
        for field in ("course_ids", "recommended_course_ids", "concurrent_course_ids"):
            for predecessor in courses[course_id]["prerequisites"].get(field, []):
                visit(predecessor)
        visiting.remove(course_id)
        visited.add(course_id)

    for course_id in courses:
        visit(course_id)

    for track in curriculum["degree_tracks"]:
        stage_of: dict[str, int] = {}
        for stage, key in enumerate(
            ("foundation_course_ids", "core_course_ids", "advanced_or_queued_course_ids")
        ):
            for course_id in track[key]:
                stage_of[course_id] = stage
        for course_id, stage in stage_of.items():
            for prerequisite in courses[course_id]["prerequisites"]["course_ids"]:
                if prerequisite in stage_of:
                    assert stage_of[prerequisite] <= stage, (
                        f"{track['id']}: {course_id} (stage {stage}) precedes prerequisite "
                        f"{prerequisite} (stage {stage_of[prerequisite]})"
                    )


def test_wave22_new_courses_appear_in_pathways():
    curriculum = _read_json(CURRICULUM_PATH)
    assert len(curriculum["pathways"]) == 11
    pathway_courses = {
        course_id for pathway in curriculum["pathways"] for course_id in pathway["course_ids"]
    }
    assert WAVE22_NEW_COURSES <= pathway_courses


def test_wave22_validator_reports_documented_inventory():
    report = validate_repository(ROOT)
    assert report.ok, report.errors
    independent = {
        "courses": len(_load_courses()),
        "cases": sum(
            len(_read_json(path)["cases"])
            for path in (ROOT / "content/courses").glob("*/rubrics/*.json")
        ),
    }
    assert report.inventory["courses"] == independent["courses"] == EXPECTED_COURSE_COUNT
    assert report.inventory["cases"] == independent["cases"] == 689


def test_wave22_inventory_counts_match_published_docs():
    bench_protocols = list((ROOT / "content/bench/protocols").glob("*.json"))
    assert len(bench_protocols) == EXPECTED_BENCH_PROTOCOL_COUNT

    study_tools = _study_tool_ids()
    assert len(study_tools) == EXPECTED_STUDY_TOOL_COUNT
    assert len(set(study_tools)) == EXPECTED_STUDY_TOOL_COUNT
    study_chunks = _study_tool_chunks()
    assert len(study_chunks) == EXPECTED_STUDY_TOOL_CHUNK_COUNT

    bench_chunks = _bench_schematic_groups()
    assert len(bench_chunks) == EXPECTED_BENCH_CHUNK_COUNT
    registry_source = BENCH_SCHEMATIC_REGISTRY_PATH.read_text(encoding="utf-8")
    group_by_protocol = dict(
        re.findall(
            r'^\s*"([a-z0-9-]+)":\s*\n?\s*"([a-z0-9-]+)",', registry_source, re.M
        )
    )
    protocol_ids = {path.stem for path in bench_protocols}
    assert protocol_ids <= set(group_by_protocol), sorted(protocol_ids - set(group_by_protocol))
    assert set(group_by_protocol.values()) <= set(bench_chunks)


def test_wave22_structured_rubric_coverage_reaches_every_unpinned_course():
    courses = _load_courses()
    per_course = {}
    for course_id in courses:
        per_course[course_id] = sum(
            1 for question in _questions(course_id) if question["type"] == "structured"
        )

    total = sum(per_course.values())
    assert total == EXPECTED_STRUCTURED_TOTAL, total
    with_structured = {cid for cid, count in per_course.items() if count > 0}
    assert len(with_structured) == EXPECTED_STRUCTURED_COURSES, len(with_structured)
    assert set(per_course) - with_structured == PINNED_ZERO_STRUCTURED

    for course_id, count in per_course.items():
        if course_id in PINNED_ZERO_STRUCTURED:
            assert count == 0, (course_id, count)
        else:
            assert count >= 1, (course_id, count)

    for course_id in sorted(WAVE22_NEW_COURSES):
        assert per_course[course_id] >= 2, (course_id, per_course[course_id])


def test_wave22_degree_tracks_markdown_cites_new_courses_and_counts():
    doc = DEGREE_TRACKS_DOC_PATH.read_text(encoding="utf-8")
    curriculum = _read_json(CURRICULUM_PATH)
    courses = _load_courses()

    for expected in (
        "**114 authored partial course packages**",
        "**91** deterministic Study Tools",
        "**53** stateful Bench Practice simulations",
        "`114/114`",
        "(114 Total)",
    ):
        assert expected in doc, f"Missing expected content in docs/DEGREE_TRACKS.md: {expected}"

    cited_versions: dict[str, set[str]] = {}
    mismatches: list[tuple[str, str, str]] = []
    for match in re.finditer(r"`([a-z0-9-]+)`\s*\(`([0-9]+\.[0-9]+\.[0-9]+)`\)", doc):
        course_id, version = match.group(1), match.group(2)
        cited_versions.setdefault(course_id, set()).add(version)
        if course_id in courses and courses[course_id]["version"] != version:
            mismatches.append((course_id, version, courses[course_id]["version"]))
    assert not mismatches, f"Stale course version citations in docs/DEGREE_TRACKS.md: {mismatches}"

    for course_id in sorted(WAVE22_NEW_COURSES):
        assert cited_versions.get(course_id) == {"0.1.0"}, (course_id, cited_versions.get(course_id))

    for track in curriculum["degree_tracks"]:
        expected_total = len(_track_course_set(track))
        table_match = re.search(
            rf"\|\s*`{re.escape(track['id'])}`.*?\|\s*(\d+)\s+authored packages",
            doc,
        )
        assert table_match and int(table_match.group(1)) == expected_total, (
            track["id"],
            table_match.group(1) if table_match else None,
            expected_total,
        )
        section_match = re.search(
            rf"### \d+\.\d+ `{re.escape(track['id'])}`.*?"
            rf"\*\*Staged Progression \((\d+) Authored Packages\):\*\*",
            doc,
            re.DOTALL,
        )
        assert section_match and int(section_match.group(1)) == expected_total, (
            track["id"],
            section_match.group(1) if section_match else None,
            expected_total,
        )


def test_wave22_scope_audit_and_completion_index_document_new_courses():
    audit = SCOPE_AUDIT_DOC_PATH.read_text(encoding="utf-8")
    completion = COMPLETION_DOC_PATH.read_text(encoding="utf-8")

    for course_id in sorted(WAVE22_NEW_COURSES):
        assert f"../content/courses/{course_id}/course.json), 0.1.0" in audit, course_id
        assert f"/courses/{course_id}/syllabus.md)" in completion, course_id
        course = _read_json(ROOT / "content/courses" / course_id / "course.json")
        assert "partial" in audit.casefold()
        assert course["maturity"] == "partial"

    registry_ids = {source["id"] for source in _read_json(REGISTRY_PATH)["sources"]}
    for course_id, prefix in (
        ("molecular-oncology", "moonc-"),
        ("pcb-design-fabrication", "pcbdf-"),
        ("metallurgy-materials-processing", "mmp-"),
        ("molecular-lab-practice", "mlp-"),
    ):
        source_map = _read_json(ROOT / "content/courses" / course_id / "source-map.json")
        referenced = {
            source_id
            for module in source_map["modules"]
            for source_id in module.get("source_ids", [])
        }
        assert referenced, course_id
        assert referenced <= registry_ids, (course_id, sorted(referenced - registry_ids))
        assert any(source_id.startswith(prefix) for source_id in referenced), course_id
