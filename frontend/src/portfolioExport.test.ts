import { afterEach, describe, expect, it, vi } from "vitest";
import {
  buildStudyPortfolioMarkdown,
  downloadStudyPortfolioMarkdown,
} from "./portfolioExport";
import type {
  CourseSummary,
  DegreeTrack,
  Enrollment,
  LearningCourseSummary,
} from "./types";

const courses: CourseSummary[] = [
  {
    id: "cell-biology",
    title: "Foundations of Cell and Molecular Biology",
    description: "Reason about cells and molecular experiments.",
    domain: "Life sciences",
    level: "Year 1",
    maturity: "partial",
    version: "0.4.0",
    lesson_count: 14,
    limitations: ["Partial package."],
  },
  {
    id: "biophysics",
    title: "Biophysics",
    description: "Quantitative mechanics and transport in living systems.",
    domain: "Life sciences",
    level: "Year 3",
    maturity: "partial",
    version: "0.2.0",
    lesson_count: 12,
    limitations: ["Partial package."],
  },
  {
    id: "circuits",
    title: "Circuits I",
    description: "Analyze linear electrical networks.",
    domain: "Engineering",
    level: "Year 2",
    maturity: "partial",
    version: "0.3.0",
    lesson_count: 10,
    limitations: ["Partial package."],
  },
];

const enrollments: Enrollment[] = [
  {
    course_id: "cell-biology",
    content_version: "0.3.0",
    created_at: "2026-01-01T00:00:00Z",
  },
  {
    course_id: "biophysics",
    content_version: "0.2.0",
    created_at: "2026-01-02T00:00:00Z",
  },
];

const learningSummary: Record<string, LearningCourseSummary> = {
  "cell-biology": {
    course_id: "cell-biology",
    completed_lessons: 3,
    total_lessons: 14,
    due_cards: 4,
    new_cards: 2,
    scheduled_cards: 8,
    total_cards: 14,
    attempted_questions: 5,
    total_questions: 20,
    provisional_mastered_objectives: 2,
    total_objectives: 6,
    next_lesson_id: "cell-biology-4",
    next_lesson_title: "Controls and confounders",
  },
  biophysics: {
    course_id: "biophysics",
    completed_lessons: 12,
    total_lessons: 12,
    due_cards: 0,
    new_cards: 0,
    scheduled_cards: 0,
    total_cards: 0,
    attempted_questions: 0,
    total_questions: 0,
    next_lesson_id: null,
    next_lesson_title: null,
  },
};

const degreeTracks: DegreeTrack[] = [
  {
    id: "track-regen",
    title: "Regenerative Medicine & Bioengineering",
    goal: "Cell biology to biofabrication.",
    non_credential_disclaimer: "Self-study planning track only.",
    foundation_course_ids: ["cell-biology"],
    core_course_ids: ["biomaterials"],
    advanced_or_queued_course_ids: [],
    hands_on_projects: [],
  },
  {
    id: "track-ece",
    title: "Electrical & Computer Engineering",
    goal: "Circuits and embedded systems.",
    non_credential_disclaimer: "Self-study planning track only.",
    foundation_course_ids: ["circuits"],
    core_course_ids: [],
    advanced_or_queued_course_ids: [],
    hands_on_projects: [],
  },
];

describe("buildStudyPortfolioMarkdown", () => {
  it("includes a header, generated date, disclaimer, pinned tracks, per-course progress, and bookmarks", () => {
    const markdown = buildStudyPortfolioMarkdown({
      courses,
      enrollments,
      learningSummary,
      bookmarks: ["cell-biology", "circuits"],
      pinnedTrackIds: ["track-regen"],
      degreeTracks,
      generatedAt: "2027-01-01T13:52:35.123Z",
    });

    expect(markdown).toContain("# uniStemCourseSimulators — Study Portfolio");
    expect(markdown).toContain("- **Generated:** 2027-01-01T13:52:35Z");
    expect(markdown).toContain("- **Enrolled courses:** 2");
    expect(markdown).toContain("- **Bookmarked courses:** 2");
    expect(markdown).toContain("- **Pinned target tracks:** 1");
    expect(markdown).toContain("not an academic transcript");
    expect(markdown).toContain("## Study goal and target tracks");
    expect(markdown).toContain("### Regenerative Medicine & Bioengineering");
    expect(markdown).toContain("Cell biology to biofabrication.");
    expect(markdown).not.toContain("### Electrical & Computer Engineering");
    expect(markdown).toContain(
      "### Foundations of Cell and Molecular Biology (`cell-biology`)",
    );
    expect(markdown).toContain(
      "- **Enrollment:** content v0.3.0 · update available (v0.4.0)",
    );
    expect(markdown).toContain(
      "- **Reading progress:** 3 / 14 lessons marked read (21%)",
    );
    expect(markdown).toContain(
      "- **Retrieval cards:** 4 due · 2 not yet reviewed · 8 scheduled later · 14 total",
    );
    expect(markdown).toContain(
      "- **Practice attempts:** 5 / 20 practice items attempted",
    );
    expect(markdown).toContain(
      "- **Objective practice indicators (provisional):** 2 / 6 met",
    );
    expect(markdown).toContain(
      "- **Next lesson:** Controls and confounders (`cell-biology-4`)",
    );
    expect(markdown).toContain("- **Bookmarked:** yes");
    expect(markdown).toContain(
      "- **Next lesson:** all available lessons are marked read",
    );
    expect(markdown).toContain("## Bookmarked for later");
    expect(markdown).toContain("- Circuits I (`circuits`)");
    expect(markdown.endsWith("\n")).toBe(true);
  });

  it("falls back to neutral messaging when nothing is pinned, enrolled, or bookmarked", () => {
    const markdown = buildStudyPortfolioMarkdown({
      courses,
      enrollments: [],
      bookmarks: [],
      generatedAt: "2027-01-01T00:00:00Z",
    });

    expect(markdown).toContain(
      "- _No degree track is pinned. Pin a self-study target track",
    );
    expect(markdown).toContain("- _No enrollments yet._");
    expect(markdown).toContain(
      "- _No bookmarked courses outside current enrollments._",
    );
  });

  it("notes unavailable summaries and collapses newlines in course titles", () => {
    const markdown = buildStudyPortfolioMarkdown({
      courses: [
        {
          ...courses[0],
          title: "Foundations\nof Cell # Biology",
        },
      ],
      enrollments: [enrollments[0]],
      learningSummary: {},
      summaryUnavailable: true,
      bookmarks: [],
      generatedAt: "2027-01-01T00:00:00Z",
    });

    expect(markdown).toContain(
      "### Foundations of Cell # Biology (`cell-biology`)",
    );
    expect(markdown).toContain(
      "- **Progress:** per-course reading and review counts are temporarily unavailable.",
    );
  });
});

describe("downloadStudyPortfolioMarkdown", () => {
  afterEach(() => {
    vi.useRealTimers();
    vi.restoreAllMocks();
  });

  function stubDownloadEnvironment() {
    const createObjectURL = vi.fn(() => "blob:portfolio-test");
    const revokeObjectURL = vi.fn();
    vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(() => {});
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: createObjectURL,
    });
    Object.defineProperty(URL, "revokeObjectURL", {
      configurable: true,
      value: revokeObjectURL,
    });
    let capturedAnchor: HTMLAnchorElement | null = null;
    const originalAppend = document.body.append.bind(document.body);
    vi.spyOn(document.body, "append").mockImplementation((...nodes) => {
      for (const node of nodes) {
        if (node instanceof HTMLAnchorElement) capturedAnchor = node;
      }
      originalAppend(...nodes);
    });
    return {
      createObjectURL,
      getAnchor: () => capturedAnchor as HTMLAnchorElement | null,
    };
  }

  it("downloads uniStemCourseSimulators-study-portfolio.md as UTF-8 Markdown", () => {
    const { createObjectURL, getAnchor } = stubDownloadEnvironment();
    const ok = downloadStudyPortfolioMarkdown("# Portfolio\n");
    expect(ok).toBe(true);
    expect(createObjectURL).toHaveBeenCalledTimes(1);
    const blob = (createObjectURL.mock.calls[0] as unknown[])[0] as Blob;
    expect(blob.type).toBe("text/markdown;charset=utf-8");
    expect(getAnchor()?.download).toBe(
      "uniStemCourseSimulators-study-portfolio.md",
    );
  });

  it("sanitizes an unsafe filename base", () => {
    const { getAnchor } = stubDownloadEnvironment();
    expect(downloadStudyPortfolioMarkdown("# x\n", "../evil name:*?")).toBe(
      true,
    );
    expect(getAnchor()?.download).toBe("evil-name.md");
  });

  it("returns false and warns when the download cannot be created", () => {
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: vi.fn(() => {
        throw new Error("Blob blocked");
      }),
    });
    expect(downloadStudyPortfolioMarkdown("# x\n")).toBe(false);
    expect(warnSpy).toHaveBeenCalled();
  });
});
