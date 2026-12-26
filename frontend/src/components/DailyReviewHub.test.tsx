import { act, fireEvent, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { api } from "../api";
import type {
  CardSchedule,
  CourseSummary,
  CurriculumMap,
  DailyReviewCard,
  DailyReviewQueue,
  Enrollment,
} from "../types";
import { DailyReviewHub } from "./DailyReviewHub";

afterEach(() => {
  vi.restoreAllMocks();
});

const courses: CourseSummary[] = [
  {
    id: "cryobiology",
    title: "Cryobiology & Biopreservation",
    description: "Low-temperature biophysics.",
    domain: "Biomedical Engineering",
    level: "Year 4",
    maturity: "partial",
    version: "0.2.0",
    lesson_count: 17,
    limitations: [],
  },
  {
    id: "mass-spec",
    title: "Mass Spectrometry & Proteomics",
    description: "Bioanalytical mass spectrometry.",
    domain: "Chemistry",
    level: "Year 4",
    maturity: "partial",
    version: "0.2.0",
    lesson_count: 17,
    limitations: [],
  },
];

const enrollments: Enrollment[] = [
  {
    course_id: "cryobiology",
    content_version: "0.2.0",
    created_at: "2026-12-20T00:00:00Z",
  },
  {
    course_id: "mass-spec",
    content_version: "0.2.0",
    created_at: "2026-12-21T00:00:00Z",
  },
];

const curriculum: CurriculumMap = {
  schema_version: "1.0",
  description: "Daily review test map.",
  nodes: [],
  pathways: [],
  alignment_maps: [],
  degree_tracks: [
    {
      id: "track-cryo",
      title: "Biopreservation Track",
      goal: "Cryobiology studies.",
      non_credential_disclaimer: "Self-study only.",
      foundation_course_ids: [],
      core_course_ids: ["cryobiology"],
      advanced_or_queued_course_ids: [],
      hands_on_projects: [],
    },
    {
      id: "track-analytical",
      title: "Analytical Chemistry Track",
      goal: "Mass spectrometry studies.",
      non_credential_disclaimer: "Self-study only.",
      foundation_course_ids: [],
      core_course_ids: ["mass-spec"],
      advanced_or_queued_course_ids: [],
      hands_on_projects: [],
    },
  ],
};

function makeSchedule(overrides: Partial<CardSchedule> = {}): CardSchedule {
  return {
    policy_version: "retrieval-schedule-v1",
    last_rating: "good",
    review_count: 1,
    repetitions: 1,
    ease: 2.5,
    interval_days: 1,
    due_at: "2026-12-27T12:00:00Z",
    reviewed_at: "2026-12-26T12:00:00Z",
    due: false,
    ...overrides,
  };
}

function makeCard(
  courseId: string,
  courseTitle: string,
  cardId: string,
  overrides: Partial<DailyReviewCard> = {},
): DailyReviewCard {
  return {
    course_id: courseId,
    course_title: courseTitle,
    card_id: cardId,
    lesson_id: `${courseId}-1`,
    lesson_title: `${courseTitle} Lesson 1`,
    front: `Question for ${cardId}`,
    back: `Answer for ${cardId}`,
    learning_objective_ids: [],
    schedule: null,
    content_changed_since_last_review: false,
    ...overrides,
  };
}

function makeQueue(
  overrides: Partial<DailyReviewQueue> = {},
): DailyReviewQueue {
  return {
    policy_version: "retrieval-schedule-v1",
    policy: "Self-rated spaced retrieval schedule.",
    generated_at: "2026-12-26T12:00:00Z",
    counts: {
      due: 1,
      new: 1,
      upcoming: 1,
      total_due_all_courses: 1,
      total_new_all_courses: 1,
      returned: 2,
    },
    limit: 40,
    due: [
      makeCard("cryobiology", "Cryobiology & Biopreservation", "cryo-due-1", {
        schedule: makeSchedule({ due: true }),
      }),
    ],
    new: [makeCard("mass-spec", "Mass Spectrometry & Proteomics", "ms-new-1")],
    limitations:
      "Ratings schedule study timing and are not practice scores or mastery evidence.",
    ...overrides,
  };
}

describe("DailyReviewHub cross-course spaced retrieval", () => {
  it("prompts unauthenticated visitors to sign in or start a guest session without fetching", () => {
    const fetchSpy = vi.spyOn(api, "dailyReviewQueue");
    render(
      <DailyReviewHub
        hasSession={false}
        courses={courses}
        enrollments={[]}
        curriculum={curriculum}
      />,
    );
    expect(
      screen.getByRole("heading", { name: "Daily review", level: 1 }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Start a guest session or sign in" }),
    ).toHaveAttribute("href", "#/account");
    expect(fetchSpy).not.toHaveBeenCalled();
  });

  it("loads cross-course queue with AbortController cleanup, runs Focus Mode with guarded keyboard shortcuts, and updates progress", async () => {
    const user = userEvent.setup();
    let capturedSignal: AbortSignal | undefined;
    const queueSpy = vi
      .spyOn(api, "dailyReviewQueue")
      .mockImplementation(async (options) => {
        capturedSignal = options?.signal;
        return makeQueue();
      });
    const reviewSpy = vi
      .spyOn(api, "reviewCard")
      .mockResolvedValueOnce({
        card_id: "cryo-due-1",
        lesson_id: "cryobiology-1",
        rating: "good",
        schedule: makeSchedule({ interval_days: 6, review_count: 2 }),
      })
      .mockResolvedValueOnce({
        card_id: "ms-new-1",
        lesson_id: "mass-spec-1",
        rating: "easy",
        schedule: makeSchedule({
          interval_days: 4,
          last_rating: "easy",
          review_count: 1,
        }),
      });

    const { container, unmount } = render(
      <div>
        <input aria-label="Scratchpad input" />
        <textarea aria-label="Scratchpad notes" />
        <div contentEditable aria-label="Editable scratchpad" />
        <DailyReviewHub
          hasSession
          courses={courses}
          enrollments={enrollments}
          curriculum={curriculum}
        />
      </div>,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();
    expect(queueSpy).toHaveBeenCalledWith({
      courseId: undefined,
      signal: expect.any(AbortSignal),
    });
    expect(capturedSignal?.aborted).toBe(false);

    // Cross-course summary counts
    const summary = screen.getByLabelText("Daily review summary");
    expect(
      within(summary).getByText("Due now").nextElementSibling,
    ).toHaveTextContent("1");
    expect(
      within(summary).getByText("Not yet reviewed").nextElementSibling,
    ).toHaveTextContent("1");
    expect(
      within(summary).getByText("Scheduled later").nextElementSibling,
    ).toHaveTextContent("1");

    // Source course & lesson links on Focus Mode card
    const focusCard = container.querySelector(
      ".review-focus-card",
    ) as HTMLElement;
    expect(
      within(focusCard).getByRole("link", {
        name: "Cryobiology & Biopreservation",
      }),
    ).toHaveAttribute("href", "#/course/cryobiology");
    expect(
      within(focusCard).getByRole("link", {
        name: "Cryobiology & Biopreservation Lesson 1",
      }),
    ).toHaveAttribute("href", "#/course/cryobiology/lesson/cryobiology-1");

    // Initial progress bar
    const progressBar = screen.getByRole("progressbar", {
      name: "Session progress: 0 of 2 active cards reviewed",
    });
    expect(progressBar).toHaveAttribute("value", "0");
    expect(progressBar).toHaveAttribute("max", "2");

    // Persistent polite live region with NO nested role="status"
    const liveStatus = container.querySelector(
      ".review-hub-status",
    ) as HTMLElement;
    expect(liveStatus).toHaveAttribute("aria-live", "polite");
    expect(liveStatus).toHaveAttribute("aria-atomic", "true");
    expect(liveStatus).not.toHaveAttribute("role");
    expect(liveStatus.querySelector('[role="status"], [aria-live]')).toBeNull();

    // Shortcut guards: IME composing, modifiers, input, textarea, select, button, link, contentEditable
    fireEvent.keyDown(window, { key: " ", isComposing: true });
    expect(screen.queryByText("Answer for cryo-due-1")).toBeNull();

    fireEvent.keyDown(window, { key: " ", ctrlKey: true });
    expect(screen.queryByText("Answer for cryo-due-1")).toBeNull();

    const scratchInput = screen.getByLabelText("Scratchpad input");
    scratchInput.focus();
    fireEvent.keyDown(scratchInput, { key: " " });
    expect(screen.queryByText("Answer for cryo-due-1")).toBeNull();

    const scratchTextarea = screen.getByLabelText("Scratchpad notes");
    scratchTextarea.focus();
    fireEvent.keyDown(scratchTextarea, { key: " " });
    expect(screen.queryByText("Answer for cryo-due-1")).toBeNull();

    const courseSelect = screen.getByRole("combobox", { name: "Course" });
    courseSelect.focus();
    fireEvent.keyDown(courseSelect, { key: " " });
    expect(screen.queryByText("Answer for cryo-due-1")).toBeNull();

    const revealBtn = screen.getByRole("button", { name: "Reveal answer" });
    revealBtn.focus();
    fireEvent.keyDown(revealBtn, { key: " " });
    expect(screen.queryByText("Answer for cryo-due-1")).toBeNull();

    const courseLink = within(focusCard).getByRole("link", {
      name: "Cryobiology & Biopreservation",
    });
    courseLink.focus();
    fireEvent.keyDown(courseLink, { key: " " });
    expect(screen.queryByText("Answer for cryo-due-1")).toBeNull();

    const editable = screen.getByLabelText("Editable scratchpad");
    editable.focus();
    fireEvent.keyDown(editable, { key: " " });
    expect(screen.queryByText("Answer for cryo-due-1")).toBeNull();

    // Rating shortcuts do not fire before answer is revealed
    editable.blur();
    await user.keyboard("3");
    expect(reviewSpy).not.toHaveBeenCalled();

    // Space reveals answer when focus is outside blocked elements
    await user.keyboard(" ");
    expect(screen.getByText("Answer for cryo-due-1")).toBeInTheDocument();

    // Rating shortcuts blocked during composing / modifier / focus on button
    fireEvent.keyDown(window, { key: "3", isComposing: true });
    fireEvent.keyDown(window, { key: "3", metaKey: true });
    revealBtn.focus();
    fireEvent.keyDown(revealBtn, { key: "3" });
    expect(reviewSpy).not.toHaveBeenCalled();

    // Pressing "3" rates card 1 as "good" and advances to card 2
    revealBtn.blur();
    await user.keyboard("3");
    expect(reviewSpy).toHaveBeenCalledWith("cryobiology", "cryo-due-1", "good");
    expect(
      await screen.findByText("Question for ms-new-1"),
    ).toBeInTheDocument();
    expect(liveStatus).toHaveTextContent(
      /Saved “good”\. Next review in 6 days/,
    );
    expect(
      screen.getByRole("progressbar", {
        name: "Session progress: 1 of 2 active cards reviewed",
      }),
    ).toHaveAttribute("value", "1");

    // Reveal card 2 via Space and rate "4" (easy) to reach caught-up state
    await user.keyboard(" ");
    expect(screen.getByText("Answer for ms-new-1")).toBeInTheDocument();
    await user.keyboard("4");
    expect(reviewSpy).toHaveBeenCalledWith("mass-spec", "ms-new-1", "easy");
    expect(
      await screen.findByText(/All active cards in this view are caught up/),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("progressbar", {
        name: "Session progress: 2 of 2 active cards reviewed",
      }),
    ).toHaveAttribute("value", "2");

    // Unmount aborts the request controller cleanly
    unmount();
    expect(capturedSignal?.aborted).toBe(true);
  });

  it("filters by degree track and course, supports clear filters, and recovers from fetch errors", async () => {
    const user = userEvent.setup();
    const queueSpy = vi
      .spyOn(api, "dailyReviewQueue")
      .mockRejectedValueOnce(new Error("Temporary network error"))
      .mockResolvedValueOnce(makeQueue())
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 0, new: 1, upcoming: 0 },
          due: [],
          upcoming: [],
        }),
      )
      .mockResolvedValueOnce(makeQueue());

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Temporary network error",
    );
    await user.click(screen.getByRole("button", { name: "Try again" }));
    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();

    // Filter by Analytical Chemistry degree track -> shows only mass-spec card
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Degree track" }),
      "track-analytical",
    );
    expect(screen.getByText("Question for ms-new-1")).toBeInTheDocument();
    expect(screen.queryByText("Question for cryo-due-1")).toBeNull();

    // Filter by specific course -> passes courseId to API
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "mass-spec",
    );
    await act(async () => {
      await Promise.resolve();
    });
    expect(queueSpy).toHaveBeenLastCalledWith({
      courseId: "mass-spec",
      signal: expect.any(AbortSignal),
    });

    // Clear filters resets both selects
    await user.click(screen.getByRole("button", { name: "Clear filters" }));
    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();
    expect(screen.getByRole("combobox", { name: "Degree track" })).toHaveValue(
      "",
    );
    expect(screen.getByRole("combobox", { name: "Course" })).toHaveValue("");
  });

  it("shows empty enrollment prompt when signed in with zero enrollments", async () => {
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue(
      makeQueue({
        counts: { due: 0, new: 0, upcoming: 0 },
        due: [],
        new: [],
        upcoming: [],
      }),
    );

    render(<DailyReviewHub hasSession courses={courses} enrollments={[]} />);
    expect(await screen.findByText(/No enrollments yet/)).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Explore the course catalog" }),
    ).toHaveAttribute("href", "#/courses");
  });

  it("offers Load next batch when a limited batch finishes with more queued cards on the server", async () => {
    const user = userEvent.setup();
    const queueSpy = vi
      .spyOn(api, "dailyReviewQueue")
      .mockResolvedValueOnce(
        makeQueue({
          counts: {
            due: 2,
            new: 0,
            upcoming: 0,
            total_due_all_courses: 2,
            total_new_all_courses: 0,
            returned: 1,
          },
          limit: 1,
          new: [],
        }),
      )
      .mockResolvedValueOnce(
        makeQueue({
          counts: {
            due: 1,
            new: 0,
            upcoming: 1,
            total_due_all_courses: 1,
            total_new_all_courses: 0,
            returned: 1,
          },
          limit: 1,
          due: [
            makeCard(
              "cryobiology",
              "Cryobiology & Biopreservation",
              "cryo-due-2",
              { schedule: makeSchedule({ due: true }) },
            ),
          ],
          new: [],
        }),
      );
    vi.spyOn(api, "reviewCard").mockResolvedValueOnce({
      card_id: "cryo-due-1",
      lesson_id: "cryobiology-1",
      rating: "good",
      schedule: makeSchedule({ interval_days: 6, review_count: 2 }),
    });

    render(
      <DailyReviewHub hasSession courses={courses} enrollments={enrollments} />,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    await user.click(screen.getByRole("button", { name: /^Good:/ }));

    expect(
      await screen.findByText(/Batch complete\. 1 more card remains/),
    ).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Load next batch" }));
    expect(
      await screen.findByText("Question for cryo-due-2"),
    ).toBeInTheDocument();
    expect(queueSpy).toHaveBeenCalledTimes(2);
  });
});
