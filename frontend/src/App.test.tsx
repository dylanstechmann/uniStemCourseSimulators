import { act, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeAll, describe, expect, it, vi } from "vitest";
import App from "./App";
import { api, ApiError } from "./api";
import { PINNED_TRACKS_STORAGE_KEY } from "./pinnedTracks";
import type {
  AssessmentPlan,
  Course,
  CurriculumMap,
  Gradebook,
  Lesson,
  ReviewQueue,
} from "./types";

beforeAll(async () => {
  await Promise.all([
    import("./components/AccountPanel"),
    import("./components/CourseWorkspace"),
    import("./components/DailyReviewHub"),
    import("./components/MyLearningView"),
    import("./components/StudyTools"),
    import("./components/BenchPractice"),
    import("./components/MathMarkdown"),
  ]);
}, 30_000);

afterEach(() => {
  window.location.hash = "";
  vi.restoreAllMocks();
  try {
    window.localStorage.clear();
  } catch {
    // Ignore restricted storage during cleanup.
  }
});

describe("startup recovery", () => {
  it("retries a failed startup without losing the requested page", async () => {
    const user = userEvent.setup();
    const session = vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses")
      .mockRejectedValueOnce(new Error("Connection interrupted"))
      .mockResolvedValue([]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    window.location.hash = "/tools/diffusion";
    render(<App />);

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Connection interrupted",
    );
    expect(screen.getByText("Session unavailable")).toBeInTheDocument();
    expect(
      screen.queryByRole("heading", { name: "Diffusion timescale" }),
    ).not.toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Try again" }));
    await screen.findByRole("button", { name: "Calculate" }, { timeout: 5000 });
    expect(
      screen.getByRole("heading", { name: "Diffusion timescale" }),
    ).toBeInTheDocument();
    expect(session).toHaveBeenCalledTimes(2);
    expect(window.location.hash).toBe("#/tools/diffusion");
    expect(screen.queryByRole("alert")).not.toBeInTheDocument();
    expect(screen.getByText("Public reader")).toBeInTheDocument();
  });

  it("renders immediately without blocking on api.sources() and degrades gracefully when sources fail", async () => {
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    let rejectSources!: (reason: Error) => void;
    const sourcesPromise = new Promise<never>((_resolve, reject) => {
      rejectSources = reject;
    });
    vi.spyOn(api, "sources").mockReturnValue(sourcesPromise);

    window.location.hash = "/tools/diffusion";
    render(<App />);

    // Platform renders while api.sources() is still pending
    await screen.findByRole("button", { name: "Calculate" }, { timeout: 5000 });
    expect(
      screen.getByRole("heading", { name: "Diffusion timescale" }),
    ).toBeInTheDocument();
    expect(screen.getByText("Public reader")).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();

    // Transient api.sources() failure degrades gracefully without blocking platform
    await act(async () => {
      rejectSources(new ApiError("Sources temporarily unavailable", 503));
      await Promise.resolve();
    });

    await waitFor(() =>
      expect(warnSpy).toHaveBeenCalledWith(
        "Unable to load source registry",
        503,
      ),
    );
    expect(
      screen.queryByRole("heading", {
        name: "Unable to load the learning platform",
      }),
    ).toBeNull();
    expect(screen.queryByRole("alert")).toBeNull();
    expect(
      screen.getByRole("heading", { name: "Diffusion timescale" }),
    ).toBeInTheDocument();
  });
});

describe("shared scientific tools route", () => {
  it("opens a calculator directly for a public reader", async () => {
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    window.location.hash = "/tools/diffusion";
    render(<App />);
    const calcButton = await screen.findByRole(
      "button",
      { name: "Calculate" },
      { timeout: 5000 },
    );
    expect(
      screen.getByRole("heading", { name: "Diffusion timescale" }),
    ).toBeInTheDocument();
    expect(screen.getByRole("link", { name: "Study tools" })).toHaveAttribute(
      "aria-current",
      "page",
    );
    await userEvent.click(calcButton);
    expect(screen.getByText("10 s")).toBeInTheDocument();
  });

  it("splits hash query parameters for StudyTools preset deep links and auto-calculates", async () => {
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    window.location.hash = "/tools/diffusion?length=2&diffusivity=1e-12";
    render(<App />);

    expect(
      await screen.findByRole(
        "spinbutton",
        { name: "Diffusion distance (μm)" },
        { timeout: 5000 },
      ),
    ).toHaveValue(2);
    expect(
      screen.getByRole("heading", { name: "Diffusion timescale" }),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Characteristic diffusion time").nextElementSibling,
    ).toHaveTextContent("4 s");
  });

  it("splits hash query parameters for BenchPractice replay deep links", async () => {
    const benchProtocol = {
      id: "micropipette-gravimetric-verification",
      version: "0.1.0",
      title: "Gravimetric verification of a 1000 µL micropipette",
      layer: 0,
      summary: "Check a pipette by weighing water.",
      scenario: "Routine gravimetric verification.",
      actions: [{ name: "fit_tip", label: "Fit tip", params: [] }],
      limitations: ["Formative practice only."],
      sources: [],
    };
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "benchProtocols").mockResolvedValue([benchProtocol]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(benchProtocol);

    window.location.hash =
      "/bench/micropipette-gravimetric-verification?seed=4242&mode=practice";
    render(<App />);

    expect(
      await screen.findByRole(
        "heading",
        { name: benchProtocol.title },
        { timeout: 5000 },
      ),
    ).toBeInTheDocument();
    expect(await screen.findByLabelText("Replay seed (optional)")).toHaveValue(
      "4242",
    );
    expect(screen.getByRole("combobox", { name: "Mode" })).toHaveValue(
      "practice",
    );
  });
});

describe("reader keyboard navigation", () => {
  it("moves the skip-link focus to main without replacing the course route", async () => {
    const course: Course = {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      description: "Reason about cell experiments.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.1",
      lesson_count: 4,
      limitations: ["This partial package is not a semester course."],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: ["High-school biology and chemistry"],
        statement: "Review basic molecular structure before beginning.",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Original partial syllabus.",
      license: "CC-BY-4.0",
      review_status: {},
      assessment_policy: {},
    };
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([course]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "A planning map for this route test.",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    } satisfies CurriculumMap);
    vi.spyOn(api, "course").mockResolvedValue(course);
    const scroll = vi.fn();
    Object.defineProperty(Element.prototype, "scrollIntoView", {
      configurable: true,
      value: scroll,
    });
    window.location.hash = "/course/cell-biology";
    render(<App />);
    await screen.findByRole(
      "heading",
      {
        name: course.title,
        level: 1,
      },
      { timeout: 5000 },
    );
    const originalRoute = window.location.hash;
    await userEvent.click(
      screen.getByRole("link", { name: "Skip to main content" }),
    );
    expect(window.location.hash).toBe(originalRoute);
    expect(screen.getByRole("main")).toHaveFocus();
    expect(scroll).toHaveBeenCalledOnce();
    expect(
      screen.getByRole("heading", { name: course.title, level: 1 }),
    ).toBeInTheDocument();
  });

  it("parses a scheduled activity URL and opens the matching enrolled practice set", async () => {
    const course: Course = {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      description: "Reason about cell experiments.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.35.0",
      lesson_count: 0,
      limitations: ["This partial package is not a semester course."],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "No prerequisites for this route fixture.",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Test syllabus.",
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
          objective_count: 0,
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
      limitations: "Practice does not establish course completion.",
    };
    const reviewQueue: ReviewQueue = {
      course_id: course.id,
      content_version: course.version,
      policy_version: "retrieval-schedule-v1",
      policy: "Self-rated retrieval.",
      generated_at: "2026-10-10T12:00:00Z",
      counts: { due: 0, new: 0, upcoming: 0 },
      due: [],
      new: [],
      upcoming: [],
      limitations: "Self-ratings are not grades.",
    };

    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-1", email: null, is_guest: true },
      csrf_token: "fixture-csrf-token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([course]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "A route-test map.",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    } satisfies CurriculumMap);
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: course.id,
        content_version: course.version,
        created_at: "2026-10-10T12:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "gradebook").mockResolvedValue(gradebook);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(assessmentPlan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "practiceAssessment").mockResolvedValue({
      course_id: course.id,
      assessment_id: "practice-one",
      title: "Control-selection practice",
      content_version: course.version,
      points: 1,
      questions: [],
    });

    window.location.hash =
      "/course/cell-biology/gradebook/assessment/practice-one";
    render(<App />);

    expect(
      await screen.findByRole(
        "heading",
        {
          name: "Control-selection practice",
          level: 2,
        },
        { timeout: 5000 },
      ),
    ).toBeInTheDocument();
  });

  it("parses an enrolled archived-version lesson route as read-only content", async () => {
    const current: Course = {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      description: "Reason about cell experiments.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.2.0",
      lesson_count: 1,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Current syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    const archived = { ...current, version: "0.1.0" };
    const lesson: Lesson = {
      id: "lesson-one",
      title: "Saved reading",
      markdown: "This is the archived reading text.",
      learning_objective_ids: [],
      source_ids: [],
      worked_example: "",
      questions: [],
      retrieval_cards: [],
    };
    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-archive", email: null, is_guest: true },
      csrf_token: "fixture-csrf-token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([current]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "A historical route test.",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    } satisfies CurriculumMap);
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: current.id,
        content_version: current.version,
        created_at: "2026-10-10T12:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    const archivedCourseRequest = vi
      .spyOn(api, "archivedCourse")
      .mockResolvedValue(archived);
    const archivedLessonRequest = vi
      .spyOn(api, "archivedLesson")
      .mockResolvedValue(lesson);
    const currentCourseRequest = vi.spyOn(api, "course");

    window.location.hash =
      "/course/cell-biology/version/0.1.0/lesson/lesson-one";
    render(<App />);

    expect(
      await screen.findByText(
        "This is the archived reading text.",
        {},
        { timeout: 5000 },
      ),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Archived package · read-only"),
    ).toBeInTheDocument();
    expect(archivedCourseRequest).toHaveBeenCalledWith(
      "cell-biology",
      "0.1.0",
      { signal: expect.any(AbortSignal) },
    );
    expect(archivedLessonRequest).toHaveBeenCalledWith(
      "cell-biology",
      "0.1.0",
      "lesson-one",
      { signal: expect.any(AbortSignal) },
    );
    expect(currentCourseRequest).not.toHaveBeenCalled();
  });
});

describe("persisted accessibility reading preferences", () => {
  function mockPublicStartup() {
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
  }

  it("hydrates larger text and higher contrast preferences from localStorage on mount", async () => {
    window.localStorage.setItem("unistem:pref:large-text", "true");
    window.localStorage.setItem("unistem:pref:high-contrast", "true");
    mockPublicStartup();

    const { container, unmount } = render(<App />);
    await screen.findByText("Public reader");

    expect(screen.getByRole("button", { name: "Larger text" })).toHaveAttribute(
      "aria-pressed",
      "true",
    );
    expect(
      screen.getByRole("button", { name: "Higher contrast" }),
    ).toHaveAttribute("aria-pressed", "true");
    const shell = container.querySelector(".app-shell");
    expect(shell).toHaveClass("large-text");
    expect(shell).toHaveClass("high-contrast");
    expect(document.documentElement).toHaveClass("large-text");

    unmount();
    expect(document.documentElement).not.toHaveClass("large-text");
  });

  it("persists reading preference toggles to localStorage on click", async () => {
    const user = userEvent.setup();
    mockPublicStartup();

    const { container } = render(<App />);
    await screen.findByText("Public reader");

    const largerTextBtn = screen.getByRole("button", { name: "Larger text" });
    const higherContrastBtn = screen.getByRole("button", {
      name: "Higher contrast",
    });
    expect(largerTextBtn).toHaveAttribute("aria-pressed", "false");
    expect(higherContrastBtn).toHaveAttribute("aria-pressed", "false");
    expect(document.documentElement).not.toHaveClass("large-text");

    await user.click(largerTextBtn);
    await user.click(higherContrastBtn);
    expect(largerTextBtn).toHaveAttribute("aria-pressed", "true");
    expect(higherContrastBtn).toHaveAttribute("aria-pressed", "true");
    expect(window.localStorage.getItem("unistem:pref:large-text")).toBe("true");
    expect(window.localStorage.getItem("unistem:pref:high-contrast")).toBe(
      "true",
    );
    expect(container.querySelector(".app-shell")).toHaveClass(
      "large-text",
      "high-contrast",
    );
    expect(document.documentElement).toHaveClass("large-text");

    await user.click(largerTextBtn);
    await user.click(higherContrastBtn);
    expect(largerTextBtn).toHaveAttribute("aria-pressed", "false");
    expect(higherContrastBtn).toHaveAttribute("aria-pressed", "false");
    expect(window.localStorage.getItem("unistem:pref:large-text")).toBe(
      "false",
    );
    expect(window.localStorage.getItem("unistem:pref:high-contrast")).toBe(
      "false",
    );
    expect(document.documentElement).not.toHaveClass("large-text");
  });

  it("falls back gracefully without throwing when localStorage access fails", async () => {
    const user = userEvent.setup();
    vi.spyOn(Storage.prototype, "getItem").mockImplementation(() => {
      throw new DOMException("Storage blocked", "SecurityError");
    });
    vi.spyOn(Storage.prototype, "setItem").mockImplementation(() => {
      throw new DOMException("Storage blocked", "SecurityError");
    });
    mockPublicStartup();

    const { container } = render(<App />);
    await screen.findByText("Public reader");

    const largerTextBtn = screen.getByRole("button", { name: "Larger text" });
    const higherContrastBtn = screen.getByRole("button", {
      name: "Higher contrast",
    });
    expect(largerTextBtn).toHaveAttribute("aria-pressed", "false");
    expect(higherContrastBtn).toHaveAttribute("aria-pressed", "false");

    await user.click(largerTextBtn);
    await user.click(higherContrastBtn);
    expect(largerTextBtn).toHaveAttribute("aria-pressed", "true");
    expect(higherContrastBtn).toHaveAttribute("aria-pressed", "true");
    expect(container.querySelector(".app-shell")).toHaveClass(
      "large-text",
      "high-contrast",
    );
  });

  it("toggles dark mode from the topbar and synchronizes three-state theme preference in AccountPanel", async () => {
    const user = userEvent.setup();
    mockPublicStartup();

    render(<App />);
    await screen.findByText("Public reader");

    const darkModeBtn = screen.getByRole("button", { name: "Dark mode" });
    expect(darkModeBtn).toHaveAttribute("aria-pressed", "false");
    expect(
      document
        .querySelector('meta[name="color-scheme"]')
        ?.getAttribute("content"),
    ).toBe("light dark");

    // Two-state comfort toggle enables dark mode and stores "dark"
    await user.click(darkModeBtn);
    expect(darkModeBtn).toHaveAttribute("aria-pressed", "true");
    expect(window.localStorage.getItem("unistem:pref:color-scheme")).toBe(
      "dark",
    );
    expect(
      document
        .querySelector('meta[name="color-scheme"]')
        ?.getAttribute("content"),
    ).toBe("dark");

    // Toggling again when OS is light removes stored override (returns to "system")
    await user.click(darkModeBtn);
    expect(darkModeBtn).toHaveAttribute("aria-pressed", "false");
    expect(window.localStorage.getItem("unistem:pref:color-scheme")).toBeNull();
    expect(
      document
        .querySelector('meta[name="color-scheme"]')
        ?.getAttribute("content"),
    ).toBe("light dark");

    // Navigate to Account and data to test three-state Theme radio controls
    await user.click(screen.getByRole("link", { name: "Account and data" }));
    expect(
      await screen.findByRole("heading", { name: "Display preferences" }),
    ).toBeInTheDocument();

    const systemRadio = screen.getByRole("radio", {
      name: "System (Currently light)",
    });
    const darkRadio = screen.getByRole("radio", { name: "Dark" });
    const lightRadio = screen.getByRole("radio", { name: "Light" });
    expect(systemRadio).toBeChecked();

    await user.click(darkRadio);
    expect(darkRadio).toBeChecked();
    expect(darkModeBtn).toHaveAttribute("aria-pressed", "true");
    expect(window.localStorage.getItem("unistem:pref:color-scheme")).toBe(
      "dark",
    );

    await user.click(lightRadio);
    expect(lightRadio).toBeChecked();
    expect(darkModeBtn).toHaveAttribute("aria-pressed", "false");
    expect(window.localStorage.getItem("unistem:pref:color-scheme")).toBe(
      "light",
    );

    await user.click(systemRadio);
    expect(systemRadio).toBeChecked();
    expect(window.localStorage.getItem("unistem:pref:color-scheme")).toBeNull();
  });

  it("renders MyLearningView on #/learning and opens Quick jump from the topbar", async () => {
    const user = userEvent.setup();
    const enrolledCourse: Course = {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      description: "Reason about cell experiments.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.2.0",
      lesson_count: 6,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Test syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    const bookmarkedCourse: Course = {
      ...enrolledCourse,
      id: "circuits",
      title: "Circuits I",
      domain: "Engineering",
      version: "0.1.0",
    };
    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-1", email: null, is_guest: true },
      csrf_token: "token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([
      enrolledCourse,
      bookmarkedCourse,
    ]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: "cell-biology",
        content_version: "0.1.0",
        created_at: "2026-01-01T00:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue(["circuits"]);

    window.location.hash = "/learning";
    const { container } = render(<App />);

    expect(
      await screen.findByRole("heading", { name: "Enrolled courses" }),
    ).toBeInTheDocument();
    expect(
      screen.getByText(/Version update review needed/),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Bookmarked for later" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Practice gradebook" }),
    ).toHaveAttribute("href", "#/course/cell-biology/gradebook");

    // Open Quick jump from topbar
    await user.click(screen.getByRole("button", { name: "Quick jump" }));
    const dialog = container.querySelector("dialog") as HTMLDialogElement;
    expect(dialog.open).toBe(true);
    const jumpSearch = screen.getByRole("combobox", {
      name: "Jump to course, tool, or bench lab",
    });
    await user.type(jumpSearch, "Circuits I");
    expect(
      screen.getByRole("option", { name: /Circuits I.*Course/ }),
    ).toHaveAttribute("href", "#/course/circuits");
  });
});

describe("degree track hash deep-linking and QuickJump integration", () => {
  it("routes #/courses?track=<id> and #/?track=<id> into CourseCatalog and exposes degree tracks in QuickJumpDialog", async () => {
    const user = userEvent.setup();
    const catalogCourses: Course[] = [
      {
        id: "cell-biology",
        title: "Foundations of Cell and Molecular Biology",
        description: "Reason about cell experiments.",
        domain: "Life sciences",
        level: "Year 1",
        maturity: "partial",
        version: "0.2.0",
        lesson_count: 6,
        limitations: [],
        prerequisites: {
          course_ids: [],
          recommended_course_ids: [],
          concurrent_course_ids: [],
          knowledge: [],
          statement: "",
        },
        outcomes: [],
        lesson_objectives: [],
        modules: [],
        weeks: [],
        syllabus_markdown: "Test syllabus.",
        license: "CC-BY-4.0",
        review_status: "unreviewed",
        assessment_policy: {},
      },
      {
        id: "circuits",
        title: "Circuits I",
        description: "Analyze resistive and RC circuits.",
        domain: "Engineering",
        level: "Year 2",
        maturity: "partial",
        version: "0.1.0",
        lesson_count: 8,
        limitations: [],
        prerequisites: {
          course_ids: [],
          recommended_course_ids: [],
          concurrent_course_ids: [],
          knowledge: [],
          statement: "",
        },
        outcomes: [],
        lesson_objectives: [],
        modules: [],
        weeks: [],
        syllabus_markdown: "Test syllabus.",
        license: "CC-BY-4.0",
        review_status: "unreviewed",
        assessment_policy: {},
      },
    ];
    const trackCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Track deep-link map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Cells.",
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
          id: "circuits",
          title: "Circuits I",
          domain: "Engineering",
          level: "Year 2",
          maturity: "partial",
          description: "Circuits.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "circuits",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regenerative-medicine-bioengineering",
          title: "Regenerative Medicine, Anti-Aging & Bioengineering",
          goal: "Cell biology and biofabrication.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-electrical-computer-engineering",
          title: "Electrical & Computer Engineering",
          goal: "Circuit analysis and embedded systems.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: ["circuits"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [
            {
              id: "open-daq",
              title: "Open Sensor & DAQ Harness",
              summary: "Signal conditioning harness.",
              cost_and_sourcing_focus: "Commodity op-amps and ADCs.",
              course_ids: ["circuits"],
            },
          ],
        },
      ],
    };

    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue(catalogCourses);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue(trackCurriculum);

    window.location.hash = "/?track=track-electrical-computer-engineering";
    const { container } = render(<App />);

    expect(
      await screen.findByRole("heading", { name: "Goal-Driven Degree Tracks" }),
    ).toBeInTheDocument();

    const trackCards = Array.from(
      container.querySelectorAll("section.track-section details.track-card"),
    ) as HTMLDetailsElement[];
    expect(trackCards[0].open).toBe(false);
    expect(trackCards[1].open).toBe(true);
    expect(container.querySelector(".track-filter-status")).toHaveTextContent(
      /Electrical & Computer Engineering/,
    );

    // Quick jump includes degree tracks and links to #/courses?track=<id>
    await user.click(screen.getByRole("button", { name: "Quick jump" }));
    const dialog = container.querySelector("dialog") as HTMLDialogElement;
    expect(dialog.open).toBe(true);
    expect(
      screen.getByText(/Search across 2 degree tracks/),
    ).toBeInTheDocument();

    const jumpSearch = screen.getByRole("combobox", {
      name: "Jump to course, tool, or bench lab",
    });
    await user.type(jumpSearch, "Regenerative Medicine");
    const regenLink = screen.getByRole("option", {
      name: /Regenerative Medicine, Anti-Aging & Bioengineering.*Degree track/,
    });
    expect(regenLink).toHaveAttribute(
      "href",
      "#/courses?track=track-regenerative-medicine-bioengineering",
    );

    await user.click(regenLink);
    expect(dialog.open).toBe(false);
    expect(window.location.hash).toBe(
      "#/courses?track=track-regenerative-medicine-bioengineering",
    );

    await vi.waitFor(() => {
      expect(container.querySelector(".track-filter-status")).toHaveTextContent(
        /Regenerative Medicine, Anti-Aging & Bioengineering/,
      );
    });
    expect(trackCards[0].open).toBe(true);
  });

  it("routes #/tools?track=<id>, #/bench?track=<id>, and passes curriculum into MyLearningView on #/learning", async () => {
    const benchProtocol = {
      id: "electronic-bench-power-and-opamp-triage",
      version: "0.1.0",
      title: "Dual-rail bench PSU bring-up and op-amp amplifier fault triage",
      layer: 0,
      summary: "Check power rails and op-amp output offset.",
      scenario: "Bench amplifier bring-up.",
      actions: [
        { name: "enable_power_rails", label: "Enable rails", params: [] },
      ],
      limitations: ["Formative practice only."],
      sources: [],
    };
    const cellProtocol = {
      ...benchProtocol,
      id: "aseptic-medium-change-with-hidden-contamination",
      title: "Aseptic medium change with hidden contamination",
    };
    const catalogCourses: Course[] = [
      {
        id: "cell-biology",
        title: "Foundations of Cell and Molecular Biology",
        description: "Reason about cell experiments.",
        domain: "Life sciences",
        level: "Year 1",
        maturity: "partial",
        version: "0.2.0",
        lesson_count: 6,
        limitations: [],
        prerequisites: {
          course_ids: [],
          recommended_course_ids: [],
          concurrent_course_ids: [],
          knowledge: [],
          statement: "",
        },
        outcomes: [],
        lesson_objectives: [],
        modules: [],
        weeks: [],
        syllabus_markdown: "Test syllabus.",
        license: "CC-BY-4.0",
        review_status: "unreviewed",
        assessment_policy: {},
      },
      {
        id: "circuits",
        title: "Circuits I",
        description: "Analyze resistive and RC circuits.",
        domain: "Engineering",
        level: "Year 2",
        maturity: "partial",
        version: "0.1.0",
        lesson_count: 8,
        limitations: [],
        prerequisites: {
          course_ids: [],
          recommended_course_ids: [],
          concurrent_course_ids: [],
          knowledge: [],
          statement: "",
        },
        outcomes: [],
        lesson_objectives: [],
        modules: [],
        weeks: [],
        syllabus_markdown: "Test syllabus.",
        license: "CC-BY-4.0",
        review_status: "unreviewed",
        assessment_policy: {},
      },
    ];
    const trackCurriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Cross-view track map.",
      nodes: [
        {
          id: "cell-biology",
          title: "Foundations of Cell and Molecular Biology",
          domain: "Life sciences",
          level: "Year 1",
          maturity: "partial",
          description: "Cells.",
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
          id: "circuits",
          title: "Circuits I",
          domain: "Engineering",
          level: "Year 2",
          maturity: "partial",
          description: "Circuits.",
          prerequisites: {
            course_ids: [],
            recommended_course_ids: [],
            concurrent_course_ids: [],
            knowledge: [],
            statement: "",
          },
          package_id: "circuits",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regenerative-medicine-bioengineering",
          title: "Regenerative Medicine, Anti-Aging & Bioengineering",
          goal: "Cell biology and biofabrication.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology", "cell-culture-practice"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
        {
          id: "track-electrical-computer-engineering",
          title: "Electrical & Computer Engineering",
          goal: "Circuit analysis and embedded systems.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: [],
          core_course_ids: ["circuits", "circuits-1"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-track", email: null, is_guest: true },
      csrf_token: "token",
    });
    vi.spyOn(api, "courses").mockResolvedValue(catalogCourses);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue(trackCurriculum);
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: "circuits",
        content_version: "0.1.0",
        created_at: "2026-01-01T00:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      benchProtocol,
      cellProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(benchProtocol);

    // 1. #/tools?track=<id>
    window.location.hash = "/tools?track=track-electrical-computer-engineering";
    const { unmount } = render(<App />);
    expect(
      await screen.findByText(
        /Filtered to degree track:/,
        {},
        { timeout: 5000 },
      ),
    ).toBeInTheDocument();
    expect(screen.getByLabelText("Degree track")).toHaveValue(
      "track-electrical-computer-engineering",
    );
    expect(
      screen.getByRole("link", { name: "RC charging and discharging" }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("link", { name: "Dilution" })).toBeNull();
    unmount();

    // 2. #/bench/<id>?seed=4242&mode=practice&track=<id>
    window.location.hash =
      "/bench/electronic-bench-power-and-opamp-triage?seed=4242&mode=practice&track=track-electrical-computer-engineering";
    const { unmount: unmountBench } = render(<App />);
    expect(
      await screen.findByText(
        /Filtered to degree track:/,
        {},
        { timeout: 5000 },
      ),
    ).toBeInTheDocument();
    expect(screen.getByLabelText("Degree track")).toHaveValue(
      "track-electrical-computer-engineering",
    );
    expect(await screen.findByLabelText("Replay seed (optional)")).toHaveValue(
      "4242",
    );
    expect(screen.getByRole("combobox", { name: "Mode" })).toHaveValue(
      "practice",
    );
    expect(
      screen.getByRole("link", { name: benchProtocol.title }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("link", { name: cellProtocol.title })).toBeNull();
    unmountBench();

    // 3. #/learning receives curriculum and shows Degree track progress
    window.location.hash = "/learning";
    render(<App />);
    expect(
      await screen.findByRole("heading", { name: "Degree track progress" }),
    ).toBeInTheDocument();
    expect(
      await screen.findByRole("link", {
        name: "Track study tools for Electrical & Computer Engineering",
      }),
    ).toHaveAttribute(
      "href",
      "#/tools?track=track-electrical-computer-engineering",
    );
  });

  it("passes curriculum and enrolledCourseIds into CourseWorkspace for degree track membership and prerequisite readiness", async () => {
    const bioCourse: Course = {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      description: "Cell experiments.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.2.0",
      lesson_count: 6,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Cell bio syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    const biomaterialsCourse: Course = {
      ...bioCourse,
      id: "biomaterials",
      title: "Biomaterials & Polymer Scaffolds",
      domain: "Bioengineering",
      level: "Year 3",
      prerequisites: {
        course_ids: ["cell-biology", "organic-chemistry"],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "Complete cell biology and organic chemistry first.",
      },
    };
    const orgChemCourse: Course = {
      ...bioCourse,
      id: "organic-chemistry",
      title: "Organic Chemistry",
      domain: "Chemistry",
      level: "Year 2",
    };
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Workspace wiring test map.",
      nodes: [
        {
          id: "cell-biology",
          title: bioCourse.title,
          domain: bioCourse.domain,
          level: bioCourse.level,
          maturity: "partial",
          description: bioCourse.description,
          prerequisites: bioCourse.prerequisites,
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "organic-chemistry",
          title: orgChemCourse.title,
          domain: orgChemCourse.domain,
          level: orgChemCourse.level,
          maturity: "partial",
          description: orgChemCourse.description,
          prerequisites: orgChemCourse.prerequisites,
          package_id: "organic-chemistry",
          related_package_ids: [],
          relation_note: null,
        },
        {
          id: "biomaterials",
          title: biomaterialsCourse.title,
          domain: biomaterialsCourse.domain,
          level: biomaterialsCourse.level,
          maturity: "partial",
          description: biomaterialsCourse.description,
          prerequisites: biomaterialsCourse.prerequisites,
          package_id: "biomaterials",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regen",
          title: "Regenerative Medicine & Bioengineering",
          goal: "Organize cell biology and biomaterials.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: ["biomaterials"],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-workspace", email: null, is_guest: true },
      csrf_token: "token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([
      bioCourse,
      orgChemCourse,
      biomaterialsCourse,
    ]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue(curriculum);
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: "cell-biology",
        content_version: "0.2.0",
        created_at: "2026-01-01T00:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "course").mockResolvedValue(biomaterialsCourse);

    window.location.hash = "/course/biomaterials";
    render(<App />);

    const tracksHeading = await screen.findByRole("heading", {
      name: "Degree tracks containing this course",
    });
    const tracksCard = tracksHeading.closest("section") as HTMLElement;
    expect(tracksCard).toHaveAttribute(
      "aria-labelledby",
      "course-degree-tracks-heading",
    );
    expect(tracksCard).toHaveTextContent("Core");
    expect(
      screen.getByRole("link", {
        name: "Regenerative Medicine & Bioengineering",
      }),
    ).toHaveAttribute("href", "#/courses?track=track-regen");

    const reqHeading = await screen.findByRole("heading", {
      name: "Required course dependencies",
    });
    const reqList = reqHeading.nextElementSibling as HTMLElement;
    const enrolledChip = await within(reqList).findByText("Enrolled");
    expect(enrolledChip).toHaveTextContent("✓ Enrolled");
    expect(enrolledChip).toHaveAttribute("data-satisfied", "true");
    const pendingChip = within(reqList).getByText("Not yet enrolled");
    expect(pendingChip).toHaveTextContent("○ Not yet enrolled");
    expect(pendingChip).toHaveAttribute("data-satisfied", "false");
  });

  it("persists pinned target tracks across CourseCatalog and MyLearningView and syncs cross-tab storage events", async () => {
    const user = userEvent.setup();
    const cellCourse: Course = {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      description: "Cell experiments.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.2.0",
      lesson_count: 6,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Cell bio syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Pinned track flow test map.",
      nodes: [
        {
          id: "cell-biology",
          title: cellCourse.title,
          domain: cellCourse.domain,
          level: cellCourse.level,
          maturity: "partial",
          description: cellCourse.description,
          prerequisites: cellCourse.prerequisites,
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-regenerative-medicine-bioengineering",
          title: "Regenerative Medicine & Bioengineering",
          track_group: "mission",
          goal: "Cell biology and biofabrication.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-pin", email: null, is_guest: true },
      csrf_token: "token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([cellCourse]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue(curriculum);
    vi.spyOn(api, "enrollments").mockResolvedValue([]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);

    window.location.hash = "/courses";
    render(<App />);

    // Pin the track inside CourseCatalog
    const tracksHeading = await screen.findByRole("heading", {
      name: "Goal-Driven Degree Tracks",
    });
    const tracksSection = tracksHeading.closest("section") as HTMLElement;
    const trackSummary = within(tracksSection).getByText(
      "Regenerative Medicine & Bioengineering",
    );
    await user.click(trackSummary);
    const pinButton = screen.getByRole("button", {
      name: "Pin target track for Regenerative Medicine & Bioengineering",
    });
    await user.click(pinButton);
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBe(
      JSON.stringify(["track-regenerative-medicine-bioengineering"]),
    );

    // Navigate to My learning: pinned track appears at 0 enrollments with starter course
    await user.click(screen.getByRole("link", { name: /My learning/ }));
    expect(
      await screen.findByRole("heading", { name: "Degree track progress" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", {
        name: "Regenerative Medicine & Bioengineering",
        level: 3,
      }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).toHaveAttribute("href", "#/course/cell-biology");

    // Unpin from My learning updates localStorage and removes the 0-enrollment track card
    const unpinBtn = screen.getByRole("button", {
      name: "Pin target track for Regenerative Medicine & Bioengineering",
    });
    expect(unpinBtn).toHaveAttribute("aria-pressed", "true");
    await user.click(unpinBtn);
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBe("[]");
    expect(
      screen.getByText(/No active or pinned degree tracks yet\./),
    ).toBeInTheDocument();

    // Cross-tab storage event restores pinned track live in MyLearningView
    act(() => {
      window.dispatchEvent(
        new StorageEvent("storage", {
          key: PINNED_TRACKS_STORAGE_KEY,
          newValue: JSON.stringify([
            "track-regenerative-medicine-bioengineering",
          ]),
        }),
      );
    });
    expect(
      await screen.findByRole("heading", {
        name: "Regenerative Medicine & Bioengineering",
        level: 3,
      }),
    ).toBeInTheDocument();
  });

  it("prunes stale pinned track IDs on curriculum load and StorageEvent, and isolates pinned tracks on sign-out, delete, and user switch", async () => {
    const user = userEvent.setup({ delay: null });
    const cellCourse: Course = {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      description: "Cell experiments.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.2.0",
      lesson_count: 6,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Cell bio syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    const curriculum: CurriculumMap = {
      schema_version: "1.0",
      description: "Pruning and isolation map.",
      nodes: [
        {
          id: "cell-biology",
          title: cellCourse.title,
          domain: cellCourse.domain,
          level: cellCourse.level,
          maturity: "partial",
          description: cellCourse.description,
          prerequisites: cellCourse.prerequisites,
          package_id: "cell-biology",
          related_package_ids: [],
          relation_note: null,
        },
      ],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-valid",
          title: "Valid Self-Study Track",
          track_group: "mission",
          goal: "Valid goal.",
          non_credential_disclaimer: "Self-study planning track only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    };

    window.localStorage.setItem(
      PINNED_TRACKS_STORAGE_KEY,
      JSON.stringify(["track-valid", "track-stale-deleted"]),
    );

    vi.spyOn(api, "session")
      .mockResolvedValueOnce({
        user: { id: "guest-1", email: null, is_guest: true },
        csrf_token: "token",
      })
      .mockResolvedValueOnce({ user: null, csrf_token: null });
    vi.spyOn(api, "courses").mockResolvedValue([cellCourse]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue(curriculum);
    vi.spyOn(api, "enrollments").mockResolvedValue([]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "register").mockResolvedValue({
      user: { id: "guest-1", email: "user@example.org", is_guest: false },
      csrf_token: "token-2",
    });
    vi.spyOn(api, "login").mockResolvedValue({
      user: { id: "user-2", email: "other@example.org", is_guest: false },
      csrf_token: "token-3",
    });
    vi.spyOn(api, "logout").mockResolvedValue({ ok: true } as never);

    window.location.hash = "/learning";
    render(<App />);

    expect(
      await screen.findByRole("heading", {
        name: "Valid Self-Study Track",
        level: 3,
      }),
    ).toBeInTheDocument();

    // Stale ID was pruned from both state and localStorage once curriculum loaded
    await vi.waitFor(() => {
      expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBe(
        JSON.stringify(["track-valid"]),
      );
    });

    // Cross-tab StorageEvent with stale + valid IDs filters out stale IDs
    act(() => {
      window.dispatchEvent(
        new StorageEvent("storage", {
          key: PINNED_TRACKS_STORAGE_KEY,
          newValue: JSON.stringify(["track-stale-2", "track-valid"]),
        }),
      );
    });
    await vi.waitFor(() => {
      expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBe(
        JSON.stringify(["track-valid"]),
      );
    });

    // Guest-to-registered upgrade keeping same user.id preserves pinned tracks
    await user.click(screen.getByRole("link", { name: "Account and data" }));
    await user.type(
      await screen.findByLabelText("Email address"),
      "user@example.org",
    );
    await user.type(screen.getByLabelText("Password"), "correct-horse-battery");
    await user.click(screen.getByRole("button", { name: "Create account" }));
    expect(await screen.findByRole("status")).toHaveTextContent(
      /Account created/,
    );
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBe(
      JSON.stringify(["track-valid"]),
    );

    // Signing out clears pinned tracks
    await user.click(screen.getByRole("button", { name: "Sign out" }));
    expect(await screen.findByRole("status")).toHaveTextContent("Signed out.");
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBeNull();

    // Starting a guest session from public reader preserves local pins, then switching directly to user-2 clears them
    vi.spyOn(api, "guest").mockResolvedValue({
      user: { id: "guest-2", email: null, is_guest: true },
      csrf_token: "token-g2",
    });
    act(() => {
      window.localStorage.setItem(
        PINNED_TRACKS_STORAGE_KEY,
        JSON.stringify(["track-valid"]),
      );
      window.dispatchEvent(
        new StorageEvent("storage", {
          key: PINNED_TRACKS_STORAGE_KEY,
          newValue: JSON.stringify(["track-valid"]),
        }),
      );
    });
    await user.click(
      screen.getByRole("button", { name: "Start guest session" }),
    );
    expect(await screen.findByRole("status")).toHaveTextContent(
      /Guest session started/,
    );
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBe(
      JSON.stringify(["track-valid"]),
    );

    await user.click(
      screen.getByRole("button", { name: "Use an existing account" }),
    );
    await user.clear(screen.getByLabelText("Email address"));
    await user.type(
      screen.getByLabelText("Email address"),
      "other@example.org",
    );
    await user.clear(screen.getByLabelText("Password"));
    await user.type(screen.getByLabelText("Password"), "correct-horse-battery");
    await user.click(screen.getByRole("button", { name: "Sign in" }));
    expect(await screen.findByRole("status")).toHaveTextContent("Signed in.");
    await vi.waitFor(() => {
      expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBeNull();
    });
  });

  it("loads learning summary into MyLearningView and routes #/tools?course= and #/bench?course=", async () => {
    const bioCourse: Course = {
      id: "biophysics",
      title: "Biophysics",
      description: "Mechanics and transport in living systems.",
      domain: "Life sciences",
      level: "Year 3",
      maturity: "partial",
      version: "0.3.0",
      lesson_count: 10,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Biophysics syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    const dlsProtocol = {
      id: "dls-nanoparticle-sizing-and-dlvo-triage",
      version: "0.1.0",
      title:
        "Dynamic light scattering (DLS) nanoparticle sizing & DLVO stability triage",
      layer: 0,
      summary: "Check nanoparticle sizing and colloidal stability.",
      scenario: "DLS triage scenario.",
      actions: [
        { name: "check_cuvettes", label: "Check cuvettes", params: [] },
      ],
      limitations: ["Formative practice only."],
      sources: [],
    };
    const otherProtocol = {
      ...dlsProtocol,
      id: "micropipette-gravimetric-verification",
      title: "Gravimetric verification of a 1000 µL micropipette",
    };

    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-summary", email: null, is_guest: true },
      csrf_token: "token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([bioCourse]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: "biophysics",
        content_version: "0.3.0",
        created_at: "2026-01-01T00:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "learningSummary").mockResolvedValue({
      courses: [
        {
          course_id: "biophysics",
          completed_lessons: 4,
          total_lessons: 10,
          due_cards: 7,
          new_cards: 0,
          scheduled_cards: 5,
          total_cards: 12,
          attempted_questions: 3,
          total_questions: 15,
          next_lesson_id: "biophysics-5",
          next_lesson_title: "Membrane potentials",
        },
      ],
    });
    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      otherProtocol,
      dlsProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(dlsProtocol);

    // 1. My learning displays server learning summary progress bar & non-interactive due-card badge
    window.location.hash = "/learning";
    const { unmount } = render(<App />);
    expect(
      await screen.findByText("4 / 10 lessons marked read"),
    ).toBeInTheDocument();
    const dueBadge = screen.getByText("7 cards due");
    expect(dueBadge.tagName).toBe("SPAN");
    expect(dueBadge).toHaveClass("learning-due-badge", "is-due");
    expect(screen.getByRole("link", { name: "Review queue" })).toHaveAttribute(
      "href",
      "#/course/biophysics/review",
    );
    unmount();

    // 2. #/tools?course=biophysics filters StudyTools to biophysics
    window.location.hash = "/tools?course=biophysics";
    const { unmount: unmountTools } = render(<App />);
    expect(
      await screen.findByText(/Filtered to course:/, {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Worm-like chain (WLC) force" }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("link", { name: "Dilution" })).toBeNull();
    unmountTools();

    // 3. #/bench?course=biophysics filters BenchPractice to biophysics and shows Related courses
    window.location.hash = "/bench?course=biophysics";
    render(<App />);
    expect(
      await screen.findByText(/Filtered to course:/, {}, { timeout: 5000 }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: dlsProtocol.title }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("link", { name: otherProtocol.title }),
    ).toBeNull();
    expect(
      screen.getByRole("heading", { name: "Related courses" }),
    ).toBeInTheDocument();
  });

  it("degrades gracefully with a non-blocking notice when learningSummary rejects while still rendering enrolled cards", async () => {
    const bioCourse: Course = {
      id: "biophysics",
      title: "Biophysics",
      description: "Mechanics and transport in living systems.",
      domain: "Life sciences",
      level: "Year 3",
      maturity: "partial",
      version: "0.3.0",
      lesson_count: 10,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Biophysics syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-err", email: null, is_guest: true },
      csrf_token: "token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([bioCourse]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: "biophysics",
        content_version: "0.3.0",
        created_at: "2026-01-01T00:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    const summarySpy = vi
      .spyOn(api, "learningSummary")
      .mockRejectedValue(new ApiError("Service unavailable", 503));

    window.location.hash = "/learning";
    render(<App />);

    expect(
      await screen.findByText(
        "Per-course reading and review counts are temporarily unavailable.",
      ),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Biophysics" }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();
    expect(summarySpy).toHaveBeenCalledWith({
      signal: expect.any(AbortSignal),
    });
    expect(warnSpy).toHaveBeenCalledWith(
      "Unable to load learning summary",
      503,
    );
  });

  it("gates learningSummary strictly on #/learning with enrollments and clears prior user counts on direct account switch", async () => {
    const user = userEvent.setup({ delay: null });
    const bioCourse: Course = {
      id: "biophysics",
      title: "Biophysics",
      description: "Mechanics and transport in living systems.",
      domain: "Life sciences",
      level: "Year 3",
      maturity: "partial",
      version: "0.3.0",
      lesson_count: 10,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Biophysics syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };

    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-a", email: null, is_guest: true },
      csrf_token: "token-a",
    });
    vi.spyOn(api, "courses").mockResolvedValue([bioCourse]);
    vi.spyOn(api, "course").mockResolvedValue(bioCourse);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: "biophysics",
        content_version: "0.3.0",
        created_at: "2026-01-01T00:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue({
      course_id: "biophysics",
      content_version: "0.3.0",
      policy_version: "retrieval-schedule-v1",
      policy: "Self-rated.",
      generated_at: "2026-01-01T00:00:00Z",
      counts: { due: 0, new: 0, upcoming: 0 },
      due: [],
      new: [],
      upcoming: [],
      limitations: "",
    });
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "gradebook").mockResolvedValue({
      course_id: "biophysics",
      assessment_role: "formative",
      aggregation: "best",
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
      limitations: "",
    });
    vi.spyOn(api, "assessmentPlan").mockResolvedValue({
      course_id: "biophysics",
      content_version: "0.3.0",
      grading_mode: "formative-only",
      course_grade_status: "not_configured",
      categories: [],
      category_aggregation: "points",
      attempt_policy: "",
      solution_release: "",
      late_policy: "",
      appeals: "",
      assessments: [],
    });
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);
    vi.spyOn(api, "login").mockResolvedValue({
      user: { id: "account-b", email: "b@example.org", is_guest: false },
      csrf_token: "token-b",
    });

    let resolveUserBSummary!: (value: {
      courses: {
        course_id: string;
        completed_lessons: number;
        total_lessons: number;
        due_cards: number;
        new_cards: number;
        scheduled_cards: number;
        total_cards: number;
        attempted_questions: number;
        total_questions: number;
        next_lesson_id: string | null;
        next_lesson_title: string | null;
      }[];
    }) => void;
    const userBSummaryPromise = new Promise<{
      courses: {
        course_id: string;
        completed_lessons: number;
        total_lessons: number;
        due_cards: number;
        new_cards: number;
        scheduled_cards: number;
        total_cards: number;
        attempted_questions: number;
        total_questions: number;
        next_lesson_id: string | null;
        next_lesson_title: string | null;
      }[];
    }>((resolve) => {
      resolveUserBSummary = resolve;
    });

    const summarySpy = vi
      .spyOn(api, "learningSummary")
      .mockResolvedValueOnce({
        courses: [
          {
            course_id: "biophysics",
            completed_lessons: 9,
            total_lessons: 10,
            due_cards: 5,
            new_cards: 0,
            scheduled_cards: 5,
            total_cards: 10,
            attempted_questions: 4,
            total_questions: 12,
            next_lesson_id: "biophysics-10",
            next_lesson_title: "Polymer mechanics",
          },
        ],
      })
      .mockReturnValueOnce(userBSummaryPromise);

    // 1. Visiting #/courses does NOT call learningSummary
    window.location.hash = "/courses";
    render(<App />);
    await screen.findByRole("heading", { name: "Course catalog" });
    expect(summarySpy).not.toHaveBeenCalled();

    // 2. Visiting #/course/biophysics does NOT call learningSummary
    act(() => {
      window.location.hash = "/course/biophysics";
      window.dispatchEvent(new HashChangeEvent("hashchange"));
    });
    await screen.findByRole("heading", { name: "Biophysics", level: 1 });
    expect(summarySpy).not.toHaveBeenCalled();

    // 3. Visiting #/learning calls learningSummary once for guest-a
    await user.click(screen.getByRole("link", { name: /My learning/ }));
    expect(
      await screen.findByText("9 / 10 lessons marked read"),
    ).toBeInTheDocument();
    expect(screen.getByText("5 cards due")).toBeInTheDocument();
    expect(summarySpy).toHaveBeenCalledTimes(1);

    // 4. Switch directly from guest-a to account-b via Account panel
    await user.click(screen.getByRole("link", { name: "Account and data" }));
    await user.click(
      await screen.findByRole("button", { name: "Use an existing account" }),
    );
    await user.type(screen.getByLabelText("Email address"), "b@example.org");
    await user.type(screen.getByLabelText("Password"), "correct-horse-battery");
    await user.click(screen.getByRole("button", { name: "Sign in" }));
    expect(await screen.findByRole("status")).toHaveTextContent("Signed in.");

    // 5. Return to #/learning while account-b's summary is still pending -> guest-a's 9/10 counts MUST NOT leak!
    await user.click(screen.getByRole("link", { name: /My learning/ }));
    await screen.findByRole("link", { name: "Biophysics" });
    expect(screen.queryByText("9 / 10 lessons marked read")).toBeNull();
    expect(screen.queryByText("5 cards due")).toBeNull();

    // Once account-b's summary resolves, account-b's counts appear
    await act(async () => {
      resolveUserBSummary({
        courses: [
          {
            course_id: "biophysics",
            completed_lessons: 1,
            total_lessons: 10,
            due_cards: 0,
            new_cards: 8,
            scheduled_cards: 0,
            total_cards: 8,
            attempted_questions: 0,
            total_questions: 12,
            next_lesson_id: "biophysics-2",
            next_lesson_title: "Thermal fluctuations",
          },
        ],
      });
      await userBSummaryPromise;
    });
    expect(
      await screen.findByText("1 / 10 lessons marked read"),
    ).toBeInTheDocument();
    expect(screen.getByText("8 new cards")).toBeInTheDocument();
  });

  it("keeps active StudyTools session mounted when clearing ?course= because App strips filter query params", async () => {
    const user = userEvent.setup();
    const bioCourse: Course = {
      id: "biophysics",
      title: "Biophysics",
      description: "Mechanics and transport.",
      domain: "Life sciences",
      level: "Year 3",
      maturity: "partial",
      version: "0.3.0",
      lesson_count: 10,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Biophysics syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([bioCourse]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });

    window.location.hash = "/tools/wlc-polymer-force?course=biophysics";
    render(<App />);
    const lpInput = await screen.findByRole(
      "spinbutton",
      { name: "Persistence length Lp (nm)" },
      { timeout: 5000 },
    );
    await user.clear(lpInput);
    await user.type(lpInput, "42");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("Kuhn length b").nextElementSibling,
    ).toHaveTextContent("84 nm");

    // Clicking "Show all study tools" removes ?course= without remounting Calculator
    await user.click(
      screen.getByRole("button", { name: "Show all study tools" }),
    );
    expect(window.location.hash).toBe("#/tools/wlc-polymer-force");
    expect(
      screen.getByRole("spinbutton", { name: "Persistence length Lp (nm)" }),
    ).toHaveValue(42);
    expect(
      screen.getByText("Kuhn length b").nextElementSibling,
    ).toHaveTextContent("84 nm");
  });

  it("keeps active BenchPractice ProtocolRunner mounted when clearing ?course= because App strips filter query params", async () => {
    const user = userEvent.setup();
    const bioCourse: Course = {
      id: "biophysics",
      title: "Biophysics",
      description: "Mechanics and transport.",
      domain: "Life sciences",
      level: "Year 3",
      maturity: "partial",
      version: "0.3.0",
      lesson_count: 10,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Biophysics syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    const dlsProtocol = {
      id: "dls-nanoparticle-sizing-and-dlvo-triage",
      version: "0.1.0",
      title:
        "Dynamic light scattering (DLS) nanoparticle sizing & DLVO stability triage",
      layer: 0,
      summary: "Check nanoparticle sizing and colloidal stability.",
      scenario: "DLS triage scenario.",
      actions: [
        { name: "check_cuvettes", label: "Check cuvettes", params: [] },
      ],
      limitations: ["Formative practice only."],
      sources: [],
    };
    const otherProtocol = {
      ...dlsProtocol,
      id: "micropipette-gravimetric-verification",
      title: "Gravimetric verification of a 1000 µL micropipette",
    };

    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([bioCourse]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      otherProtocol,
      dlsProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(dlsProtocol);
    vi.spyOn(api, "benchReplay").mockResolvedValue({
      protocol_id: dlsProtocol.id,
      protocol_version: "0.1.0",
      seed: 4242,
      mode: "guided",
      finished: false,
      clock_minutes: 1.5,
      guidance: ["Inspect the cuvette."],
      panels: [{ title: "Instrument", rows: [["Status", "Ready"]] }],
      log: [],
      debrief: null,
    });

    window.location.hash = "/bench?course=biophysics";
    render(<App />);
    await user.click(
      await screen.findByRole(
        "button",
        { name: "Start run" },
        { timeout: 5000 },
      ),
    );
    expect(await screen.findByText("(clock 1.5 min)")).toBeInTheDocument();

    // Clicking "Show all bench labs" transitions to #/bench/<protocolId> without remounting ProtocolRunner
    await user.click(
      screen.getByRole("button", { name: "Show all bench labs" }),
    );
    expect(window.location.hash).toBe(`#/bench/${dlsProtocol.id}`);
    expect(screen.getByText("(clock 1.5 min)")).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: dlsProtocol.title }),
    ).toBeInTheDocument();
  });

  it("routes #/review to DailyReviewHub and highlights Daily review in the sidebar navigation", async () => {
    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-review", email: null, is_guest: true },
      csrf_token: "token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "enrollments").mockResolvedValue([]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue({
      policy_version: "retrieval-schedule-v1",
      policy: "Self-rated spaced retrieval.",
      generated_at: "2026-12-26T12:00:00Z",
      counts: { due: 0, new: 0, upcoming: 0 },
      limit: 40,
      due: [],
      new: [],
      limitations: "Ratings schedule study timing only.",
    });

    window.location.hash = "/review";
    render(<App />);

    expect(
      await screen.findByRole("heading", { name: "Daily review", level: 1 }),
    ).toBeInTheDocument();
    expect(screen.getByRole("link", { name: "Daily review" })).toHaveAttribute(
      "aria-current",
      "page",
    );
  });

  it("clears stale learningSummary counts when a subsequent learningSummary fetch fails on revisit", async () => {
    const user = userEvent.setup();
    const bioCourse: Course = {
      id: "biophysics",
      title: "Biophysics",
      description: "Mechanics and transport in living systems.",
      domain: "Life sciences",
      level: "Year 3",
      maturity: "partial",
      version: "0.3.0",
      lesson_count: 10,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Biophysics syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };

    vi.spyOn(console, "warn").mockImplementation(() => {});
    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "guest-stale", email: null, is_guest: true },
      csrf_token: "token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([bioCourse]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: "biophysics",
        content_version: "0.3.0",
        created_at: "2026-01-01T00:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "learningSummary")
      .mockResolvedValueOnce({
        courses: [
          {
            course_id: "biophysics",
            completed_lessons: 4,
            total_lessons: 10,
            due_cards: 7,
            new_cards: 0,
            scheduled_cards: 5,
            total_cards: 12,
            attempted_questions: 3,
            total_questions: 15,
            next_lesson_id: "biophysics-5",
            next_lesson_title: "Membrane potentials",
          },
        ],
      })
      .mockRejectedValueOnce(new ApiError("Service unavailable", 503));

    window.location.hash = "/learning";
    render(<App />);

    expect(await screen.findByText("7 cards due")).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Start daily review (7 due)" }),
    ).toBeInTheDocument();

    // Navigate away and back to trigger a second summary fetch that rejects
    await user.click(screen.getByRole("link", { name: "Course catalog" }));
    await screen.findByRole("heading", { name: "Course catalog" });

    await user.click(screen.getByRole("link", { name: /My learning/ }));
    expect(
      await screen.findByText(
        "Per-course reading and review counts are temporarily unavailable.",
      ),
    ).toBeInTheDocument();
    expect(screen.queryByText("7 cards due")).toBeNull();
    expect(
      screen.queryByRole("link", { name: "Start daily review (7 due)" }),
    ).toBeNull();
    expect(screen.queryByText("4 / 10 lessons marked read")).toBeNull();
  });

  it("preserves skip-link focus on initial mount and moves focus to active tool/protocol headings on in-page switches", async () => {
    const user = userEvent.setup();
    const pipetteProtocol = {
      id: "micropipette-gravimetric-verification",
      version: "0.1.0",
      title: "Gravimetric verification of a 1000 µL micropipette",
      layer: 0,
      summary: "Check a pipette by weighing water.",
      scenario: "Routine gravimetric verification.",
      actions: [{ name: "fit_tip", label: "Fit tip", params: [] }],
      limitations: ["Formative practice only."],
      sources: [],
    };
    const asepticProtocol = {
      ...pipetteProtocol,
      id: "aseptic-medium-change-with-hidden-contamination",
      title: "Aseptic medium change with hidden contamination",
    };
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      pipetteProtocol,
      asepticProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockImplementation(async (id) =>
      id === asepticProtocol.id ? asepticProtocol : pipetteProtocol,
    );

    window.location.hash = "/tools/dilution";
    render(<App />);

    expect(
      await screen.findByRole(
        "heading",
        { name: "Dilution", level: 2 },
        { timeout: 5000 },
      ),
    ).toBeInTheDocument();
    // Initial mount must not steal focus onto <main> ahead of the Skip Link
    expect(screen.getByRole("main")).not.toHaveFocus();

    // Switching calculators within #/tools/... focuses the new calculator heading instead of <main>
    await user.click(screen.getByRole("link", { name: "Buffer pH" }));
    await waitFor(() =>
      expect(
        screen.getByRole("heading", {
          name: "Buffer pH",
          level: 2,
        }),
      ).toHaveFocus(),
    );
    expect(screen.getByRole("main")).not.toHaveFocus();

    // Cross-section navigation to Bench practice moves focus to <main>
    await user.click(screen.getByRole("link", { name: "Bench practice" }));
    expect(
      await screen.findByRole(
        "heading",
        { name: pipetteProtocol.title, level: 2 },
        { timeout: 5000 },
      ),
    ).toBeInTheDocument();
    expect(screen.getByRole("main")).toHaveFocus();

    // Switching protocols within #/bench/... focuses the new protocol heading instead of <main>
    await user.click(screen.getByRole("link", { name: asepticProtocol.title }));
    await waitFor(() =>
      expect(
        screen.getByRole("heading", {
          name: asepticProtocol.title,
          level: 2,
        }),
      ).toHaveFocus(),
    );
    expect(screen.getByRole("main")).not.toHaveFocus();
  });

  it("preserves assessment heading focus on same-course gradebook transitions, browser back/forward, and restores main focus when closing back to gradebook", async () => {
    const user = userEvent.setup();
    const course: Course = {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      description: "Reason about cell experiments.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.35.0",
      lesson_count: 0,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Test syllabus.",
      license: "CC-BY-4.0",
      review_status: "unreviewed",
      assessment_policy: {},
    };
    const plan: AssessmentPlan = {
      course_id: course.id,
      content_version: course.version,
      grading_mode: "graded-course",
      course_grade_status: "configured_no_submissions",
      categories: [],
      category_aggregation: "points",
      attempt_policy: "Up to two attempts.",
      solution_release: "After submission.",
      late_policy: "No deadlines.",
      appeals: "Request a human review.",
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
      limitations: "Practice does not establish course completion.",
    };
    const reviewQueue: ReviewQueue = {
      course_id: course.id,
      content_version: course.version,
      policy_version: "retrieval-schedule-v1",
      policy: "Self-rated retrieval.",
      generated_at: "2026-10-10T12:00:00Z",
      counts: { due: 0, new: 0, upcoming: 0 },
      due: [],
      new: [],
      upcoming: [],
      limitations: "Self-ratings are not grades.",
    };

    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "learner-1", email: "a@example.org", is_guest: false },
      csrf_token: "token",
    });
    vi.spyOn(api, "courses").mockResolvedValue([course]);
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
    });
    vi.spyOn(api, "enrollments").mockResolvedValue([
      {
        course_id: course.id,
        content_version: course.version,
        created_at: "2026-10-10T12:00:00Z",
      },
    ]);
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "course").mockResolvedValue(course);
    vi.spyOn(api, "progress").mockResolvedValue([]);
    vi.spyOn(api, "notes").mockResolvedValue([]);
    vi.spyOn(api, "attempts").mockResolvedValue([]);
    vi.spyOn(api, "gradebook").mockResolvedValue(gradebook);
    vi.spyOn(api, "assessmentPlan").mockResolvedValue(plan);
    vi.spyOn(api, "gradedSubmissions").mockResolvedValue([]);
    vi.spyOn(api, "reviewQueue").mockResolvedValue(reviewQueue);
    vi.spyOn(api, "archivedCourseVersions").mockResolvedValue([]);
    vi.spyOn(api, "gradedAssessment").mockResolvedValue({
      course_id: course.id,
      assessment_id: "homework-1",
      title: "Control analysis",
      content_version: course.version,
      points: 2,
      attempts_used: 0,
      attempt_limit: 2,
      schedule_status: "open",
      questions: [],
    });
    vi.spyOn(api, "practiceAssessment").mockResolvedValue({
      course_id: course.id,
      assessment_id: "practice-one",
      title: "Control-selection practice",
      content_version: course.version,
      points: 1,
      questions: [],
    });

    window.location.hash = "/course/cell-biology/gradebook";
    render(<App />);

    // Opening a graded assignment from the gradebook focuses its h2 instead of <main>
    const openAssignmentBtn = await screen.findByRole(
      "button",
      { name: "Open assignment" },
      { timeout: 5000 },
    );
    await user.click(openAssignmentBtn);
    const gradedHeading = await screen.findByRole("heading", {
      name: "Control analysis",
      level: 2,
    });
    await waitFor(() => expect(gradedHeading).toHaveFocus());
    expect(screen.getByRole("main")).not.toHaveFocus();

    // Opening a practice set from the gradebook focuses its h2 instead of <main>
    await user.click(screen.getByRole("button", { name: "Open practice set" }));
    const practiceHeading = await screen.findByRole("heading", {
      name: "Control-selection practice",
      level: 2,
    });
    await waitFor(() => expect(practiceHeading).toHaveFocus());
    expect(screen.getByRole("main")).not.toHaveFocus();

    // Browser Back/Forward hash navigation back to the graded assignment focuses its h2 instead of <main>
    act(() => {
      window.location.hash =
        "/course/cell-biology/gradebook/assessment/homework-1";
      window.dispatchEvent(new HashChangeEvent("hashchange"));
    });
    const backGradedHeading = await screen.findByRole("heading", {
      name: "Control analysis",
      level: 2,
    });
    await waitFor(() => expect(backGradedHeading).toHaveFocus());
    expect(screen.getByRole("main")).not.toHaveFocus();

    // Browser Forward hash navigation to the practice set focuses its h2 instead of <main>
    act(() => {
      window.location.hash =
        "/course/cell-biology/gradebook/assessment/practice-one";
      window.dispatchEvent(new HashChangeEvent("hashchange"));
    });
    const forwardPracticeHeading = await screen.findByRole("heading", {
      name: "Control-selection practice",
      level: 2,
    });
    await waitFor(() => expect(forwardPracticeHeading).toHaveFocus());
    expect(screen.getByRole("main")).not.toHaveFocus();

    // Closing back to .../gradebook restores focus to <main>
    await user.click(
      screen.getByRole("button", { name: "Close practice set" }),
    );
    expect(window.location.hash).toBe("#/course/cell-biology/gradebook");
    await waitFor(() => expect(screen.getByRole("main")).toHaveFocus());
  });
});

describe("Wave 21 route document titles and learner-data error recovery", () => {
  it("keeps the learner-data Retry button mounted and focused across retries and moves focus to main heading on recovery", async () => {
    const user = userEvent.setup({ delay: null });
    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "u-1", email: "learner@example.org", is_guest: false },
      csrf_token: "csrf-1",
    });
    vi.spyOn(api, "courses").mockResolvedValue([
      {
        id: "cell-biology",
        title: "Foundations of Cell Biology",
        description: "Partial course.",
        domain: "Life sciences",
        level: "Year 1",
        maturity: "partial",
        version: "0.35.0",
        lesson_count: 1,
        limitations: [],
      },
    ]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [],
    });
    vi.spyOn(api, "sources").mockResolvedValue([]);

    let rejectRetryOnce!: (reason: Error) => void;
    let resolveRetryTwice!: (value: []) => void;
    const enrollmentsSpy = vi
      .spyOn(api, "enrollments")
      .mockRejectedValueOnce(new Error("Enrollment store temporarily down"))
      .mockImplementationOnce(
        () =>
          new Promise((_resolve, reject) => {
            rejectRetryOnce = reject;
          }),
      )
      .mockImplementationOnce(
        () =>
          new Promise((resolve) => {
            resolveRetryTwice = resolve;
          }),
      );
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);

    window.location.hash = "/courses";
    render(<App />);

    await waitFor(() =>
      expect(document.title).toBe("Course catalog · uniStemCourseSimulators"),
    );

    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent("Enrollment store temporarily down");
    const retryButton = screen.getByRole("button", { name: "Retry" });
    expect(alert.contains(retryButton)).toBe(false);
    retryButton.focus();
    expect(retryButton).toHaveFocus();

    // Clicking Retry keeps the button mounted with aria-disabled="true" and Retrying…
    await user.click(retryButton);
    expect(retryButton).toBeInTheDocument();
    expect(retryButton).toHaveAttribute("aria-disabled", "true");
    expect(retryButton).toHaveTextContent("Retrying…");
    expect(retryButton).toHaveFocus();
    expect(enrollmentsSpy).toHaveBeenCalledTimes(2);

    // Clicking the aria-disabled="true" Retry button again while pending does not fire another request
    await user.click(retryButton);
    expect(enrollmentsSpy).toHaveBeenCalledTimes(2);

    // Repeated error retains focus on the Retry button
    await act(async () => {
      rejectRetryOnce(new Error("Still down"));
    });
    expect(retryButton).toHaveAttribute("aria-disabled", "false");
    expect(retryButton).toHaveTextContent("Retry");
    expect(retryButton).toHaveFocus();

    // Recovery moves focus to the main heading and clears the alert
    await user.click(retryButton);
    await act(async () => {
      resolveRetryTwice([]);
    });
    await waitFor(() => expect(enrollmentsSpy).toHaveBeenCalledTimes(3));
    await waitFor(() => expect(screen.queryByRole("alert")).toBeNull());
    expect(screen.getByRole("heading", { level: 1 })).toHaveFocus();
  });

  it("does not steal focus to h1 if the user moves focus elsewhere during a pending learner-data retry", async () => {
    const user = userEvent.setup({ delay: null });
    vi.spyOn(api, "session").mockResolvedValue({
      user: { id: "u-focus", email: "focus@example.org", is_guest: false },
      csrf_token: "csrf-focus",
    });
    vi.spyOn(api, "courses").mockResolvedValue([
      {
        id: "cell-biology",
        title: "Foundations of Cell Biology",
        description: "Partial course.",
        domain: "Life sciences",
        level: "Year 1",
        maturity: "partial",
        version: "0.35.0",
        lesson_count: 1,
        limitations: [],
      },
    ]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [],
    });
    vi.spyOn(api, "sources").mockResolvedValue([]);

    let resolveRetry!: (value: []) => void;
    const enrollmentsSpy = vi
      .spyOn(api, "enrollments")
      .mockRejectedValueOnce(new Error("Temporary network hiccup"))
      .mockImplementationOnce(
        () =>
          new Promise((resolve) => {
            resolveRetry = resolve;
          }),
      );
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);

    window.location.hash = "/courses";
    render(<App />);

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Temporary network hiccup",
    );
    const retryButton = screen.getByRole("button", { name: "Retry" });
    await user.click(retryButton);
    expect(enrollmentsSpy).toHaveBeenCalledTimes(2);
    expect(retryButton).toHaveAttribute("aria-disabled", "true");

    // Move focus to another control while the retry is in flight
    const darkModeButton = screen.getByRole("button", { name: "Dark mode" });
    darkModeButton.focus();
    expect(darkModeButton).toHaveFocus();

    await act(async () => {
      resolveRetry([]);
    });
    await waitFor(() => expect(screen.queryByRole("alert")).toBeNull());
    expect(darkModeButton).toHaveFocus();
    expect(screen.getByRole("heading", { level: 1 })).not.toHaveFocus();
  });

  it("clears an actively visible learner-data error alert when signing out", async () => {
    const user = userEvent.setup({ delay: null });
    vi.spyOn(api, "session")
      .mockResolvedValueOnce({
        user: { id: "u-2", email: "signedin@example.org", is_guest: false },
        csrf_token: "csrf-2",
      })
      .mockResolvedValueOnce({ user: null, csrf_token: null });
    vi.spyOn(api, "courses").mockResolvedValue([]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [],
    });
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "enrollments").mockRejectedValueOnce(
      new Error("Active learner-data failure"),
    );
    vi.spyOn(api, "bookmarks").mockResolvedValue([]);
    vi.spyOn(api, "logout").mockResolvedValue(undefined);

    window.location.hash = "/account";
    render(<App />);

    await waitFor(() =>
      expect(document.title).toBe("Account and data · uniStemCourseSimulators"),
    );
    const activeAlert = await screen.findByRole("alert");
    expect(activeAlert).toHaveTextContent("Active learner-data failure");
    await user.click(
      await screen.findByRole(
        "button",
        { name: "Sign out" },
        { timeout: 5000 },
      ),
    );
    await waitFor(() => expect(screen.queryByRole("alert")).toBeNull());
  });

  it("sets descriptive document.title for parameterized routes and startupError", async () => {
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([
      {
        id: "cell-biology",
        title: "Foundations of Cell Biology",
        description: "Partial course.",
        domain: "Life sciences",
        level: "Year 1",
        maturity: "partial",
        version: "0.35.0",
        lesson_count: 1,
        limitations: [],
      },
    ]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [],
    });
    vi.spyOn(api, "sources").mockResolvedValue([]);
    vi.spyOn(api, "course").mockResolvedValue({
      id: "cell-biology",
      title: "Foundations of Cell Biology",
      description: "Partial course.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.35.0",
      lesson_count: 1,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "",
      license: "CC-BY-4.0",
      review_status: {},
      assessment_policy: {},
    });
    vi.spyOn(api, "benchProtocols").mockResolvedValue([]);

    window.location.hash = "/courses";
    const first = render(<App />);

    await waitFor(() =>
      expect(document.title).toBe("Course catalog · uniStemCourseSimulators"),
    );

    const routeExpectations: [string, string][] = [
      [
        "/course/cell-biology/gradebook",
        "Practice gradebook · Foundations of Cell Biology · uniStemCourseSimulators",
      ],
      [
        "/course/cell-biology/cases",
        "Case studio · Foundations of Cell Biology · uniStemCourseSimulators",
      ],
      [
        "/tools/diffusion",
        "Diffusion timescale · Study tools · uniStemCourseSimulators",
      ],
      [
        "/bench/micropipette-gravimetric-verification",
        "Gravimetric verification of a 1000 µL micropipette · Bench practice · uniStemCourseSimulators",
      ],
      ["/learning", "My learning · uniStemCourseSimulators"],
    ];
    for (const [hash, expectedTitle] of routeExpectations) {
      act(() => {
        window.location.hash = hash;
        window.dispatchEvent(new HashChangeEvent("hashchange"));
      });
      await waitFor(() => expect(document.title).toBe(expectedTitle));
    }
    first.unmount();

    vi.spyOn(api, "session").mockRejectedValueOnce(new Error("Backend down"));
    window.location.hash = "/courses";
    render(<App />);
    await waitFor(() =>
      expect(document.title).toBe("Unable to load · uniStemCourseSimulators"),
    );
  });

  it("toggles TrackActions filter back to all when clicking an active track filter", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });
    vi.spyOn(api, "courses").mockResolvedValue([
      {
        id: "cell-biology",
        title: "Foundations of Cell Biology",
        description: "Partial course.",
        domain: "Life sciences",
        level: "Year 1",
        maturity: "partial",
        version: "0.35.0",
        lesson_count: 1,
        limitations: [],
      },
      {
        id: "circuits",
        title: "Circuits I",
        description: "Partial course.",
        domain: "Engineering",
        level: "Year 2",
        maturity: "partial",
        version: "0.1.0",
        lesson_count: 1,
        limitations: [],
      },
    ]);
    vi.spyOn(api, "curriculum").mockResolvedValue({
      schema_version: "1.0",
      description: "Test map",
      nodes: [],
      pathways: [],
      alignment_maps: [],
      degree_tracks: [
        {
          id: "track-bio",
          title: "Biology Track",
          goal: "Study cell biology.",
          non_credential_disclaimer: "Self-study planning guide only.",
          foundation_course_ids: ["cell-biology"],
          core_course_ids: [],
          advanced_or_queued_course_ids: [],
          hands_on_projects: [],
        },
      ],
    });
    vi.spyOn(api, "sources").mockResolvedValue([]);

    window.location.hash = "/courses";
    render(<App />);

    const tracksHeading = await screen.findByRole("heading", {
      name: /Degree tracks/i,
    });
    const tracksSection = tracksHeading.closest("section") as HTMLElement;
    await user.click(within(tracksSection).getByText("Biology Track"));
    const filterButton = within(tracksSection).getByRole("button", {
      name: "Filter catalog to this track for Biology Track",
    });
    expect(filterButton).toHaveAttribute("aria-pressed", "false");

    await user.click(filterButton);
    expect(filterButton).toHaveAttribute("aria-pressed", "true");
    expect(screen.queryByRole("link", { name: "Circuits I" })).toBeNull();

    // Clicking again toggles track filter back to "all"
    await user.click(filterButton);
    expect(filterButton).toHaveAttribute("aria-pressed", "false");
    expect(
      screen.getByRole("link", { name: "Circuits I" }),
    ).toBeInTheDocument();
  });
});
