import { useState } from "react";
import { errorMessage } from "../api";
import type { CardRating, CardReviewResult, CardSchedule } from "../types";

const RATINGS: {
  value: CardRating;
  shortcut: string;
  label: string;
  hint: string;
}[] = [
  {
    value: "again",
    shortcut: "1",
    label: "Again",
    hint: "I could not recall the answer",
  },
  {
    value: "hard",
    shortcut: "2",
    label: "Hard",
    hint: "I recalled it with real effort",
  },
  {
    value: "good",
    shortcut: "3",
    label: "Good",
    hint: "I recalled it after a short pause",
  },
  {
    value: "easy",
    shortcut: "4",
    label: "Easy",
    hint: "I recalled it immediately",
  },
];

export const RATING_SHORTCUTS: Record<string, CardRating> = Object.fromEntries(
  RATINGS.map((item) => [item.shortcut, item.value]),
) as Record<string, CardRating>;

function isEditableTarget(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  const tag = target.tagName.toLowerCase();
  return (
    tag === "input" ||
    tag === "textarea" ||
    tag === "select" ||
    target.isContentEditable ||
    Boolean(target.closest("[contenteditable='true'], [contenteditable='']"))
  );
}

export function isShortcutBlockedTarget(
  target: EventTarget | null,
  key?: string,
): boolean {
  if (
    typeof document !== "undefined" &&
    Boolean(document.querySelector("dialog[open], [aria-modal='true']"))
  ) {
    return true;
  }
  if (isEditableTarget(target)) return true;
  if (key === " " || key === "Space") {
    if (!(target instanceof HTMLElement)) return false;
    return Boolean(target.closest("a, button, summary"));
  }
  return false;
}

function plural(value: number, unit: string) {
  const rounded = Math.round(value * 10) / 10;
  return `${rounded} ${unit}${rounded === 1 ? "" : "s"}`;
}

export function describeSchedule(
  schedule: CardSchedule,
  nowMs: number = Date.now(),
): string {
  if (schedule.due) return "Due for review now.";
  const due = new Date(schedule.due_at);
  if (schedule.interval_days === 0) {
    const minutes = Math.max(1, Math.round((due.getTime() - nowMs) / 60000));
    return `Shown again in about ${plural(minutes, "minute")}.`;
  }
  return `Next review in ${plural(schedule.interval_days, "day")} (${due.toLocaleDateString(
    undefined,
    { year: "numeric", month: "short", day: "numeric" },
  )}).`;
}

export function CardRatingControls({
  cardId,
  schedule,
  enabled,
  onRate,
  showShortcuts = false,
  suppressFeedback = false,
}: {
  cardId: string;
  schedule?: CardSchedule | null;
  enabled: boolean;
  onRate: (rating: CardRating) => Promise<CardReviewResult | void>;
  showShortcuts?: boolean;
  suppressFeedback?: boolean;
}) {
  const [internalBusy, setInternalBusy] = useState(false);
  const [status, setStatus] = useState("");
  const [error, setError] = useState("");

  async function rate(rating: CardRating) {
    if (!enabled || internalBusy) return;
    setInternalBusy(true);
    if (!suppressFeedback) {
      setError("");
      setStatus("");
    }
    try {
      const result = await onRate(rating);
      if (!suppressFeedback && result) {
        setStatus(`Saved “${rating}”. ${describeSchedule(result.schedule)}`);
      }
    } catch (reason) {
      if (!suppressFeedback) {
        setError(errorMessage(reason));
      }
    } finally {
      setInternalBusy(false);
    }
  }

  return (
    <div
      className="card-rating"
      role="group"
      aria-label={`Rate your recall for card ${cardId}`}
    >
      <p className="muted">
        After revealing the answer, rate your own recall to schedule the next
        review. This is a self-assessment, not a score.
      </p>
      <div className="actions">
        {RATINGS.map((item) => (
          <button
            key={item.value}
            type="button"
            title={item.hint}
            aria-label={`${item.label}: ${item.hint}`}
            disabled={!enabled || internalBusy}
            onClick={() => void rate(item.value)}
          >
            {item.label}
            {showShortcuts && (
              <>
                {" "}
                <kbd aria-hidden="true">{item.shortcut}</kbd>
              </>
            )}
          </button>
        ))}
      </div>
      {schedule && !status && (
        <p className="muted">{describeSchedule(schedule)}</p>
      )}
      {!suppressFeedback && status && <p role="status">{status}</p>}
      {!suppressFeedback && error && (
        <p role="alert" className="error">
          {error}
        </p>
      )}
    </div>
  );
}
