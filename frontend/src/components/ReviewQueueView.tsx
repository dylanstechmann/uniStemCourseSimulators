import {
  useCallback,
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
} from "react";
import { errorMessage } from "../api";
import {
  buildFlashcardExportLimitations,
  downloadFlashcardsJson,
  downloadFlashcardsTsv,
  type ExportableFlashcard,
} from "../flashcardExport";
import type {
  CardRating,
  CardReviewResult,
  ReviewQueue,
  ReviewQueueCard,
} from "../types";
import {
  CardRatingControls,
  describeSchedule,
  isShortcutBlockedTarget,
  RATING_SHORTCUTS,
} from "./CardRatingControls";
import { MarkdownReader } from "./MarkdownReader";

function ReviewCard({
  courseId,
  card,
  enabled,
  onRate,
}: {
  courseId: string;
  card: ReviewQueueCard;
  enabled: boolean;
  onRate: (
    cardId: string,
    rating: CardRating,
  ) => Promise<CardReviewResult | void>;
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
          suppressFeedback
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
  const [statusState, setStatusState] = useState<"idle" | "saved" | "failed">(
    "idle",
  );
  const [focusError, setFocusError] = useState("");
  const [focusRestoreTick, setFocusRestoreTick] = useState(0);
  const focusBusyRef = useRef(false);
  const lastFocusStatusRef = useRef("");
  const focusHeadingRef = useRef<HTMLHeadingElement>(null);
  const sectionHeadingRef = useRef<HTMLHeadingElement>(null);
  const pendingFocusRestoreRef = useRef(false);
  const prevShowFocusViewRef = useRef(false);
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
  const exportableCards = useMemo<ExportableFlashcard[]>(
    () => [
      ...queue.due.map((card) => ({
        card_id: card.card_id,
        course_id: courseId,
        lesson_id: card.lesson_id,
        lesson_title: card.lesson_title,
        front: card.front,
        back: card.back,
        learning_objective_ids: card.learning_objective_ids,
        bucket: "due" as const,
        schedule: card.schedule,
      })),
      ...queue.new.map((card) => ({
        card_id: card.card_id,
        course_id: courseId,
        lesson_id: card.lesson_id,
        lesson_title: card.lesson_title,
        front: card.front,
        back: card.back,
        learning_objective_ids: card.learning_objective_ids,
        bucket: "new" as const,
        schedule: card.schedule,
      })),
      ...queue.upcoming.map((card) => ({
        card_id: card.card_id,
        course_id: courseId,
        lesson_id: card.lesson_id,
        lesson_title: card.lesson_title,
        front: card.front,
        back: card.back,
        learning_objective_ids: card.learning_objective_ids,
        bucket: "upcoming" as const,
        schedule: card.schedule,
      })),
    ],
    [courseId, queue.due, queue.new, queue.upcoming],
  );
  const activeEntry = activeEntries[0] ?? null;
  const activeCard = activeEntry?.card ?? null;
  const showFocusView = focusMode && activeCard !== null;
  const isRevealed =
    activeCard !== null && revealedCardId === activeCard.card_id;

  const announceFocusStatus = useCallback((rawMessage: string) => {
    let next = rawMessage;
    if (next === lastFocusStatusRef.current) {
      next += "\u00A0";
    }
    lastFocusStatusRef.current = next;
    setFocusStatus(next);
  }, []);

  const handleFocusRate = useCallback(
    async (
      cardId: string,
      rating: CardRating,
    ): Promise<CardReviewResult | void> => {
      if (!enabled || focusBusyRef.current) return;
      focusBusyRef.current = true;
      setFocusBusy(true);
      setFocusError("");
      setFocusStatus("");
      setStatusState("idle");
      try {
        const result = await onRate(cardId, rating);
        setRevealedCardId(null);
        pendingFocusRestoreRef.current = true;
        setFocusRestoreTick((tick) => tick + 1);
        setStatusState("saved");
        announceFocusStatus(
          `Saved “${rating}”. ${describeSchedule(result.schedule)}`,
        );
        return result;
      } catch (reason) {
        setFocusStatus("");
        setStatusState("idle");
        setFocusError(errorMessage(reason));
        return;
      } finally {
        focusBusyRef.current = false;
        setFocusBusy(false);
      }
    },
    [enabled, onRate, announceFocusStatus],
  );

  const handleListRate = useCallback(
    async (
      cardId: string,
      rating: CardRating,
    ): Promise<CardReviewResult | void> => {
      if (!enabled) return;
      setFocusError("");
      setFocusStatus("");
      setStatusState("idle");
      try {
        const result = await onRate(cardId, rating);
        setStatusState("saved");
        announceFocusStatus(
          `Saved “${rating}”. ${describeSchedule(result.schedule)}`,
        );
        return result;
      } catch (reason) {
        setFocusStatus("");
        setStatusState("idle");
        setFocusError(errorMessage(reason));
        return;
      }
    },
    [enabled, onRate, announceFocusStatus],
  );

  function handleExportTsv() {
    if (exportableCards.length === 0) return;
    setFocusError("");
    const ok = downloadFlashcardsTsv(courseId, exportableCards, {
      scope_label: `Course: ${courseId}`,
      limitations: buildFlashcardExportLimitations(queue.limitations),
    });
    if (ok) {
      const count = exportableCards.length;
      setStatusState("saved");
      announceFocusStatus(
        `Exported ${count} ${count === 1 ? "card" : "cards"} as Anki TSV.`,
      );
    } else {
      setStatusState("failed");
      announceFocusStatus("Export failed.");
    }
  }

  function handleExportJson() {
    if (exportableCards.length === 0) return;
    setFocusError("");
    const ok = downloadFlashcardsJson(courseId, exportableCards, {
      scope_label: `Course: ${courseId}`,
      limitations: buildFlashcardExportLimitations(queue.limitations),
    });
    if (ok) {
      const count = exportableCards.length;
      setStatusState("saved");
      announceFocusStatus(
        `Exported ${count} ${count === 1 ? "card" : "cards"} as JSON.`,
      );
    } else {
      setStatusState("failed");
      announceFocusStatus("Export failed.");
    }
  }

  useEffect(() => {
    const leftFocusOnDepletion =
      prevShowFocusViewRef.current &&
      !showFocusView &&
      focusMode &&
      activeEntries.length === 0;
    prevShowFocusViewRef.current = showFocusView;

    if (!pendingFocusRestoreRef.current && !leftFocusOnDepletion) return;
    pendingFocusRestoreRef.current = false;

    if (showFocusView) {
      focusHeadingRef.current?.focus();
    } else {
      sectionHeadingRef.current?.focus();
    }
  }, [focusRestoreTick, showFocusView, focusMode, activeEntries.length]);

  useEffect(() => {
    if (!showFocusView || !activeCard) return;
    function handleKeyDown(event: KeyboardEvent) {
      if (event.isComposing || event.keyCode === 229) return;
      if (event.ctrlKey || event.metaKey || event.altKey) return;
      const isSpace = event.key === " " || event.code === "Space";
      if (isShortcutBlockedTarget(event.target, isSpace ? " " : event.key)) {
        return;
      }

      if (isSpace) {
        event.preventDefault();
        setRevealedCardId((previous) =>
          previous === activeCard.card_id ? null : activeCard.card_id,
        );
        return;
      }

      const rating = RATING_SHORTCUTS[event.key];
      if (!rating) return;
      if (!isRevealed || !enabled || focusBusy || focusBusyRef.current) return;
      event.preventDefault();
      void handleFocusRate(activeCard.card_id, rating);
    }

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [
    showFocusView,
    activeCard,
    isRevealed,
    enabled,
    focusBusy,
    handleFocusRate,
  ]);

  return (
    <section className="card" aria-labelledby="review-queue-heading">
      <h2 id="review-queue-heading" ref={sectionHeadingRef} tabIndex={-1}>
        Spaced retrieval review
      </h2>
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
      <div className="review-focus-toolbar">
        {activeEntries.length > 0 && (
          <>
            <button
              type="button"
              aria-pressed={focusMode}
              onClick={() => {
                setFocusMode((previous) => !previous);
                setRevealedCardId(null);
                setFocusStatus("");
                setStatusState("idle");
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
          </>
        )}
        <button
          type="button"
          disabled={exportableCards.length === 0}
          onClick={handleExportTsv}
        >
          Export cards (.tsv)
        </button>
        <button
          type="button"
          disabled={exportableCards.length === 0}
          onClick={handleExportJson}
        >
          Export queue (.json)
        </button>
      </div>
      <p
        className="copy-status review-hub-status"
        role="status"
        aria-live="polite"
        aria-atomic="true"
        data-state={statusState}
      >
        {focusStatus}
      </p>
      {focusError && (
        <p role="alert" className="error">
          {focusError}
        </p>
      )}
      {showFocusView && activeEntry ? (
        <article className="review-focus-card" aria-labelledby={focusHeadingId}>
          <p className="muted review-focus-indicator">
            Card 1 of {activeEntries.length} ready for review ·{" "}
            {activeEntry.bucket}
          </p>
          <h3 id={focusHeadingId} ref={focusHeadingRef} tabIndex={-1}>
            {activeEntry.card.front}
          </h3>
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
                showShortcuts
                suppressFeedback
                onRate={(rating) =>
                  handleFocusRate(activeEntry.card.card_id, rating)
                }
              />
            </div>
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
                  onRate={handleListRate}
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
                  onRate={handleListRate}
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
