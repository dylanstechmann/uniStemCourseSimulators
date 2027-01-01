import { useState } from "react";
import { act, fireEvent, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import type {
  CardRating,
  CardReviewResult,
  CardSchedule,
  ReviewQueue,
  ReviewQueueCard,
} from "../types";
import { describeSchedule } from "./CardRatingControls";
import { ReviewQueueView } from "./ReviewQueueView";

const schedule = (overrides: Partial<CardSchedule> = {}): CardSchedule => ({
  policy_version: "retrieval-schedule-v1",
  last_rating: "good",
  review_count: 1,
  repetitions: 1,
  ease: 2.5,
  interval_days: 1,
  due_at: "2026-10-08T12:00:00.000000Z",
  reviewed_at: "2026-10-07T12:00:00.000000Z",
  due: false,
  ...overrides,
});

const card = (
  id: string,
  overrides: Partial<ReviewQueueCard> = {},
): ReviewQueueCard => ({
  card_id: id,
  lesson_id: "cell-biology-1",
  lesson_title: "What counts as evidence",
  front: `Front of ${id}`,
  back: `Back of ${id}`,
  learning_objective_ids: [],
  schedule: null,
  content_changed_since_last_review: false,
  ...overrides,
});

const queue = (overrides: Partial<ReviewQueue> = {}): ReviewQueue => ({
  course_id: "cell-biology",
  content_version: "0.18.0",
  policy_version: "retrieval-schedule-v1",
  policy: "Self-rated retrieval schedule (retrieval-schedule-v1).",
  generated_at: "2026-10-09T12:00:00.000000Z",
  counts: { due: 1, new: 1, upcoming: 1 },
  due: [card("due-card", { schedule: schedule({ due: true }) })],
  new: [card("new-card", { content_changed_since_last_review: true })],
  upcoming: [
    card("later-card", {
      schedule: schedule({ interval_days: 6, last_rating: "easy" }),
    }),
  ],
  limitations:
    "Ratings are your own self-assessment after revealing an answer. The schedule is not a practice score.",
  ...overrides,
});

describe("spaced retrieval review queue", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });
  it("separates due, new and scheduled cards and keeps the self-assessment notice", () => {
    render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue()}
        enabled
        onRate={vi.fn()}
      />,
    );
    expect(
      screen.getByText("1 due now · 1 not yet reviewed · 1 scheduled later"),
    ).toBeInTheDocument();
    expect(screen.getByText(/not a practice score/)).toBeInTheDocument();
    const due = screen.getByRole("list", { name: "Cards due now" });
    expect(within(due).getByText("Front of due-card")).toBeInTheDocument();
    const fresh = screen.getByRole("list", { name: "Cards not yet reviewed" });
    expect(
      within(fresh).getByText(/card text changed since your last review/),
    ).toBeInTheDocument();
    const table = screen.getByRole("table");
    expect(
      within(table).getByRole("rowheader", { name: "Front of later-card" }),
    ).toBeInTheDocument();
    expect(within(table).getByText("easy")).toBeInTheDocument();
    expect(
      within(due).getByRole("link", { name: "What counts as evidence" }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/cell-biology-1");
  });

  it("saves a self-rating for a revealed card and reports the next interval", async () => {
    const onRate = vi.fn().mockResolvedValue({
      card_id: "due-card",
      lesson_id: "cell-biology-1",
      rating: "good",
      schedule: schedule({ interval_days: 6, review_count: 2 }),
    });
    render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue({
          counts: { due: 1, new: 0, upcoming: 0 },
          new: [],
          upcoming: [],
        })}
        enabled
        onRate={onRate}
      />,
    );
    await userEvent.click(screen.getByText("Reveal answer"));
    const controls = screen.getByRole("group", {
      name: "Rate your recall for card due-card",
    });
    await userEvent.click(
      within(controls).getByRole("button", { name: /^Good:/ }),
    );
    expect(onRate).toHaveBeenCalledWith(
      "due-card",
      "good",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );
    expect(await screen.findByRole("status")).toHaveTextContent(
      /Saved “good”\. Next review in 6 days/,
    );
  });

  it("disables ratings when the enrollment cannot save work", async () => {
    render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue({
          counts: { due: 1, new: 0, upcoming: 0 },
          new: [],
          upcoming: [],
        })}
        enabled={false}
        onRate={vi.fn()}
      />,
    );
    await userEvent.click(screen.getByText("Reveal answer"));
    for (const button of within(
      screen.getByRole("group", { name: "Rate your recall for card due-card" }),
    ).getAllByRole("button")) {
      expect(button).toBeDisabled();
    }
  });

  it("describes relearning, scheduled and due states", () => {
    const now = Date.parse("2026-10-07T12:00:00Z");
    expect(
      describeSchedule(
        schedule({
          interval_days: 0,
          due_at: "2026-10-07T12:10:00.000000Z",
        }),
        now,
      ),
    ).toBe("Shown again in about 10 minutes.");
    expect(describeSchedule(schedule({ interval_days: 1 }), now)).toMatch(
      /^Next review in 1 day \(/,
    );
    expect(describeSchedule(schedule({ due: true }), now)).toBe(
      "Due for review now.",
    );
  });

  it("renders a native semantic progress bar when cards exist and hides it when the queue is empty", () => {
    const { rerender } = render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue()}
        enabled
        onRate={vi.fn()}
      />,
    );
    const bar = screen.getByRole("progressbar", {
      name: "Scheduled progress: 1 of 3 cards scheduled later",
    });
    expect(bar.tagName).toBe("PROGRESS");
    expect(bar).toHaveClass("track-progress-bar");
    expect(bar).toHaveAttribute("value", "1");
    expect(bar).toHaveAttribute("max", "3");

    rerender(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue({
          counts: { due: 0, new: 0, upcoming: 0 },
          due: [],
          new: [],
          upcoming: [],
        })}
        enabled
        onRate={vi.fn()}
      />,
    );
    expect(screen.queryByRole("progressbar")).toBeNull();
    expect(screen.queryByRole("button", { name: "Focus mode" })).toBeNull();
  });

  it("supports opt-in Focus mode with Space reveal and 1–4 rating shortcuts guarded per WCAG 2.1.4", async () => {
    const user = userEvent.setup();
    const onRate = vi.fn().mockResolvedValue({
      card_id: "due-card",
      lesson_id: "cell-biology-1",
      rating: "good",
      schedule: schedule({ interval_days: 6, review_count: 2 }),
    });
    render(
      <div>
        <input aria-label="External text field" />
        <ReviewQueueView
          courseId="cell-biology"
          queue={queue()}
          enabled
          onRate={onRate}
        />
      </div>,
    );

    const toggle = screen.getByRole("button", { name: "Focus mode" });
    expect(toggle).toHaveAttribute("aria-pressed", "false");

    // Shortcuts do NOT fire when Focus mode is off
    await user.keyboard("3");
    expect(onRate).not.toHaveBeenCalled();

    // Enable Focus mode
    await user.click(toggle);
    expect(toggle).toHaveAttribute("aria-pressed", "true");
    expect(
      screen.getByText("Card 1 of 2 ready for review · Due now"),
    ).toBeInTheDocument();
    expect(screen.getByText("Front of due-card")).toBeInTheDocument();
    expect(screen.queryByText("Back of due-card")).toBeNull();
    expect(screen.getByText(/reveal answer/)).toBeInTheDocument();

    // Rating shortcuts do NOT fire before answer is revealed
    await user.keyboard("3");
    expect(onRate).not.toHaveBeenCalled();

    // Space does NOT reveal when typing inside an input
    const externalInput = screen.getByLabelText("External text field");
    externalInput.focus();
    await user.keyboard(" ");
    expect(screen.queryByText("Back of due-card")).toBeNull();

    // Move focus away from input/button so Space reveals the answer
    externalInput.blur();
    await user.keyboard(" ");
    expect(screen.getByText("Back of due-card")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Hide answer" })).toHaveAttribute(
      "aria-expanded",
      "true",
    );

    // Rating shortcut does NOT fire while focused in an input
    externalInput.focus();
    await user.keyboard("3");
    expect(onRate).not.toHaveBeenCalled();

    // Rating shortcut fires when revealed and focus is outside editable inputs
    externalInput.blur();
    await user.keyboard("3");
    expect(onRate).toHaveBeenCalledWith(
      "due-card",
      "good",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );
    expect(await screen.findByRole("status")).toHaveTextContent(
      /Saved “good”\. Next review in 6 days/,
    );
  });

  it("ignores rating shortcuts in Focus mode when rating is disabled", async () => {
    const user = userEvent.setup();
    const onRate = vi.fn();
    render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue()}
        enabled={false}
        onRate={onRate}
      />,
    );
    await user.click(screen.getByRole("button", { name: "Focus mode" }));
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    expect(screen.getByText("Back of due-card")).toBeInTheDocument();
    await user.keyboard("1");
    await user.keyboard("2");
    await user.keyboard("3");
    await user.keyboard("4");
    expect(onRate).not.toHaveBeenCalled();
  });

  it("blocks Space and 1–4 shortcuts during IME composition and when a modal dialog is open, and handles focus on Hide answer cleanly", async () => {
    const user = userEvent.setup();
    const onRate = vi.fn().mockResolvedValue({
      card_id: "due-card",
      lesson_id: "cell-biology-1",
      rating: "good",
      schedule: schedule({ interval_days: 6, review_count: 2 }),
    });
    const { container } = render(
      <div>
        <dialog aria-label="Quick jump">Quick jump modal</dialog>
        <ReviewQueueView
          courseId="cell-biology"
          queue={queue()}
          enabled
          onRate={onRate}
        />
      </div>,
    );

    const dialog = container.querySelector("dialog") as HTMLDialogElement;
    await user.click(screen.getByRole("button", { name: "Focus mode" }));

    // isComposing: true blocks Space before reveal
    fireEvent.keyDown(window, { key: " ", isComposing: true });
    expect(screen.queryByText("Back of due-card")).toBeNull();

    // Open <dialog open> blocks Space before reveal
    dialog.setAttribute("open", "");
    fireEvent.keyDown(window, { key: " " });
    expect(screen.queryByText("Back of due-card")).toBeNull();
    dialog.removeAttribute("open");

    // Reveal answer by clicking Reveal answer -> focus stays on Hide answer button
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    const hideButton = screen.getByRole("button", { name: "Hide answer" });
    expect(hideButton).toHaveFocus();
    expect(screen.getByText("Back of due-card")).toBeInTheDocument();

    // isComposing: true blocks 1–4 after reveal
    fireEvent.keyDown(window, { key: "3", isComposing: true });
    expect(onRate).not.toHaveBeenCalled();

    // Open <dialog open> blocks 1–4 after reveal
    dialog.setAttribute("open", "");
    fireEvent.keyDown(window, { key: "3" });
    expect(onRate).not.toHaveBeenCalled();
    dialog.removeAttribute("open");

    // Space keydown while focused on Hide answer button does NOT double-toggle
    hideButton.focus();
    fireEvent.keyDown(hideButton, { key: " " });
    expect(screen.getByText("Back of due-card")).toBeInTheDocument();
    expect(hideButton).toHaveAttribute("aria-expanded", "true");

    // Pressing "3" while focused on Hide answer button rates the card immediately
    await user.keyboard("3");
    expect(onRate).toHaveBeenCalledTimes(1);
    expect(onRate).toHaveBeenCalledWith(
      "due-card",
      "good",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );
  });

  it("shares a single focusBusyRef guard between rating button clicks and 1–4 shortcuts so click + key while pending invokes onRate only once", async () => {
    const user = userEvent.setup();
    let resolveRate!: (result: CardReviewResult) => void;
    const pendingRate = new Promise<CardReviewResult>((resolve) => {
      resolveRate = resolve;
    });
    const onRate = vi.fn().mockReturnValueOnce(pendingRate);

    render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue()}
        enabled
        onRate={onRate}
      />,
    );

    await user.click(screen.getByRole("button", { name: "Focus mode" }));
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));

    // Click Good button, then immediately press "3" while onRate is still pending
    const goodBtn = screen.getByRole("button", { name: /^Good:/ });
    fireEvent.click(goodBtn);
    fireEvent.keyDown(window, { key: "3" });
    expect(onRate).toHaveBeenCalledTimes(1);
    expect(onRate).toHaveBeenCalledWith(
      "due-card",
      "good",
      expect.objectContaining({ signal: expect.any(AbortSignal) }),
    );

    // All rating buttons are disabled while pending
    for (const btn of within(
      screen.getByRole("group", { name: "Rate your recall for card due-card" }),
    ).getAllByRole("button")) {
      expect(btn).toBeDisabled();
    }

    await act(async () => {
      resolveRate({
        card_id: "due-card",
        lesson_id: "cell-biology-1",
        rating: "good",
        schedule: schedule({ interval_days: 6, review_count: 2 }),
      });
      await pendingRate;
    });

    expect(await screen.findByRole("status")).toHaveTextContent(
      /Saved “good”\. Next review in 6 days/,
    );
  });

  it("restores focus to the next card heading and then section heading on last card while keeping polite status mounted", async () => {
    const user = userEvent.setup();
    const rateSpy = vi.fn<(cardId: string, rating: CardRating) => void>();

    function StatefulReviewHarness() {
      const [currentQueue, setCurrentQueue] = useState<ReviewQueue>(() =>
        queue(),
      );

      async function handleRate(
        cardId: string,
        rating: CardRating,
      ): Promise<CardReviewResult> {
        rateSpy(cardId, rating);
        const nextSchedule = schedule({
          interval_days: rating === "easy" ? 10 : 6,
          last_rating: rating,
          review_count: 2,
        });
        setCurrentQueue((prev) => {
          const nextDue = prev.due.filter((c) => c.card_id !== cardId);
          const nextNew = prev.new.filter((c) => c.card_id !== cardId);
          return {
            ...prev,
            counts: {
              due: nextDue.length,
              new: nextNew.length,
              upcoming: prev.counts.upcoming + 1,
            },
            due: nextDue,
            new: nextNew,
          };
        });
        return {
          card_id: cardId,
          lesson_id: "cell-biology-1",
          rating,
          schedule: nextSchedule,
        };
      }

      return (
        <ReviewQueueView
          courseId="cell-biology"
          queue={currentQueue}
          enabled
          onRate={handleRate}
        />
      );
    }

    render(<StatefulReviewHarness />);

    await user.click(screen.getByRole("button", { name: "Focus mode" }));
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));

    // Click rating button on card 1 -> focus moves to card 2 heading and status announces
    await user.click(screen.getByRole("button", { name: /^Good:/ }));
    const nextHeading = await screen.findByRole("heading", {
      name: "Front of new-card",
      level: 3,
    });
    expect(nextHeading).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);
    expect(screen.getByRole("status")).toHaveTextContent(
      /Saved “good”\. Next review in 6 days/,
    );

    // Rate the last card -> Focus card unmounts, focus moves to section heading, status remains visible
    await user.keyboard(" ");
    expect(screen.getByText("Back of new-card")).toBeInTheDocument();
    await user.keyboard("4");

    const sectionHeading = await screen.findByRole("heading", {
      name: "Spaced retrieval review",
      level: 2,
    });
    expect(sectionHeading).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);
    expect(screen.getByRole("status")).toHaveTextContent(
      /Saved “easy”\. Next review in 10 days/,
    );
    expect(rateSpy).toHaveBeenCalledTimes(2);
  });

  it("handles Focus mode rating rejection by clearing stale status, showing an alert, keeping card revealed, and allowing retry", async () => {
    const user = userEvent.setup();
    const goodSchedule = schedule({
      last_rating: "good",
      interval_days: 6,
      review_count: 2,
    });
    const onRate = vi
      .fn<(cardId: string, rating: CardRating) => Promise<CardReviewResult>>()
      .mockResolvedValueOnce({
        card_id: "due-card",
        lesson_id: "cell-biology-1",
        rating: "good",
        schedule: goodSchedule,
      })
      .mockRejectedValueOnce(new Error("Review server temporarily unavailable"))
      .mockResolvedValueOnce({
        card_id: "due-card",
        lesson_id: "cell-biology-1",
        rating: "easy",
        schedule: schedule({
          last_rating: "easy",
          interval_days: 10,
          review_count: 3,
        }),
      });

    render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue()}
        enabled
        onRate={onRate}
      />,
    );

    await user.click(screen.getByRole("button", { name: "Focus mode" }));
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));

    // 1. Seed a saved status message first
    await user.click(screen.getByRole("button", { name: /^Good:/ }));
    expect(await screen.findByRole("status")).toHaveTextContent(
      /Saved “good”\. Next review in 6 days/,
    );

    // 2. Next rating rejects -> stale status clears, alert appears, card stays revealed & enabled
    await user.click(screen.getByRole("button", { name: "Reveal answer" }));
    await user.click(screen.getByRole("button", { name: /^Hard:/ }));
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Review server temporarily unavailable",
    );
    expect(screen.getByRole("status")).toHaveTextContent("");
    expect(screen.getByText("Back of due-card")).toBeInTheDocument();
    const easyBtn = screen.getByRole("button", { name: /^Easy:/ });
    expect(easyBtn).toBeEnabled();

    // 3. Retry via keyboard shortcut succeeds cleanly (proving focusBusyRef reset in finally)
    await user.keyboard("4");
    expect(await screen.findByRole("status")).toHaveTextContent(
      /Saved “easy”\. Next review in 10 days/,
    );
    expect(screen.queryByRole("alert")).toBeNull();
    expect(onRate).toHaveBeenCalledTimes(3);
  });

  it("exports due, new, and upcoming cards as Anki TSV and JSON via the single persistent polite live region and disables buttons when empty", async () => {
    const user = userEvent.setup();
    const capturedBlobs: Blob[] = [];
    const createObjectURL = vi.fn((blob: Blob) => {
      capturedBlobs.push(blob);
      return `blob:review-export-${capturedBlobs.length}`;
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

    try {
      const { rerender } = render(
        <ReviewQueueView
          courseId="cell-biology"
          queue={queue({
            due: [
              card("due-card", {
                front: "=CMD\tformula",
                back: "Line 1\nLine 2",
                learning_objective_ids: ["cb-lo-1"],
                schedule: schedule({ due: true }),
              }),
            ],
            new: [
              card("new-card", {
                front: "-$E=mc^2$",
                back: "-2.98e-8",
                content_changed_since_last_review: true,
              }),
            ],
          })}
          enabled
          onRate={vi.fn()}
        />,
      );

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

      // Single persistent polite live region, no duplicate role="status"
      const statusRegions = screen.getAllByRole("status");
      expect(statusRegions).toHaveLength(1);
      expect(statusRegions[0]).toHaveAttribute("aria-live", "polite");
      expect(statusRegions[0]).toHaveAttribute("aria-atomic", "true");

      // Export Anki TSV (all 3 cards: due + new + upcoming)
      await user.click(tsvBtn);
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(screen.getAllByRole("status")).toHaveLength(1);
      expect(screen.getByRole("status")).toHaveTextContent(
        "Exported 3 cards as Anki TSV.",
      );
      expect(screen.getByRole("status")).toHaveAttribute("data-state", "saved");

      const tsvText = await readBlob(capturedBlobs[0]);
      expect(tsvText).toContain("#separator:tab");
      expect(tsvText).toContain("#html:true");
      expect(tsvText).toContain("#tags column:3");
      expect(tsvText).toContain("#notetype:Basic");
      expect(tsvText).toContain("'=CMD formula\tLine 1<br>Line 2\t");
      expect(tsvText).toContain("-$E=mc^2$\t-2.98e-8\t");
      expect(tsvText).toContain("Front of later-card\tBack of later-card\t");

      // Export JSON
      await user.click(jsonBtn);
      expect(clickSpy).toHaveBeenCalledTimes(2);
      expect(screen.getByRole("status")).toHaveTextContent(
        "Exported 3 cards as JSON.",
      );
      const jsonPayload = JSON.parse(await readBlob(capturedBlobs[1])) as {
        schema_version: string;
        card_count: number;
        limitations: string;
        cards: { card_id: string; bucket: string }[];
      };
      expect(jsonPayload.schema_version).toBe("flashcard-export-v1");
      expect(jsonPayload.card_count).toBe(3);
      expect(jsonPayload.limitations).toMatch(/synthetic/i);
      expect(jsonPayload.cards.map((c) => `${c.bucket}:${c.card_id}`)).toEqual([
        "due:due-card",
        "new:new-card",
        "upcoming:later-card",
      ]);

      // Failure path updates the same live region with data-state="failed"
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: undefined,
      });
      await user.click(tsvBtn);
      expect(screen.getAllByRole("status")).toHaveLength(1);
      expect(screen.getByRole("status")).toHaveTextContent("Export failed.");
      expect(screen.getByRole("status")).toHaveAttribute(
        "data-state",
        "failed",
      );

      // Empty queue disables both export buttons
      rerender(
        <ReviewQueueView
          courseId="cell-biology"
          queue={queue({
            counts: { due: 0, new: 0, upcoming: 0 },
            due: [],
            new: [],
            upcoming: [],
          })}
          enabled
          onRate={vi.fn()}
        />,
      );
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

  it("guards list-mode ratings against concurrent submissions, restores focus across remaining cards to the section heading, and displays per-card inline error alerts", async () => {
    const user = userEvent.setup();
    let resolveFirstRate!: (result: CardReviewResult) => void;
    const pendingFirstRate = new Promise<CardReviewResult>((resolve) => {
      resolveFirstRate = resolve;
    });

    const onRateSpy = vi.fn<(cardId: string, rating: CardRating) => void>();

    function StatefulListHarness() {
      const [currentQueue, setCurrentQueue] = useState<ReviewQueue>(() =>
        queue(),
      );
      const [callCount, setCallCount] = useState(0);

      async function handleRate(
        cardId: string,
        rating: CardRating,
      ): Promise<CardReviewResult> {
        onRateSpy(cardId, rating);
        const callNumber = callCount + 1;
        setCallCount(callNumber);
        if (callNumber === 1) {
          const result = await pendingFirstRate;
          setCurrentQueue((prev) => {
            const nextDue = prev.due.filter((c) => c.card_id !== cardId);
            const nextNew = prev.new.filter((c) => c.card_id !== cardId);
            return {
              ...prev,
              counts: {
                due: nextDue.length,
                new: nextNew.length,
                upcoming: prev.counts.upcoming + 1,
              },
              due: nextDue,
              new: nextNew,
            };
          });
          return result;
        }
        if (callNumber === 2) {
          throw new Error("Could not save list rating");
        }
        const result: CardReviewResult = {
          card_id: cardId,
          lesson_id: "cell-biology-1",
          rating,
          schedule: schedule({
            last_rating: rating,
            interval_days: 10,
            review_count: 2,
          }),
        };
        setCurrentQueue((prev) => {
          const nextDue = prev.due.filter((c) => c.card_id !== cardId);
          const nextNew = prev.new.filter((c) => c.card_id !== cardId);
          return {
            ...prev,
            counts: {
              due: nextDue.length,
              new: nextNew.length,
              upcoming: prev.counts.upcoming + 1,
            },
            due: nextDue,
            new: nextNew,
          };
        });
        return result;
      }

      return (
        <ReviewQueueView
          courseId="cell-biology"
          queue={currentQueue}
          enabled
          onRate={handleRate}
        />
      );
    }

    render(<StatefulListHarness />);

    // Reveal both cards in list mode
    const revealSummaries = screen.getAllByText("Reveal answer");
    await user.click(revealSummaries[0]);
    await user.click(revealSummaries[1]);

    const dueControls = screen.getByRole("group", {
      name: "Rate your recall for card due-card",
    });
    const newControls = screen.getByRole("group", {
      name: "Rate your recall for card new-card",
    });

    // Click Good on card 1 -> while pending, ALL list-mode rating buttons (including card 2) are disabled
    fireEvent.click(
      within(dueControls).getByRole("button", { name: /^Good:/ }),
    );
    for (const btn of [
      ...within(dueControls).getAllByRole("button"),
      ...within(newControls).getAllByRole("button"),
    ]) {
      expect(btn).toBeDisabled();
    }
    fireEvent.click(
      within(newControls).getByRole("button", { name: /^Easy:/ }),
    );
    expect(onRateSpy).toHaveBeenCalledTimes(1);

    // Resolve card 1 -> focus restores to remaining card's heading (h4)
    await act(async () => {
      resolveFirstRate({
        card_id: "due-card",
        lesson_id: "cell-biology-1",
        rating: "good",
        schedule: schedule({ interval_days: 6, review_count: 2 }),
      });
      await pendingFirstRate;
    });

    const nextListHeading = await screen.findByRole("heading", {
      name: "Front of new-card",
      level: 4,
    });
    expect(nextListHeading).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);
    expect(screen.getByRole("status")).toHaveTextContent(
      /Saved “good”\. Next review in 6 days/,
    );

    // Second call fails -> renders a single inline role="alert" directly inside the failed card
    const remainingCardItem = nextListHeading.closest("li") as HTMLElement;
    await user.click(
      within(remainingCardItem).getByRole("button", { name: /^Hard:/ }),
    );
    const alerts = screen.getAllByRole("alert");
    expect(alerts).toHaveLength(1);
    expect(remainingCardItem).toContainElement(alerts[0]);
    expect(alerts[0]).toHaveTextContent("Could not save list rating");
    expect(screen.getByRole("status")).toHaveTextContent("");

    // Retry on the last active card succeeds -> clears alert and moves focus to section heading
    await user.click(
      within(remainingCardItem).getByRole("button", { name: /^Easy:/ }),
    );
    expect(screen.queryByRole("alert")).toBeNull();
    const sectionHeading = await screen.findByRole("heading", {
      name: "Spaced retrieval review",
      level: 2,
    });
    expect(sectionHeading).toHaveFocus();
    expect(document.activeElement).not.toBe(document.body);
    expect(screen.getByRole("status")).toHaveTextContent(
      /Saved “easy”\. Next review in 10 days/,
    );
    expect(onRateSpy).toHaveBeenCalledTimes(3);
  });
});

describe("review queue cancellation", () => {
  function pendingRating() {
    let resolveRate!: (value: CardReviewResult) => void;
    let capturedSignal: AbortSignal | undefined;
    const onRate = vi.fn(
      (
        _cardId: string,
        _rating: CardRating,
        options?: { signal?: AbortSignal },
      ) => {
        capturedSignal = options?.signal;
        return new Promise<CardReviewResult>((resolve) => {
          resolveRate = resolve;
        });
      },
    );
    return {
      onRate,
      getSignal: () => capturedSignal,
      resolve: (value: CardReviewResult) => resolveRate(value),
    };
  }

  it("cancels an in-flight rating, keeps the card, ignores the late settlement, and reports a neutral status", async () => {
    const pending = pendingRating();
    const { container } = render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue({
          counts: { due: 1, new: 0, upcoming: 0 },
          new: [],
          upcoming: [],
        })}
        enabled
        onRate={pending.onRate}
      />,
    );

    await userEvent.click(screen.getByText("Reveal answer"));
    const controls = screen.getByRole("group", {
      name: "Rate your recall for card due-card",
    });
    await userEvent.click(
      within(controls).getByRole("button", { name: /^Good:/ }),
    );
    expect(pending.getSignal()?.aborted).toBe(false);

    const cancelButton = screen.getByRole("button", {
      name: "Cancel rating",
    });
    await userEvent.click(cancelButton);

    expect(pending.getSignal()?.aborted).toBe(true);
    const status = container.querySelector(".review-hub-status") as HTMLElement;
    expect(status).toHaveAttribute("data-state", "cancelled");
    expect(status).toHaveTextContent("Rating cancelled. Nothing was saved.");
    expect(screen.queryByRole("alert")).toBeNull();
    expect(screen.queryByRole("button", { name: "Cancel rating" })).toBeNull();
    expect(screen.getByText("Front of due-card")).toBeInTheDocument();

    // Late settlement after cancellation is ignored
    await act(async () => {
      pending.resolve({
        card_id: "due-card",
        lesson_id: "cell-biology-1",
        rating: "good",
        schedule: schedule({ interval_days: 6, review_count: 2 }),
      });
    });
    expect(status).toHaveAttribute("data-state", "cancelled");
    expect(status).toHaveTextContent("Rating cancelled. Nothing was saved.");
    expect(container.querySelector(".review-hub-status")).toBe(status);
  });

  it("cancels an in-flight rating with Escape", async () => {
    const pending = pendingRating();
    render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue()}
        enabled
        onRate={pending.onRate}
      />,
    );

    await userEvent.click(screen.getAllByText("Reveal answer")[0]);
    await userEvent.click(
      within(
        screen.getByRole("group", {
          name: "Rate your recall for card due-card",
        }),
      ).getByRole("button", { name: /^Hard:/ }),
    );
    expect(pending.getSignal()?.aborted).toBe(false);

    await act(async () => {
      fireEvent.keyDown(window, { key: "Escape" });
    });

    expect(pending.getSignal()?.aborted).toBe(true);
    expect(screen.getByRole("status")).toHaveAttribute(
      "data-state",
      "cancelled",
    );
    expect(screen.getByRole("status")).toHaveTextContent(
      "Rating cancelled. Nothing was saved.",
    );
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("aborts an in-flight rating when the view unmounts", async () => {
    const pending = pendingRating();
    const { unmount } = render(
      <ReviewQueueView
        courseId="cell-biology"
        queue={queue()}
        enabled
        onRate={pending.onRate}
      />,
    );

    await userEvent.click(screen.getAllByText("Reveal answer")[0]);
    await userEvent.click(
      within(
        screen.getByRole("group", {
          name: "Rate your recall for card due-card",
        }),
      ).getByRole("button", { name: /^Easy:/ }),
    );
    expect(pending.getSignal()?.aborted).toBe(false);

    unmount();
    expect(pending.getSignal()?.aborted).toBe(true);
  });
});
