import { useState } from "react";
import { act, fireEvent, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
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
    expect(onRate).toHaveBeenCalledWith("due-card", "good");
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
    expect(onRate).toHaveBeenCalledWith("due-card", "good");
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
    expect(onRate).toHaveBeenCalledWith("due-card", "good");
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
    expect(onRate).toHaveBeenCalledWith("due-card", "good");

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
});
