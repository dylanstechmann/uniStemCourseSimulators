import { act, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { api, ApiError } from "../api";
import type {
  AssessmentPlan,
  Course,
  CurriculumMap,
  Gradebook,
  GradedSubmission,
  Lesson,
  Note,
  Progress,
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
    window.location.hash = "";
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
        { timeout: 10000 },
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
      { signal: expect.any(AbortSignal) },
    );
    expect(archivedLessonRequest).toHaveBeenCalledWith(
      "cell-biology",
      "0.34.0",
      "lesson-one",
      { signal: expect.any(AbortSignal) },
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
      await screen.findByRole(
        "link",
        {
          name: "Start first lesson: Lesson One",
        },
        { timeout: 5000 },
      ),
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
      await screen.findByRole(
        "link",
        {
          name: "Continue reading: Lesson Two",
        },
        { timeout: 5000 },
      ),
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
      await screen.findByRole(
        "link",
        {
          name: "All lessons marked read — open Review queue",
        },
        { timeout: 5000 },
      ),
    ).toHaveAttribute("href", "#/course/cell-biology/review");
  });

  it("renders Degree tracks containing this course with stage badges and clickable links on the overview", async () => {
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Test track membership map.",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-foundational",
          title: "Foundational STEM Core",
          goal: "Build STEM fundamentals.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-regen",
          title: "Regenerative Medicine & Bioengineering",
          goal: "Biofabrication workflows.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: ["cell-biology"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-biophysics-capstone",
          title: "Quantitative Systems Biology",
          goal: "Advanced biological modeling.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: [],
          advanced_or_queued_course_ids: ["cell-biology"],
          hands_on_projects: [],
        },
        {
          id: "track-unrelated",
          title: "Nuclear Engineering Systems",
          goal: "Reactor physics.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["nuclear-engineering"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };
    vi.spyOn(api, "course").mockResolvedValue(course);

    const { rerender } = render(
      <CourseWorkspace
        id={course.id}
        showGradebook={false}
        catalog={[course]}
        curriculum={curriculum}
        enrolled={false}
        hasSession={false}
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    const heading = await screen.findByRole("heading", {
      name: "Degree tracks containing this course",
    });
    const section = heading.closest("section") as HTMLElement;
    expect(section).toHaveAttribute(
      "aria-labelledby",
      "course-degree-tracks-heading",
    );

    const items = within(section).getAllByRole("listitem");
    expect(items).toHaveLength(3);
    expect(items[0]).toHaveTextContent("Foundation");
    expect(
      within(items[0]).getByRole("link", { name: "Foundational STEM Core" }),
    ).toHaveAttribute("href", "#/courses?track=track-foundational");

    expect(items[1]).toHaveTextContent("Core");
    expect(
      within(items[1]).getByRole("link", {
        name: "Regenerative Medicine & Bioengineering",
      }),
    ).toHaveAttribute("href", "#/courses?track=track-regen");

    expect(items[2]).toHaveTextContent("Advanced");
    expect(
      within(items[2]).getByRole("link", {
        name: "Quantitative Systems Biology",
      }),
    ).toHaveAttribute("href", "#/courses?track=track-biophysics-capstone");

    expect(
      within(section).queryByText("Nuclear Engineering Systems"),
    ).toBeNull();

    // Hidden when no tracks contain the course
    rerender(
      <CourseWorkspace
        id={course.id}
        showGradebook={false}
        catalog={[course]}
        curriculum={{ ...curriculum, degree_tracks: [] }}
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
      screen.queryByRole("heading", {
        name: "Degree tracks containing this course",
      }),
    ).toBeNull();
  });

  it("renders prerequisite enrollment-readiness chips when hasSession is true and links cataloged prerequisites", async () => {
    const courseWithPrereqs: Course = {
      ...course,
      id: "biomaterials",
      title: "Biomaterials & Polymer Scaffolds",
      prerequisites: {
        course_ids: ["cell-biology", "organic-chemistry", "queued-polymers"],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: ["Basic stoichiometry"],
        statement: "Complete prerequisite courses before biomaterials.",
      },
    };
    const organicChemistry: Course = {
      ...course,
      id: "organic-chemistry",
      title: "Organic Chemistry",
      domain: "Chemistry",
    };
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Prerequisite readiness fixture.",
      nodes: [
        {
          id: "queued-polymers",
          title: "Queued Polymer Chemistry",
          domain: "Chemistry",
          level: "Year 2",
          maturity: "catalog-only",
          description: "Not yet authored.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: null,
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [],
    };
    vi.spyOn(api, "course").mockResolvedValue(courseWithPrereqs);

    const { rerender } = render(
      <CourseWorkspace
        id={courseWithPrereqs.id}
        showGradebook={false}
        catalog={[course, organicChemistry, courseWithPrereqs]}
        curriculum={curriculum}
        enrolledCourseIds={["cell-biology"]}
        enrolled={false}
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    const reqHeading = await screen.findByRole("heading", {
      name: "Required course dependencies",
    });
    const reqList = reqHeading.nextElementSibling as HTMLElement;
    const reqItems = within(reqList).getAllByRole("listitem");
    expect(reqItems).toHaveLength(3);

    // 1. Enrolled catalog prerequisite -> link + ✓ Enrolled
    expect(
      within(reqItems[0]).getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toHaveAttribute("href", "#/course/cell-biology");
    const enrolledChip = within(reqItems[0]).getByText("Enrolled");
    expect(enrolledChip).toHaveTextContent("✓ Enrolled");
    expect(enrolledChip).toHaveAttribute("data-satisfied", "true");
    expect(enrolledChip).toHaveClass("is-satisfied");

    // 2. Unenrolled catalog prerequisite -> link + ○ Not yet enrolled
    expect(
      within(reqItems[1]).getByRole("link", { name: "Organic Chemistry" }),
    ).toHaveAttribute("href", "#/course/organic-chemistry");
    const pendingChip = within(reqItems[1]).getByText("Not yet enrolled");
    expect(pendingChip).toHaveTextContent("○ Not yet enrolled");
    expect(pendingChip).toHaveAttribute("data-satisfied", "false");
    expect(pendingChip).toHaveClass("is-pending");

    // 3. Uncataloged queued prerequisite -> plain text (no link) + ○ Not yet enrolled
    expect(within(reqItems[2]).queryByRole("link")).toBeNull();
    expect(reqItems[2]).toHaveTextContent("Queued Polymer Chemistry");
    const queuedChip = within(reqItems[2]).getByText("Not yet enrolled");
    expect(queuedChip).toHaveTextContent("○ Not yet enrolled");
    expect(queuedChip).toHaveAttribute("data-satisfied", "false");

    // Public reader (hasSession=false) does not display enrollment-readiness chips
    rerender(
      <CourseWorkspace
        id={courseWithPrereqs.id}
        showGradebook={false}
        catalog={[course, organicChemistry, courseWithPrereqs]}
        curriculum={curriculum}
        enrolledCourseIds={[]}
        enrolled={false}
        hasSession={false}
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    expect(within(reqList).queryByText(/Enrolled|Not yet enrolled/)).toBeNull();
  });

  it("renders Unlocks next with required downstream readiness chips and recommended follow-on courses", async () => {
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Downstream unlock fixture.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Base course.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "molecular-biology",
          title: "Molecular Biology",
          domain: "Life sciences",
          level: "Year 2",
          maturity: "partial",
          description: "Ready once cell-biology is enrolled.",
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: ["cell-biology"],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "molecular-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "immunology",
          title: "Immunology",
          domain: "Life sciences",
          level: "Year 3",
          maturity: "partial",
          description: "Already enrolled downstream course.",
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "immunology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "biomaterials",
          title: "Biomaterials & Polymer Scaffolds",
          domain: "Bioengineering",
          level: "Year 3",
          maturity: "partial",
          description: "Needs organic chemistry too.",
          prerequisites: {
            course_ids: ["cell-biology", "organic-chemistry"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "biomaterials",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "biophysics",
          title: "Biophysics",
          domain: "Life sciences",
          level: "Year 3",
          maturity: "partial",
          description: "Recommended follow-on.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: ["cell-biology"],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "biophysics",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "queued-bioprinting",
          title: "Queued Bioprinting",
          domain: "Bioengineering",
          level: "Year 4",
          maturity: "catalog-only",
          description: "Catalog-only node must be excluded.",
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: ["cell-biology"],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: null,
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [],
    };
    vi.spyOn(api, "course").mockResolvedValue(course);

    const { rerender } = render(
      <CourseWorkspace
        id={course.id}
        showGradebook={false}
        catalog={[course]}
        curriculum={curriculum}
        enrolledCourseIds={["cell-biology", "immunology"]}
        enrolled={false}
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    const heading = await screen.findByRole("heading", {
      name: "Unlocks next",
    });
    const section = heading.closest("section") as HTMLElement;
    expect(section).toHaveAttribute(
      "aria-labelledby",
      "course-unlocks-next-heading",
    );
    expect(
      within(section).getByRole("heading", {
        name: "Required prerequisite for",
      }),
    ).toBeInTheDocument();

    const requiredList = within(section).getAllByRole("list")[0];
    const items = within(requiredList).getAllByRole("listitem");
    expect(items).toHaveLength(3);

    // Sorted alphabetically: Biomaterials -> Immunology -> Molecular Biology
    expect(
      within(items[0]).getByRole("link", {
        name: "Biomaterials & Polymer Scaffolds",
      }),
    ).toHaveAttribute("href", "#/course/biomaterials");
    const pendingChip = within(items[0]).getByText(
      "1 more prerequisite needed",
    );
    expect(pendingChip).toHaveAttribute("data-unlock-status", "pending");

    expect(
      within(items[1]).getByRole("link", { name: "Immunology" }),
    ).toHaveAttribute("href", "#/course/immunology");
    const enrolledChip = within(items[1]).getByText("Enrolled");
    expect(enrolledChip).toHaveAttribute("data-unlock-status", "enrolled");

    expect(
      within(items[2]).getByRole("link", { name: "Molecular Biology" }),
    ).toHaveAttribute("href", "#/course/molecular-biology");
    const readyChip = within(items[2]).getByText("Ready to enroll");
    expect(readyChip).toHaveAttribute("data-unlock-status", "ready");

    // Catalog-only node excluded
    expect(within(section).queryByText("Queued Bioprinting")).toBeNull();

    // Recommended follow-on disclosure lists Biophysics with status chip (and does not duplicate Molecular Biology)
    const recommendedDetails = section.querySelector(
      "details.course-unlocks-recommended",
    ) as HTMLDetailsElement;
    expect(recommendedDetails).not.toBeNull();
    expect(
      within(recommendedDetails).getByText("Recommended follow-on courses (1)"),
    ).toBeInTheDocument();
    const recItem = within(recommendedDetails)
      .getByRole("link", { name: "Biophysics" })
      .closest("li") as HTMLElement;
    expect(
      within(recItem).getByRole("link", { name: "Biophysics" }),
    ).toHaveAttribute("href", "#/course/biophysics");
    expect(within(recItem).getByText("Ready to enroll")).toHaveAttribute(
      "data-unlock-status",
      "ready",
    );

    // When signed in with 0 enrollments, sole missing self-prereq shows "Enroll in this course first"
    // and 2 missing prereqs shows "2 more prerequisites needed"
    rerender(
      <CourseWorkspace
        id={course.id}
        showGradebook={false}
        catalog={[course]}
        curriculum={curriculum}
        enrolledCourseIds={[]}
        enrolled={false}
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    const updatedItems = within(
      within(section).getAllByRole("list")[0],
    ).getAllByRole("listitem");
    expect(
      within(updatedItems[0]).getByText("2 more prerequisites needed"),
    ).toHaveAttribute("data-unlock-status", "pending");
    expect(
      within(updatedItems[2]).getByText("Enroll in this course first"),
    ).toHaveAttribute("data-unlock-status", "pending");

    // Signed-out reader omits readiness chips while keeping downstream links
    rerender(
      <CourseWorkspace
        id={course.id}
        showGradebook={false}
        catalog={[course]}
        curriculum={curriculum}
        enrolledCourseIds={[]}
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
      within(section).queryByText(
        /Enrolled|Ready to enroll|Enroll in this course first|\d+ more prerequisites? needed/,
      ),
    ).toBeNull();
    expect(
      within(section).getByRole("link", { name: "Molecular Biology" }),
    ).toBeInTheDocument();
  });

  it("links course view tabs and overview sections to course-scoped Study tools and Bench labs", async () => {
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

    const tabs = await screen.findByRole("navigation", {
      name: "Course views",
    });
    const toolsTab = within(tabs).getByRole("link", {
      name: /^Study tools \(\d+\)$/,
    });
    expect(toolsTab).toHaveAttribute("href", "#/tools?course=biophysics");

    const benchTab = within(tabs).getByRole("link", {
      name: /^Bench labs \(\d+\)$/,
    });
    expect(benchTab).toHaveAttribute("href", "#/bench?course=biophysics");

    expect(
      screen.getByRole("link", {
        name: /Filter study tools to Biophysics/,
      }),
    ).toHaveAttribute("href", "#/tools?course=biophysics");
    expect(
      screen.getByRole("link", {
        name: /Filter bench practice to Biophysics/,
      }),
    ).toHaveAttribute("href", "#/bench?course=biophysics");
  });

  it("splits enrolled learner-state fetches by active view (2 on overview, 4 on lesson, gradebook bundle only on gradebook)", async () => {
    const user = userEvent.setup();
    const courseWithLesson: Course = {
      ...course,
      modules: [
        {
          id: "mod-1",
          title: "Module 1",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson One", learning_objective_ids: [] },
          ],
        },
      ],
    };
    const lessonWithQuestion: Lesson = {
      id: "l1",
      title: "Lesson One",
      markdown: "Lesson body text.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [
        {
          id: "q1",
          type: "single_choice",
          prompt: "Pick the first option.",
          options: ["Option A", "Option B"],
          points: 1,
          learning_objective_ids: [],
          assessment_role: "formative",
        },
      ],
      retrieval_cards: [],
    };
    vi.spyOn(api, "course").mockResolvedValue(courseWithLesson);
    vi.spyOn(api, "lesson").mockResolvedValue(lessonWithQuestion);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    const progressSpy = vi.spyOn(api, "progress").mockResolvedValue([]);
    const reviewSpy = vi
      .spyOn(api, "reviewQueue")
      .mockResolvedValue(reviewQueue);
    const notesSpy = vi.spyOn(api, "notes").mockResolvedValue([]);
    const attemptsSpy = vi.spyOn(api, "attempts").mockResolvedValue([]);
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockResolvedValue(gradebook);
    const planSpy = vi
      .spyOn(api, "assessmentPlan")
      .mockResolvedValue(assessmentPlan);
    const submissionsSpy = vi
      .spyOn(api, "gradedSubmissions")
      .mockResolvedValue([]);
    vi.spyOn(api, "attempt").mockResolvedValue({
      id: "att-1",
      course_id: courseWithLesson.id,
      question_id: "q1",
      content_version: courseWithLesson.version,
      response: { response: 0 },
      score: 1,
      effective_score: 1,
      max_score: 1,
      appeal: null,
      result: {
        score: 1,
        max_score: 1,
        correct: true,
        assessment_role: "formative",
        grading_policy_version: "practice-v1",
        feedback: {
          diagnosis: "correct_result_reasoning_not_assessed",
          misconception: null,
          next_step: "Continue.",
          lesson_id: "l1",
          reasoning_assessed: false,
          provisional: false,
        },
      },
      objective_ids: [],
      created_at: "2026-12-26T12:00:00Z",
    });

    // 1. Course overview fetches ONLY progress + reviewQueue (2 requests)
    const { rerender } = render(
      <CourseWorkspace
        id={courseWithLesson.id}
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    await screen.findByRole("progressbar");
    await waitFor(() => {
      expect(progressSpy).toHaveBeenCalledTimes(1);
      expect(reviewSpy).toHaveBeenCalledTimes(1);
    });
    expect(notesSpy).not.toHaveBeenCalled();
    expect(attemptsSpy).not.toHaveBeenCalled();
    expect(gradebookSpy).not.toHaveBeenCalled();
    expect(planSpy).not.toHaveBeenCalled();
    expect(submissionsSpy).not.toHaveBeenCalled();

    // 2. Lesson view adds ONLY notes + attempts (4 total), and submitting does not fetch gradebook
    rerender(
      <CourseWorkspace
        id={courseWithLesson.id}
        lessonId="l1"
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    await screen.findByRole("heading", { name: "Lesson One" });
    await waitFor(() => {
      expect(notesSpy).toHaveBeenCalledTimes(1);
      expect(attemptsSpy).toHaveBeenCalledTimes(1);
    });
    expect(gradebookSpy).not.toHaveBeenCalled();
    expect(planSpy).not.toHaveBeenCalled();
    expect(submissionsSpy).not.toHaveBeenCalled();

    await user.click(screen.getByLabelText("Option A"));
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    await screen.findByText(/1 \/ 1 practice points/);
    expect(gradebookSpy).not.toHaveBeenCalled();

    // 3. Navigating to Gradebook fetches gradebook + assessmentPlan + gradedSubmissions fresh
    rerender(
      <CourseWorkspace
        id={courseWithLesson.id}
        showGradebook
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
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
      await screen.findByText(gradebook.limitations, {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Practice gradebook" }),
    ).toBeInTheDocument();
    expect(gradebookSpy).toHaveBeenCalledTimes(1);
    expect(planSpy).toHaveBeenCalledTimes(1);
    expect(submissionsSpy).toHaveBeenCalledTimes(1);
  });

  it("shows an accessible gradebookError alert with Retry instead of getting stuck loading when gradebook fetch fails", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockRejectedValueOnce(new Error("Gradebook service unavailable"))
      .mockResolvedValueOnce(gradebook);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);

    render(
      <CourseWorkspace
        id={course.id}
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

    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent("Gradebook service unavailable");
    expect(screen.queryByText("Loading saved practice evidence…")).toBeNull();

    const retryButton = screen.getByRole("button", { name: "Retry" });
    expect(alert.contains(retryButton)).toBe(false);
    await user.click(retryButton);
    expect(
      await screen.findByText(gradebook.limitations, {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(gradebookSpy).toHaveBeenCalledTimes(2);
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("clears stale top-level error when re-entering lesson fetches", async () => {
    const courseWithLesson: Course = {
      ...course,
      modules: [
        {
          id: "mod-1",
          title: "Module 1",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson One", learning_objective_ids: [] },
          ],
        },
      ],
    };
    const lessonOne: Lesson = {
      id: "l1",
      title: "Lesson One",
      markdown: "Body text.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [],
      retrieval_cards: [],
    };
    vi.spyOn(api, "course").mockResolvedValue(courseWithLesson);
    vi.spyOn(api, "lesson").mockResolvedValue(lessonOne);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "notes")
      .mockRejectedValueOnce(new Error("Notes temporarily unavailable"))
      .mockResolvedValueOnce([]);

    const { rerender } = render(
      <CourseWorkspace
        id={courseWithLesson.id}
        lessonId="l1"
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Notes temporarily unavailable",
    );

    // Leave lesson view, then re-enter -> stale top-level error clears and notes succeed
    rerender(
      <CourseWorkspace
        id={courseWithLesson.id}
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    rerender(
      <CourseWorkspace
        id={courseWithLesson.id}
        lessonId="l1"
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    await screen.findByRole("heading", { name: "Lesson One" });
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("clears stale gradebook data and shows gradebookError with Retry when revisiting Practice gradebook during a failed refetch", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);

    let resolveInitialGradebook!: (value: Gradebook) => void;
    const initialGradebookPromise = new Promise<Gradebook>((resolve) => {
      resolveInitialGradebook = resolve;
    });
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockReturnValueOnce(initialGradebookPromise)
      .mockRejectedValueOnce(new Error("Gradebook refetch failed"))
      .mockResolvedValueOnce(gradebook);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);

    const { rerender } = render(
      <CourseWorkspace
        id={course.id}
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

    // Loading state uses accessible role="status"
    const loadingEvidence = await screen.findByText(
      "Loading saved practice evidence…",
    );
    expect(loadingEvidence).toHaveAttribute("role", "status");

    await act(async () => {
      resolveInitialGradebook(gradebook);
      await initialGradebookPromise;
    });

    expect(
      await screen.findByText(gradebook.limitations, {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(screen.getByText("Control-selection practice")).toBeInTheDocument();

    // Leave Practice gradebook, then revisit when api.gradebook rejects
    rerender(
      <CourseWorkspace
        id={course.id}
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
    rerender(
      <CourseWorkspace
        id={course.id}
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

    // Stale gradebook & assessment plan are cleared and gradebookError + Retry are shown
    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent("Gradebook refetch failed");
    expect(screen.queryByText(gradebook.limitations)).toBeNull();
    expect(screen.queryByText("Control-selection practice")).toBeNull();

    const retryButton = screen.getByRole("button", { name: "Retry" });
    expect(alert.contains(retryButton)).toBe(false);
    await user.click(retryButton);
    expect(
      await screen.findByText(gradebook.limitations, {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(gradebookSpy).toHaveBeenCalledTimes(3);
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("shows dedicated lessonError alert instead of getting stuck loading even when api.course resolves afterwards", async () => {
    const courseWithLessons: Course = {
      ...course,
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
      ],
    };
    const lessonTwo: Lesson = {
      id: "l2",
      title: "Lesson Two",
      markdown: "Recovered lesson body.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [],
      retrieval_cards: [],
    };

    let resolveCourse!: (value: Course) => void;
    const coursePromise = new Promise<Course>((resolve) => {
      resolveCourse = resolve;
    });
    vi.spyOn(api, "course").mockReturnValueOnce(coursePromise);
    vi.spyOn(api, "lesson")
      .mockRejectedValueOnce(new Error("Lesson package unavailable"))
      .mockResolvedValueOnce(lessonTwo);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);

    const { rerender } = render(
      <CourseWorkspace
        id={courseWithLessons.id}
        lessonId="l1"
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

    // Let api.lesson reject BEFORE api.course resolves
    await act(async () => {
      await Promise.resolve();
    });
    await act(async () => {
      resolveCourse(courseWithLessons);
      await coursePromise;
    });

    // Concurrent isCurrentEnrolled/needsNotes/needsAttempts effects must NOT wipe lessonError
    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent("Lesson package unavailable");
    expect(screen.queryByText("Loading lesson…")).toBeNull();
    expect(
      screen.getByRole("heading", { name: "Lesson unavailable" }),
    ).toBeInTheDocument();

    // Navigating to a valid lesson clears lessonError and loads the lesson
    rerender(
      <CourseWorkspace
        id={courseWithLessons.id}
        lessonId="l2"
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
    expect(
      await screen.findByRole("heading", { name: "Lesson Two" }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("preserves courseError instead of hanging on Loading course across sub-route changes", async () => {
    vi.spyOn(api, "course").mockRejectedValueOnce(
      new Error("Course service temporarily unavailable"),
    );
    vi.spyOn(api, "lesson").mockRejectedValueOnce(new Error("Lesson offline"));

    const { rerender } = render(
      <CourseWorkspace
        id={course.id}
        lessonId="l1"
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

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Course service temporarily unavailable",
    );

    // Switching sub-routes on the same mounted CourseWorkspace must NOT clear courseError
    rerender(
      <CourseWorkspace
        id={course.id}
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

    expect(screen.getByRole("alert")).toHaveTextContent(
      "Course service temporarily unavailable",
    );
    expect(screen.queryByText("Loading course…")).toBeNull();
  });

  it("renders a native transitive prerequisite chain disclosure with tier ordering, clickable links, and visual+text status chips when signed in", async () => {
    const user = userEvent.setup();
    const capstoneCourse: Course = {
      ...course,
      id: "tissue-engineering",
      title: "Tissue Engineering",
      prerequisites: {
        course_ids: ["biomaterials", "cell-biology"],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "Complete biomaterials and cell biology first.",
      },
    };
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Transitive prerequisite chain test map.",
      nodes: [
        {
          id: "general-chemistry",
          title: "General Chemistry",
          domain: "Chemistry",
          level: "Year 1",
          maturity: "partial",
          description: "Foundational chemistry.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "general-chemistry",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Cell biology.",
          prerequisites: {
            course_ids: ["general-chemistry"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "biomaterials",
          title: "Biomaterials & Polymer Scaffolds",
          domain: "Bioengineering",
          level: "Year 3",
          maturity: "partial",
          description: "Scaffold design.",
          prerequisites: {
            course_ids: ["cell-biology"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "biomaterials",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "tissue-engineering",
          title: "Tissue Engineering",
          domain: "Bioengineering",
          level: "Year 4",
          maturity: "partial",
          description: "Capstone course.",
          prerequisites: {
            course_ids: ["biomaterials", "cell-biology"],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "tissue-engineering",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [],
    };
    vi.spyOn(api, "course").mockResolvedValue(capstoneCourse);

    const { container, rerender } = render(
      <CourseWorkspace
        id={capstoneCourse.id}
        showGradebook={false}
        catalog={[course, capstoneCourse]}
        curriculum={curriculum}
        enrolledCourseIds={["general-chemistry"]}
        enrolled={false}
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    await screen.findByRole("heading", { name: "Tissue Engineering" });

    const chainDetails = container.querySelector(
      "details.prereq-chain",
    ) as HTMLDetailsElement | null;
    expect(chainDetails).not.toBeNull();
    const summary = chainDetails!.querySelector("summary") as HTMLElement;
    expect(summary).toHaveTextContent(
      "Prerequisite path (3 courses across 3 tiers)",
    );
    // Accessibility accordion guidance: no heading elements inside <summary>
    expect(summary.querySelector("h1, h2, h3, h4, h5, h6")).toBeNull();

    await user.click(summary);
    expect(chainDetails!.open).toBe(true);

    // Ordered earliest foundation -> intermediate -> immediate prerequisites in forward study order
    const tiers = Array.from(
      chainDetails!.querySelectorAll("li.prereq-chain-tier"),
    );
    expect(tiers).toHaveLength(3);

    expect(tiers[0]).toHaveTextContent("Step 1 of 3 — Earliest foundations");
    expect(
      within(tiers[0] as HTMLElement).getByRole("link", {
        name: "General Chemistry",
      }),
    ).toHaveAttribute("href", "#/course/general-chemistry");
    expect(
      within(tiers[0] as HTMLElement).getByText("Enrolled"),
    ).toHaveTextContent("✓ Enrolled");

    expect(tiers[1]).toHaveTextContent(
      "Step 2 of 3 — Intermediate prerequisites",
    );
    expect(
      within(tiers[1] as HTMLElement).getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toHaveAttribute("href", "#/course/cell-biology");
    expect(
      within(tiers[1] as HTMLElement).getByText("Not yet enrolled"),
    ).toHaveTextContent("○ Not yet enrolled");

    expect(tiers[2]).toHaveTextContent("Step 3 of 3 — Immediate prerequisites");
    expect(
      within(tiers[2] as HTMLElement).getByRole("link", {
        name: "Biomaterials & Polymer Scaffolds",
      }),
    ).toHaveAttribute("href", "#/course/biomaterials");
    expect(
      within(tiers[2] as HTMLElement).getByText("Not yet enrolled"),
    ).toHaveTextContent("○ Not yet enrolled");

    // Signed-out visitors still see links without enrollment status chips
    rerender(
      <CourseWorkspace
        id={capstoneCourse.id}
        showGradebook={false}
        catalog={[course, capstoneCourse]}
        curriculum={curriculum}
        enrolledCourseIds={[]}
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
      within(chainDetails!).queryByText(/Enrolled|Not yet enrolled/),
    ).toBeNull();
    expect(
      within(chainDetails!).getByRole("link", { name: "General Chemistry" }),
    ).toBeInTheDocument();

    // Hidden when the course only has 1 direct prerequisite tier (already listed right above)
    vi.spyOn(api, "course").mockResolvedValue({
      ...course,
      prerequisites: {
        ...course.prerequisites,
        course_ids: ["general-chemistry"],
      },
    });
    rerender(
      <CourseWorkspace
        id={course.id}
        showGradebook={false}
        catalog={[course, capstoneCourse]}
        curriculum={curriculum}
        enrolledCourseIds={[]}
        enrolled={false}
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    await screen.findByRole("heading", {
      name: "Foundations of Cell and Molecular Biology",
    });
    expect(container.querySelector("details.prereq-chain")).toBeNull();

    // Hidden when the course has 0 prerequisites in the curriculum graph
    vi.spyOn(api, "course").mockResolvedValue(capstoneCourse);
    rerender(
      <CourseWorkspace
        id={capstoneCourse.id}
        showGradebook={false}
        catalog={[course, capstoneCourse]}
        curriculum={{ ...curriculum, nodes: [] }}
        enrolledCourseIds={[]}
        enrolled={false}
        hasSession={false}
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    await screen.findByRole("heading", { name: "Tissue Engineering" });
    expect(container.querySelector("details.prereq-chain")).toBeNull();
  });

  it("ignores stale reviewQueue refresh responses when a newer card rating completes first", async () => {
    const user = userEvent.setup();
    const initialQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 2, new: 0, upcoming: 0 },
      due: [
        {
          card_id: "card-1",
          lesson_id: "l1",
          lesson_title: "Lesson One",
          front: "Front of card-1",
          back: "Back of card-1",
          learning_objective_ids: [],
          schedule: null,
          content_changed_since_last_review: false,
        },
        {
          card_id: "card-2",
          lesson_id: "l1",
          lesson_title: "Lesson One",
          front: "Front of card-2",
          back: "Back of card-2",
          learning_objective_ids: [],
          schedule: null,
          content_changed_since_last_review: false,
        },
      ],
    };
    const staleQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 1, new: 0, upcoming: 1 },
      due: [initialQueue.due[1]],
    };
    const newerQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 0, new: 0, upcoming: 2 },
      due: [],
    };
    const lessonWithCards: Lesson = {
      id: "l1",
      title: "Lesson One",
      markdown: "Body text.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [],
      retrieval_cards: [
        {
          id: "card-1",
          front: "Front of card-1",
          back: "Back of card-1",
          learning_objective_ids: [],
        },
        {
          id: "card-2",
          front: "Front of card-2",
          back: "Back of card-2",
          learning_objective_ids: [],
        },
      ],
    };
    const courseWithLesson: Course = {
      ...course,
      modules: [
        {
          id: "mod-1",
          title: "Module 1",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson One", learning_objective_ids: [] },
          ],
        },
      ],
    };

    let resolveFirstQueueRefresh!: (value: ReviewQueue) => void;
    const firstQueueRefresh = new Promise<ReviewQueue>((resolve) => {
      resolveFirstQueueRefresh = resolve;
    });

    vi.spyOn(api, "course").mockResolvedValue(courseWithLesson);
    vi.spyOn(api, "lesson").mockResolvedValue(lessonWithCards);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue")
      .mockResolvedValueOnce(initialQueue)
      .mockReturnValueOnce(firstQueueRefresh)
      .mockResolvedValueOnce(newerQueue);
    vi.spyOn(api, "reviewCard").mockImplementation(
      async (_cid, cardId, rating) => ({
        card_id: cardId,
        lesson_id: "l1",
        rating,
        schedule: {
          policy_version: "retrieval-schedule-v1",
          last_rating: rating,
          review_count: 1,
          repetitions: 1,
          ease: 2.5,
          interval_days: 6,
          due_at: "2026-10-16T12:00:00Z",
          reviewed_at: "2026-10-10T12:00:00Z",
          due: false,
        },
      }),
    );

    render(
      <CourseWorkspace
        id={courseWithLesson.id}
        lessonId="l1"
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    await screen.findByRole("heading", { name: "Lesson One" });
    expect(
      await screen.findByRole("link", { name: "Review queue (2 due)" }),
    ).toBeInTheDocument();

    // Reveal both cards in lesson view and overlap two rateCard calls
    const revealButtons = screen.getAllByText("Reveal answer");
    await user.click(revealButtons[0]);
    await user.click(revealButtons[1]);

    const card1Group = screen.getByRole("group", {
      name: "Rate your recall for card card-1",
    });
    const card2Group = screen.getByRole("group", {
      name: "Rate your recall for card card-2",
    });

    // Trigger card-1 rating (its reviewQueue refresh stays pending), then card-2 rating (resolves immediately to 0 due)
    await user.click(
      within(card1Group).getByRole("button", { name: /^Good:/ }),
    );
    await user.click(
      within(card2Group).getByRole("button", { name: /^Easy:/ }),
    );

    // Newer queue (0 due) is active
    expect(
      await screen.findByRole("link", { name: "Review queue" }),
    ).toBeInTheDocument();

    // Now the stale first refresh (1 due) settles -> must NOT overwrite the newer 0-due snapshot
    await act(async () => {
      resolveFirstQueueRefresh(staleQueue);
      await firstQueueRefresh;
    });
    expect(
      screen.getByRole("link", { name: "Review queue" }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("link", { name: /1 due/ })).toBeNull();
  });

  it("does not let a failed second concurrent rating suppress the first rating's reviewQueue refresh", async () => {
    const user = userEvent.setup();
    const initialQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 2, new: 0, upcoming: 0 },
      due: [
        {
          card_id: "card-1",
          lesson_id: "l1",
          lesson_title: "Lesson One",
          front: "Front of card-1",
          back: "Back of card-1",
          learning_objective_ids: [],
          schedule: null,
          content_changed_since_last_review: false,
        },
        {
          card_id: "card-2",
          lesson_id: "l1",
          lesson_title: "Lesson One",
          front: "Front of card-2",
          back: "Back of card-2",
          learning_objective_ids: [],
          schedule: null,
          content_changed_since_last_review: false,
        },
      ],
    };
    const afterFirstRatingQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 1, new: 0, upcoming: 1 },
      due: [initialQueue.due[1]],
    };
    const lessonWithCards: Lesson = {
      id: "l1",
      title: "Lesson One",
      markdown: "Body text.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [],
      retrieval_cards: [
        {
          id: "card-1",
          front: "Front of card-1",
          back: "Back of card-1",
          learning_objective_ids: [],
        },
        {
          id: "card-2",
          front: "Front of card-2",
          back: "Back of card-2",
          learning_objective_ids: [],
        },
      ],
    };
    const courseWithLesson: Course = {
      ...course,
      modules: [
        {
          id: "mod-1",
          title: "Module 1",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson One", learning_objective_ids: [] },
          ],
        },
      ],
    };

    let resolveFirstQueueRefresh!: (value: ReviewQueue) => void;
    const firstQueueRefresh = new Promise<ReviewQueue>((resolve) => {
      resolveFirstQueueRefresh = resolve;
    });

    vi.spyOn(api, "course").mockResolvedValue(courseWithLesson);
    vi.spyOn(api, "lesson").mockResolvedValue(lessonWithCards);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue")
      .mockResolvedValueOnce(initialQueue)
      .mockReturnValueOnce(firstQueueRefresh);
    vi.spyOn(api, "reviewCard").mockImplementation(
      async (_cid, cardId, rating) => {
        if (cardId === "card-2") {
          throw new Error("Rating card-2 rejected by server.");
        }
        return {
          card_id: cardId,
          lesson_id: "l1",
          rating,
          schedule: {
            policy_version: "retrieval-schedule-v1",
            last_rating: rating,
            review_count: 1,
            repetitions: 1,
            ease: 2.5,
            interval_days: 6,
            due_at: "2026-10-16T12:00:00Z",
            reviewed_at: "2026-10-10T12:00:00Z",
            due: false,
          },
        };
      },
    );

    render(
      <CourseWorkspace
        id={courseWithLesson.id}
        lessonId="l1"
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    await screen.findByRole("heading", { name: "Lesson One" });
    expect(
      await screen.findByRole("link", { name: "Review queue (2 due)" }),
    ).toBeInTheDocument();

    const revealButtons = screen.getAllByText("Reveal answer");
    await user.click(revealButtons[0]);
    await user.click(revealButtons[1]);

    const card1Group = screen.getByRole("group", {
      name: "Rate your recall for card card-1",
    });
    const card2Group = screen.getByRole("group", {
      name: "Rate your recall for card card-2",
    });

    // Trigger card-1 rating (its reviewQueue refresh stays pending), then card-2 rating which rejects
    await user.click(
      within(card1Group).getByRole("button", { name: /^Good:/ }),
    );
    await user.click(
      within(card2Group).getByRole("button", { name: /^Easy:/ }),
    );
    expect(
      await screen.findByText("Rating card-2 rejected by server."),
    ).toBeInTheDocument();

    // First rating's queue refresh settles -> MUST still apply (1 due) because card-2 failed before fetching a queue
    await act(async () => {
      resolveFirstQueueRefresh(afterFirstRatingQueue);
      await firstQueueRefresh;
    });
    expect(
      await screen.findByRole("link", { name: "Review queue (1 due)" }),
    ).toBeInTheDocument();
  });

  it("keeps the fresher reviewQueue snapshot when an earlier card rating resolves on the server after a later rating", async () => {
    const user = userEvent.setup();
    const initialQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 2, new: 0, upcoming: 0 },
      due: [
        {
          card_id: "card-1",
          lesson_id: "l1",
          lesson_title: "Lesson One",
          front: "Front of card-1",
          back: "Back of card-1",
          learning_objective_ids: [],
          schedule: null,
          content_changed_since_last_review: false,
        },
        {
          card_id: "card-2",
          lesson_id: "l1",
          lesson_title: "Lesson One",
          front: "Front of card-2",
          back: "Back of card-2",
          learning_objective_ids: [],
          schedule: null,
          content_changed_since_last_review: false,
        },
      ],
    };
    const intermediateQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 1, new: 0, upcoming: 1 },
      due: [initialQueue.due[0]],
    };
    const freshestQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 0, new: 0, upcoming: 2 },
      due: [],
    };
    const lessonWithCards: Lesson = {
      id: "l1",
      title: "Lesson One",
      markdown: "Body text.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [],
      retrieval_cards: [
        {
          id: "card-1",
          front: "Front of card-1",
          back: "Back of card-1",
          learning_objective_ids: [],
        },
        {
          id: "card-2",
          front: "Front of card-2",
          back: "Back of card-2",
          learning_objective_ids: [],
        },
      ],
    };
    const courseWithLesson: Course = {
      ...course,
      modules: [
        {
          id: "mod-1",
          title: "Module 1",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson One", learning_objective_ids: [] },
          ],
        },
      ],
    };

    let resolveCard1Review!: () => void;
    const card1ReviewPromise = new Promise<void>((resolve) => {
      resolveCard1Review = resolve;
    });
    let resolveCard2Queue!: (value: ReviewQueue) => void;
    const card2QueuePromise = new Promise<ReviewQueue>((resolve) => {
      resolveCard2Queue = resolve;
    });

    vi.spyOn(api, "course").mockResolvedValue(courseWithLesson);
    vi.spyOn(api, "lesson").mockResolvedValue(lessonWithCards);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue")
      .mockResolvedValueOnce(initialQueue)
      .mockReturnValueOnce(card2QueuePromise)
      .mockResolvedValueOnce(freshestQueue);
    vi.spyOn(api, "reviewCard").mockImplementation(
      async (_cid, cardId, rating) => {
        if (cardId === "card-1") {
          await card1ReviewPromise;
        }
        return {
          card_id: cardId,
          lesson_id: "l1",
          rating,
          schedule: {
            policy_version: "retrieval-schedule-v1",
            last_rating: rating,
            review_count: 1,
            repetitions: 1,
            ease: 2.5,
            interval_days: 6,
            due_at: "2026-10-16T12:00:00Z",
            reviewed_at: "2026-10-10T12:00:00Z",
            due: false,
          },
        };
      },
    );

    render(
      <CourseWorkspace
        id={courseWithLesson.id}
        lessonId="l1"
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    await screen.findByRole("heading", { name: "Lesson One" });
    expect(
      await screen.findByRole("link", { name: "Review queue (2 due)" }),
    ).toBeInTheDocument();

    const revealButtons = screen.getAllByText("Reveal answer");
    await user.click(revealButtons[0]);
    await user.click(revealButtons[1]);

    const card1Group = screen.getByRole("group", {
      name: "Rate your recall for card card-1",
    });
    const card2Group = screen.getByRole("group", {
      name: "Rate your recall for card card-2",
    });

    // Click card-1 first (its reviewCard stays pending on server), then card-2 (resolves first on server -> fetches intermediate queue)
    await user.click(
      within(card1Group).getByRole("button", { name: /^Good:/ }),
    );
    await user.click(
      within(card2Group).getByRole("button", { name: /^Easy:/ }),
    );

    // Now card-1 finishes on server AFTER card-2 -> fetches freshest 0-due snapshot
    await act(async () => {
      resolveCard1Review();
      await card1ReviewPromise;
    });
    expect(
      await screen.findByRole("link", { name: "Review queue" }),
    ).toBeInTheDocument();

    // Card-2's older intermediate queue (1 due) settles late -> MUST NOT overwrite the fresher 0-due snapshot
    await act(async () => {
      resolveCard2Queue(intermediateQueue);
      await card2QueuePromise;
    });
    expect(
      screen.getByRole("link", { name: "Review queue" }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("link", { name: /1 due/ })).toBeNull();
  });

  it("shows a visible reviewError alert with Retry loading queue above ReviewQueueView when queue refresh fails after a saved rating, and recovers on retry", async () => {
    const user = userEvent.setup();
    const initialQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 1, new: 0, upcoming: 0 },
      due: [
        {
          card_id: "card-1",
          lesson_id: "l1",
          lesson_title: "Lesson One",
          front: "Front of card-1",
          back: "Back of card-1",
          learning_objective_ids: [],
          schedule: null,
          content_changed_since_last_review: false,
        },
      ],
      new: [],
      upcoming: [],
    };
    const refreshedQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 0, new: 0, upcoming: 1 },
      due: [],
      new: [],
      upcoming: [
        {
          ...initialQueue.due[0],
          schedule: {
            policy_version: "retrieval-schedule-v1",
            last_rating: "good",
            review_count: 1,
            repetitions: 1,
            ease: 2.5,
            interval_days: 6,
            due_at: "2026-10-16T12:00:00Z",
            reviewed_at: "2026-10-10T12:00:00Z",
            due: false,
          },
        },
      ],
    };

    let resolveRetry!: (value: ReviewQueue) => void;
    const retryPromise = new Promise<ReviewQueue>((resolve) => {
      resolveRetry = resolve;
    });

    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    const queueSpy = vi
      .spyOn(api, "reviewQueue")
      .mockResolvedValueOnce(initialQueue)
      .mockRejectedValueOnce(new Error("Queue refresh timed out."))
      .mockReturnValueOnce(retryPromise);
    vi.spyOn(api, "reviewCard").mockResolvedValueOnce({
      card_id: "card-1",
      lesson_id: "l1",
      rating: "good",
      schedule: refreshedQueue.upcoming[0].schedule!,
    });

    render(
      <CourseWorkspace
        id={course.id}
        showGradebook={false}
        showReview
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

    expect(await screen.findByText("Front of card-1")).toBeInTheDocument();
    await user.click(screen.getByText("Reveal answer"));
    await user.click(screen.getByRole("button", { name: /^Good:/ }));

    // Partial-completion alert renders visibly above ReviewQueueView with stale-queue context and Retry loading queue
    const alert = await screen.findByRole("alert");
    const errorBox = alert.closest(".review-queue-error") as HTMLElement;
    expect(errorBox).not.toBeNull();
    expect(errorBox).toHaveClass("error");
    expect(alert).toHaveTextContent(
      /Could not refresh the review queue \(cards shown below may be out of date\): Queue refresh timed out\./,
    );
    const reviewHeading = screen.getByRole("heading", {
      name: "Spaced retrieval review",
    });
    expect(
      errorBox.compareDocumentPosition(reviewHeading) &
        Node.DOCUMENT_POSITION_FOLLOWING,
    ).toBeTruthy();

    // Clicking Retry loading queue keeps focusable button with aria-disabled="true", suppresses duplicate clicks, updates queue, and restores focus to #review-queue-heading
    const retryButton = within(errorBox).getByRole("button", {
      name: "Retry loading queue",
    });
    expect(retryButton).toHaveAttribute("aria-disabled", "false");
    await user.click(retryButton);
    expect(queueSpy).toHaveBeenCalledTimes(3);
    const retryingButton = within(errorBox).getByRole("button", {
      name: "Retrying…",
    });
    expect(retryingButton).toHaveAttribute("aria-disabled", "true");
    expect(retryingButton).not.toBeDisabled();
    expect(retryingButton).toHaveFocus();
    // Clicking again while aria-disabled="true" must not fire a second request
    await user.click(retryingButton);
    expect(queueSpy).toHaveBeenCalledTimes(3);

    await act(async () => {
      resolveRetry(refreshedQueue);
      await retryPromise;
    });
    expect(
      await screen.findByText(
        "0 due now · 0 not yet reviewed · 1 scheduled later",
      ),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();
    await waitFor(() => {
      expect(document.getElementById("review-queue-heading")).toHaveFocus();
    });
  });

  it("ignores in-flight reviewCard and retryReviewQueue responses after switching to another course (courseEpochRef isolation)", async () => {
    const user = userEvent.setup();
    const courseA: Course = {
      ...course,
      id: "course-a",
      title: "Course A",
    };
    const courseB: Course = {
      ...course,
      id: "course-b",
      title: "Course B",
    };

    const queueA: ReviewQueue = {
      ...reviewQueue,
      course_id: "course-a",
      content_version: courseA.version,
      counts: { due: 1, new: 0, upcoming: 0 },
      due: [
        {
          card_id: "card-a1",
          lesson_id: "l1",
          lesson_title: "Lesson A1",
          front: "Front of Course A card",
          back: "Back of Course A card",
          learning_objective_ids: [],
          schedule: {
            policy_version: "retrieval-schedule-v1",
            last_rating: "good",
            review_count: 1,
            repetitions: 1,
            ease: 2.5,
            interval_days: 1,
            due_at: "2026-10-10T12:00:00Z",
            reviewed_at: "2026-10-09T12:00:00Z",
            due: true,
          },
          content_changed_since_last_review: false,
        },
      ],
      new: [],
      upcoming: [],
    };
    const queueB: ReviewQueue = {
      ...reviewQueue,
      course_id: "course-b",
      content_version: courseB.version,
      counts: { due: 1, new: 0, upcoming: 0 },
      due: [
        {
          card_id: "card-b1",
          lesson_id: "l1",
          lesson_title: "Lesson B1",
          front: "Front of Course B card",
          back: "Back of Course B card",
          learning_objective_ids: [],
          schedule: {
            policy_version: "retrieval-schedule-v1",
            last_rating: "good",
            review_count: 1,
            repetitions: 1,
            ease: 2.5,
            interval_days: 1,
            due_at: "2026-10-10T12:00:00Z",
            reviewed_at: "2026-10-09T12:00:00Z",
            due: true,
          },
          content_changed_since_last_review: false,
        },
      ],
      new: [],
      upcoming: [],
    };

    let resolveCourseARate!: (value: {
      card_id: string;
      lesson_id: string;
      rating: "good";
      schedule: NonNullable<ReviewQueue["due"][number]["schedule"]>;
    }) => void;
    const deferredRateA = new Promise<{
      card_id: string;
      lesson_id: string;
      rating: "good";
      schedule: NonNullable<ReviewQueue["due"][number]["schedule"]>;
    }>((resolve) => {
      resolveCourseARate = resolve;
    });

    let rejectCourseARetry!: (reason: Error) => void;
    const deferredRetryA = new Promise<ReviewQueue>((_resolve, reject) => {
      rejectCourseARetry = reject;
    });

    let resolveCourseBRetry!: (value: ReviewQueue) => void;
    const deferredRetryB = new Promise<ReviewQueue>((resolve) => {
      resolveCourseBRetry = resolve;
    });

    vi.spyOn(api, "course").mockImplementation(async (courseId) =>
      courseId === "course-a" ? courseA : courseB,
    );
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    let courseAMode: "ok" | "fail" | "defer" = "ok";
    let courseBMode: "ok" | "fail" | "defer" = "ok";
    const queueSpy = vi
      .spyOn(api, "reviewQueue")
      .mockImplementation(async (courseId) => {
        if (courseId === "course-a") {
          if (courseAMode === "fail") {
            throw new Error("Course A transient error");
          }
          if (courseAMode === "defer") {
            return deferredRetryA;
          }
          return queueA;
        }
        if (courseBMode === "fail") {
          throw new Error("Course B transient error");
        }
        if (courseBMode === "defer") {
          return deferredRetryB;
        }
        return queueB;
      });
    const reviewCardSpy = vi
      .spyOn(api, "reviewCard")
      .mockReturnValueOnce(deferredRateA);

    const { rerender } = render(
      <CourseWorkspace
        id={courseA.id}
        showGradebook={false}
        showReview
        enrollmentVersion={courseA.version}
        catalog={[courseA, courseB]}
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
      await screen.findByText("Front of Course A card"),
    ).toBeInTheDocument();
    await user.click(screen.getByText("Reveal answer"));
    await user.click(screen.getByRole("button", { name: /^Good:/ }));
    expect(reviewCardSpy).toHaveBeenCalledTimes(1);
    expect(reviewCardSpy).toHaveBeenCalledWith(
      "course-a",
      "card-a1",
      "good",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );

    // Switch to Course B while Course A's api.reviewCard is still in flight
    rerender(
      <CourseWorkspace
        id={courseB.id}
        showGradebook={false}
        showReview
        enrollmentVersion={courseB.version}
        catalog={[courseA, courseB]}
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
      await screen.findByText("Front of Course B card"),
    ).toBeInTheDocument();

    const courseACallsBeforeResolve = queueSpy.mock.calls.filter(
      ([cid]) => cid === "course-a",
    ).length;

    // Settling Course A's deferred reviewCard must NOT call api.reviewQueue("course-a") or overwrite Course B
    resolveCourseARate({
      card_id: "card-a1",
      lesson_id: "l1",
      rating: "good",
      schedule: queueA.due[0].schedule!,
    });
    await act(async () => {
      await deferredRateA;
    });
    expect(
      queueSpy.mock.calls.filter(([cid]) => cid === "course-a"),
    ).toHaveLength(courseACallsBeforeResolve);
    expect(screen.getByText("Front of Course B card")).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();

    // Switch back to Course A with failing reviewQueue -> shows Retry loading queue, start deferred retry, then switch to Course B with an active retry of its own
    courseAMode = "fail";
    rerender(
      <CourseWorkspace
        id={courseA.id}
        showGradebook={false}
        showReview
        enrollmentVersion={courseA.version}
        catalog={[courseA, courseB]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Course A transient error",
    );
    const courseACallsBeforeRetry = queueSpy.mock.calls.filter(
      ([cid]) => cid === "course-a",
    ).length;
    courseAMode = "defer";
    await user.click(
      screen.getByRole("button", { name: "Retry loading queue" }),
    );
    expect(
      queueSpy.mock.calls.filter(([cid]) => cid === "course-a"),
    ).toHaveLength(courseACallsBeforeRetry + 1);

    courseBMode = "fail";
    rerender(
      <CourseWorkspace
        id={courseB.id}
        showGradebook={false}
        showReview
        enrollmentVersion={courseB.version}
        catalog={[courseA, courseB]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Course B transient error",
    );
    courseBMode = "defer";
    await user.click(
      screen.getByRole("button", { name: "Retry loading queue" }),
    );
    const courseBRetryingBtn = screen.getByRole("button", {
      name: "Retrying…",
    });
    expect(courseBRetryingBtn).toHaveAttribute("aria-disabled", "true");

    // Rejecting Course A's stale deferred retry must neither overwrite Course B's alert nor clear Course B's active Retrying state
    rejectCourseARetry(new Error("Stale Course A retry failure"));
    await act(async () => {
      await deferredRetryA.catch(() => {});
    });
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Course B transient error",
    );
    expect(screen.getByRole("alert")).not.toHaveTextContent(
      "Stale Course A retry failure",
    );
    expect(screen.getByRole("button", { name: "Retrying…" })).toHaveAttribute(
      "aria-disabled",
      "true",
    );

    // Completing Course B's active retry recovers cleanly
    await act(async () => {
      resolveCourseBRetry(queueB);
      await deferredRetryB;
    });
    expect(
      await screen.findByText("Front of Course B card"),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("keeps a graded assignment opened from the Assessment Plan mounted with score and feedback after submission refreshes the plan", async () => {
    const user = userEvent.setup();
    const initialPlan: AssessmentPlan = {
      ...assessmentPlan,
      grading_mode: "graded-course",
      course_grade_status: "configured_no_submissions",
      assessments: [
        {
          id: "homework-1",
          title: "Control analysis",
          type: "homework",
          mode: "graded",
          category_id: "homework",
          week: 1,
          points: 2,
          item_count: 1,
          objective_count: 1,
          release_at: null,
          due_at: null,
          attempt_limit: 2,
          attempt_scoring: "highest",
          schedule_status: "open",
        },
      ],
    };
    const refreshedPlan: AssessmentPlan = {
      ...initialPlan,
      course_grade_status: "configured_with_submissions",
    };
    const savedSubmission: GradedSubmission = {
      id: "submission-1",
      course_id: course.id,
      assessment_id: "homework-1",
      content_version: course.version,
      attempt_number: 1,
      responses: { choice: { response: 0 } },
      results: [
        {
          question_id: "choice",
          score: 2,
          max_score: 2,
          feedback: {
            diagnosis: "correct_result_reasoning_not_assessed",
            hint: "Match delivery conditions.",
            misconception: null,
            next_step: "Compare the matched control with the treatment arm.",
            lesson_id: "lesson-one",
            reasoning_assessed: false,
            provisional: false,
          },
        },
      ],
      score: 2,
      effective_score: 2,
      max_score: 2,
      score_percent: 100,
      effective_score_percent: 100,
      submitted_at: "2026-10-06T12:00:00Z",
      appeal: null,
    };

    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "gradebook").mockResolvedValue(gradebook);
    const planSpy = vi
      .spyOn(api, "assessmentPlan")
      .mockResolvedValueOnce(initialPlan)
      .mockResolvedValue(refreshedPlan);
    vi.spyOn(api, "gradedSubmissions")
      .mockResolvedValueOnce([])
      .mockResolvedValue([savedSubmission]);
    vi.spyOn(api, "gradedAssessment").mockResolvedValue({
      course_id: course.id,
      assessment_id: "homework-1",
      title: "Control analysis",
      content_version: course.version,
      points: 2,
      attempts_used: 0,
      attempt_limit: 2,
      schedule_status: "open",
      questions: [
        {
          id: "choice",
          type: "single_choice",
          prompt: "Select the matched control.",
          options: ["Vehicle", "Active drug"],
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
        },
      ],
    });
    vi.spyOn(api, "submitGradedAssessment").mockResolvedValue(savedSubmission);

    const { rerender } = render(
      <CourseWorkspace
        id={course.id}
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

    const openButton = await screen.findByRole(
      "button",
      { name: "Open assignment" },
      { timeout: 5000 },
    );
    await user.click(openButton);

    expect(window.location.hash).toBe(
      "#/course/cell-biology/gradebook/assessment/homework-1",
    );

    const assignmentRegion = await screen.findByRole("region", {
      name: "Graded assignment",
    });
    expect(
      await within(assignmentRegion).findByText("Select the matched control."),
    ).toBeInTheDocument();

    await user.click(
      within(assignmentRegion).getByRole("radio", { name: "Vehicle" }),
    );
    await user.click(
      within(assignmentRegion).getByRole("button", {
        name: "Submit assignment",
      }),
    );

    await waitFor(() => expect(planSpy).toHaveBeenCalledTimes(2));

    // Even after refreshAfterGradedSubmission updates assessmentPlan while assessmentId prop
    // remains undefined, GradedAssessment stays mounted with score, feedback, and appeal controls.
    const persistedRegion = screen.getByRole("region", {
      name: "Graded assignment",
    });
    expect(
      await within(persistedRegion).findByRole("heading", {
        name: "Attempt 1: 2 / 2 points",
      }),
    ).toBeInTheDocument();
    expect(persistedRegion).toHaveTextContent(
      "Compare the matched control with the treatment arm.",
    );
    expect(persistedRegion).toHaveTextContent("attempts used: 1 of 2");
    expect(
      within(persistedRegion).getByLabelText("Request human review"),
    ).toBeInTheDocument();

    // Leaving the gradebook clears the locally opened assignment cleanly
    rerender(
      <CourseWorkspace
        id={course.id}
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
    rerender(
      <CourseWorkspace
        id={course.id}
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
      await screen.findByRole("button", { name: "Open assignment" }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("region", { name: "Graded assignment" }),
    ).toBeNull();
  });

  it("demotes syllabus headings inside <h2>Syllabus</h2> so only one <h1> exists on the page and omits aria-pressed on action-verb bookmark button", async () => {
    const courseWithH1Syllabus: Course = {
      ...course,
      syllabus_markdown:
        "# Foundations of Cell and Molecular Biology\n\n## Weekly Overview\n\nDetailed syllabus notes.",
    };
    vi.spyOn(api, "course").mockResolvedValue(courseWithH1Syllabus);

    const { container } = render(
      <CourseWorkspace
        id={course.id}
        showGradebook={false}
        catalog={[courseWithH1Syllabus]}
        enrolled={false}
        hasSession
        bookmarked
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    await screen.findByText("Detailed syllabus notes.");
    expect(container.querySelectorAll("h1")).toHaveLength(1);
    expect(
      screen.getByRole("heading", {
        name: "Foundations of Cell and Molecular Biology",
        level: 3,
      }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Weekly Overview", level: 4 }),
    ).toBeInTheDocument();
    const bookmarkBtn = screen.getByRole("button", { name: "Remove bookmark" });
    expect(bookmarkBtn).not.toHaveAttribute("aria-pressed");
  });

  it("keeps gradebook intact and refreshes it instead of wiping to null when switching to gradebook while a practice attempt is in flight", async () => {
    const user = userEvent.setup();
    const courseWithLesson: Course = {
      ...course,
      modules: [
        {
          id: "mod-1",
          title: "Module 1",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson One", learning_objective_ids: [] },
          ],
        },
      ],
    };
    const lessonWithQuestion: Lesson = {
      id: "l1",
      title: "Lesson One",
      markdown: "Lesson body text.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [
        {
          id: "q1",
          type: "single_choice",
          prompt: "Pick the first option.",
          options: ["Option A", "Option B"],
          points: 1,
          learning_objective_ids: [],
          assessment_role: "formative",
        },
      ],
      retrieval_cards: [],
    };
    vi.spyOn(api, "course").mockResolvedValue(courseWithLesson);
    vi.spyOn(api, "lesson").mockResolvedValue(lessonWithQuestion);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockResolvedValueOnce(gradebook)
      .mockResolvedValueOnce({ ...gradebook, attempt_count: 1, score: 1 });
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);

    let resolveAttempt!: (
      value: Awaited<ReturnType<typeof api.attempt>>,
    ) => void;
    vi.spyOn(api, "attempt").mockImplementation(
      () =>
        new Promise((resolve) => {
          resolveAttempt = resolve;
        }),
    );

    const { rerender } = render(
      <CourseWorkspace
        id={courseWithLesson.id}
        lessonId="l1"
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    await screen.findByRole("heading", { name: "Lesson One" });
    await user.click(screen.getByLabelText("Option A"));
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );

    // Switch to Practice gradebook while api.attempt is still in flight
    rerender(
      <CourseWorkspace
        id={courseWithLesson.id}
        showGradebook
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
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
      await screen.findByText(gradebook.limitations, {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(gradebookSpy).toHaveBeenCalledTimes(1);

    // Resolving the earlier lesson attempt must NOT wipe gradebook to null; it refreshes cleanly
    await act(async () => {
      resolveAttempt({
        id: "att-in-flight",
        course_id: courseWithLesson.id,
        question_id: "q1",
        content_version: courseWithLesson.version,
        response: { response: 0 },
        score: 1,
        effective_score: 1,
        max_score: 1,
        appeal: null,
        result: {
          score: 1,
          max_score: 1,
          correct: true,
          assessment_role: "formative",
          grading_policy_version: "practice-v1",
          feedback: {
            diagnosis: "correct_result_reasoning_not_assessed",
            misconception: null,
            next_step: "Continue.",
            lesson_id: "l1",
            reasoning_assessed: false,
            provisional: false,
          },
        },
        objective_ids: [],
        created_at: "2026-12-26T12:00:00Z",
      });
    });

    await waitFor(() => expect(gradebookSpy).toHaveBeenCalledTimes(2));
    expect(screen.getByText(gradebook.limitations)).toBeInTheDocument();
  });

  it("aborts in-flight fetches on course switch without AbortError alerts, ignores late course-A attempts, and retains PracticeAssessmentView on background gradebook refresh failure", async () => {
    const user = userEvent.setup({ delay: null });
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    const courseA: Course = {
      ...course,
      id: "course-a",
      title: "Course Alpha",
      modules: [
        {
          id: "mod-a",
          title: "Module A",
          source_ids: [],
          lessons: [
            { id: "la-1", title: "Alpha Lesson", learning_objective_ids: [] },
          ],
        },
      ],
    };
    const courseB: Course = {
      ...course,
      id: "course-b",
      title: "Course Beta",
      modules: [],
    };
    const courseBPlan: AssessmentPlan = {
      ...assessmentPlan,
      course_id: courseB.id,
      assessments: [
        {
          ...assessmentPlan.assessments[0],
          id: "beta-practice",
          title: "Beta practice set",
        },
      ],
    };
    const courseBGradebook: Gradebook = {
      ...gradebook,
      course_id: courseB.id,
      limitations: "Beta gradebook remains intact during transient failures.",
    };

    const abortedSignals: AbortSignal[] = [];
    const rejectOnAbort = <T,>(signal?: AbortSignal) =>
      new Promise<T>((_resolve, reject) => {
        if (!signal) return;
        abortedSignals.push(signal);
        signal.addEventListener("abort", () => {
          reject(new DOMException("Aborted", "AbortError"));
        });
      });

    vi.spyOn(api, "course").mockImplementation(async (id) =>
      id === courseB.id ? courseB : courseA,
    );
    vi.spyOn(api, "lesson").mockImplementation((id, _lessonId, options) => {
      if (id === courseA.id) {
        return Promise.resolve({
          id: "la-1",
          title: "Alpha Lesson",
          markdown: "Alpha reading.",
          learning_objective_ids: [],
          source_ids: [],
          worked_example: "",
          questions: [
            {
              id: "qa-1",
              type: "single_choice",
              prompt: "Alpha question",
              options: ["Yes", "No"],
              points: 1,
              learning_objective_ids: [],
              assessment_role: "formative",
            },
          ],
          retrieval_cards: [],
        });
      }
      return rejectOnAbort(options?.signal);
    });
    vi.spyOn(api, "archivedCourseVersions").mockImplementation(
      (id, options) => {
        if (id === courseA.id) return rejectOnAbort(options?.signal);
        return Promise.reject(new ApiError("Versions unavailable", 503));
      },
    );
    vi.spyOn(api, "reviewQueue").mockImplementation((id, options) =>
      id === courseA.id
        ? rejectOnAbort(options?.signal)
        : Promise.resolve({ ...reviewQueue, course_id: courseB.id }),
    );
    vi.spyOn(api, "progress").mockImplementation((id, options) =>
      id === courseA.id ? rejectOnAbort(options?.signal) : Promise.resolve([]),
    );
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    const planSpy = vi
      .spyOn(api, "assessmentPlan")
      .mockResolvedValue(courseBPlan);
    const gradedSubsSpy = vi
      .spyOn(api, "gradedSubmissions")
      .mockResolvedValue([]);
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockResolvedValueOnce(courseBGradebook)
      .mockRejectedValueOnce(new Error("Transient gradebook timeout"));
    vi.spyOn(api, "practiceAssessment").mockResolvedValue({
      course_id: courseB.id,
      assessment_id: "beta-practice",
      title: "Beta practice set",
      content_version: courseB.version,
      points: 1,
      questions: [
        {
          id: "qb-1",
          type: "single_choice",
          prompt: "Beta practice question",
          options: ["First", "Second"],
          points: 1,
          learning_objective_ids: [],
          assessment_role: "formative",
        },
      ],
    });

    let resolveCourseAAttempt!: (
      value: Awaited<ReturnType<typeof api.attempt>>,
    ) => void;
    const attemptSpy = vi
      .spyOn(api, "attempt")
      .mockImplementationOnce(
        () =>
          new Promise((resolve) => {
            resolveCourseAAttempt = resolve;
          }),
      )
      .mockResolvedValueOnce({
        id: "att-b-1",
        course_id: courseB.id,
        question_id: "qb-1",
        content_version: courseB.version,
        response: { response: 0 },
        score: 1,
        effective_score: 1,
        max_score: 1,
        appeal: null,
        result: {
          score: 1,
          max_score: 1,
          correct: true,
          assessment_role: "formative",
          grading_policy_version: "practice-v1",
          feedback: {
            diagnosis: "correct_result_reasoning_not_assessed",
            misconception: null,
            next_step: "Next.",
            lesson_id: null,
            reasoning_assessed: false,
            provisional: false,
          },
        },
        objective_ids: [],
        created_at: "2026-12-26T12:00:00Z",
      });

    const { rerender } = render(
      <CourseWorkspace
        id={courseA.id}
        lessonId="la-1"
        showGradebook={false}
        enrollmentVersion={courseA.version}
        catalog={[courseA, courseB]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    await screen.findByRole("heading", { name: "Alpha Lesson" });
    await user.click(screen.getByLabelText("Yes"));
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(attemptSpy).toHaveBeenCalledTimes(1);

    // Switch to Course B Practice gradebook while Course A fetches + attempt are still in flight
    rerender(
      <CourseWorkspace
        id={courseB.id}
        assessmentId="beta-practice"
        showGradebook
        enrollmentVersion={courseB.version}
        catalog={[courseA, courseB]}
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
        { name: "Beta practice set" },
        { timeout: 10000 },
      ),
    ).toBeInTheDocument();
    expect(screen.getByText(courseBGradebook.limitations)).toBeInTheDocument();
    expect(abortedSignals.length).toBeGreaterThanOrEqual(3);
    expect(abortedSignals.every((signal) => signal.aborted)).toBe(true);
    // AbortErrors must NOT flash any role="alert"
    expect(screen.queryByRole("alert")).toBeNull();
    // Non-abort archivedCourseVersions failure logs sanitized status only
    expect(warnSpy).toHaveBeenCalledWith(
      "Unable to load archived course versions",
      503,
    );

    // Late resolution of Course A's attempt must NOT trigger a Course B gradebook refresh
    await act(async () => {
      resolveCourseAAttempt({
        id: "att-a-stale",
        course_id: courseA.id,
        question_id: "qa-1",
        content_version: courseA.version,
        response: { response: 0 },
        score: 1,
        effective_score: 1,
        max_score: 1,
        appeal: null,
        result: {
          score: 1,
          max_score: 1,
          correct: true,
          assessment_role: "formative",
          grading_policy_version: "practice-v1",
          feedback: {
            diagnosis: "correct_result_reasoning_not_assessed",
            misconception: null,
            next_step: "Next.",
            lesson_id: "la-1",
            reasoning_assessed: false,
            provisional: false,
          },
        },
        objective_ids: [],
        created_at: "2026-12-26T12:00:00Z",
      });
    });
    expect(gradebookSpy).toHaveBeenCalledTimes(1);

    // Submitting inside PracticeAssessmentView triggers ONLY api.gradebook (not plan/submissions),
    // and a transient refresh failure retains both gradebook and mounted PracticeAssessmentView
    await user.click(screen.getByLabelText("First"));
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    await waitFor(() => expect(gradebookSpy).toHaveBeenCalledTimes(2));
    expect(planSpy).toHaveBeenCalledTimes(1);
    expect(gradedSubsSpy).toHaveBeenCalledTimes(1);
    expect(
      screen.getByRole("heading", { name: "Beta practice set" }),
    ).toBeInTheDocument();
    expect(screen.getByText(courseBGradebook.limitations)).toBeInTheDocument();
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Transient gradebook timeout",
    );
  }, 15_000);

  it("defers course-b progress, gradebook, and attempts fetches until api.course('course-b') resolves across a v1-to-v2 switch", async () => {
    const courseA: Course = {
      ...course,
      id: "course-a",
      title: "Course Alpha",
      version: "1.0.0",
    };
    const courseB: Course = {
      ...course,
      id: "course-b",
      title: "Course Beta",
      version: "2.0.0",
    };

    let resolveCourseB!: (value: Course) => void;
    vi.spyOn(api, "course").mockImplementation((id) => {
      if (id === courseB.id) {
        return new Promise<Course>((resolve) => {
          resolveCourseB = resolve;
        });
      }
      return Promise.resolve(courseA);
    });
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    const reviewSpy = vi
      .spyOn(api, "reviewQueue")
      .mockImplementation(async (id) => ({
        ...reviewQueue,
        course_id: id,
        content_version: id === courseB.id ? courseB.version : courseA.version,
      }));
    const progressSpy = vi.spyOn(api, "progress").mockResolvedValue([]);
    const attemptsSpy = vi.spyOn(api, "attempts").mockResolvedValue([]);
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockImplementation(async (id) => ({
        ...gradebook,
        course_id: id,
        limitations:
          id === courseB.id ? "Beta v2 gradebook" : "Alpha v1 gradebook",
      }));
    const planSpy = vi
      .spyOn(api, "assessmentPlan")
      .mockImplementation(async (id) => ({
        ...assessmentPlan,
        course_id: id,
        content_version: id === courseB.id ? courseB.version : courseA.version,
      }));
    const subsSpy = vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);

    const { rerender } = render(
      <CourseWorkspace
        id={courseA.id}
        showGradebook
        enrollmentVersion={courseA.version}
        catalog={[courseA, courseB]}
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
      await screen.findByText("Alpha v1 gradebook", {}, { timeout: 5000 }),
    ).toBeInTheDocument();

    // Switch to course-b (v2) while api.course("course-b") is still pending
    rerender(
      <CourseWorkspace
        id={courseB.id}
        showGradebook
        enrollmentVersion={courseB.version}
        catalog={[courseA, courseB]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    expect(await screen.findByText("Loading course…")).toBeInTheDocument();
    expect(
      progressSpy.mock.calls.filter(([cid]) => cid === courseB.id),
    ).toHaveLength(0);
    expect(
      gradebookSpy.mock.calls.filter(([cid]) => cid === courseB.id),
    ).toHaveLength(0);
    expect(
      attemptsSpy.mock.calls.filter(([cid]) => cid === courseB.id),
    ).toHaveLength(0);
    expect(
      planSpy.mock.calls.filter(([cid]) => cid === courseB.id),
    ).toHaveLength(0);
    expect(
      subsSpy.mock.calls.filter(([cid]) => cid === courseB.id),
    ).toHaveLength(0);
    expect(
      reviewSpy.mock.calls.filter(([cid]) => cid === courseB.id),
    ).toHaveLength(0);

    await act(async () => {
      resolveCourseB(courseB);
    });
    expect(
      await screen.findByText("Beta v2 gradebook", {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(
      progressSpy.mock.calls.filter(([cid]) => cid === courseB.id),
    ).toHaveLength(1);
    expect(
      gradebookSpy.mock.calls.filter(([cid]) => cid === courseB.id),
    ).toHaveLength(1);
    expect(
      attemptsSpy.mock.calls.filter(([cid]) => cid === courseB.id),
    ).toHaveLength(1);
  });

  it("ignores late submitGradedAssessment, saveNote, markProgress, and aborted gradebook refreshes across course switch and unmount", async () => {
    const user = userEvent.setup({ delay: null });
    const courseA: Course = {
      ...course,
      id: "course-a",
      title: "Course Alpha",
      modules: [
        {
          id: "mod-a",
          title: "Module A",
          source_ids: [],
          lessons: [
            { id: "la-1", title: "Alpha Lesson", learning_objective_ids: [] },
          ],
        },
      ],
    };
    const courseB: Course = {
      ...course,
      id: "course-b",
      title: "Course Beta",
      modules: [
        {
          id: "mod-b",
          title: "Module B",
          source_ids: [],
          lessons: [
            { id: "lb-1", title: "Beta Lesson", learning_objective_ids: [] },
          ],
        },
      ],
    };
    const gradedPlanFor = (cid: string): AssessmentPlan => ({
      ...assessmentPlan,
      course_id: cid,
      grading_mode: "graded-course",
      course_grade_status: "configured_no_submissions",
      assessments: [
        {
          id: "hw-1",
          title: `${cid} homework`,
          type: "homework",
          mode: "graded",
          category_id: "homework",
          week: 1,
          points: 2,
          item_count: 1,
          objective_count: 1,
          release_at: null,
          due_at: null,
          attempt_limit: 2,
          attempt_scoring: "highest",
          schedule_status: "open",
        },
      ],
    });
    const submissionA: GradedSubmission = {
      id: "sub-a-1",
      course_id: courseA.id,
      assessment_id: "hw-1",
      content_version: courseA.version,
      attempt_number: 1,
      responses: { choice: { response: 0 } },
      results: [
        {
          question_id: "choice",
          score: 2,
          max_score: 2,
          feedback: {
            diagnosis: "correct_result_reasoning_not_assessed",
            misconception: null,
            next_step: "Done.",
            lesson_id: "la-1",
            reasoning_assessed: false,
            provisional: false,
          },
        },
      ],
      score: 2,
      effective_score: 2,
      max_score: 2,
      score_percent: 100,
      effective_score_percent: 100,
      submitted_at: "2026-12-26T12:00:00Z",
      appeal: null,
    };

    vi.spyOn(api, "course").mockImplementation(async (id) =>
      id === courseB.id ? courseB : courseA,
    );
    vi.spyOn(api, "lesson").mockImplementation(async (_id, lessonId) => ({
      id: lessonId,
      title: lessonId === "lb-1" ? "Beta Lesson" : "Alpha Lesson",
      markdown: "Lesson reading.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [
        {
          id: `${lessonId}:q1`,
          type: "single_choice",
          prompt: "Pick one",
          options: ["One", "Two"],
          points: 1,
          learning_objective_ids: [],
          assessment_role: "formative",
        },
      ],
      retrieval_cards: [],
    }));
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    const planSpy = vi
      .spyOn(api, "assessmentPlan")
      .mockImplementation(async (id) => gradedPlanFor(id));
    const subsSpy = vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);
    vi.spyOn(api, "gradedAssessment").mockImplementation(async (id) => ({
      course_id: id,
      assessment_id: "hw-1",
      title: `${id} homework`,
      content_version: course.version,
      points: 2,
      attempts_used: 0,
      attempt_limit: 2,
      schedule_status: "open",
      questions: [
        {
          id: "choice",
          type: "single_choice",
          prompt: "Select the control.",
          options: ["Vehicle", "Drug"],
          points: 2,
          learning_objective_ids: [],
          assessment_role: "graded",
        },
      ],
    }));

    let resolveNoteA!: (value: Note) => void;
    vi.spyOn(api, "saveNote").mockImplementationOnce(
      () =>
        new Promise<Note>((resolve) => {
          resolveNoteA = resolve;
        }),
    );
    let resolveProgressA!: (value: Progress) => void;
    vi.spyOn(api, "setProgress").mockImplementationOnce(
      () =>
        new Promise<Progress>((resolve) => {
          resolveProgressA = resolve;
        }),
    );

    const refreshSignals: AbortSignal[] = [];
    let deferCourseAGradebookRefresh = false;
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockImplementation((id, options) => {
        if (id === courseA.id && deferCourseAGradebookRefresh) {
          return new Promise<Gradebook>((_resolve, reject) => {
            if (options?.signal) {
              refreshSignals.push(options.signal);
              options.signal.addEventListener("abort", () => {
                reject(new DOMException("Aborted", "AbortError"));
              });
            }
          });
        }
        return Promise.resolve({
          ...gradebook,
          course_id: id,
          limitations: `${id} gradebook`,
        });
      });

    let resolveSubmitA!: (value: GradedSubmission) => void;
    let resolveSubmitUnmount!: (value: GradedSubmission) => void;
    vi.spyOn(api, "submitGradedAssessment")
      .mockImplementationOnce(
        () =>
          new Promise<GradedSubmission>((resolve) => {
            resolveSubmitA = resolve;
          }),
      )
      .mockResolvedValueOnce(submissionA)
      .mockImplementationOnce(
        () =>
          new Promise<GradedSubmission>((resolve) => {
            resolveSubmitUnmount = resolve;
          }),
      );

    // 1. Pending saveNote + markProgress on Course A switched to Course B
    const { rerender, unmount } = render(
      <CourseWorkspace
        id={courseA.id}
        lessonId="la-1"
        showGradebook={false}
        enrollmentVersion={courseA.version}
        catalog={[courseA, courseB]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    await screen.findByRole("heading", { name: "Alpha Lesson" });
    await user.type(
      screen.getByRole("textbox", { name: "Your private note" }),
      "Course A note",
    );
    await user.click(screen.getByRole("button", { name: "Save note" }));
    await user.click(screen.getByRole("button", { name: "Mark as read" }));

    rerender(
      <CourseWorkspace
        id={courseB.id}
        lessonId="lb-1"
        showGradebook={false}
        enrollmentVersion={courseB.version}
        catalog={[courseA, courseB]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    await screen.findByRole("heading", { name: "Beta Lesson" });

    // Resolving Course A's note & progress late must not pollute Course B's note or reading progress
    await act(async () => {
      resolveNoteA({ lesson_id: "la-1", body: "Course A note" });
      resolveProgressA({
        lesson_id: "la-1",
        completed: true,
        evidence: "learner-marked",
      });
    });
    expect(
      screen.getByRole("textbox", { name: "Your private note" }),
    ).toHaveValue("");
    expect(
      screen.getByText("0 marked read. This is self-reported progress."),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();

    // 2. Pending background gradebook refresh + submitGradedAssessment on Course A switched to Course B
    rerender(
      <CourseWorkspace
        id={courseA.id}
        assessmentId="hw-1"
        showGradebook
        enrollmentVersion={courseA.version}
        catalog={[courseA, courseB]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    const regionA = await screen.findByRole("region", {
      name: "Graded assignment",
    });
    await within(regionA).findByText("Select the control.");
    deferCourseAGradebookRefresh = true;

    // Trigger a pending submitGradedAssessment on Course A
    await user.click(within(regionA).getByRole("radio", { name: "Vehicle" }));
    await user.click(
      within(regionA).getByRole("button", { name: "Submit assignment" }),
    );

    // Also start a pending background gradebook refresh via an appeal on a practice attempt? Instead, trigger one via Course B switch after a pending refresh!
    // First switch to Course B while Course A's submitGradedAssessment is still pending
    rerender(
      <CourseWorkspace
        id={courseB.id}
        showGradebook
        enrollmentVersion={courseB.version}
        catalog={[courseA, courseB]}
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
      await screen.findByText("course-b gradebook", {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    const gbCountBeforeLateSubmit = gradebookSpy.mock.calls.length;
    const planCountBeforeLateSubmit = planSpy.mock.calls.length;
    const subsCountBeforeLateSubmit = subsSpy.mock.calls.length;

    await act(async () => {
      resolveSubmitA(submissionA);
    });
    expect(gradebookSpy).toHaveBeenCalledTimes(gbCountBeforeLateSubmit);
    expect(planSpy).toHaveBeenCalledTimes(planCountBeforeLateSubmit);
    expect(subsSpy).toHaveBeenCalledTimes(subsCountBeforeLateSubmit);
    expect(screen.queryByRole("alert")).toBeNull();

    // 3. Pending background gradebook refresh aborts cleanly on course switch without alert
    deferCourseAGradebookRefresh = false;
    rerender(
      <CourseWorkspace
        id={courseA.id}
        showGradebook
        enrollmentVersion={courseA.version}
        catalog={[courseA, courseB]}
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
      await screen.findByText("course-a gradebook", {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Open assignment" }));
    const openRegionA = await screen.findByRole("region", {
      name: "Graded assignment",
    });
    await within(openRegionA).findByText("Select the control.");
    deferCourseAGradebookRefresh = true;
    await user.click(
      within(openRegionA).getByRole("radio", { name: "Vehicle" }),
    );
    await user.click(
      within(openRegionA).getByRole("button", { name: "Submit assignment" }),
    );
    await waitFor(() =>
      expect(refreshSignals.length).toBeGreaterThanOrEqual(1),
    );
    expect(refreshSignals[0].aborted).toBe(false);

    rerender(
      <CourseWorkspace
        id={courseB.id}
        showGradebook
        enrollmentVersion={courseB.version}
        catalog={[courseA, courseB]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    expect(refreshSignals[0].aborted).toBe(true);
    expect(
      await screen.findByText("course-b gradebook", {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();

    // 4. Unmounting while submitGradedAssessment is pending triggers ZERO background GETs on late resolution
    await user.click(screen.getByRole("button", { name: "Open assignment" }));
    const regionB = await screen.findByRole("region", {
      name: "Graded assignment",
    });
    await within(regionB).findByText("Select the control.");
    await user.click(within(regionB).getByRole("radio", { name: "Vehicle" }));
    await user.click(
      within(regionB).getByRole("button", { name: "Submit assignment" }),
    );

    const gbBeforeUnmount = gradebookSpy.mock.calls.length;
    const planBeforeUnmount = planSpy.mock.calls.length;
    const subsBeforeUnmount = subsSpy.mock.calls.length;
    unmount();

    await act(async () => {
      resolveSubmitUnmount({
        ...submissionA,
        id: "sub-b-unmount",
        course_id: courseB.id,
      });
    });
    expect(gradebookSpy).toHaveBeenCalledTimes(gbBeforeUnmount);
    expect(planSpy).toHaveBeenCalledTimes(planBeforeUnmount);
    expect(subsSpy).toHaveBeenCalledTimes(subsBeforeUnmount);
  }, 15_000);

  it("refreshes assessmentPlan, gradedSubmissions, and gradebook after requestGradedAppeal while showGradebook is enabled", async () => {
    const user = userEvent.setup({ delay: null });
    const gradedPlan: AssessmentPlan = {
      ...assessmentPlan,
      grading_mode: "graded-course",
      course_grade_status: "configured_with_submissions",
      assessments: [
        {
          id: "hw-appeal",
          title: "Appeal homework",
          type: "homework",
          mode: "graded",
          category_id: "homework",
          week: 1,
          points: 2,
          item_count: 1,
          objective_count: 1,
          release_at: null,
          due_at: null,
          attempt_limit: 2,
          attempt_scoring: "highest",
          schedule_status: "open",
        },
      ],
    };
    const existingSubmission: GradedSubmission = {
      id: "sub-appeal-1",
      course_id: course.id,
      assessment_id: "hw-appeal",
      content_version: course.version,
      attempt_number: 1,
      responses: { choice: { response: 1 } },
      results: [
        {
          question_id: "choice",
          score: 0,
          max_score: 2,
          feedback: {
            diagnosis: "incorrect_result",
            misconception: null,
            next_step: "Check the control.",
            lesson_id: "lesson-one",
            reasoning_assessed: false,
            provisional: false,
          },
        },
      ],
      score: 0,
      effective_score: 0,
      max_score: 2,
      score_percent: 0,
      effective_score_percent: 0,
      submitted_at: "2026-12-26T12:00:00Z",
      appeal: null,
    };

    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockResolvedValue(gradebook);
    const planSpy = vi
      .spyOn(api, "assessmentPlan")
      .mockResolvedValue(gradedPlan);
    const subsSpy = vi
      .spyOn(api, "gradedSubmissions")
      .mockResolvedValue([existingSubmission]);
    vi.spyOn(api, "gradedAssessment").mockResolvedValue({
      course_id: course.id,
      assessment_id: "hw-appeal",
      title: "Appeal homework",
      content_version: course.version,
      points: 2,
      attempts_used: 1,
      attempt_limit: 2,
      schedule_status: "open",
      questions: [
        {
          id: "choice",
          type: "single_choice",
          prompt: "Select the control.",
          options: ["Vehicle", "Drug"],
          points: 2,
          learning_objective_ids: [],
          assessment_role: "graded",
        },
      ],
    });
    const appealSpy = vi
      .spyOn(api, "requestGradedAppeal")
      .mockResolvedValueOnce({
        id: "graded-appeal-1",
        submission_id: existingSubmission.id,
        course_id: course.id,
        assessment_id: "hw-appeal",
        attempt_number: 1,
        reason: "Please review my selected comparison condition carefully.",
        status: "open",
        decision: null,
        review_note: null,
        original_score: 0,
        effective_score: 0,
        max_score: 2,
        created_at: "2026-12-26T12:05:00Z",
        reviewed_at: null,
      });

    render(
      <CourseWorkspace
        id={course.id}
        assessmentId="hw-appeal"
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

    const appealInput = await screen.findByLabelText("Request human review");
    await user.type(
      appealInput,
      "Please review my selected comparison condition carefully.",
    );
    await user.click(
      screen.getByRole("button", { name: "Send for human review" }),
    );

    await waitFor(() => expect(appealSpy).toHaveBeenCalledTimes(1));
    await waitFor(() => expect(gradebookSpy).toHaveBeenCalledTimes(2));
    await waitFor(() => expect(planSpy).toHaveBeenCalledTimes(2));
    await waitFor(() => expect(subsSpy).toHaveBeenCalledTimes(2));
  });

  it("renders a non-destructive inline gradebook refresh alert with Retry while keeping PracticeAssessmentView mounted and recovers cleanly", async () => {
    const user = userEvent.setup({ delay: null });
    let resolveRetry!: (value: Gradebook) => void;
    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);
    vi.spyOn(api, "practiceAssessment").mockResolvedValue({
      course_id: course.id,
      assessment_id: "practice-one",
      title: "Control-selection practice",
      content_version: course.version,
      points: 1,
      questions: [
        {
          id: "q-practice",
          type: "single_choice",
          prompt: "Choose the control",
          options: ["Vehicle", "Active"],
          points: 1,
          learning_objective_ids: [],
          assessment_role: "formative",
        },
      ],
    });
    vi.spyOn(api, "attempt").mockResolvedValueOnce({
      id: "att-refresh-err",
      course_id: course.id,
      question_id: "q-practice",
      content_version: course.version,
      response: { response: 0 },
      score: 1,
      effective_score: 1,
      max_score: 1,
      appeal: null,
      result: {
        score: 1,
        max_score: 1,
        correct: true,
        assessment_role: "formative",
        grading_policy_version: "practice-v1",
        feedback: {
          diagnosis: "correct_result_reasoning_not_assessed",
          misconception: null,
          next_step: "Next.",
          lesson_id: null,
          reasoning_assessed: false,
          provisional: false,
        },
      },
      objective_ids: [],
      created_at: "2026-12-26T12:00:00Z",
    });
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockResolvedValueOnce(gradebook)
      .mockRejectedValueOnce(new Error("Gradebook service timed out"))
      .mockImplementationOnce(
        () =>
          new Promise<Gradebook>((resolve) => {
            resolveRetry = resolve;
          }),
      );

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
        { name: "Control-selection practice" },
        { timeout: 10000 },
      ),
    ).toBeInTheDocument();

    await user.click(screen.getByLabelText("Vehicle"));
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );

    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent(
      "Your update was saved, but gradebook totals could not refresh: Gradebook service timed out",
    );
    // PracticeAssessmentView and GradebookView both remain mounted
    expect(
      screen.getByRole("heading", { name: "Control-selection practice" }),
    ).toBeInTheDocument();
    expect(screen.getByText(gradebook.limitations)).toBeInTheDocument();

    // Retry button sits outside role="alert", uses aria-disabled + Retrying…, suppresses duplicates, and recovers cleanly
    const retryButton = screen.getByRole("button", { name: "Retry" });
    expect(alert.contains(retryButton)).toBe(false);
    retryButton.focus();
    await user.click(retryButton);
    expect(gradebookSpy).toHaveBeenCalledTimes(3);
    expect(retryButton).toHaveAttribute("aria-disabled", "true");
    expect(retryButton).toHaveTextContent("Retrying…");
    expect(retryButton).toHaveFocus();

    await user.click(retryButton);
    expect(gradebookSpy).toHaveBeenCalledTimes(3);

    await act(async () => {
      resolveRetry({ ...gradebook, score: 1, max_score: 1, attempt_count: 1 });
    });
    await waitFor(() => expect(screen.queryByRole("alert")).toBeNull());
    expect(
      screen.getByText("1 / 1 practice points", { selector: "strong.score" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Control-selection practice" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Course assessment plan", level: 2 }),
    ).toHaveFocus();
  }, 15_000);

  it("retries a failed full refresh after submitGradedAssessment across a repeat failure, re-fetches plan and submissions, and does not steal focus when moved elsewhere", async () => {
    const user = userEvent.setup({ delay: null });
    const initialPlan: AssessmentPlan = {
      ...assessmentPlan,
      grading_mode: "graded-course",
      course_grade_status: "configured_no_submissions",
      assessments: [
        {
          id: "hw-full-retry",
          title: "Full-refresh homework",
          type: "homework",
          mode: "graded",
          category_id: "homework",
          week: 1,
          points: 2,
          item_count: 1,
          objective_count: 1,
          release_at: null,
          due_at: null,
          attempt_limit: 2,
          attempt_scoring: "highest",
          schedule_status: "open",
        },
      ],
    };
    const refreshedPlan: AssessmentPlan = {
      ...initialPlan,
      course_grade_status: "configured_with_submissions",
    };
    const savedSubmission: GradedSubmission = {
      id: "sub-full-retry-1",
      course_id: course.id,
      assessment_id: "hw-full-retry",
      content_version: course.version,
      attempt_number: 1,
      responses: { choice: { response: 0 } },
      results: [
        {
          question_id: "choice",
          score: 2,
          max_score: 2,
          feedback: {
            diagnosis: "correct_result_reasoning_not_assessed",
            hint: "Match controls.",
            misconception: null,
            next_step: "Continue.",
            lesson_id: "lesson-one",
            reasoning_assessed: false,
            provisional: false,
          },
        },
      ],
      score: 2,
      effective_score: 2,
      max_score: 2,
      score_percent: 100,
      effective_score_percent: 100,
      submitted_at: "2026-12-26T12:00:00Z",
      appeal: null,
    };

    let rejectFirstRetry!: (reason: Error) => void;
    let resolveSecondRetry!: (value: Gradebook) => void;

    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "gradedAssessment").mockResolvedValue({
      course_id: course.id,
      assessment_id: "hw-full-retry",
      title: "Full-refresh homework",
      content_version: course.version,
      points: 2,
      attempts_used: 0,
      attempt_limit: 2,
      schedule_status: "open",
      questions: [
        {
          id: "choice",
          type: "single_choice",
          prompt: "Pick the matched control.",
          options: ["Vehicle", "Drug"],
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
        },
      ],
    });
    vi.spyOn(api, "submitGradedAssessment").mockResolvedValueOnce(
      savedSubmission,
    );

    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockResolvedValueOnce(gradebook)
      .mockRejectedValueOnce(new Error("Refresh failed after submission"))
      .mockImplementationOnce(
        () =>
          new Promise<Gradebook>((_resolve, reject) => {
            rejectFirstRetry = reject;
          }),
      )
      .mockImplementationOnce(
        () =>
          new Promise<Gradebook>((resolve) => {
            resolveSecondRetry = resolve;
          }),
      );
    const planSpy = vi
      .spyOn(api, "assessmentPlan")
      .mockResolvedValueOnce(initialPlan)
      .mockResolvedValue(refreshedPlan);
    const subsSpy = vi
      .spyOn(api, "gradedSubmissions")
      .mockResolvedValueOnce([])
      .mockResolvedValue([savedSubmission]);

    render(
      <CourseWorkspace
        id={course.id}
        assessmentId="hw-full-retry"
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

    const assignmentRegion = await screen.findByRole(
      "region",
      { name: "Graded assignment" },
      { timeout: 10000 },
    );
    await within(assignmentRegion).findByText("Pick the matched control.");

    await user.click(
      within(assignmentRegion).getByRole("radio", { name: "Vehicle" }),
    );
    await user.click(
      within(assignmentRegion).getByRole("button", {
        name: "Submit assignment",
      }),
    );

    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent(
      "Your update was saved, but gradebook totals could not refresh: Refresh failed after submission",
    );
    expect(gradebookSpy).toHaveBeenCalledTimes(2);
    expect(planSpy).toHaveBeenCalledTimes(2);
    expect(subsSpy).toHaveBeenCalledTimes(2);

    // Click inline Retry -> fails once; Retry stays mounted with aria-disabled, then re-enables and retains focus while staying in "full" mode
    const retryButton = screen.getByRole("button", { name: "Retry" });
    retryButton.focus();
    await user.click(retryButton);
    expect(gradebookSpy).toHaveBeenCalledTimes(3);
    expect(planSpy).toHaveBeenCalledTimes(3);
    expect(subsSpy).toHaveBeenCalledTimes(3);
    expect(retryButton).toHaveAttribute("aria-disabled", "true");
    expect(retryButton).toHaveTextContent("Retrying…");
    expect(retryButton).toHaveFocus();

    await act(async () => {
      rejectFirstRetry(new Error("Still offline on retry"));
    });
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Your update was saved, but gradebook totals could not refresh: Still offline on retry",
    );
    expect(retryButton).toHaveAttribute("aria-disabled", "false");
    expect(retryButton).toHaveTextContent("Retry");
    expect(retryButton).toHaveFocus();

    // Retry a second time, move focus elsewhere before it resolves, and confirm full re-fetch + no focus stealing
    await user.click(retryButton);
    expect(gradebookSpy).toHaveBeenCalledTimes(4);
    expect(planSpy).toHaveBeenCalledTimes(4);
    expect(subsSpy).toHaveBeenCalledTimes(4);

    const bookmarkButton = screen.getByRole("button", {
      name: "Bookmark course",
    });
    bookmarkButton.focus();
    expect(bookmarkButton).toHaveFocus();

    await act(async () => {
      resolveSecondRetry({
        ...gradebook,
        score: 2,
        max_score: 2,
        attempt_count: 1,
      });
    });
    await waitFor(() => expect(screen.queryByRole("alert")).toBeNull());
    expect(
      screen.getByText("2 / 2 practice points", { selector: "strong.score" }),
    ).toBeInTheDocument();
    expect(bookmarkButton).toHaveFocus();
  }, 15_000);

  it("keeps initial gradebookError Retry mounted with aria-disabled, aborts older needsGradebook loads when runGradebookRefresh starts, and manages recovery focus safely", async () => {
    const user = userEvent.setup({ delay: null });
    let rejectFirstRetry!: (reason: Error) => void;
    let resolveSecondRetry!: (value: Gradebook) => void;
    const loadSignals: AbortSignal[] = [];

    const courseWithLesson: Course = {
      ...course,
      modules: [
        {
          id: "mod-1",
          title: "Module 1",
          source_ids: [],
          lessons: [
            { id: "l1", title: "Lesson One", learning_objective_ids: [] },
          ],
        },
      ],
    };
    const lessonWithQuestion: Lesson = {
      id: "l1",
      title: "Lesson One",
      markdown: "Lesson reading.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [
        {
          id: "q1",
          type: "single_choice",
          prompt: "Choose A",
          options: ["Option A", "Option B"],
          points: 1,
          learning_objective_ids: [],
          assessment_role: "formative",
        },
      ],
      retrieval_cards: [],
    };

    let resolveAttempt!: (
      value: Awaited<ReturnType<typeof api.attempt>>,
    ) => void;
    vi.spyOn(api, "attempt").mockImplementationOnce(
      () =>
        new Promise((resolve) => {
          resolveAttempt = resolve;
        }),
    );

    vi.spyOn(api, "course").mockResolvedValue(courseWithLesson);
    vi.spyOn(api, "lesson").mockResolvedValue(lessonWithQuestion);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);

    let rejectStaleNeedsGradebook!: (reason: Error) => void;
    const gradebookSpy = vi
      .spyOn(api, "gradebook")
      .mockRejectedValueOnce(new Error("Initial gradebook unavailable"))
      .mockImplementationOnce(
        () =>
          new Promise<Gradebook>((_resolve, reject) => {
            rejectFirstRetry = reject;
          }),
      )
      .mockImplementationOnce(
        () =>
          new Promise<Gradebook>((resolve) => {
            resolveSecondRetry = resolve;
          }),
      )
      .mockImplementationOnce(
        (_id, options) =>
          new Promise<Gradebook>((_resolve, reject) => {
            if (options?.signal) loadSignals.push(options.signal);
            rejectStaleNeedsGradebook = reject;
          }),
      )
      .mockResolvedValueOnce({
        ...gradebook,
        score: 1,
        max_score: 1,
        attempt_count: 1,
        limitations: "Fresh post-attempt gradebook",
      });

    const { rerender } = render(
      <CourseWorkspace
        id={courseWithLesson.id}
        showGradebook
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );

    // 1. Accessible initial gradebookError Retry: stays mounted with aria-disabled, retains focus on repeat failure, restores focus on recovery
    const initialAlert = await screen.findByRole("alert");
    expect(initialAlert).toHaveTextContent("Initial gradebook unavailable");
    const retryBtn = screen.getByRole("button", { name: "Retry" });
    expect(initialAlert.contains(retryBtn)).toBe(false);
    retryBtn.focus();
    await user.click(retryBtn);
    expect(gradebookSpy).toHaveBeenCalledTimes(2);
    expect(retryBtn).toHaveAttribute("aria-disabled", "true");
    expect(retryBtn).toHaveTextContent("Retrying…");
    expect(retryBtn).toHaveFocus();
    // Duplicate click suppressed while in flight
    await user.click(retryBtn);
    expect(gradebookSpy).toHaveBeenCalledTimes(2);

    await act(async () => {
      rejectFirstRetry(new Error("Still down"));
    });
    expect(await screen.findByRole("alert")).toHaveTextContent("Still down");
    expect(retryBtn).toHaveAttribute("aria-disabled", "false");
    expect(retryBtn).toHaveTextContent("Retry");
    expect(retryBtn).toHaveFocus();

    await user.click(retryBtn);
    expect(gradebookSpy).toHaveBeenCalledTimes(3);
    await act(async () => {
      resolveSecondRetry(gradebook);
    });
    expect(
      await screen.findByText(gradebook.limitations, {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();
    await waitFor(() => {
      expect(
        screen.getByRole("heading", {
          name: "Course assessment plan",
          level: 2,
        }),
      ).toHaveFocus();
    });

    // 2. Race: switch to lesson, submit pending attempt, switch to gradebook while needsGradebook is pending,
    // then resolve attempt -> runGradebookRefresh aborts older needsGradebook and ignores its late error!
    rerender(
      <CourseWorkspace
        id={courseWithLesson.id}
        lessonId="l1"
        showGradebook={false}
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    await screen.findByRole("heading", { name: "Lesson One" });
    await user.click(screen.getByLabelText("Option A"));
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );

    rerender(
      <CourseWorkspace
        id={courseWithLesson.id}
        showGradebook
        enrollmentVersion={courseWithLesson.version}
        catalog={[courseWithLesson]}
        enrolled
        hasSession
        bookmarked={false}
        sources={[]}
        onEnroll={async () => {}}
        onUpgrade={async () => {}}
        onBookmark={async () => {}}
      />,
    );
    await waitFor(() => expect(loadSignals).toHaveLength(1));
    expect(loadSignals[0].aborted).toBe(false);

    await act(async () => {
      resolveAttempt({
        id: "att-race-1",
        course_id: courseWithLesson.id,
        question_id: "q1",
        content_version: courseWithLesson.version,
        response: { response: 0 },
        score: 1,
        effective_score: 1,
        max_score: 1,
        appeal: null,
        result: {
          score: 1,
          max_score: 1,
          correct: true,
          assessment_role: "formative",
          grading_policy_version: "practice-v1",
          feedback: {
            diagnosis: "correct_result_reasoning_not_assessed",
            misconception: null,
            next_step: "Next.",
            lesson_id: "l1",
            reasoning_assessed: false,
            provisional: false,
          },
        },
        objective_ids: [],
        created_at: "2026-12-26T12:00:00Z",
      });
    });

    // Older needsGradebook signal is aborted and newer refresh renders cleanly
    expect(loadSignals[0].aborted).toBe(true);
    expect(
      await screen.findByText("Fresh post-attempt gradebook"),
    ).toBeInTheDocument();

    // Even if the stale needsGradebook promise rejects with a non-abort error late, it must NOT overwrite or flash an alert
    await act(async () => {
      rejectStaleNeedsGradebook(new Error("Stale needsGradebook failure"));
    });
    expect(
      screen.getByText("Fresh post-attempt gradebook"),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();
  }, 15_000);
});

describe("course workspace review cancellation", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("passes an AbortSignal to api.reviewCard and skips the queue refetch after a cancelled rating", async () => {
    const user = userEvent.setup();
    const initialQueue: ReviewQueue = {
      ...reviewQueue,
      counts: { due: 1, new: 0, upcoming: 0 },
      due: [
        {
          card_id: "card-1",
          lesson_id: "l1",
          lesson_title: "Lesson One",
          front: "Front of card-1",
          back: "Back of card-1",
          learning_objective_ids: [],
          schedule: null,
          content_changed_since_last_review: false,
        },
      ],
    };
    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "gradebook").mockResolvedValue(gradebook);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);
    const queueSpy = vi
      .spyOn(api, "reviewQueue")
      .mockResolvedValue(initialQueue);
    let capturedSignal: AbortSignal | undefined;
    let resolveReview!: (
      value: Awaited<ReturnType<typeof api.reviewCard>>,
    ) => void;
    const reviewCardSpy = vi
      .spyOn(api, "reviewCard")
      .mockImplementation((_courseId, _cardId, _rating, options) => {
        capturedSignal = options?.signal;
        return new Promise((resolve) => {
          resolveReview = resolve;
        });
      });

    render(
      <CourseWorkspace
        id={course.id}
        showGradebook={false}
        showReview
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
      await screen.findByText("Front of card-1", {}, { timeout: 10000 }),
    ).toBeInTheDocument();
    await user.click(screen.getByText("Reveal answer"));
    await user.click(screen.getByRole("button", { name: /^Good:/ }));

    expect(capturedSignal).toBeInstanceOf(AbortSignal);
    expect(capturedSignal?.aborted).toBe(false);
    expect(queueSpy).toHaveBeenCalledTimes(1);

    await user.click(screen.getByRole("button", { name: "Cancel rating" }));
    expect(capturedSignal?.aborted).toBe(true);

    // A late settlement of the cancelled rating must not refetch the queue or show an error
    await act(async () => {
      resolveReview({
        card_id: "card-1",
        lesson_id: "l1",
        rating: "good",
        schedule: {
          policy_version: "retrieval-schedule-v1",
          last_rating: "good",
          review_count: 1,
          repetitions: 1,
          ease: 2.5,
          interval_days: 6,
          due_at: "2026-10-16T12:00:00Z",
          reviewed_at: "2026-10-10T12:00:00Z",
          due: false,
        },
      });
    });

    expect(queueSpy).toHaveBeenCalledTimes(1);
    expect(reviewCardSpy).toHaveBeenCalledTimes(1);
    expect(screen.queryByRole("alert")).toBeNull();
    expect(screen.getByText("Front of card-1")).toBeInTheDocument();
  });
});
