import { render, screen, within } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { api } from "../api";
import type {
  AssessmentPlan,
  Course,
  Gradebook,
  Lesson,
  ReviewQueue,
} from "../types";
import { CourseWorkspace } from "./CourseWorkspace";

const course: Course = {
  id: "cell-biology",
  title: "Foundations of Cell and Molecular Biology",
  description: "A partial course fixture.",
  domain: "Life sciences",
  level: "Year 1",
  maturity: "partial",
  version: "0.35.0",
  lesson_count: 1,
  limitations: ["This package remains formative-only."],
  prerequisites: {
    course_ids: [],
    recommended_course_ids: [],
    concurrent_course_ids: [],
    knowledge: [],
    statement: "No prerequisites are required for this fixture.",
  },
  outcomes: [],
  lesson_objectives: [],
  modules: [],
  weeks: [],
  syllabus_markdown: "A test syllabus.",
  license: "CC-BY-4.0",
  review_status: "unreviewed",
  assessment_policy: {},
};

const assessmentPlan: AssessmentPlan = {
  course_id: course.id,
  content_version: course.version,
  grading_mode: "formative-only",
  course_grade_status: "not_configured",
  categories: [],
  category_aggregation: "points",
  attempt_policy: "Unlimited practice.",
  solution_release: "After submission.",
  late_policy: "No deadlines.",
  appeals: "Request a human review.",
  assessments: [
    {
      id: "practice-one",
      title: "Control-selection practice",
      type: "practice",
      mode: "practice",
      category_id: null,
      week: 1,
      points: 1,
      item_count: 1,
      objective_count: 1,
      release_at: null,
      due_at: null,
      attempt_limit: null,
      attempt_scoring: "highest",
      schedule_status: "practice",
    },
  ],
};

const gradebook: Gradebook = {
  course_id: course.id,
  assessment_role: "formative",
  aggregation: "best result per question",
  score: 0,
  max_score: 0,
  attempt_count: 0,
  manual_override_count: 0,
  objective_evidence_policy: {
    version: "practice-evidence-v1",
    minimum_distinct_items: 3,
    minimum_item_coverage: 0.8,
    minimum_performance: 0.8,
  },
  objective_evidence: {},
  limitations: "Formative practice does not establish course completion.",
};

const reviewQueue: ReviewQueue = {
  course_id: course.id,
  content_version: course.version,
  policy_version: "retrieval-schedule-v1",
  policy: "Self-rated retrieval practice.",
  generated_at: "2026-10-10T12:00:00Z",
  counts: { due: 0, new: 0, upcoming: 0 },
  due: [],
  new: [],
  upcoming: [],
  limitations: "Self-ratings are not grades.",
};

describe("course schedule activity deep links", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });
  it("opens the matching practice activity from the enrollment-pinned plan", async () => {
    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "gradebook").mockResolvedValue(gradebook);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);
    vi.spyOn(api, "practiceAssessment").mockResolvedValue({
      course_id: course.id,
      assessment_id: "practice-one",
      title: "Control-selection practice",
      content_version: course.version,
      points: 1,
      questions: [],
    });
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([
      "0.34.0",
      course.version,
    ]);

    render(
      <CourseWorkspace
        id={course.id}
        assessmentId="practice-one"
        showGradebook
        enrollmentVersion={course.version}
        catalog={[course]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    expect(
      await screen.findByRole(
        "heading",
        {
          name: "Control-selection practice",
        },
        { timeout: 5000 },
      ),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Read version 0.34.0" }),
    ).toHaveAttribute("href", "#/course/cell-biology/version/0.34.0");
  });

  it("renders an archived package read-only and links within its saved version", async () => {
    const archivedCourse: Course = {
      ...course,
      version: "0.34.0",
      modules: [
        {
          id: "module-one",
          title: "Controls",
          source_ids: [],
          lessons: [
            {
              id: "lesson-one",
              title: "Archived lesson",
              learning_objective_ids: [],
            },
          ],
        },
      ],
      weeks: [
        {
          week: 1,
          title: "Archived week",
          lessons: [{ id: "lesson-one", title: "Archived lesson" }],
          assessments: [],
        },
      ],
    };
    const archivedLesson: Lesson = {
      id: "lesson-one",
      title: "Archived lesson",
      markdown: "This is the saved reading.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [],
      retrieval_cards: [],
    };
    const archivedCourseRequest = vi
      .spyOn(api, "archivedCourse")
      .mockResolvedValue(archivedCourse);
    const archivedLessonRequest = vi
      .spyOn(api, "archivedLesson")
      .mockResolvedValue(archivedLesson);
    const currentCourseRequest = vi.spyOn(api, "course");
    const progressRequest = vi.spyOn(api, "progress");

    render(
      <CourseWorkspace
        id={course.id}
        archivedVersion="0.34.0"
        lessonId="lesson-one"
        showGradebook={false}
        enrollmentVersion={course.version}
        catalog={[course]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    expect(
      await screen.findByRole("heading", { name: "Archived lesson" }),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Archived package · read-only"),
    ).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Mark as read" })).toBeDisabled();
    expect(screen.getByRole("button", { name: "Save note" })).toBeDisabled();
    expect(
      screen.getByRole("link", { name: /Open the current course version/ }),
    ).toHaveAttribute("href", "#/course/cell-biology");
    expect(archivedCourseRequest).toHaveBeenCalledWith(
      "cell-biology",
      "0.34.0",
    );
    expect(archivedLessonRequest).toHaveBeenCalledWith(
      "cell-biology",
      "0.34.0",
      "lesson-one",
    );
    expect(currentCourseRequest).not.toHaveBeenCalled();
    expect(progressRequest).not.toHaveBeenCalled();
    expect(
      screen.queryByRole("link", { name: "Practice gradebook" }),
    ).toBeNull();
  });

  it("renders course-linked Interactive study tools on the course overview", async () => {
    vi.spyOn(api, "course").mockResolvedValue({
      ...course,
      id: "biophysics",
      title: "Biophysics",
    });

    render(
      <CourseWorkspace
        id="biophysics"
        showGradebook={false}
        catalog={[course]}
        enrolled={false}
        hasSession={false}
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    expect(
      await screen.findByRole("heading", { name: "Interactive study tools" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Worm-like chain (WLC) force" }),
    ).toHaveAttribute("href", "#/tools/wlc-polymer-force");
    expect(
      screen.getByRole("link", { name: "Nernst & GHK membrane potential" }),
    ).toHaveAttribute("href", "#/tools/nernst-ghk-membrane");
  });

  it("renders course-linked Bench practice simulations on the course overview", async () => {
    vi.spyOn(api, "course").mockResolvedValue({
      ...course,
      id: "bioreactors",
      title: "Bioreactors & Tissue Culture Engineering",
    });

    render(
      <CourseWorkspace
        id="bioreactors"
        showGradebook={false}
        catalog={[course]}
        enrolled={false}
        hasSession={false}
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    expect(
      await screen.findByRole("heading", {
        name: "Bench practice simulations",
      }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", {
        name: "Stirred-tank bioreactor dissolved-oxygen cascade & aeration triage",
      }),
    ).toHaveAttribute("href", "#/bench/bioreactor-dissolved-oxygen-cascade");
  });

  it("renders a native reading-progress bar with honest disclaimer for enrolled learners and hides it when unenrolled or archived", async () => {
    const courseWithLessons: Course = {
      ...course,
      lesson_count: 4,
      modules: [
        {
          id: "mod-1",
          title: "Foundations",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson 1", learning_objective_ids: [] },
            { id: "l2", title: "Lesson 2", learning_objective_ids: [] },
            { id: "l3", title: "Lesson 3", learning_objective_ids: [] },
            { id: "l4", title: "Lesson 4", learning_objective_ids: [] },
          ],
        },
      ],
    };
    vi.spyOn(api, "course").mockResolvedValue(courseWithLessons);
    vi.spyOn(api, "archivedCourse").mockResolvedValue({
      ...courseWithLessons,
      version: "0.34.0",
    });
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([
      { lesson_id: "l1", completed: true, evidence: "learner-marked" },
      { lesson_id: "l2", completed: true, evidence: "learner-marked" },
      { lesson_id: "l3", completed: false, evidence: "learner-marked" },
    ]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "gradebook").mockResolvedValue(gradebook);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);

    const { rerender } = render(
      <CourseWorkspace
        id={courseWithLessons.id}
        showGradebook={false}
        enrollmentVersion={courseWithLessons.version}
        catalog={[courseWithLessons]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    const progressBar = await screen.findByRole(
      "progressbar",
      {
        name: "Reading progress: 2 of 4 lessons marked read",
      },
      { timeout: 5000 },
    );
    expect(progressBar.tagName).toBe("PROGRESS");
    expect(progressBar).toHaveClass("track-progress-bar");
    expect(progressBar).toHaveAttribute("value", "2");
    expect(progressBar).toHaveAttribute("max", "4");
    expect(screen.getByText("50%")).toBeInTheDocument();
    expect(
      screen.getByText(
        /Self-marked reading progress is separate from practice results and is not mastery or a grade\./,
      ),
    ).toBeInTheDocument();

    // Unenrolled learner should not see the reading progress bar
    rerender(
      <CourseWorkspace
        id={courseWithLessons.id}
        showGradebook={false}
        catalog={[courseWithLessons]}
        enrolled={false}
        hasSession={false}
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    expect(screen.queryByRole("progressbar")).toBeNull();

    // Archived read-only view should not see the reading progress bar
    rerender(
      <CourseWorkspace
        id={courseWithLessons.id}
        archivedVersion="0.34.0"
        showGradebook={false}
        enrollmentVersion={courseWithLessons.version}
        catalog={[courseWithLessons]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    await screen.findByText("Archived package · read-only");
    expect(screen.queryByRole("progressbar")).toBeNull();
  });

  it("passes Previous and Next lesson links across module boundaries in both current and archived lesson views", async () => {
    const multiModuleCourse: Course = {
      ...course,
      lesson_count: 3,
      modules: [
        {
          id: "mod-1",
          title: "Module 1",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson One", learning_objective_ids: [] },
            { id: "l2", title: "Lesson Two", learning_objective_ids: [] },
          ],
        },
        {
          id: "mod-2",
          title: "Module 2",
          source_ids: [],
          lessons: [
            { id: "l3", title: "Lesson Three", learning_objective_ids: [] },
          ],
        },
      ],
    };
    const middleLesson: Lesson = {
      id: "l2",
      title: "Lesson Two",
      markdown: "## Core concept\n\nBody text.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [],
      retrieval_cards: [],
    };
    vi.spyOn(api, "course").mockResolvedValue(multiModuleCourse);
    vi.spyOn(api, "lesson").mockResolvedValue(middleLesson);
    vi.spyOn(api, "archivedCourse").mockResolvedValue({
      ...multiModuleCourse,
      version: "0.34.0",
    });
    vi.spyOn(api, "archivedLesson").mockResolvedValue(middleLesson);

    const { rerender } = render(
      <CourseWorkspace
        id={multiModuleCourse.id}
        lessonId="l2"
        showGradebook={false}
        catalog={[multiModuleCourse]}
        enrolled={false}
        hasSession={false}
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    const sequence = await screen.findByRole("navigation", {
      name: "Lesson sequence",
    });
    expect(
      within(sequence).getByRole("link", {
        name: /Previous lesson\s*Lesson One/,
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/l1");
    expect(
      within(sequence).getByRole("link", {
        name: /Next lesson\s*Lesson Three/,
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/l3");

    // Archived version preserves /version/<v> in lesson sequence links
    rerender(
      <CourseWorkspace
        id={multiModuleCourse.id}
        archivedVersion="0.34.0"
        lessonId="l2"
        showGradebook={false}
        catalog={[multiModuleCourse]}
        enrolled={false}
        hasSession={false}
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    await screen.findByText("Archived package · read-only");
    const archivedSeq = screen.getByRole("navigation", {
      name: "Lesson sequence",
    });
    expect(
      within(archivedSeq).getByRole("link", {
        name: /Previous lesson\s*Lesson One/,
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/version/0.34.0/lesson/l1");
    expect(
      within(archivedSeq).getByRole("link", {
        name: /Next lesson\s*Lesson Three/,
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/version/0.34.0/lesson/l3");
  });

  it("renders Start first lesson, Continue reading, and Review queue resume CTAs inside course reading progress", async () => {
    const courseWithModules: Course = {
      ...course,
      lesson_count: 3,
      modules: [
        {
          id: "mod-1",
          title: "Module 1",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson One", learning_objective_ids: [] },
            { id: "l2", title: "Lesson Two", learning_objective_ids: [] },
          ],
        },
        {
          id: "mod-2",
          title: "Module 2",
          source_ids: [],
          lessons: [
            { id: "l3", title: "Lesson Three", learning_objective_ids: [] },
          ],
        },
      ],
    };
    vi.spyOn(api, "course").mockResolvedValue(courseWithModules);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "gradebook").mockResolvedValue(gradebook);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);

    // 1. 0 lessons marked read -> "Start first lesson: Lesson One"
    const progressSpy = vi.spyOn(api, "progress").mockResolvedValue([]);
    const { unmount } = render(
      <CourseWorkspace
        id={courseWithModules.id}
        showGradebook={false}
        enrollmentVersion={courseWithModules.version}
        catalog={[courseWithModules]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    expect(
      await screen.findByRole("link", {
        name: "Start first lesson: Lesson One",
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/l1");
    unmount();

    // 2. First lesson marked read -> "Continue reading: Lesson Two"
    progressSpy.mockResolvedValue([
      { lesson_id: "l1", completed: true, evidence: "learner-marked" },
    ]);
    const partialRender = render(
      <CourseWorkspace
        id={courseWithModules.id}
        showGradebook={false}
        enrollmentVersion={courseWithModules.version}
        catalog={[courseWithModules]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    expect(
      await screen.findByRole("link", {
        name: "Continue reading: Lesson Two",
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/l2");
    partialRender.unmount();

    // 3. All lessons marked read -> "All lessons marked read — open Review queue"
    progressSpy.mockResolvedValue([
      { lesson_id: "l1", completed: true, evidence: "learner-marked" },
      { lesson_id: "l2", completed: true, evidence: "learner-marked" },
      { lesson_id: "l3", completed: true, evidence: "learner-marked" },
    ]);
    render(
      <CourseWorkspace
        id={courseWithModules.id}
        showGradebook={false}
        enrollmentVersion={courseWithModules.version}
        catalog={[courseWithModules]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    expect(
      await screen.findByRole("link", {
        name: "All lessons marked read — open Review queue",
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/review");
  });
});
