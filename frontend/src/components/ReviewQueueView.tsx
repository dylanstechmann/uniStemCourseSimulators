import { useEffect, useId, useMemo, useState } from "react";
import { errorMessage } from "../api";
import type {
  CardRating,
  CardReviewResult,
  ReviewQueue,
  ReviewQueueCard,
} from "../types";
import { CardRatingControls, describeSchedule } from "./CardRatingControls";
import { MarkdownReader } from "./MarkdownReader";

const RATING_SHORTCUTS: Record<string, CardRating> = {
  "1": "again",
  "2": "hard",
  "3": "good",
  "4": "easy",
};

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

function isInteractiveActivationTarget(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  return Boolean(target.closest("a, button, summary"));
}

function ReviewCard({
  courseId,
  card,
  enabled,
  onRate,
}: {
  courseId: string;
  card: ReviewQueueCard;
  enabled: boolean;
  onRate: (cardId: string, rating: CardRating) => Promise<CardReviewResult>;
}) {
  return (
    <li className="review-card">
      <h4>{card.front}</h4>
      <p className="muted">
        From{" "}
        <a
          href={`#/course/${encodeURIComponent(courseId)}/lesson/${encodeURIComponent(card.lesson_id)}`}
        >
          {card.lesson_title}
        </a>
        {card.content_changed_since_last_review &&
          " · card text changed since your last review, so its schedule restarted"}
      </p>
      <details aria-label={`Answer for card ${card.card_id}`}>
        <summary>Reveal answer</summary>
        <MarkdownReader>{card.back}</MarkdownReader>
        <CardRatingControls
          cardId={card.card_id}
          schedule={card.schedule}
          enabled={enabled}
          onRate={(rating) => onRate(card.card_id, rating)}
        />
      </details>
    </li>
  );
}

export function ReviewQueueView({
  courseId,
  queue,
  enabled,
  onRate,
}: {
  courseId: string;
  queue: ReviewQueue;
  enabled: boolean;
  onRate: (cardId: string, rating: CardRating) => Promise<CardReviewResult>;
}) {
  const [focusMode, setFocusMode] = useState(false);
  const [revealedCardId, setRevealedCardId] = useState<string | null>(null);
  const [focusBusy, setFocusBusy] = useState(false);
  const [focusStatus, setFocusStatus] = useState("");
  const [focusError, setFocusError] = useState("");
  const progressLabelId = useId();
  const focusHeadingId = useId();
  const focusAnswerId = useId();

  const total = queue.counts.due + queue.counts.new + queue.counts.upcoming;
  const scheduledPercent =
    total > 0 ? Math.round((queue.counts.upcoming / total) * 100) : 0;

  const activeEntries = useMemo(
    () => [
      ...queue.due.map((card) => ({ card, bucket: "Due now" as const })),
      ...queue.new.map((card) => ({
        card,
        bucket: "Not yet reviewed" as const,
      })),
    ],
    [queue.due, queue.new],
  );
  const activeEntry = activeEntries[0] ?? null;
  const activeCard = activeEntry?.card ?? null;
  const showFocusView = focusMode && activeCard !== null;
  const isRevealed =
    activeCard !== null && revealedCardId === activeCard.card_id;

  useEffect(() => {
    if (!showFocusView || !activeCard) return;
    function handleKeyDown(event: KeyboardEvent) {
      if (event.ctrlKey || event.metaKey || event.altKey) return;
      if (isEditableTarget(event.target)) return;

      if (event.key === " " || event.code === "Space") {
        if (isInteractiveActivationTarget(event.target)) return;
        event.preventDefault();
        setRevealedCardId((previous) =>
          previous === activeCard.card_id ? null : activeCard.card_id,
        );
        return;
      }

      const rating = RATING_SHORTCUTS[event.key];
      if (!rating) return;
      if (!isRevealed || !enabled || focusBusy) return;
      event.preventDefault();
      setFocusBusy(true);
      setFocusError("");
      setFocusStatus("");
      void onRate(activeCard.card_id, rating)
        .then((result) => {
          setFocusStatus(
            `Saved “${rating}”. ${describeSchedule(result.schedule)}`,
          );
        })
        .catch((reason) => {
          setFocusError(errorMessage(reason));
        })
        .finally(() => {
          setFocusBusy(false);
        });
    }

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [showFocusView, activeCard, isRevealed, enabled, focusBusy, onRate]);

  return (
    <section className="card" aria-labelledby="review-queue-heading">
      <h2 id="review-queue-heading">Spaced retrieval review</h2>
      <p className="score" aria-live="polite">
        {queue.counts.due} due now · {queue.counts.new} not yet reviewed ·{" "}
        {queue.counts.upcoming} scheduled later
      </p>
      {total > 0 && (
        <div className="track-progress review-queue-progress">
          <div className="track-progress-header">
            <span id={progressLabelId} className="track-progress-label">
              Scheduled progress: {queue.counts.upcoming} of {total} cards
              scheduled later
            </span>
            <span className="track-progress-pct" aria-hidden="true">
              {scheduledPercent}%
            </span>
          </div>
          <progress
            className="track-progress-bar"
            value={queue.counts.upcoming}
            max={total}
            aria-labelledby={progressLabelId}
          />
        </div>
      )}
      <p className="notice">{queue.limitations}</p>
      <details>
        <summary>How the schedule works</summary>
        <p>{queue.policy}</p>
      </details>
      {activeEntries.length > 0 && (
        <div className="review-focus-toolbar">
          <button
            type="button"
            aria-pressed={focusMode}
            onClick={() => {
              setFocusMode((previous) => !previous);
              setRevealedCardId(null);
              setFocusStatus("");
              setFocusError("");
            }}
          >
            Focus mode
          </button>
          <span className="muted">
            {focusMode
              ? "Showing one active card at a time with optional keyboard shortcuts."
              : "Review one card at a time with optional keyboard shortcuts."}
          </span>
        </div>
      )}
      {showFocusView && activeEntry ? (
        <article className="review-focus-card" aria-labelledby={focusHeadingId}>
          <p className="muted review-focus-indicator">
            Card 1 of {activeEntries.length} ready for review ·{" "}
            {activeEntry.bucket}
          </p>
          <h3 id={focusHeadingId}>{activeEntry.card.front}</h3>
          <p className="muted">
            From{" "}
            <a
              href={`#/course/${encodeURIComponent(courseId)}/lesson/${encodeURIComponent(activeEntry.card.lesson_id)}`}
            >
              {activeEntry.card.lesson_title}
            </a>
            {activeEntry.card.content_changed_since_last_review &&
              " · card text changed since your last review, so its schedule restarted"}
          </p>
          <button
            type="button"
            aria-expanded={isRevealed}
            aria-controls={focusAnswerId}
            onClick={() =>
              setRevealedCardId((previous) =>
                previous === activeEntry.card.card_id
                  ? null
                  : activeEntry.card.card_id,
              )
            }
          >
            {isRevealed ? "Hide answer" : "Reveal answer"}
          </button>
          {isRevealed && (
            <div id={focusAnswerId} className="review-focus-answer">
              <MarkdownReader>{activeEntry.card.back}</MarkdownReader>
              <CardRatingControls
                key={activeEntry.card.card_id}
                cardId={activeEntry.card.card_id}
                schedule={activeEntry.card.schedule}
                enabled={enabled && !focusBusy}
                onRate={(rating) => {
                  setFocusStatus("");
                  setFocusError("");
                  return onRate(activeEntry.card.card_id, rating);
                }}
              />
            </div>
          )}
          {focusStatus && <p role="status">{focusStatus}</p>}
          {focusError && (
            <p role="alert" className="error">
              {focusError}
            </p>
          )}
          <p className="review-kbd-legend muted">
            Shortcuts: <kbd>Space</kbd> reveal answer · <kbd>1</kbd> Again ·{" "}
            <kbd>2</kbd> Hard · <kbd>3</kbd> Good · <kbd>4</kbd> Easy
          </p>
        </article>
      ) : (
        <>
          <h3>Due now</h3>
          {queue.due.length === 0 ? (
            <p>No cards are due right now.</p>
          ) : (
            <ol aria-label="Cards due now">
              {queue.due.map((card) => (
                <ReviewCard
                  key={card.card_id}
                  courseId={courseId}
                  card={card}
                  enabled={enabled}
                  onRate={onRate}
                />
              ))}
            </ol>
          )}
          <h3>Not yet reviewed</h3>
          {queue.new.length === 0 ? (
            <p>Every published card in this package has a schedule.</p>
          ) : (
            <ol aria-label="Cards not yet reviewed">
              {queue.new.map((card) => (
                <ReviewCard
                  key={card.card_id}
                  courseId={courseId}
                  card={card}
                  enabled={enabled}
                  onRate={onRate}
                />
              ))}
            </ol>
          )}
          <h3>Scheduled later</h3>
          {queue.upcoming.length === 0 ? (
            <p>No cards are scheduled for later yet.</p>
          ) : (
            <div
              className="table-scroll"
              role="region"
              aria-label="Scrollable review schedule table"
              tabIndex={0}
            >
              <table>
                <caption>
                  Upcoming reviews, earliest first. Dates are shown in your
                  browser&apos;s time zone.
                </caption>
                <thead>
                  <tr>
                    <th scope="col">Card</th>
                    <th scope="col">Lesson</th>
                    <th scope="col">Next review</th>
                    <th scope="col">Last rating</th>
                  </tr>
                </thead>
                <tbody>
                  {queue.upcoming.map((card) => (
                    <tr key={card.card_id}>
                      <th scope="row">{card.front}</th>
                      <td>{card.lesson_title}</td>
                      <td>
                        {card.schedule
                          ? new Date(card.schedule.due_at).toLocaleString()
                          : "—"}
                      </td>
                      <td>{card.schedule?.last_rating ?? "—"}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </>
      )}
    </section>
  );
}
