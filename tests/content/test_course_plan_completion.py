"""Every existing plan offers a scheduled, ungraded route through its project, unless it is a declared pilot."""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
MANIFESTS = sorted((ROOT / "content/courses").glob("*/course.json"))
# This package intentionally remains partial and has no project although all ten outlined lessons exist.
PARTIAL_WITHOUT_PROJECT = {"cell-culture-practice"}
# This 0.1.0 package keeps its project guide inside week 14 and links it from the syllabus
# rather than adding a fifteenth lesson to its fourteen-lesson module sequence.
SYLLABUS_GUIDE_LESSON = {
    "systems-reliability-safety-engineering": "assignments/systems-reliability-audit-project-guide.md",
}


@pytest.mark.parametrize("path", MANIFESTS, ids=lambda path: path.parent.name)
def test_existing_plan_has_usable_project_and_current_index(path):
    manifest = json.loads(path.read_text(encoding="utf-8"))
    assert len(MANIFESTS) >= 35
    assert manifest["maturity"] == "partial"
    assert manifest["review"]["status"] == "unreviewed"
    assert manifest["grading_policy"]["mode"] == "formative-only"
    index = (ROOT / "docs/COURSE_PLAN_COMPLETION.md").read_text(encoding="utf-8")
    row = next(line for line in index.splitlines() if f"/courses/{manifest['id']}/syllabus.md)" in line)
    label = re.search(
        rf"\[([^\]]+)\]\(\.\./content/courses/{re.escape(manifest['id'])}/syllabus\.md\)",
        row,
    )
    assert label, f"plan row has no syllabus link labeled for {manifest['id']}: {row!r}"
    assert " ".join(label.group(1).split()) == " ".join(manifest["title"].split()), (
        f"{manifest['id']}: plan label {label.group(1)!r} != manifest title {manifest['title']!r}"
    )
    weeks = manifest["duration"]["weeks"]
    assert f"| {manifest['version']} | {len(weeks)} |" in row
    lessons = [lesson for module in manifest["modules"] for lesson in module["lessons"]]
    if manifest["id"] in PARTIAL_WITHOUT_PROJECT:
        assert len(lessons) == 10 and not any(lesson["reading"].startswith("assignments/") for lesson in lessons)
        assert not [a for a in manifest["assessments"] if a["type"] == "project"]
        assert "Ten-lesson partial; no project" in row
        return
    projects = [a for a in manifest["assessments"] if a["type"] == "project"]
    assert len(projects) == 1
    project = projects[0]
    assert (project["mode"], project["points"], project["question_ids"]) == ("self-assessment", 0, [])
    if manifest["id"] in SYLLABUS_GUIDE_LESSON:
        guide_reading = SYLLABUS_GUIDE_LESSON[manifest["id"]]
        assert (path.parent / guide_reading).is_file()
        assert f"../content/courses/{manifest['id']}/{guide_reading}" in row
        syllabus = (path.parent / "syllabus.md").read_text(encoding="utf-8")
        assert guide_reading in syllabus
        assert any(project["id"] in week["assessment_ids"] for week in weeks)
        rehearsals = [a for a in manifest["assessments"] if a["mode"] == "practice"
                      and "rehearsal" in a["id"]]
        assert rehearsals and all(a["question_ids"] for a in rehearsals)
        assert any(a["id"] in week["assessment_ids"] for a in rehearsals for week in weeks)
        cases = json.loads((path.parent / manifest["case_rubrics"]).read_text(encoding="utf-8"))["cases"]
        milestones = [case for case in cases if ":project-m" in case["id"]]
        assert len(milestones) >= 5
        assert all(case["mode"] == "self-assessment" for case in milestones)
        assert all(criterion["points"] == 0 for case in milestones for criterion in case["rubric"])
        return
    guides = [
        lesson
        for lesson in lessons
        if lesson["reading"].startswith("assignments/")
        and (lesson["id"].endswith("project-guide") or "project guide" in lesson["title"].lower())
    ]
    assert len(guides) == 1
    guide = guides[0]
    assert (path.parent / guide["reading"]).is_file()
    assert guide["question_ids"]
    assert any(guide["id"] in week["lesson_ids"] for week in weeks)
    assert any(project["id"] in week["assessment_ids"] for week in weeks)
    rehearsals = [a for a in manifest["assessments"] if a["mode"] == "practice"
                  and set(guide["question_ids"]) <= set(a["question_ids"])]
    assert rehearsals
    assert any(a["id"] in week["assessment_ids"] for a in rehearsals for week in weeks)
    cases = json.loads((path.parent / manifest["case_rubrics"]).read_text(encoding="utf-8"))["cases"]
    milestones = [case for case in cases if ":project-m" in case["id"]]
    assert len(milestones) >= 5
    assert all(case["mode"] == "self-assessment" for case in milestones)
    assert all(criterion["points"] == 0 for case in milestones for criterion in case["rubric"])
    assert f"../content/courses/{manifest['id']}/{guide['reading']}" in row
