import json
from pathlib import Path

import pytest

from courselab.content import ContentInvalid, ContentMissing, ContentRepository
from tests._helpers import bump_mtime


def test_percentage_point_unit_is_public_without_exposing_the_answer_key():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    question = next(
        item
        for item in repository.questions("cell-biology")
        if item["id"] == "cell-biology-12:image-quantification-contrast"
    )

    public = repository.public_question(question)

    assert public.unit == "pp"
    assert "solution_spec" not in public.model_dump()


def test_week14_design_studio_is_a_delivered_ungraded_lesson():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("cell-biology")
    week14 = next(week for week in course.weeks if week.week == 14)

    scheduled = {lesson.id: lesson.title for lesson in week14.lessons}
    assert scheduled["cell-biology-review-design-studio"] == (
        "Experimental-design studio: mechanisms, controls, and follow-up"
    )
    assert all(activity.mode in {"practice", "self-assessment"} for activity in week14.assessments)
    assert course.lesson_count == 45

    lesson = repository.lesson("cell-biology", "cell-biology-review-design-studio")
    assert set(lesson.learning_objective_ids) == {
        "cell-biology-20-objective-3",
        "cell-biology-22-objective-3",
        "cell-biology-24-objective-3",
        "cell-biology-26-objective-3",
        "cell-biology-28-objective-2",
    }
    assert "### 1. Variant mechanism and independent controls" in lesson.markdown
    assert "### 4. Distinguish reduced proliferation" in lesson.markdown
    assert lesson.questions == []


def test_final_review_and_project_routes_render_as_ungraded_learner_material():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("cell-biology")
    weeks = {week.week: week for week in course.weeks}
    assert "cell-biology-project-guide" in {lesson.id for lesson in weeks[10].lessons}
    assert "cell-biology-review-14-synthesis" in {lesson.id for lesson in weeks[14].lessons}
    assert all(activity.mode in {"practice", "self-assessment"} for activity in weeks[14].assessments)

    guide = repository.lesson("cell-biology", "cell-biology-project-guide")
    resource_prefix = "/api/v1/courses/cell-biology/resources/"
    assert f"({resource_prefix}assignments/project-rehearsal-cultures.csv)" in guide.markdown
    assert f"({resource_prefix}assessment-specs/integrative-project-candidate-cultures.csv)" in guide.markdown
    assert "(#/course/cell-biology/lesson/cell-biology-28)" in guide.markdown
    assert len(guide.questions) == 4
    assert all("solution_spec" not in question.model_dump() for question in guide.questions)

    synthesis = repository.lesson("cell-biology", "cell-biology-review-14-synthesis")
    assert f"({resource_prefix}assignments/final-review-feedback-variant-clones.csv)" in synthesis.markdown
    assert "(#/course/cell-biology/lesson/cell-biology-review-8-quantitative)" in synthesis.markdown
    assert synthesis.questions == []
    assert repository.learner_resource(
        "cell-biology", "assignments/final-review-feedback-variant-clones.csv"
    ).startswith(b"genotype,clone,")
    with pytest.raises(ContentMissing, match="Learner resource not found"):
        repository.learner_resource(
            "cell-biology", "assessment-specs/integrative-project-candidate-observations.csv"
        )

    milestones = [case for case in repository.case_studies("cell-biology") if case.id.startswith("cell-biology:project-m")]
    assert [case.id for case in milestones] == [
        "cell-biology:project-m1-question",
        "cell-biology:project-m2-plan",
        "cell-biology:project-m3-evidence",
        "cell-biology:project-m4-interpretation",
        "cell-biology:project-m5-methods",
    ]
    assert all(case.mode == "self-assessment" and case.criteria for case in milestones)


def test_markdown_lesson_links_resolve_to_current_and_archived_routes():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    lesson = repository.lesson("cell-biology", "cell-biology-review-design-studio")

    assert (
        "[Variant mechanism and isogenic evidence](#/course/cell-biology/lesson/cell-biology-20)"
        in lesson.markdown
    )
    assert (
        "[Integrative regenerative-biology study design](#/course/cell-biology/lesson/cell-biology-28)"
        in lesson.markdown
    )
    course = repository.course("cell-biology")
    assert (
        "[ungraded written-design studio](#/course/cell-biology/lesson/cell-biology-review-design-studio)"
        in course.syllabus_markdown
    )
    homework_datasets = {
        "cell-biology-hw1": "assignments/homework-01-m6p-sorting.csv",
        "cell-biology-hw2": "assignments/homework-02-inhibition-rates.csv",
        "cell-biology-hw3": "assignments/homework-03-lesion-removal.csv",
        "cell-biology-hw4": "assignments/homework-04-chip-reporter.csv",
        "cell-biology-hw5": "assignments/homework-05-rna-protein.csv",
        "cell-biology-hw6": "assignments/homework-06-isogenic-clones.csv",
        "cell-biology-hw7": "assignments/homework-07-matrix-spreading.csv",
        "cell-biology-hw8": "assignments/homework-08-cell-state.csv",
    }
    for lesson_id, dataset_path in homework_datasets.items():
        assert f"/lesson/{lesson_id})" in course.syllabus_markdown
        assignment = repository.lesson("cell-biology", lesson_id)
        assert f"/api/v1/courses/cell-biology/resources/{dataset_path}" in assignment.markdown

    linked_reading = repository.lesson("cell-biology", "cell-biology-2")
    assert "https://www.nist.gov/pml/special-publication-330/sp-330-section-2" in linked_reading.markdown
    # The source map is a repository file the app does not serve, so the reading shows its text without a dead link.
    assert "See the package source map and the repository source registry." in linked_reading.markdown
    assert "../source-map.json" not in linked_reading.markdown
    image_lab = repository.lesson("cell-biology", "cell-biology-lab-01")
    assert (
        "[CSV file](/api/v1/courses/cell-biology/resources/labs/image-counts.csv)"
        in image_lab.markdown
    )
    asset_path = "labs/image-counts.csv"
    asset_bytes = repository.learner_resource("cell-biology", asset_path)
    assert asset_bytes == (content_root / "courses/cell-biology" / asset_path).read_bytes()
    with pytest.raises(ContentMissing, match="Learner resource not found"):
        repository.learner_resource(
            "cell-biology", "assessment-specs/lab-01-candidate-observations.csv"
        )

    version = repository.manifest("cell-biology")["version"]
    archived_repository = ContentRepository(
        content_root,
        package_snapshot=("cell-biology", repository.package_files("cell-biology")),
        archived_version=version,
    )
    archived_lesson = archived_repository.lesson(
        "cell-biology", "cell-biology-review-design-studio"
    )
    assert (
        f"[Variant mechanism and isogenic evidence](#/course/cell-biology/version/{version}/lesson/cell-biology-20)"
        in archived_lesson.markdown
    )
    archived_course = archived_repository.course("cell-biology")
    assert (
        f"[ungraded written-design studio](#/course/cell-biology/version/{version}/lesson/cell-biology-review-design-studio)"
        in archived_course.syllabus_markdown
    )
    for lesson_id, dataset_path in homework_datasets.items():
        assert f"/version/{version}/lesson/{lesson_id})" in archived_course.syllabus_markdown
        archived_assignment = archived_repository.lesson("cell-biology", lesson_id)
        assert (
            f"/api/v1/courses/cell-biology/versions/{version}/resources/{dataset_path}"
            in archived_assignment.markdown
        )
    archived_lab = archived_repository.lesson(
        "cell-biology", "cell-biology-lab-01"
    )
    assert (
        "[CSV file](/api/v1/courses/cell-biology/versions/"
        f"{version}/resources/labs/image-counts.csv)"
    ) in archived_lab.markdown
    assert archived_repository.learner_resource(
        "cell-biology", asset_path
    ) == asset_bytes


def test_biochemistry_week14_case_studio_is_delivered_as_ungraded_practice():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week14 = next(week for week in course.weeks if week.week == 14)

    case_activity = next(
        activity for activity in week14.assessments if activity.id == "biochemistry-case"
    )
    assert case_activity.mode == "self-assessment"

    lesson = repository.lesson("biochemistry", "biochemistry-13")
    assert lesson.learning_objective_ids == [
        "biochemistry-13-objective-1",
        "biochemistry-13-objective-2",
        "biochemistry-13-objective-3",
    ]
    assert "## Ungraded case studio:" in lesson.markdown
    assert "Nothing is submitted, collected or graded." in lesson.markdown
    assert "0.50 mmol/(L·h)" in lesson.markdown


def test_biochemistry_week4_purification_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week4 = next(week for week in course.weeks if week.week == 4)

    assert "biochemistry-protein-purification" in {lesson.id for lesson in week4.lessons}
    assert "biochemistry-protein-purification-practice" in {
        assessment.id for assessment in week4.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-protein-purification")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-protein-purification-objective-1",
        "biochemistry-protein-purification-objective-2",
    }
    assert len(lesson.questions) == 6
    assert len(lesson.retrieval_cards) == 4
    assert "| Ion-exchange pool | 20 | 0.80 | 210 | 16 | 4,200 | 262.5 | 70 | 4.375 |" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week9_tca_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week9 = next(week for week in course.weeks if week.week == 9)

    assert "biochemistry-tca-cycle" in {lesson.id for lesson in week9.lessons}
    assert "biochemistry-tca-cycle-practice" in {
        assessment.id for assessment in week9.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-tca-cycle")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-tca-cycle-objective-1",
        "biochemistry-tca-cycle-objective-2",
        "biochemistry-tca-cycle-objective-3",
    }
    assert len(lesson.questions) == 8
    assert len(lesson.retrieval_cards) == 5
    assert "3 NADH are produced per turn" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week8_nucleotide_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week8 = next(week for week in course.weeks if week.week == 8)

    assert "biochemistry-nucleotide-biosynthesis" in {
        lesson.id for lesson in week8.lessons
    }
    assert "biochemistry-nucleotide-biosynthesis-practice" in {
        assessment.id for assessment in week8.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-nucleotide-biosynthesis")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-nucleotide-objective-1",
        "biochemistry-nucleotide-objective-2",
        "biochemistry-nucleotide-objective-3",
    }
    assert len(lesson.questions) == 9
    assert len(lesson.retrieval_cards) == 5
    assert (
        r"$\mathrm{AMP}$ synthesis from $\mathrm{IMP}$ uses aspartate and $\mathrm{GTP}$"
        in lesson.markdown
    )
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week10_gluconeogenesis_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week10 = next(week for week in course.weeks if week.week == 10)

    assert "biochemistry-gluconeogenesis" in {lesson.id for lesson in week10.lessons}
    assert "biochemistry-gluconeogenesis-practice" in {
        assessment.id for assessment in week10.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-gluconeogenesis")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-gluconeogenesis-objective-1",
        "biochemistry-gluconeogenesis-objective-2",
    }
    assert len(lesson.questions) == 7
    assert len(lesson.retrieval_cards) == 4
    assert r"$4\;\mathrm{ATP}$, $2\;\mathrm{GTP}$ and $2\;\mathrm{NADH}$" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week12_glycogen_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week12 = next(week for week in course.weeks if week.week == 12)

    assert "biochemistry-glycogen-metabolism" in {lesson.id for lesson in week12.lessons}
    assert "biochemistry-glycogen-metabolism-practice" in {
        assessment.id for assessment in week12.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-glycogen-metabolism")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-glycogen-objective-1",
        "biochemistry-glycogen-objective-2",
    }
    assert len(lesson.questions) == 7
    assert len(lesson.retrieval_cards) == 4
    assert "two ATP equivalents per residue incorporated" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week12_cholesterol_lipoprotein_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week12 = next(week for week in course.weeks if week.week == 12)

    assert "biochemistry-cholesterol-lipoproteins" in {
        lesson.id for lesson in week12.lessons
    }
    assert "biochemistry-cholesterol-lipoproteins-practice" in {
        assessment.id for assessment in week12.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-cholesterol-lipoproteins")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-cholesterol-objective-1",
        "biochemistry-cholesterol-objective-2",
        "biochemistry-cholesterol-objective-3",
    }
    assert len(lesson.questions) == 9
    assert len(lesson.retrieval_cards) == 5
    assert "SCAP-SREBP system" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week13_pentose_phosphate_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week13 = next(week for week in course.weeks if week.week == 13)

    assert "biochemistry-pentose-phosphate" in {lesson.id for lesson in week13.lessons}
    assert "biochemistry-pentose-phosphate-practice" in {
        assessment.id for assessment in week13.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-pentose-phosphate")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-ppp-objective-1",
        "biochemistry-ppp-objective-2",
        "biochemistry-ppp-objective-3",
    }
    assert len(lesson.questions) == 9
    assert len(lesson.retrieval_cards) == 5
    assert "2 NADPH, 1 CO2" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week13_fatty_acid_synthesis_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week13 = next(week for week in course.weeks if week.week == 13)

    assert "biochemistry-fatty-acid-synthesis" in {lesson.id for lesson in week13.lessons}
    assert "biochemistry-fatty-acid-synthesis-practice" in {
        assessment.id for assessment in week13.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-fatty-acid-synthesis")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-fatty-synthesis-objective-1",
        "biochemistry-fatty-synthesis-objective-2",
        "biochemistry-neutral-lipid-objective-1",
        "biochemistry-neutral-lipid-objective-2",
    }
    assert len(lesson.questions) == 14
    assert len(lesson.retrieval_cards) == 8
    assert "7 ATP at ACC and 14 NADPH" in lesson.markdown
    assert "ATGL converts TAG to diacylglycerol" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week11_fatty_acid_oxidation_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week11 = next(week for week in course.weeks if week.week == 11)

    assert "biochemistry-fatty-acid-oxidation" in {lesson.id for lesson in week11.lessons}
    assert "biochemistry-fatty-acid-oxidation-practice" in {
        assessment.id for assessment in week11.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-fatty-acid-oxidation")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-fatty-acid-objective-1",
        "biochemistry-fatty-acid-objective-2",
    }
    assert len(lesson.questions) == 7
    assert len(lesson.retrieval_cards) == 4
    assert "106 mol ATP equivalents per mol palmitate" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week11_ketone_body_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week11 = next(week for week in course.weeks if week.week == 11)

    assert "biochemistry-ketone-body-metabolism" in {lesson.id for lesson in week11.lessons}
    assert "biochemistry-ketone-body-metabolism-practice" in {
        assessment.id for assessment in week11.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-ketone-body-metabolism")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-ketone-objective-1",
        "biochemistry-ketone-objective-2",
        "biochemistry-ketone-objective-3",
        "biochemistry-ketone-objective-4",
    }
    assert len(lesson.questions) == 9
    assert len(lesson.retrieval_cards) == 6
    assert "Mature hepatocytes generally lack that route" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week2_urea_cycle_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week2 = next(week for week in course.weeks if week.week == 2)

    assert "biochemistry-urea-cycle" in {lesson.id for lesson in week2.lessons}
    assert "biochemistry-urea-cycle-practice" in {
        assessment.id for assessment in week2.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-urea-cycle")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-urea-cycle-objective-1",
        "biochemistry-urea-cycle-objective-2",
        "biochemistry-urea-cycle-objective-3",
    }
    assert len(lesson.questions) == 9
    assert len(lesson.retrieval_cards) == 5
    assert "3 ATP molecules but 4 high-energy phosphate equivalents" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


def test_biochemistry_week2_amino_acid_carbon_lesson_and_practice_are_delivered():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)
    course = repository.course("biochemistry")
    week2 = next(week for week in course.weeks if week.week == 2)

    assert "biochemistry-amino-acid-carbon-skeletons" in {
        lesson.id for lesson in week2.lessons
    }
    assert "biochemistry-amino-acid-carbon-skeletons-practice" in {
        assessment.id for assessment in week2.assessments
    }
    lesson = repository.lesson("biochemistry", "biochemistry-amino-acid-carbon-skeletons")
    assert set(lesson.learning_objective_ids) == {
        "biochemistry-amino-carbon-objective-1",
        "biochemistry-amino-carbon-objective-2",
        "biochemistry-amino-carbon-objective-3",
    }
    assert len(lesson.questions) == 9
    assert len(lesson.retrieval_cards) == 5
    assert "not a net glucose precursor in mammals" in lesson.markdown
    assert all("solution_spec" not in question.model_dump() for question in lesson.questions)


@pytest.mark.parametrize(("weeks", "error"), [
    ([{"week": 2, "title": "Later", "lesson_ids": [], "assessment_ids": []},
      {"week": 1, "title": "Earlier", "lesson_ids": [], "assessment_ids": []}],
     "strictly increasing"),
    ([{"week": 1, "title": "First", "lesson_ids": [], "assessment_ids": []},
      {"week": 1, "title": "Repeat", "lesson_ids": [], "assessment_ids": []}],
     "strictly increasing"),
    ([{"week": 1, "title": "Repeated lesson", "lesson_ids": ["lesson-one", "lesson-one"],
       "assessment_ids": []}], "cannot repeat"),
    ([{"week": 1, "title": "Repeated activity", "lesson_ids": [],
       "assessment_ids": ["practice-controls", "practice-controls"]}], "cannot repeat"),
    ([{"week": 0, "title": "Outside range", "lesson_ids": [], "assessment_ids": []}],
     "entry is invalid"),
    ([{"week": 53, "title": "Outside range", "lesson_ids": [], "assessment_ids": []}],
     "entry is invalid"),
])
def test_course_rejects_invalid_week_schedules(content_root, weeks, error):
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["duration"] = {"weeks": weeks}
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    with pytest.raises(ContentInvalid, match=error):
        ContentRepository(content_root).course("test-course")


def test_questions_cache_parses_once_per_file_version(content_root, monkeypatch):
    repository = ContentRepository(content_root)
    original = repository._read
    reads = []

    def counting_read(course_id, relative):
        if relative.endswith("practice.json"):
            reads.append(relative)
        return original(course_id, relative)

    monkeypatch.setattr(repository, "_read", counting_read)
    first = repository.questions("test-course")
    second = repository.questions("test-course")
    assert first == second
    assert first is not second
    assert len(reads) == 1


def test_questions_cache_invalidates_when_bank_changes(app, content_root, monkeypatch):
    assert app is not None
    repository = ContentRepository(content_root)
    original = repository._read
    reads = []

    def counting_read(course_id, relative):
        if relative.endswith("practice.json"):
            reads.append(relative)
        return original(course_id, relative)

    monkeypatch.setattr(repository, "_read", counting_read)
    bank_path = content_root / "courses/test-course/question-banks/practice.json"
    first = repository.questions("test-course")
    assert len(reads) == 1

    bank = json.loads(bank_path.read_text(encoding="utf-8"))
    bank["questions"][0]["prompt"] = "Select the changed negative control."
    bank_path.write_text(json.dumps(bank, indent=2) + "\n", encoding="utf-8")
    bump_mtime(bank_path)

    second = repository.questions("test-course")
    assert second[0]["prompt"] == "Select the changed negative control."
    assert second != first
    assert len(reads) == 2

    third = repository.questions("test-course")
    assert third == second
    assert len(reads) == 2


def test_questions_use_manifest_bank_and_reject_unsafe_references(content_root):
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    course_dir = manifest_path.parent
    bank = json.loads((course_dir / "question-banks" / "practice.json").read_text(encoding="utf-8"))
    custom_path = course_dir / "question-banks" / "custom-practice.json"
    custom_bank = {
        "course_id": "test-course",
        "questions": [
            {**bank["questions"][0], "id": "custom-practice-question"},
        ],
    }
    custom_path.write_text(json.dumps(custom_bank), encoding="utf-8")
    manifest["practice_question_bank"] = "question-banks/custom-practice.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    repository = ContentRepository(content_root)
    assert [item["id"] for item in repository.questions("test-course")] == [
        "custom-practice-question"
    ]

    manifest["practice_question_bank"] = "../../outside.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(ContentInvalid, match="Unsafe content reference"):
        repository.questions("test-course")

    manifest["practice_question_bank"] = 42
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(ContentInvalid, match="Unsafe practice question-bank reference"):
        repository.questions("test-course")


def test_links_the_application_cannot_serve_render_as_text(content_root):
    reading = content_root / "courses" / "test-course" / "modules" / "one.md"
    reading.write_text(
        "# Experiment\n\nSee the [source map](../source-map.json), [this lesson](one.md), [data](data.csv) "
        "and [a site](https://example.org/page.md).\n\nCode keeps `handlers[name](event)`, and ![a figure](plot.png) "
        "stays an image.\n",
        encoding="utf-8",
    )
    markdown = ContentRepository(content_root).lesson("test-course", "lesson-one").markdown
    assert (
        "See the source map, [this lesson](#/course/test-course/lesson/lesson-one), data "
        "and [a site](https://example.org/page.md)." in markdown
    )
    assert "`handlers[name](event)`" in markdown and "![a figure](plot.png)" in markdown


def test_links_into_another_course_route_to_that_course_lesson():
    root = Path(__file__).resolve().parents[2] / "content"
    markdown = ContentRepository(root).lesson("calculus-3", "calculus-3-13").markdown
    assert "#/course/linear-algebra/lesson/linear-algebra-2" in markdown
    assert "../../linear-algebra/" not in markdown


def test_links_to_a_missing_course_render_as_text(content_root):
    reading = content_root / "courses" / "test-course" / "modules" / "one.md"
    reading.write_text(
        "# Experiment\n\nSee [another course](../../missing-course/modules/one.md) and "
        "[an escape](../../../outside/modules/one.md).\n",
        encoding="utf-8",
    )
    markdown = ContentRepository(content_root).lesson("test-course", "lesson-one").markdown
    assert "See another course and an escape." in markdown


def test_package_archive_ignores_interpreter_caches(content_root):
    package = content_root / "courses" / "test-course"
    (package / "modules" / "__pycache__").mkdir()
    (package / "modules" / "__pycache__" / "one.cpython-312.pyc").write_bytes(b"\x00bytecode")
    (package / "modules" / "stale.pyc").write_bytes(b"\x00bytecode")

    files = ContentRepository(content_root).package_files("test-course")

    assert "modules/one.md" in files
    assert not [name for name in files if "__pycache__" in name or name.endswith(".pyc")]


def test_private_assessment_paths_are_confined_to_separate_read_root(tmp_path):
    public_root = tmp_path / "content"
    public_course = public_root / "courses" / "cell-biology"
    public_course.mkdir(parents=True)
    public_decoy = public_course / "answers.json"
    public_decoy.write_text('{"answer":"public decoy"}', encoding="utf-8")

    private_root = tmp_path / "private-assessments"
    private_file = private_root / "courses" / "cell-biology" / "assignments" / "homework-2.json"
    private_file.parent.mkdir(parents=True)
    private_file.write_text('{"answer":"private key"}', encoding="utf-8")

    repository = ContentRepository(public_root, private_root)
    assert repository.assessment_source_file(
        "cell-biology", "private://assignments/homework-2.json",
    ) == private_file.resolve()

    # A missing private mount cannot fall back to similarly named public content.
    without_private_root = ContentRepository(public_root)
    with pytest.raises(ContentMissing):
        without_private_root.assessment_source_file("cell-biology", "private://answers.json")

    for unsafe in (
        "private://../answers.json",
        "private:///absolute.json",
        "private://./answers.json",
        "private://assignments/../../answers.json",
        "private://assignments\\answers.json",
        "private://C:/outside.json",
    ):
        with pytest.raises(ContentInvalid):
            repository.assessment_source_file("cell-biology", unsafe)

    with pytest.raises(ValueError, match="separate roots"):
        ContentRepository(public_root, public_root / "private-assessments")


def test_private_assessment_symlink_cannot_escape_mount(tmp_path):
    public_root = tmp_path / "content"
    private_root = tmp_path / "private-assessments"
    course_root = private_root / "courses" / "cell-biology"
    course_root.mkdir(parents=True)
    outside = tmp_path / "outside.json"
    outside.write_text('{"answer":"outside"}', encoding="utf-8")
    link = course_root / "escape.json"
    try:
        link.symlink_to(outside)
    except (OSError, NotImplementedError):
        pytest.skip("Symlink creation is unavailable on this Windows host")

    repository = ContentRepository(public_root, private_root)
    with pytest.raises(ContentInvalid):
        repository.assessment_source_file("cell-biology", "private://escape.json")

    # The course directory itself must stay under the mount as well.
    second_private_root = tmp_path / "second-private-assessments"
    courses_root = second_private_root / "courses"
    courses_root.mkdir(parents=True)
    outside_course = tmp_path / "outside-course"
    outside_course.mkdir()
    (outside_course / "answer.json").write_text("{}", encoding="utf-8")
    try:
        (courses_root / "cell-biology").symlink_to(outside_course, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("Directory symlink creation is unavailable on this Windows host")

    repository = ContentRepository(public_root, second_private_root)
    with pytest.raises(ContentInvalid):
        repository.assessment_source_file("cell-biology", "private://answer.json")


def test_real_repository_exposes_degree_tracks_and_expanded_course_routes():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)

    curriculum = repository.curriculum()
    track_ids = [track.id for track in curriculum.degree_tracks]
    assert track_ids == [
        "track-foundational-stem-engineering-core",
        "track-regenerative-medicine-bioengineering",
        "track-autonomous-labs-robotics",
        "track-lab-facilities-energy-nuclear-materials",
        "track-nuclear-engineering-radiation-systems",
        "track-electrical-computer-engineering",
        "track-mechanical-thermal-materials-engineering",
        "track-chemical-bioprocess-materials-engineering",
        "track-molecular-drug-discovery-pharmacology",
        "track-civil-structural-closed-loop-habitats",
        "track-biomedical-engineering",
        "track-computer-science-scientific-ai-labs",
        "track-physics-optics-applied-biophysics",
        "track-chemistry-analytical-materials-science",
        "track-applied-mathematics-quantitative-modeling",
        "track-materials-manufacturing-open-hardware",
        "track-energy-systems-electrochemistry-thermal",
        "track-synthetic-biology-biomanufacturing",
        "track-semiconductors-photonics-microsystems",
        "track-water-environmental-regenerative-infrastructure",
        "track-biomedical-imaging-quantitative-diagnostics",
        "track-geroscience-epigenetics-longevity-systems",
        "track-bioanalytical-proteomics-cryopreservation",
        "track-plasma-fusion-vacuum-cryogenic-engineering",
        "track-neuroscience-neural-engineering-brain-longevity",
        "track-computational-engineering-rf-multiphysics-simulation",
        "track-systems-pharmacology-single-cell-longevity-therapeutics",
        "track-realtime-systems-polymer-biofabrication-hardware",
    ]
    assert [track.track_group for track in curriculum.degree_tracks[:4]] == ["mission"] * 4
    assert [track.track_group for track in curriculum.degree_tracks[4:]] == ["discipline"] * 24
    assert len(repository.catalog()) == 115
    for track in curriculum.degree_tracks:
        assert track.track_group in ("mission", "discipline")
        disclaimer = track.non_credential_disclaimer.lower()
        assert "not" in disclaimer or "no " in disclaimer
        assert "credit" in disclaimer or "accredit" in disclaimer
        assert track.hands_on_projects
        for project in track.hands_on_projects:
            assert project.course_ids
            assert project.cost_and_sourcing_focus

    expected_packages = {
        "biophysics": (
            "0.4.1",
            16,
            6,
            [
                "labs/single-molecule-traces.csv",
                "assignments/biophysics-assay-rehearsal.csv",
                "assessment-specs/biophysics-assay-candidates.csv",
            ],
        ),
        "nanomedicine": (
            "0.3.1",
            17,
            6,
            [
                "labs/nanoparticle-metrology.csv",
                "assignments/nanocarrier-candidates.csv",
            ],
        ),
        "biomaterials": ("0.7.2", 26, 7, ["assignments/implant-fabrication-candidates.csv"]),
        "materials-science": ("0.5.1", 14, None, []),
    }
    for course_id, (version, lesson_count, case_count, resources) in expected_packages.items():
        course = repository.course(course_id)
        assert course.version == version
        lessons = [lesson for module in course.modules for lesson in module.lessons]
        assert len(lessons) == lesson_count
        if case_count is not None:
            assert len(repository.case_studies(course_id)) == case_count
        for rel_path in resources:
            resource_bytes = repository.learner_resource(course_id, rel_path)
            assert len(resource_bytes) > 0 and b"\n" in resource_bytes
        first_question = repository.questions(course_id)[0]
        public = repository.public_question(first_question)
        assert "solution_spec" not in public.model_dump()


def test_repository_caches_manifest_catalog_curriculum_and_sources_safely(content_root, monkeypatch):
    repository = ContentRepository(content_root)

    # Missing optional sources/registry.json returns [] cleanly without caching failure
    assert repository.sources() == []

    # Manifest cache hit, deep-copy isolation, and disk invalidation
    original_read = repository._read
    manifest_reads = []

    def counting_read(course_id, relative):
        if relative == "course.json":
            manifest_reads.append(course_id)
        return original_read(course_id, relative)

    monkeypatch.setattr(repository, "_read", counting_read)

    m1 = repository.manifest("test-course")
    m1["title"] = "Mutated by caller"
    m1["modules"][0]["title"] = "Mutated module"
    m2 = repository.manifest("test-course")
    assert m2["title"] == "Fixture"
    assert m2["modules"][0]["title"] == "Controls"
    assert len(manifest_reads) == 1

    # Catalog & curriculum cache hits and defensive copy isolation
    c1 = repository.catalog()
    c1[0].title = "Mutated catalog"
    c2 = repository.catalog()
    assert c2[0].title == "Fixture"
    assert len(manifest_reads) == 1

    cur1 = repository.curriculum()
    cur1.nodes[0].title = "Mutated node"
    cur2 = repository.curriculum()
    assert cur2.nodes[0].title == "Fixture"
    assert len(manifest_reads) == 1

    # Disk mutation on course.json invalidates manifest, catalog, and curriculum immediately
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    updated_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    updated_manifest["title"] = "Updated Fixture Title"
    manifest_path.write_text(json.dumps(updated_manifest), encoding="utf-8")
    bump_mtime(manifest_path)

    assert repository.manifest("test-course")["title"] == "Updated Fixture Title"
    assert repository.catalog()[0].title == "Updated Fixture Title"
    assert repository.curriculum().nodes[0].title == "Updated Fixture Title"
    assert len(manifest_reads) == 2

    # Disk mutation on curriculum-map.json invalidates curriculum()
    map_path = content_root / "curriculum-map.json"
    updated_map = json.loads(map_path.read_text(encoding="utf-8"))
    updated_map["description"] = "Updated map description"
    map_path.write_text(json.dumps(updated_map), encoding="utf-8")
    bump_mtime(map_path)
    assert repository.curriculum().description == "Updated map description"

    # Sources cache hit, defensive dict copy, and disk invalidation
    sources_dir = content_root / "sources"
    sources_dir.mkdir(exist_ok=True)
    registry_path = sources_dir / "registry.json"
    registry_path.write_text(
        json.dumps({"sources": [{"id": "s1", "title": "Source 1", "url": "https://example.org", "institution": "Inst", "license": "CC-BY-4.0"}]}),
        encoding="utf-8",
    )
    s1 = repository.sources()
    s1[0]["title"] = "Mutated source"
    s2 = repository.sources()
    assert s2[0]["title"] == "Source 1"

    registry_path.write_text(
        json.dumps({"sources": [{"id": "s1", "title": "Source 1 Revised", "url": "https://example.org", "institution": "Inst", "license": "CC-BY-4.0"}]}),
        encoding="utf-8",
    )
    bump_mtime(registry_path)
    assert repository.sources()[0]["title"] == "Source 1 Revised"

    # Archived package_snapshot mode bypasses disk stat caching cleanly
    archived = ContentRepository(
        content_root,
        package_snapshot=("test-course", repository.package_files("test-course")),
        archived_version="0.1.0",
    )
    assert archived.manifest("test-course")["title"] == "Updated Fixture Title"
    assert archived._manifest_cache == {}


def test_question_cache_lru_eviction_and_stale_version_cleanup(content_root, monkeypatch):
    repository = ContentRepository(content_root)
    monkeypatch.setattr(repository, "_MAX_QUESTION_CACHE_ENTRIES", 32)
    base_course = content_root / "courses" / "test-course"
    base_manifest = json.loads((base_course / "course.json").read_text(encoding="utf-8"))
    base_bank = json.loads((base_course / "question-banks" / "practice.json").read_text(encoding="utf-8"))

    # Create 35 course banks to exceed _MAX_QUESTION_CACHE_ENTRIES (32)
    for idx in range(35):
        cid = f"course-{idx:02d}"
        cdir = content_root / "courses" / cid
        (cdir / "question-banks").mkdir(parents=True)
        (cdir / "course.json").write_text(
            json.dumps({**base_manifest, "id": cid}),
            encoding="utf-8",
        )
        (cdir / "question-banks" / "practice.json").write_text(
            json.dumps({**base_bank, "course_id": cid}),
            encoding="utf-8",
        )

    for idx in range(35):
        repository.questions(f"course-{idx:02d}")

    assert len(repository._question_cache) == 32
    cached_courses = {key[0] for key in repository._question_cache}
    assert "course-00" not in cached_courses
    assert "course-02" not in cached_courses
    assert "course-03" in cached_courses
    assert "course-34" in cached_courses

    # Updating course-34 evicts its previous version rather than keeping two entries
    bank_34 = content_root / "courses" / "course-34" / "question-banks" / "practice.json"
    updated_34 = json.loads(bank_34.read_text(encoding="utf-8"))
    updated_34["questions"][0]["prompt"] = "Updated 34 prompt"
    bank_34.write_text(json.dumps(updated_34), encoding="utf-8")
    bump_mtime(bank_34)

    assert repository.questions("course-34")[0]["prompt"] == "Updated 34 prompt"
    assert sum(1 for key in repository._question_cache if key[0] == "course-34") == 1
    assert len(repository._question_cache) == 32


def test_retrieval_card_cache_hit_invalidation_and_snapshot_bypass(content_root, monkeypatch):
    repository = ContentRepository(content_root)
    reads: list[str] = []
    original_read = repository._read

    def counting_read(course_id, relative):
        reads.append(relative)
        return original_read(course_id, relative)

    monkeypatch.setattr(repository, "_read", counting_read)

    deck_1 = repository.course_retrieval_deck("test-course")
    deck_2 = repository.course_retrieval_deck("test-course")
    assert deck_1 is deck_2
    assert deck_1.version == "0.1.0"
    assert deck_1.title == "Fixture"
    assert repository._question_cache == {}
    assert not hasattr(repository, "course_retrieval_cards")

    cached_1 = repository.course_retrieval_cards_cached("test-course")
    cached_2 = repository.course_retrieval_cards_cached("test-course")
    assert cached_1 is cached_2 is deck_1.cards
    assert len(cached_1) == 1
    assert cached_1[0].id == "control-card"
    assert cached_1[0].front == "What does a vehicle control match?"
    assert cached_1[0].learning_objective_ids == ("objective",)
    assert len(cached_1[0].digest) == 64
    assert reads == ["course.json", "question-banks/retrieval-cards.json"]

    # Editing retrieval-cards.json invalidates the cache immediately.
    cards_path = content_root / "courses" / "test-course" / "question-banks" / "retrieval-cards.json"
    cards_pkg = json.loads(cards_path.read_text(encoding="utf-8"))
    cards_pkg["cards"][0]["back"] = "Updated card explanation."
    cards_path.write_text(json.dumps(cards_pkg), encoding="utf-8")
    bump_mtime(cards_path)

    cached_3 = repository.course_retrieval_cards_cached("test-course")
    assert cached_3 is not cached_1
    assert cached_3[0].back == "Updated card explanation."
    assert cached_3[0].digest != cached_1[0].digest

    # Editing course.json lesson title invalidates the cache immediately.
    manifest_path = content_root / "courses" / "test-course" / "course.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["modules"][0]["lessons"][0]["title"] = "Updated Experiment Title"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    bump_mtime(manifest_path)

    cached_4 = repository.course_retrieval_cards_cached("test-course")
    assert cached_4 is not cached_3
    assert cached_4[0].lesson_title == "Updated Experiment Title"

    # package_snapshot mode bypasses _retrieval_deck_cache cleanly.
    archived = ContentRepository(
        content_root,
        package_snapshot=("test-course", repository.package_files("test-course")),
        archived_version="0.1.0",
    )
    archived_cards = archived.course_retrieval_cards_cached("test-course")
    assert archived_cards == cached_4
    assert archived._retrieval_deck_cache == {}

    # Missing practice.json raises ContentInvalid for course_summary_metadata,
    # while course_retrieval_deck still succeeds without touching _question_cache.
    practice_path = content_root / "courses" / "test-course" / "question-banks" / "practice.json"
    practice_path.unlink()
    deck_without_practice = ContentRepository(content_root).course_retrieval_deck("test-course")
    assert len(deck_without_practice.cards) == 1
    with pytest.raises(ContentInvalid, match="Practice question-bank package is missing"):
        ContentRepository(content_root).course_summary_metadata("test-course")

    # Missing retrieval-cards.json when course.json exists raises ContentInvalid (not ContentMissing).
    cards_path.unlink()
    fresh_repo = ContentRepository(content_root)
    with pytest.raises(ContentInvalid, match="Retrieval-card package is missing"):
        fresh_repo.course_retrieval_deck("test-course")
    with pytest.raises(ContentInvalid, match="Retrieval-card package is missing"):
        fresh_repo.course_retrieval_cards_cached("test-course")
    with pytest.raises(ContentInvalid, match="Retrieval-card package is missing"):
        fresh_repo.course_summary_metadata("test-course")


def test_public_question_exposes_symbolic_variables_without_leaking_solution():
    content_root = Path(__file__).resolve().parents[2] / "content"
    repository = ContentRepository(content_root)

    symbolic_raw = next(
        item
        for item in repository.questions("analog-electronics")
        if item["type"] == "symbolic"
    )
    symbolic_public = repository.public_question(symbolic_raw)
    dumped = symbolic_public.model_dump()
    assert symbolic_public.symbolic_variables == [
        str(v) for v in symbolic_raw["solution_spec"]["variables"]
    ]
    assert len(symbolic_public.symbolic_variables) >= 1
    assert "solution_spec" not in dumped
    assert "expression" not in dumped
    assert "assumptions" not in dumped
    assert symbolic_raw["solution_spec"]["expression"] not in json.dumps(dumped)

    non_symbolic_raw = next(
        item
        for item in repository.questions("analog-electronics")
        if item["type"] != "symbolic"
    )
    non_symbolic_public = repository.public_question(non_symbolic_raw)
    assert non_symbolic_public.symbolic_variables == []
