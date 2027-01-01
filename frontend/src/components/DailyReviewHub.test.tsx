import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { api } from "../api";
import type {
  CardReviewResult,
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
  vi.unstubAllGlobals();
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
    {
      id: "track-both",
      title: "Bioanalytical Cryo Track",
      goal: "Combined cryobiology and mass spectrometry studies.",
      non_credential_disclaimer: "Self-study only.",
      foundation_course_ids: ["cryobiology"],
      core_course_ids: ["mass-spec"],
      advanced_or_queued_course_ids: [],
      hands_on_projects: [],
    },
    {
      id: "track-unenrolled",
      title: "Plasma Physics Track",
      goal: "Unenrolled plasma course.",
      non_credential_disclaimer: "Self-study only.",
      foundation_course_ids: [],
      core_course_ids: ["plasma-physics"],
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
    },
    limit: 50,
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

  it("serializes repeated course_id query parameters in api.dailyReviewQueue", async () => {
    const fetchMock = vi
      .fn()
      .mockResolvedValue(
        new Response(JSON.stringify(makeQueue()), { status: 200 }),
      );
    vi.stubGlobal("fetch", fetchMock);

    await api.dailyReviewQueue({ courseIds: ["cryobiology", "mass-spec"] });
    expect(fetchMock).toHaveBeenCalledWith(
      "/api/v1/reviews?course_id=cryobiology&course_id=mass-spec",
      expect.objectContaining({ method: "GET", credentials: "include" }),
    );
  });

  it("loads cross-course queue with AbortController cleanup, runs Focus Mode with guarded keyboard shortcuts, restores focus, and updates progress", async () => {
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

    // Persistent polite live region with NO nested role="status" and semantic data-state
    const liveStatus = container.querySelector(
      ".review-hub-status",
    ) as HTMLElement;
    expect(liveStatus).toHaveAttribute("aria-live", "polite");
    expect(liveStatus).toHaveAttribute("aria-atomic", "true");
    expect(liveStatus).toHaveAttribute("data-state", "idle");
    expect(liveStatus).not.toHaveAttribute("role");
    expect(liveStatus.querySelector('[role="status"], [aria-live]')).toBeNull();

    // Shortcut guards: IME composing, modifiers, input, textarea, select, button, link, contentEditable for Space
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

    // Clicking "Reveal answer" leaves focus on "Hide answer" button
    await user.click(revealBtn);
    expect(screen.getByText("Answer for cryo-due-1")).toBeInTheDocument();
    const hideBtn = screen.getByRole("button", { name: "Hide answer" });
    expect(hideBtn).toHaveFocus();

    // Rating shortcuts remain blocked during composing, modifiers, or inside editable inputs
    fireEvent.keyDown(window, { key: "3", isComposing: true });
    fireEvent.keyDown(window, { key: "3", metaKey: true });
    scratchInput.focus();
    fireEvent.keyDown(scratchInput, { key: "3" });
    expect(reviewSpy).not.toHaveBeenCalled();

    // Pressing "3" while focus is on "Hide answer" button IMMEDIATELY rates card 1
    // AND restores focus to the next card's heading (never document.body)
    hideBtn.focus();
    expect(hideBtn).toHaveFocus();
    await user.keyboard("3");
    expect(reviewSpy).toHaveBeenCalledWith(
      "cryobiology",
      "cryo-due-1",
      "good",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );
    const nextCardHeading = await screen.findByRole("heading", {
      name: "Question for ms-new-1",
      level: 3,
    });
    expect(nextCardHeading).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);
    expect(liveStatus).toHaveAttribute("data-state", "saved");
    expect(liveStatus).toHaveTextContent(
      /Saved “good”\. Next review in 6 days/,
    );
    expect(
      screen.getByRole("progressbar", {
        name: "Session progress: 1 of 2 active cards reviewed",
      }),
    ).toHaveAttribute("value", "1");

    // Space reveals card 2 immediately from focused card heading, and "4" finishes session and focuses caught-up heading
    await user.keyboard(" ");
    expect(screen.getByText("Answer for ms-new-1")).toBeInTheDocument();
    await user.keyboard("4");
    expect(reviewSpy).toHaveBeenCalledWith(
      "mass-spec",
      "ms-new-1",
      "easy",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );
    const caughtUpHeading = await screen.findByRole("heading", {
      name: /All active cards in this view are caught up/,
      level: 3,
    });
    expect(caughtUpHeading).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);
    expect(
      screen.getByRole("progressbar", {
        name: "Session progress: 2 of 2 active cards reviewed",
      }),
    ).toHaveAttribute("value", "2");

    // Unmount aborts the request controller cleanly
    unmount();
    expect(capturedSignal?.aborted).toBe(true);
  });

  it("filters server-side by degree track (sending courseIds), handles empty track enrollment locally, filters by course, and recovers from errors", async () => {
    const user = userEvent.setup();
    const queueSpy = vi
      .spyOn(api, "dailyReviewQueue")
      .mockRejectedValueOnce(new Error("Temporary network error"))
      .mockResolvedValueOnce(makeQueue())
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 0, new: 1, upcoming: 4 },
          due: [],
          new: [
            makeCard("mass-spec", "Mass Spectrometry & Proteomics", "ms-new-1"),
          ],
        }),
      )
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 1, new: 1, upcoming: 3 },
        }),
      )
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 0, new: 1, upcoming: 0 },
          due: [],
        }),
      )
      .mockResolvedValue(makeQueue());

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

    // Filter by Analytical Chemistry degree track -> server-side fetch with courseIds: ["mass-spec"]
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Degree track" }),
      "track-analytical",
    );
    expect(
      await screen.findByText("Question for ms-new-1"),
    ).toBeInTheDocument();
    expect(queueSpy).toHaveBeenLastCalledWith({
      courseIds: ["mass-spec"],
      signal: expect.any(AbortSignal),
    });
    const summary = screen.getByLabelText("Daily review summary");
    expect(
      within(summary).getByText("Scheduled later").nextElementSibling,
    ).toHaveTextContent("4");
    expect(screen.queryByRole("table")).toBeNull();

    // Multi-course degree track passes all enrolled track course IDs
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Degree track" }),
      "track-both",
    );
    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();
    expect(queueSpy).toHaveBeenLastCalledWith({
      courseIds: ["cryobiology", "mass-spec"],
      signal: expect.any(AbortSignal),
    });

    // Track with 0 enrolled courses skips network call and shows clean empty-filter state
    const callsBeforeUnenrolled = queueSpy.mock.calls.length;
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Degree track" }),
      "track-unenrolled",
    );
    expect(
      await screen.findByText(
        /No retrieval cards match the current course or degree-track filter/,
      ),
    ).toBeInTheDocument();
    expect(queueSpy).toHaveBeenCalledTimes(callsBeforeUnenrolled);
    const emptySummary = screen.getByLabelText("Daily review summary");
    expect(
      within(emptySummary).getByText("Due now").nextElementSibling,
    ).toHaveTextContent("0");
    expect(
      within(emptySummary).getByText("Not yet reviewed").nextElementSibling,
    ).toHaveTextContent("0");
    expect(
      within(emptySummary).getByText("Scheduled later").nextElementSibling,
    ).toHaveTextContent("0");

    // Reset track and filter by specific course -> passes courseId to API
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Degree track" }),
      "",
    );
    await screen.findByText("Question for ms-new-1");
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "mass-spec",
    );
    await waitFor(() => {
      expect(queueSpy).toHaveBeenLastCalledWith({
        courseId: "mass-spec",
        signal: expect.any(AbortSignal),
      });
    });

    // Clear filters resets both selects and restores focus to Degree track select
    await user.click(screen.getByRole("button", { name: "Clear filters" }));
    const trackSelect = screen.getByRole("combobox", { name: "Degree track" });
    expect(trackSelect).toHaveValue("");
    expect(screen.getByRole("combobox", { name: "Course" })).toHaveValue("");
    expect(trackSelect).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);
  });

  it("shows empty enrollment prompt when signed in with zero enrollments", async () => {
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue(
      makeQueue({
        counts: { due: 0, new: 0, upcoming: 0 },
        due: [],
        new: [],
      }),
    );

    render(<DailyReviewHub hasSession courses={courses} enrollments={[]} />);
    expect(await screen.findByText(/No enrollments yet/)).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Explore the course catalog" }),
    ).toHaveAttribute("href", "#/courses");
  });

  it("labels capped batches explicitly and keeps Load next batch enabled under a degree-track filter", async () => {
    const user = userEvent.setup();
    const queueSpy = vi
      .spyOn(api, "dailyReviewQueue")
      .mockResolvedValueOnce(makeQueue())
      .mockResolvedValueOnce(
        makeQueue({
          counts: {
            due: 1,
            new: 159,
            upcoming: 5,
          },
          limit: 1,
          due: [
            makeCard(
              "cryobiology",
              "Cryobiology & Biopreservation",
              "cryo-due-1",
              { schedule: makeSchedule({ due: true }) },
            ),
          ],
          new: [],
        }),
      )
      .mockResolvedValueOnce(
        makeQueue({
          counts: {
            due: 0,
            new: 159,
            upcoming: 6,
          },
          limit: 1,
          due: [],
          new: [
            makeCard(
              "cryobiology",
              "Cryobiology & Biopreservation",
              "cryo-new-2",
            ),
          ],
        }),
      );
    vi.spyOn(api, "reviewCard").mockResolvedValueOnce({
      card_id: "cryo-due-1",
      lesson_id: "cryobiology-1",
      rating: "good",
      schedule: makeSchedule({ interval_days: 6, review_count: 2 }),
    });

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();

    // Select degree track with server counts exceeding the loaded batch
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Degree track" }),
      "track-cryo",
    );
    expect(
      await screen.findByRole("progressbar", {
        name: "Current batch: 0 of 1 loaded card reviewed (160 active remaining)",
      }),
    ).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    await user.click(screen.getByRole("button", { name: /^Good:/ }));

    const batchHeading = await screen.findByRole("heading", {
      name: /Batch complete\. 159 more cards remain in your queue\./,
      level: 3,
    });
    expect(batchHeading).toHaveFocus();
    expect(
      screen.getByRole("progressbar", {
        name: "Current batch: 1 of 1 loaded card reviewed (159 active remaining)",
      }),
    ).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "Load next batch" }));
    const nextBatchHeading = await screen.findByRole("heading", {
      name: "Question for cryo-new-2",
      level: 3,
    });
    expect(nextBatchHeading).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);
    expect(queueSpy).toHaveBeenCalledTimes(3);
    expect(queueSpy).toHaveBeenLastCalledWith({
      courseIds: ["cryobiology"],
      signal: expect.any(AbortSignal),
    });
  });

  it("shows role='alert', preserves active card and reviewedCount, and re-enables buttons when api.reviewCard rejects", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue(makeQueue());
    vi.spyOn(api, "reviewCard").mockRejectedValueOnce(
      new Error("Rating save failed"),
    );

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    const goodBtn = screen.getByRole("button", { name: /^Good:/ });
    await user.click(goodBtn);

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Rating save failed",
    );
    // Card remains active and revealed, reviewedCount stays 0, buttons re-enabled
    expect(screen.getByText("Question for cryo-due-1")).toBeInTheDocument();
    expect(screen.getByText("Answer for cryo-due-1")).toBeInTheDocument();
    expect(
      screen.getByRole("progressbar", {
        name: "Session progress: 0 of 2 active cards reviewed",
      }),
    ).toHaveAttribute("value", "0");
    for (const btn of within(
      screen.getByRole("group", {
        name: "Rate your recall for card cryo-due-1",
      }),
    ).getAllByRole("button")) {
      expect(btn).toBeEnabled();
    }
  });

  it("renders list view with self-assessment disclaimer and schedule summary when Focus mode is toggled off, disables global shortcuts, and restores focus on list rating", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue(makeQueue());
    const reviewSpy = vi.spyOn(api, "reviewCard").mockResolvedValueOnce({
      card_id: "cryo-due-1",
      lesson_id: "cryobiology-1",
      rating: "good",
      schedule: makeSchedule({ interval_days: 6, review_count: 2 }),
    });

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();

    const focusToggle = screen.getByRole("button", { name: "Focus mode" });
    expect(focusToggle).toHaveAttribute("aria-pressed", "true");
    await user.click(focusToggle);
    expect(focusToggle).toHaveAttribute("aria-pressed", "false");

    const list = screen.getByRole("list", { name: "Active retrieval cards" });
    expect(list.tagName).toBe("OL");
    expect(
      within(list).getByText("Question for cryo-due-1"),
    ).toBeInTheDocument();
    expect(within(list).getByText("Question for ms-new-1")).toBeInTheDocument();

    // Shared CardRatingControls restores self-assessment disclaimer & describeSchedule in List Mode
    const firstCardItem = within(list).getAllByRole("listitem")[0];
    await user.click(within(firstCardItem).getByText("Reveal answer"));
    expect(
      within(firstCardItem).getByText(
        /This is a self-assessment, not a score\./,
      ),
    ).toBeInTheDocument();
    expect(
      within(firstCardItem).getByText("Due for review now."),
    ).toBeInTheDocument();

    // Global Space / 1-4 shortcuts are disabled in List Mode
    fireEvent.keyDown(window, { key: " " });
    fireEvent.keyDown(window, { key: "3" });
    expect(reviewSpy).not.toHaveBeenCalled();

    // Rating in List Mode moves focus to the next card's heading
    await user.click(
      within(firstCardItem).getByRole("button", { name: /^Good:/ }),
    );
    expect(reviewSpy).toHaveBeenCalledWith(
      "cryobiology",
      "cryo-due-1",
      "good",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );
    const remainingHeading = await screen.findByRole("heading", {
      name: "Question for ms-new-1",
      level: 3,
    });
    expect(remainingHeading).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);
  });

  it("aborts an in-flight dailyReviewQueue request and ignores late resolves or AbortErrors when switching Course", async () => {
    const user = userEvent.setup();
    let firstSignal: AbortSignal | undefined;
    let resolveFirst!: (queue: DailyReviewQueue) => void;
    let rejectFirst!: (reason: unknown) => void;
    const firstPromise = new Promise<DailyReviewQueue>((resolve, reject) => {
      resolveFirst = resolve;
      rejectFirst = reject;
    });

    const queueSpy = vi
      .spyOn(api, "dailyReviewQueue")
      .mockImplementationOnce((options) => {
        firstSignal = options?.signal;
        return firstPromise;
      })
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 0, new: 1, upcoming: 0 },
          due: [],
          new: [
            makeCard(
              "mass-spec",
              "Mass Spectrometry & Proteomics",
              "ms-filtered",
            ),
          ],
        }),
      );

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(queueSpy).toHaveBeenCalledTimes(1);
    expect(firstSignal?.aborted).toBe(false);

    // Switch course while first request is still pending
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "mass-spec",
    );
    expect(firstSignal?.aborted).toBe(true);
    expect(
      await screen.findByText("Question for ms-filtered"),
    ).toBeInTheDocument();

    // Late resolution of aborted first promise must be ignored
    await act(async () => {
      resolveFirst(makeQueue());
      await firstPromise;
    });
    expect(screen.getByText("Question for ms-filtered")).toBeInTheDocument();
    expect(screen.queryByText("Question for cryo-due-1")).toBeNull();
    expect(screen.queryByRole("alert")).toBeNull();

    // Also verify AbortError on a subsequent filter switch does not show an alert
    let secondSignal: AbortSignal | undefined;
    const abortPromise = new Promise<DailyReviewQueue>((_resolve, reject) => {
      rejectFirst = reject;
    });
    queueSpy
      .mockImplementationOnce((options) => {
        secondSignal = options?.signal;
        return abortPromise;
      })
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 1, new: 0, upcoming: 0 },
          due: [
            makeCard(
              "cryobiology",
              "Cryobiology & Biopreservation",
              "cryo-only",
              { schedule: makeSchedule({ due: true }) },
            ),
          ],
          new: [],
        }),
      );

    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "",
    );
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "cryobiology",
    );
    expect(secondSignal?.aborted).toBe(true);

    const abortErr = new Error("Aborted");
    abortErr.name = "AbortError";
    await act(async () => {
      rejectFirst(abortErr);
      await abortPromise.catch(() => {});
    });

    expect(
      await screen.findByText("Question for cryo-only"),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("prevents synchronous double-POST on rapid double-tap and ignores stale reviewCard settlement after filter switch", async () => {
    const user = userEvent.setup();
    let resolveReview!: (value: CardReviewResult) => void;
    const deferredReview = new Promise<CardReviewResult>((resolve) => {
      resolveReview = resolve;
    });

    vi.spyOn(api, "dailyReviewQueue")
      .mockResolvedValueOnce(makeQueue())
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 0, new: 1, upcoming: 2 },
          due: [],
          new: [
            makeCard(
              "mass-spec",
              "Mass Spectrometry & Proteomics",
              "ms-fresh-only",
            ),
          ],
        }),
      );
    const reviewSpy = vi
      .spyOn(api, "reviewCard")
      .mockReturnValueOnce(deferredReview);

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));

    // Synchronous double-tap of "3" fires only ONE POST
    fireEvent.keyDown(window, { key: "3" });
    fireEvent.keyDown(window, { key: "3" });
    expect(reviewSpy).toHaveBeenCalledTimes(1);

    // Switch course filter while reviewCard is still pending
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "mass-spec",
    );
    expect(
      await screen.findByText("Question for ms-fresh-only"),
    ).toBeInTheDocument();

    // Now the stale reviewCard from the prior filter resolves -> must NOT corrupt new filter's queue or reviewedCount
    await act(async () => {
      resolveReview({
        card_id: "cryo-due-1",
        lesson_id: "cryobiology-1",
        rating: "good",
        schedule: makeSchedule({ interval_days: 6, review_count: 2 }),
      });
      await deferredReview;
    });

    expect(screen.getByText("Question for ms-fresh-only")).toBeInTheDocument();
    const summary = screen.getByLabelText("Daily review summary");
    expect(
      within(summary).getByText("Not yet reviewed").nextElementSibling,
    ).toHaveTextContent("1");
    expect(
      within(summary).getByText("Scheduled later").nextElementSibling,
    ).toHaveTextContent("2");
    expect(
      screen.getByRole("progressbar", {
        name: "Session progress: 0 of 1 active card reviewed",
      }),
    ).toHaveAttribute("value", "0");
    // Rating buttons on the new filter must remain enabled (not stuck disabled)
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    expect(screen.getByRole("button", { name: /^Good:/ })).toBeEnabled();
  });

  it("resets an incompatible Course selection and fetches once with track courseIds when switching Degree track", async () => {
    const user = userEvent.setup();
    const queueSpy = vi
      .spyOn(api, "dailyReviewQueue")
      .mockResolvedValueOnce(makeQueue())
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 1, new: 0, upcoming: 0 },
          new: [],
        }),
      )
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 0, new: 1, upcoming: 0 },
          due: [],
          new: [
            makeCard(
              "mass-spec",
              "Mass Spectrometry & Proteomics",
              "ms-track-only",
            ),
          ],
        }),
      );

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();

    // First select cryobiology course
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "cryobiology",
    );
    await waitFor(() => {
      expect(queueSpy).toHaveBeenCalledTimes(2);
    });

    // Switch to Analytical Chemistry track (mass-spec only) -> resets Course and fetches ONCE with track courseIds
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Degree track" }),
      "track-analytical",
    );
    expect(
      await screen.findByText("Question for ms-track-only"),
    ).toBeInTheDocument();
    expect(screen.getByRole("combobox", { name: "Course" })).toHaveValue("");
    expect(queueSpy).toHaveBeenCalledTimes(3);
    expect(queueSpy).toHaveBeenLastCalledWith({
      courseIds: ["mass-spec"],
      signal: expect.any(AbortSignal),
    });
  });

  it("ignores a late reviewCard rejection after filter switch and clears prior saved status before showing a same-epoch failure alert", async () => {
    const user = userEvent.setup();
    let rejectStaleReview!: (reason: unknown) => void;
    const staleRejectPromise = new Promise<CardReviewResult>((_res, rej) => {
      rejectStaleReview = rej;
    });

    vi.spyOn(api, "dailyReviewQueue")
      .mockResolvedValueOnce(makeQueue())
      .mockResolvedValueOnce(makeQueue());
    vi.spyOn(api, "reviewCard")
      .mockReturnValueOnce(staleRejectPromise)
      .mockResolvedValueOnce({
        card_id: "cryo-due-1",
        lesson_id: "cryobiology-1",
        rating: "good",
        schedule: makeSchedule({ interval_days: 6, review_count: 2 }),
      })
      .mockRejectedValueOnce(new Error("Second rating failed"));

    const { container } = render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    fireEvent.click(screen.getByRole("button", { name: /^Good:/ }));

    // Switch filter while reviewCard is in flight, then reject the stale reviewCard
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "mass-spec",
    );
    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();

    await act(async () => {
      rejectStaleReview(new Error("Stale rating network error"));
      await staleRejectPromise.catch(() => {});
    });
    expect(screen.queryByRole("alert")).toBeNull();

    // Same-epoch: first rating succeeds (sets status), second rating fails (must clear prior saved status)
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    await user.click(screen.getByRole("button", { name: /^Good:/ }));
    const liveStatus = container.querySelector(
      ".review-hub-status",
    ) as HTMLElement;
    expect(liveStatus).toHaveTextContent(/Saved “good”/);
    expect(liveStatus).toHaveAttribute("data-state", "saved");

    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    await user.click(screen.getByRole("button", { name: /^Easy:/ }));
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Second rating failed",
    );
    expect(liveStatus).toHaveTextContent("");
    expect(liveStatus).toHaveAttribute("data-state", "idle");
  });

  it("suppresses stale cards and keyboard shortcuts during loading and error states", async () => {
    const user = userEvent.setup();
    let rejectSecondFetch!: (reason: unknown) => void;
    const pendingSecondFetch = new Promise<DailyReviewQueue>((_res, rej) => {
      rejectSecondFetch = rej;
    });

    vi.spyOn(api, "dailyReviewQueue")
      .mockResolvedValueOnce(makeQueue())
      .mockReturnValueOnce(pendingSecondFetch);
    const reviewSpy = vi.spyOn(api, "reviewCard");

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    expect(screen.getByText("Answer for cryo-due-1")).toBeInTheDocument();

    // Switch filter -> enters loading state and clears stale queue
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "mass-spec",
    );
    expect(screen.getByRole("status")).toHaveTextContent(
      "Loading your daily review queue…",
    );
    expect(screen.queryByText("Question for cryo-due-1")).toBeNull();

    // Shortcuts during loading do nothing
    fireEvent.keyDown(window, { key: " " });
    fireEvent.keyDown(window, { key: "3" });
    expect(reviewSpy).not.toHaveBeenCalled();

    // Fetch fails -> enters error state; shortcuts remain blocked
    await act(async () => {
      rejectSecondFetch(new Error("Queue load failed"));
      await pendingSecondFetch.catch(() => {});
    });
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Queue load failed",
    );
    fireEvent.keyDown(window, { key: " " });
    fireEvent.keyDown(window, { key: "3" });
    expect(reviewSpy).not.toHaveBeenCalled();
  });

  it("restores focus to Course select on Clear filters when no degree tracks are present, and blocks shortcuts when a modal dialog is open", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue(makeQueue());
    const reviewSpy = vi.spyOn(api, "reviewCard").mockResolvedValue({
      card_id: "cryo-due-1",
      lesson_id: "cryobiology-1",
      rating: "good",
      schedule: makeSchedule({ interval_days: 6, review_count: 2 }),
    });

    const { container } = render(
      <div>
        <dialog aria-label="Quick jump">Quick jump modal</dialog>
        <DailyReviewHub
          hasSession
          courses={courses}
          enrollments={enrollments}
          curriculum={null}
        />
      </div>,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();

    // Clear filters without degree tracks restores focus to Course select
    const courseSelect = screen.getByRole("combobox", { name: "Course" });
    await user.selectOptions(courseSelect, "mass-spec");
    await user.click(screen.getByRole("button", { name: "Clear filters" }));
    expect(courseSelect).toHaveValue("");
    expect(courseSelect).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);

    // Wait for queue to finish reloading after clearing filters
    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();

    // Open <dialog open> blocks Space and 1–4 shortcuts
    const dialog = container.querySelector("dialog") as HTMLDialogElement;
    dialog.setAttribute("open", "");
    courseSelect.blur();
    fireEvent.keyDown(window, { key: " " });
    expect(screen.queryByText("Answer for cryo-due-1")).toBeNull();

    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    expect(screen.getByText("Answer for cryo-due-1")).toBeInTheDocument();
    fireEvent.keyDown(window, { key: "3" });
    expect(reviewSpy).not.toHaveBeenCalled();

    // Closing dialog re-enables keyboard shortcuts
    dialog.removeAttribute("open");
    await user.keyboard("3");
    expect(reviewSpy).toHaveBeenCalledTimes(1);
    expect(reviewSpy).toHaveBeenCalledWith(
      "cryobiology",
      "cryo-due-1",
      "good",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );
  });

  it("exports visible filtered queue cards as Anki TSV and JSON via the existing persistent polite live region and disables export when 0 cards", async () => {
    const user = userEvent.setup();
    const capturedBlobs: Blob[] = [];
    const createObjectURL = vi.fn((blob: Blob) => {
      capturedBlobs.push(blob);
      return `blob:daily-export-${capturedBlobs.length}`;
    });
    const revokeObjectURL = vi.fn();
    const clickSpy = vi
      .spyOn(HTMLAnchorElement.prototype, "click")
      .mockImplementation(() => {});
    const originalCreate = URL.createObjectURL;
    const originalRevoke = URL.revokeObjectURL;

    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: createObjectURL,
    });
    Object.defineProperty(URL, "revokeObjectURL", {
      configurable: true,
      value: revokeObjectURL,
    });

    const readBlob = (blob: Blob) =>
      new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(String(reader.result));
        reader.onerror = () => reject(reader.error);
        reader.readAsText(blob);
      });

    vi.spyOn(api, "dailyReviewQueue")
      .mockResolvedValueOnce(makeQueue())
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 0, new: 1, upcoming: 0 },
          due: [],
          new: [
            makeCard(
              "mass-spec",
              "Mass Spectrometry & Proteomics",
              "ms-filtered-1",
              { front: "-$E=mc^2$", back: "+1+1" },
            ),
          ],
        }),
      );

    try {
      const { container } = render(
        <DailyReviewHub
          hasSession
          courses={courses}
          enrollments={enrollments}
          curriculum={curriculum}
        />,
      );

      expect(
        await screen.findByText("Question for cryo-due-1"),
      ).toBeInTheDocument();

      const liveStatus = container.querySelector(
        ".review-hub-status",
      ) as HTMLElement;
      expect(liveStatus).toHaveAttribute("aria-live", "polite");
      expect(liveStatus).not.toHaveAttribute("role");
      expect(container.querySelectorAll('[role="status"]')).toHaveLength(0);

      // Export full visible queue as TSV
      const tsvBtn = screen.getByRole("button", {
        name: "Export cards (.tsv)",
      });
      const jsonBtn = screen.getByRole("button", {
        name: "Export queue (.json)",
      });
      expect(tsvBtn).toHaveAttribute("type", "button");
      expect(jsonBtn).toHaveAttribute("type", "button");
      expect(tsvBtn).toBeEnabled();
      expect(jsonBtn).toBeEnabled();

      await user.click(tsvBtn);
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(liveStatus).toHaveTextContent("Exported 2 cards as Anki TSV.");
      expect(liveStatus).toHaveAttribute("data-state", "saved");
      expect(container.querySelectorAll('[role="status"]')).toHaveLength(0);

      const initialTsv = await readBlob(capturedBlobs[0]);
      expect(initialTsv).toContain("Question for cryo-due-1");
      expect(initialTsv).toContain("Question for ms-new-1");

      // Filter by course -> export JSON exports ONLY the filtered card
      await user.selectOptions(
        screen.getByRole("combobox", { name: "Course" }),
        "mass-spec",
      );
      expect(await screen.findByText("-$E=mc^2$")).toBeInTheDocument();

      await user.click(
        screen.getByRole("button", { name: "Export queue (.json)" }),
      );
      const filteredStatus = container.querySelector(
        ".review-hub-status",
      ) as HTMLElement;
      expect(filteredStatus).toHaveTextContent("Exported 1 card as JSON.");
      expect(filteredStatus).toHaveAttribute("data-state", "saved");
      expect(container.querySelectorAll('[role="status"]')).toHaveLength(0);

      const filteredJson = JSON.parse(await readBlob(capturedBlobs[1])) as {
        schema_version: string;
        scope_label: string;
        card_count: number;
        cards: { card_id: string; course_id: string }[];
      };
      expect(filteredJson.schema_version).toBe("flashcard-export-v1");
      expect(filteredJson.scope_label).toContain(
        "Mass Spectrometry & Proteomics",
      );
      expect(filteredJson.card_count).toBe(1);
      expect(filteredJson.cards[0].card_id).toBe("ms-filtered-1");

      // Failure path reports failed state in the same persistent live region
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: undefined,
      });
      await user.click(
        screen.getByRole("button", { name: "Export cards (.tsv)" }),
      );
      expect(filteredStatus).toHaveTextContent("Export failed.");
      expect(filteredStatus).toHaveAttribute("data-state", "failed");

      // Unenrolled track yields 0 cards -> both export buttons are disabled
      await user.selectOptions(
        screen.getByRole("combobox", { name: "Degree track" }),
        "track-unenrolled",
      );
      expect(
        await screen.findByText(
          /No retrieval cards match the current course or degree-track filter/,
        ),
      ).toBeInTheDocument();
      expect(
        screen.getByRole("button", { name: "Export cards (.tsv)" }),
      ).toBeDisabled();
      expect(
        screen.getByRole("button", { name: "Export queue (.json)" }),
      ).toBeDisabled();
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
      Object.defineProperty(URL, "revokeObjectURL", {
        configurable: true,
        value: originalRevoke,
      });
    }
  });

  it("places persistent status inside the active queue card below the toolbar and explains capped-batch, finished-batch, and upcoming-only export scope via aria-describedby", async () => {
    const user = userEvent.setup();
    const capturedBlobs: Blob[] = [];
    const originalCreate = URL.createObjectURL;
    const originalRevoke = URL.revokeObjectURL;
    const createObjectURL = vi.fn((blob: Blob) => {
      capturedBlobs.push(blob);
      return `blob:capped-${capturedBlobs.length}`;
    });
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

    const readBlob = (blob: Blob) =>
      new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(String(reader.result));
        reader.onerror = () => reject(reader.error);
        reader.readAsText(blob);
      });

    vi.spyOn(api, "dailyReviewQueue")
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 1, new: 119, upcoming: 8 },
          limit: 1,
          due: [
            makeCard(
              "cryobiology",
              "Cryobiology & Biopreservation",
              "cryo-due-1",
              { schedule: makeSchedule({ due: true }) },
            ),
          ],
          new: [],
        }),
      )
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 0, new: 0, upcoming: 7 },
          due: [],
          new: [],
        }),
      );
    vi.spyOn(api, "reviewCard").mockResolvedValueOnce({
      card_id: "cryo-due-1",
      lesson_id: "cryobiology-1",
      rating: "good",
      schedule: makeSchedule({ due: false, interval_days: 6, review_count: 2 }),
    });

    try {
      const { container } = render(
        <DailyReviewHub
          hasSession
          courses={courses}
          enrollments={enrollments}
          curriculum={curriculum}
        />,
      );

      expect(
        await screen.findByText("Question for cryo-due-1"),
      ).toBeInTheDocument();

      // Persistent status region sits inside the Active review queue card directly below the toolbar
      const queueCard = screen
        .getByRole("heading", { name: "Active review queue", level: 2 })
        .closest("section") as HTMLElement;
      const toolbar = queueCard.querySelector(
        ".review-focus-toolbar",
      ) as HTMLElement;
      const liveStatus = queueCard.querySelector(
        ".review-hub-status",
      ) as HTMLElement;
      expect(toolbar).not.toBeNull();
      expect(liveStatus).not.toBeNull();
      expect(
        toolbar.compareDocumentPosition(liveStatus) &
          Node.DOCUMENT_POSITION_FOLLOWING,
      ).toBeTruthy();

      // Capped batch export buttons link to helper note clarifying batch scope + scheduled-later location
      const tsvBtn = screen.getByRole("button", {
        name: "Export cards (.tsv)",
      });
      const jsonBtn = screen.getByRole("button", {
        name: "Export queue (.json)",
      });
      const scopeNoteId = tsvBtn.getAttribute("aria-describedby");
      expect(scopeNoteId).toBeTruthy();
      expect(jsonBtn).toHaveAttribute("aria-describedby", scopeNoteId!);
      const scopeNote = container.querySelector(`#${CSS.escape(scopeNoteId!)}`);
      expect(scopeNote).toHaveTextContent(
        /1 active card loaded in this batch \(120 total active remaining\).*Scheduled-later cards can be exported from each course’s Review queue\./,
      );

      // Exporting the capped batch records the capped active-batch scope label
      await user.click(jsonBtn);
      expect(capturedBlobs).toHaveLength(1);
      const exportedPayload = JSON.parse(await readBlob(capturedBlobs[0])) as {
        scope_label: string;
        card_count: number;
      };
      expect(exportedPayload.card_count).toBe(1);
      expect(exportedPayload.scope_label).toContain(
        "— active batch (1 of 120 active)",
      );

      // Rate cryo-due-1 as Good -> activeEntries === 0, totalActive === 119, upcoming === 9
      // Finished batch takes precedence over upcoming > 0 in exportScopeNote
      await user.click(screen.getByRole("button", { name: "Reveal answer" }));
      await user.click(screen.getByRole("button", { name: /^Good:/ }));
      expect(
        await screen.findByText(
          /Batch complete\. 119 more cards remain in your queue\./,
        ),
      ).toBeInTheDocument();
      const finishedBatchTsv = screen.getByRole("button", {
        name: "Export cards (.tsv)",
      });
      const finishedBatchJson = screen.getByRole("button", {
        name: "Export queue (.json)",
      });
      expect(finishedBatchTsv).toBeDisabled();
      expect(finishedBatchJson).toBeDisabled();
      const finishedNoteId = finishedBatchTsv.getAttribute("aria-describedby");
      expect(finishedNoteId).toBeTruthy();
      expect(finishedBatchJson).toHaveAttribute(
        "aria-describedby",
        finishedNoteId!,
      );
      const finishedNote = container.querySelector(
        `#${CSS.escape(finishedNoteId!)}`,
      );
      expect(finishedNote).toHaveTextContent(
        /Current batch is finished \(119 more active cards remain\)\. Load the next batch to export remaining active cards\./,
      );
      expect(finishedNote).not.toHaveTextContent(
        /all active cards are caught up/,
      );

      // Switch filter to an upcoming-only queue -> export disabled with explicit nearby explanation linked via aria-describedby
      await user.selectOptions(
        screen.getByRole("combobox", { name: "Course" }),
        "mass-spec",
      );
      expect(
        await screen.findByText(/All active cards in this view are caught up/),
      ).toBeInTheDocument();
      const disabledTsv = screen.getByRole("button", {
        name: "Export cards (.tsv)",
      });
      const disabledJson = screen.getByRole("button", {
        name: "Export queue (.json)",
      });
      expect(disabledTsv).toBeDisabled();
      expect(disabledJson).toBeDisabled();
      const upcomingNoteId = disabledTsv.getAttribute("aria-describedby");
      expect(upcomingNoteId).toBeTruthy();
      expect(disabledJson).toHaveAttribute("aria-describedby", upcomingNoteId!);
      const upcomingNote = container.querySelector(
        `#${CSS.escape(upcomingNoteId!)}`,
      );
      expect(upcomingNote).toHaveTextContent(
        /Export is unavailable here because all active cards are caught up\. Export 7 scheduled-later cards from each course’s Review queue\./,
      );
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
      Object.defineProperty(URL, "revokeObjectURL", {
        configurable: true,
        value: originalRevoke,
      });
    }
  });

  it("renders list-mode rating errors inline inside the matching card details and clears stale errors when toggling Focus mode", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue(makeQueue());
    vi.spyOn(api, "reviewCard").mockRejectedValueOnce(
      new Error("Could not save rating for ms-new-1."),
    );

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    expect(
      await screen.findByText("Question for cryo-due-1"),
    ).toBeInTheDocument();

    // Switch to List mode
    const focusToggle = screen.getByRole("button", { name: "Focus mode" });
    await user.click(focusToggle);
    expect(focusToggle).toHaveAttribute("aria-pressed", "false");

    const list = screen.getByRole("list", { name: "Active retrieval cards" });
    const [firstItem, secondItem] = within(list).getAllByRole("listitem");
    const firstDetails = firstItem.querySelector("details") as HTMLElement;
    const secondDetails = secondItem.querySelector("details") as HTMLElement;

    // Reveal second card and trigger a failed rating
    await user.click(within(secondItem).getByText("Reveal answer"));
    await user.click(
      within(secondItem).getByRole("button", { name: /^Hard:/ }),
    );

    // Inline alert renders inside the matching card's <details> with no duplicate top-level alert
    const inlineAlert = await within(secondDetails).findByRole("alert");
    expect(inlineAlert).toHaveTextContent(
      "Could not save rating for ms-new-1.",
    );
    expect(inlineAlert).toHaveClass("error");
    expect(within(firstDetails).queryByRole("alert")).toBeNull();
    expect(screen.getAllByRole("alert")).toHaveLength(1);

    // Toggling Focus mode back on clears stale rating errors
    await user.click(focusToggle);
    expect(focusToggle).toHaveAttribute("aria-pressed", "true");
    expect(screen.queryByRole("alert")).toBeNull();
  });
});

describe("DailyReviewHub review cancellation", () => {
  function pendingReview() {
    let resolveReview!: (value: CardReviewResult) => void;
    let capturedSignal: AbortSignal | undefined;
    const spy = vi
      .spyOn(api, "reviewCard")
      .mockImplementation((_courseId, _cardId, _rating, options) => {
        capturedSignal = options?.signal;
        return new Promise<CardReviewResult>((resolve) => {
          resolveReview = resolve;
        });
      });
    return {
      spy,
      getSignal: () => capturedSignal,
      resolve: (value: CardReviewResult) => resolveReview(value),
    };
  }

  it("cancels an in-flight rating, ignores the late settlement, and shows a neutral status", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue(makeQueue());
    const pending = pendingReview();

    const { container } = render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    await screen.findByText("Question for cryo-due-1");
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    const controls = screen.getByRole("group", {
      name: "Rate your recall for card cryo-due-1",
    });
    await user.click(within(controls).getByRole("button", { name: /^Good:/ }));
    expect(pending.getSignal()?.aborted).toBe(false);

    const cancelButton = screen.getByRole("button", {
      name: "Cancel rating",
    });
    await user.click(cancelButton);

    expect(pending.getSignal()?.aborted).toBe(true);
    const status = container.querySelector(".review-hub-status") as HTMLElement;
    expect(status).toHaveAttribute("data-state", "cancelled");
    expect(status).toHaveTextContent("Rating cancelled. Nothing was saved.");
    expect(screen.queryByRole("alert")).toBeNull();
    expect(screen.queryByRole("button", { name: "Cancel rating" })).toBeNull();

    // Optimistic queue state was never applied, so the card and counts stay intact
    expect(screen.getByText("Question for cryo-due-1")).toBeInTheDocument();
    const summary = screen.getByLabelText("Daily review summary");
    expect(
      within(summary).getByText("Due now").nextElementSibling,
    ).toHaveTextContent("1");
    expect(
      screen.getByRole("progressbar", {
        name: "Session progress: 0 of 2 active cards reviewed",
      }),
    ).toHaveAttribute("value", "0");

    // A late settlement from the cancelled request must be ignored
    await act(async () => {
      pending.resolve({
        card_id: "cryo-due-1",
        lesson_id: "cryobiology-1",
        rating: "good",
        schedule: makeSchedule({ interval_days: 6, review_count: 2 }),
      });
    });
    expect(status).toHaveAttribute("data-state", "cancelled");
    expect(status).toHaveTextContent("Rating cancelled. Nothing was saved.");
    expect(
      within(summary).getByText("Due now").nextElementSibling,
    ).toHaveTextContent("1");
    expect(container.querySelector(".review-hub-status")).toBe(status);
  });

  it("cancels an in-flight rating with the Escape key", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue(makeQueue());
    const pending = pendingReview();

    const { container } = render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    await screen.findByText("Question for cryo-due-1");
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    await user.click(
      within(
        screen.getByRole("group", {
          name: "Rate your recall for card cryo-due-1",
        }),
      ).getByRole("button", { name: /^Hard:/ }),
    );
    expect(pending.getSignal()?.aborted).toBe(false);

    await act(async () => {
      fireEvent.keyDown(window, { key: "Escape" });
    });

    expect(pending.getSignal()?.aborted).toBe(true);
    const status = container.querySelector(".review-hub-status") as HTMLElement;
    expect(status).toHaveAttribute("data-state", "cancelled");
    expect(status).toHaveTextContent("Rating cancelled. Nothing was saved.");
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("aborts an in-flight rating request when the hub unmounts", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "dailyReviewQueue").mockResolvedValue(makeQueue());
    const pending = pendingReview();

    const { unmount } = render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    await screen.findByText("Question for cryo-due-1");
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    await user.click(
      within(
        screen.getByRole("group", {
          name: "Rate your recall for card cryo-due-1",
        }),
      ).getByRole("button", { name: /^Easy:/ }),
    );
    expect(pending.getSignal()?.aborted).toBe(false);

    unmount();
    expect(pending.getSignal()?.aborted).toBe(true);
  });

  it("cancels a pending queue refresh without an error, ignores the late response, and reloads on demand", async () => {
    const user = userEvent.setup();
    let capturedSignal: AbortSignal | undefined;
    let resolveRefresh!: (value: DailyReviewQueue) => void;
    const queueSpy = vi
      .spyOn(api, "dailyReviewQueue")
      .mockResolvedValueOnce(makeQueue())
      .mockImplementationOnce((options) => {
        capturedSignal = options?.signal;
        return new Promise<DailyReviewQueue>((resolve, reject) => {
          resolveRefresh = resolve;
          options?.signal?.addEventListener("abort", () => {
            reject(new DOMException("Aborted", "AbortError"));
          });
        });
      })
      .mockResolvedValueOnce(
        makeQueue({
          counts: { due: 0, new: 0, upcoming: 0 },
          due: [],
          new: [],
        }),
      );

    render(
      <DailyReviewHub
        hasSession
        courses={courses}
        enrollments={enrollments}
        curriculum={curriculum}
      />,
    );

    await screen.findByText("Question for cryo-due-1");
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Course" }),
      "mass-spec",
    );
    expect(screen.getByRole("status")).toHaveTextContent(
      "Loading your daily review queue…",
    );
    expect(capturedSignal?.aborted).toBe(false);

    await user.click(screen.getByRole("button", { name: "Cancel loading" }));
    expect(capturedSignal?.aborted).toBe(true);
    expect(screen.getByRole("status")).toHaveTextContent(
      "Queue refresh cancelled. Your review queue was not changed.",
    );
    expect(screen.queryByRole("alert")).toBeNull();
    expect(screen.queryByText("Question for cryo-due-1")).toBeNull();

    // A late settlement of the aborted refresh must not re-render a queue
    await act(async () => {
      resolveRefresh(makeQueue());
    });
    expect(screen.getByRole("status")).toHaveTextContent(
      "Queue refresh cancelled. Your review queue was not changed.",
    );
    expect(screen.queryByText("Question for cryo-due-1")).toBeNull();

    await user.click(screen.getByRole("button", { name: "Reload queue" }));
    expect(
      await screen.findByText(
        /No retrieval cards match the current course/,
        {},
        { timeout: 5000 },
      ),
    ).toBeInTheDocument();
    expect(queueSpy).toHaveBeenCalledTimes(3);
    expect(screen.queryByText(/Queue refresh cancelled/)).toBeNull();
    expect(screen.getByLabelText("Daily review summary")).toBeInTheDocument();
  });
});
