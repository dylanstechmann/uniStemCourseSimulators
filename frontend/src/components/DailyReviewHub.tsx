import {
  useCallback,
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
} from "react";
import { api, errorMessage } from "../api";
import { getTrackCourseIds } from "../curriculumGraph";
import type {
  CardRating,
  CardReviewResult,
  CourseSummary,
  CurriculumMap,
  DailyReviewCard,
  DailyReviewQueue,
  Enrollment,
} from "../types";
import { describeSchedule } from "./CardRatingControls";
import { MarkdownReader } from "./MarkdownReader";

const RATING_OPTIONS: {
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

const RATING_SHORTCUTS: Record<string, CardRating> = {
  "1": "again",
  "2": "hard",
  "3": "good",
  "4": "easy",
};

function isShortcutBlockedTarget(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  const tag = target.tagName.toLowerCase();
  if (
    tag === "input" ||
    tag === "textarea" ||
    tag === "select" ||
    tag === "button" ||
    tag === "a" ||
    tag === "summary"
  ) {
    return true;
  }
  return Boolean(
    target.isContentEditable ||
    target.closest(
      "input, textarea, select, button, a, summary, [contenteditable='true'], [contenteditable='']",
    ),
  );
}

function cardKey(card: Pick<DailyReviewCard, "course_id" | "card_id">): string {
  return `${card.course_id}:${card.card_id}`;
}

export function DailyReviewHub({
  hasSession,
  courses,
  enrollments,
  curriculum = null,
  needsVersionReview = false,
}: {
  hasSession: boolean;
  courses: CourseSummary[];
  enrollments: Enrollment[];
  curriculum?: CurriculumMap | null;
  needsVersionReview?: boolean;
}) {
  const [selectedCourseId, setSelectedCourseId] = useState("");
  const [selectedTrackId, setSelectedTrackId] = useState("");
  const [queue, setQueue] = useState<DailyReviewQueue | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [refreshKey, setRefreshKey] = useState(0);
  const [focusMode, setFocusMode] = useState(true);
  const [revealedCardKey, setRevealedCardKey] = useState<string | null>(null);
  const [ratingBusy, setRatingBusy] = useState(false);
  const [reviewedCount, setReviewedCount] = useState(0);
  const [statusMessage, setStatusMessage] = useState("");
  const [ratingError, setRatingError] = useState("");
  const lastStatusRef = useRef("");
  const courseFilterId = useId();
  const trackFilterId = useId();
  const progressLabelId = useId();
  const focusHeadingId = useId();
  const focusAnswerId = useId();

  const courseById = useMemo(
    () => new Map(courses.map((course) => [course.id, course])),
    [courses],
  );
  const degreeTracks = useMemo(
    () => curriculum?.degree_tracks ?? [],
    [curriculum?.degree_tracks],
  );
  const selectedTrack = useMemo(
    () => degreeTracks.find((track) => track.id === selectedTrackId) ?? null,
    [degreeTracks, selectedTrackId],
  );
  const selectedTrackCourseIds = useMemo(
    () => (selectedTrack ? new Set(getTrackCourseIds(selectedTrack)) : null),
    [selectedTrack],
  );
  const enrolledCourses = useMemo(() => {
    const current = enrollments
      .map((enrollment) => {
        const course = courseById.get(enrollment.course_id);
        if (!course) return null;
        if (enrollment.content_version !== course.version) return null;
        return course;
      })
      .filter((course): course is CourseSummary => course !== null);
    if (!selectedTrackCourseIds) return current;
    return current.filter((course) => selectedTrackCourseIds.has(course.id));
  }, [enrollments, courseById, selectedTrackCourseIds]);

  useEffect(() => {
    if (
      selectedCourseId &&
      !enrolledCourses.some((course) => course.id === selectedCourseId)
    ) {
      setSelectedCourseId("");
    }
  }, [enrolledCourses, selectedCourseId]);

  useEffect(() => {
    if (!hasSession) {
      setQueue(null);
      setLoading(false);
      setError("");
      setReviewedCount(0);
      setRevealedCardKey(null);
      setStatusMessage("");
      setRatingError("");
      return;
    }

    const controller = new AbortController();
    setLoading(true);
    setError("");
    setRatingError("");
    setRevealedCardKey(null);
    setReviewedCount(0);

    api
      .dailyReviewQueue({
        courseId: selectedCourseId || undefined,
        signal: controller.signal,
      })
      .then((result) => {
        if (controller.signal.aborted) return;
        setQueue(result);
        setLoading(false);
      })
      .catch((reason: unknown) => {
        if (
          controller.signal.aborted ||
          (reason instanceof Error && reason.name === "AbortError")
        ) {
          return;
        }
        setError(errorMessage(reason));
        setLoading(false);
      });

    return () => {
      controller.abort();
    };
  }, [hasSession, selectedCourseId, refreshKey]);

  const visibleDue = useMemo(() => {
    const items = queue?.due ?? [];
    if (!selectedTrackCourseIds) return items;
    return items.filter((card) => selectedTrackCourseIds.has(card.course_id));
  }, [queue?.due, selectedTrackCourseIds]);

  const visibleNew = useMemo(() => {
    const items = queue?.new ?? [];
    if (!selectedTrackCourseIds) return items;
    return items.filter((card) => selectedTrackCourseIds.has(card.course_id));
  }, [queue?.new, selectedTrackCourseIds]);

  const visibleUpcoming = useMemo(() => {
    const items = queue?.upcoming ?? [];
    if (!selectedTrackCourseIds) return items;
    return items.filter((card) => selectedTrackCourseIds.has(card.course_id));
  }, [queue?.upcoming, selectedTrackCourseIds]);

  const summaryCounts = useMemo(() => {
    if (!queue) return { due: 0, new: 0, upcoming: 0 };
    if (selectedTrackCourseIds) {
      return {
        due: visibleDue.length,
        new: visibleNew.length,
        upcoming: visibleUpcoming.length,
      };
    }
    return queue.counts;
  }, [
    queue,
    selectedTrackCourseIds,
    visibleDue.length,
    visibleNew.length,
    visibleUpcoming.length,
  ]);

  const activeEntries = useMemo(
    () => [
      ...visibleDue.map((card) => ({ card, bucket: "Due now" as const })),
      ...visibleNew.map((card) => ({
        card,
        bucket: "Not yet reviewed" as const,
      })),
    ],
    [visibleDue, visibleNew],
  );

  const activeEntry = activeEntries[0] ?? null;
  const activeCard = activeEntry?.card ?? null;
  const activeCardIdKey = activeCard ? cardKey(activeCard) : null;
  const showFocusView = focusMode && activeCard !== null;
  const isRevealed =
    activeCardIdKey !== null && revealedCardKey === activeCardIdKey;

  const sessionTotal = reviewedCount + activeEntries.length;
  const sessionPercent =
    sessionTotal > 0 ? Math.round((reviewedCount / sessionTotal) * 100) : 0;

  const announceStatus = useCallback((rawMessage: string) => {
    let next = rawMessage;
    if (next === lastStatusRef.current) {
      next += "\u00A0";
    }
    lastStatusRef.current = next;
    setStatusMessage(next);
  }, []);

  const handleRateCard = useCallback(
    async (
      card: DailyReviewCard,
      rating: CardRating,
    ): Promise<CardReviewResult> => {
      setRatingBusy(true);
      setRatingError("");
      try {
        const result = await api.reviewCard(
          card.course_id,
          card.card_id,
          rating,
        );
        const key = cardKey(card);
        setQueue((previous) => {
          if (!previous) return previous;
          const wasInDue = previous.due.some((item) => cardKey(item) === key);
          const wasInNew = previous.new.some((item) => cardKey(item) === key);
          const nextDue = previous.due.filter((item) => cardKey(item) !== key);
          const nextNew = previous.new.filter((item) => cardKey(item) !== key);
          const updatedCard: DailyReviewCard = {
            ...card,
            schedule: result.schedule,
            content_changed_since_last_review: false,
          };
          const nextUpcoming = (previous.upcoming ?? []).filter(
            (item) => cardKey(item) !== key,
          );
          if (result.schedule.due) {
            nextDue.push(updatedCard);
          } else {
            nextUpcoming.push(updatedCard);
            nextUpcoming.sort((a, b) =>
              (a.schedule?.due_at ?? "").localeCompare(
                b.schedule?.due_at ?? "",
              ),
            );
          }
          return {
            ...previous,
            counts: {
              due: Math.max(
                0,
                previous.counts.due -
                  (wasInDue ? 1 : 0) +
                  (result.schedule.due ? 1 : 0),
              ),
              new: Math.max(0, previous.counts.new - (wasInNew ? 1 : 0)),
              upcoming:
                previous.counts.upcoming + (result.schedule.due ? 0 : 1),
            },
            due: nextDue,
            new: nextNew,
            upcoming: nextUpcoming,
          };
        });
        setRevealedCardKey(null);
        setReviewedCount((previous) => previous + 1);
        announceStatus(
          `Saved “${rating}”. ${describeSchedule(result.schedule)}`,
        );
        return result;
      } catch (reason) {
        setRatingError(errorMessage(reason));
        throw reason;
      } finally {
        setRatingBusy(false);
      }
    },
    [announceStatus],
  );

  useEffect(() => {
    if (!showFocusView || !activeCard || !activeCardIdKey) return;
    function handleKeyDown(event: KeyboardEvent) {
      if (event.isComposing || event.keyCode === 229) return;
      if (event.ctrlKey || event.metaKey || event.altKey) return;
      if (isShortcutBlockedTarget(event.target)) return;

      if (event.key === " " || event.code === "Space") {
        event.preventDefault();
        setRevealedCardKey((previous) =>
          previous === activeCardIdKey ? null : activeCardIdKey,
        );
        return;
      }

      const rating = RATING_SHORTCUTS[event.key];
      if (!rating) return;
      if (!isRevealed || ratingBusy) return;
      event.preventDefault();
      void handleRateCard(activeCard, rating).catch(() => {
        // Error state is already surfaced inside handleRateCard.
      });
    }

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [
    showFocusView,
    activeCard,
    activeCardIdKey,
    isRevealed,
    ratingBusy,
    handleRateCard,
  ]);

  function resolveCourseTitle(card: DailyReviewCard): string {
    return (
      card.course_title ||
      courseById.get(card.course_id)?.title ||
      card.course_id
    );
  }

  const hasFilters = Boolean(selectedCourseId || selectedTrackId);

  return (
    <>
      <span className="eyebrow">Cross-course spaced retrieval</span>
      <h1>Daily review</h1>
      {!hasSession ? (
        <p className="notice">
          <a href="#/account">Start a guest session or sign in</a> to review
          spaced-retrieval cards across your enrolled courses.
        </p>
      ) : (
        <>
          <p className="lead">
            Review due and new retrieval cards across all your enrolled courses
            in one focused session. Ratings schedule future review timing and
            are not practice scores or mastery evidence.
          </p>
          {needsVersionReview && (
            <p className="notice">
              Cards in courses that need an enrollment version review are
              temporarily hidden. Open that course from{" "}
              <a href="#/learning">My learning</a> to review the update.
            </p>
          )}
          <section
            className="card review-hub-filters"
            aria-label="Filter daily review queue"
          >
            <div className="review-hub-filter-grid">
              {degreeTracks.length > 0 && (
                <div>
                  <label htmlFor={trackFilterId}>Degree track</label>
                  <select
                    id={trackFilterId}
                    value={selectedTrackId}
                    onChange={(event) => {
                      setSelectedTrackId(event.currentTarget.value);
                      setReviewedCount(0);
                      setRevealedCardKey(null);
                      setStatusMessage("");
                      setRatingError("");
                    }}
                  >
                    <option value="">All degree tracks</option>
                    {degreeTracks.map((track) => (
                      <option key={track.id} value={track.id}>
                        {track.title}
                      </option>
                    ))}
                  </select>
                </div>
              )}
              <div>
                <label htmlFor={courseFilterId}>Course</label>
                <select
                  id={courseFilterId}
                  value={selectedCourseId}
                  onChange={(event) => {
                    setSelectedCourseId(event.currentTarget.value);
                    setStatusMessage("");
                    setRatingError("");
                  }}
                >
                  <option value="">All enrolled courses</option>
                  {enrolledCourses.map((course) => (
                    <option key={course.id} value={course.id}>
                      {course.title}
                    </option>
                  ))}
                </select>
              </div>
              {hasFilters && (
                <div className="review-hub-filter-actions">
                  <button
                    type="button"
                    onClick={() => {
                      setSelectedTrackId("");
                      setSelectedCourseId("");
                      setReviewedCount(0);
                      setRevealedCardKey(null);
                      setStatusMessage("");
                      setRatingError("");
                    }}
                  >
                    Clear filters
                  </button>
                </div>
              )}
            </div>
          </section>

          {loading ? (
            <p role="status">Loading your daily review queue…</p>
          ) : null}

          {error ? (
            <div className="error" role="alert">
              <p>{error}</p>
              <button
                type="button"
                onClick={() => setRefreshKey((value) => value + 1)}
              >
                Try again
              </button>
            </div>
          ) : null}

          {!loading && !error && queue ? (
            <>
              <dl
                className="learning-summary"
                aria-label="Daily review summary"
              >
                <div className="learning-stat">
                  <dt>Due now</dt>
                  <dd>{summaryCounts.due}</dd>
                </div>
                <div className="learning-stat">
                  <dt>Not yet reviewed</dt>
                  <dd>{summaryCounts.new}</dd>
                </div>
                <div className="learning-stat">
                  <dt>Scheduled later</dt>
                  <dd>{summaryCounts.upcoming}</dd>
                </div>
              </dl>

              {sessionTotal > 0 && (
                <div className="track-progress review-queue-progress">
                  <div className="track-progress-header">
                    <span id={progressLabelId} className="track-progress-label">
                      Session progress: {reviewedCount} of {sessionTotal} active{" "}
                      {sessionTotal === 1 ? "card" : "cards"} reviewed
                    </span>
                    <span className="track-progress-pct" aria-hidden="true">
                      {sessionPercent}%
                    </span>
                  </div>
                  <progress
                    className="track-progress-bar"
                    value={reviewedCount}
                    max={sessionTotal}
                    aria-labelledby={progressLabelId}
                  />
                </div>
              )}

              <p
                className="copy-status review-hub-status"
                aria-live="polite"
                aria-atomic="true"
                data-state={statusMessage ? "copied" : "idle"}
              >
                {statusMessage}
              </p>
              {ratingError && (
                <p role="alert" className="error">
                  {ratingError}
                </p>
              )}

              <section className="card" aria-labelledby="daily-review-heading">
                <h2 id="daily-review-heading">Active review queue</h2>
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
                        setRevealedCardKey(null);
                      }}
                    >
                      Focus mode
                    </button>
                    <span className="muted">
                      {focusMode
                        ? "Showing one active card at a time with keyboard shortcuts."
                        : "Showing the full list of active cards across courses."}
                    </span>
                  </div>
                )}

                {activeEntries.length === 0 ? (
                  enrollments.length === 0 ? (
                    <p className="empty">
                      No enrollments yet.{" "}
                      <a href="#/courses">Explore the course catalog</a> to
                      enroll in a course and schedule retrieval cards.
                    </p>
                  ) : !selectedTrackCourseIds &&
                    summaryCounts.due + summaryCounts.new > 0 ? (
                    <div className="notice">
                      <p>
                        Batch complete. {summaryCounts.due + summaryCounts.new}{" "}
                        more{" "}
                        {summaryCounts.due + summaryCounts.new === 1
                          ? "card remains"
                          : "cards remain"}{" "}
                        in your queue.
                      </p>
                      <button
                        type="button"
                        className="primary"
                        onClick={() => setRefreshKey((value) => value + 1)}
                      >
                        Load next batch
                      </button>
                    </div>
                  ) : summaryCounts.upcoming > 0 || reviewedCount > 0 ? (
                    <p className="notice">
                      All active cards in this view are caught up.{" "}
                      {summaryCounts.upcoming > 0
                        ? `${summaryCounts.upcoming} ${summaryCounts.upcoming === 1 ? "card is" : "cards are"} scheduled for later.`
                        : ""}
                    </p>
                  ) : hasFilters ? (
                    <p className="empty">
                      No retrieval cards match the current course or
                      degree-track filter. Clear filters to view all enrolled
                      courses.
                    </p>
                  ) : (
                    <p className="empty">
                      No retrieval cards are currently available for your
                      enrolled courses.
                    </p>
                  )
                ) : showFocusView && activeEntry ? (
                  <article
                    className="review-focus-card"
                    aria-labelledby={focusHeadingId}
                  >
                    <p className="muted review-focus-indicator">
                      {activeEntries.length}{" "}
                      {activeEntries.length === 1 ? "card" : "cards"} remaining
                      · {activeEntry.bucket}
                    </p>
                    <p className="muted review-hub-card-source">
                      Course:{" "}
                      <a
                        href={`#/course/${encodeURIComponent(activeEntry.card.course_id)}`}
                      >
                        {resolveCourseTitle(activeEntry.card)}
                      </a>{" "}
                      · Lesson:{" "}
                      <a
                        href={`#/course/${encodeURIComponent(activeEntry.card.course_id)}/lesson/${encodeURIComponent(activeEntry.card.lesson_id)}`}
                      >
                        {activeEntry.card.lesson_title}
                      </a>
                      {activeEntry.card.content_changed_since_last_review &&
                        " · card text changed since your last review, so its schedule restarted"}
                    </p>
                    <h3 id={focusHeadingId}>{activeEntry.card.front}</h3>
                    <button
                      type="button"
                      aria-expanded={isRevealed}
                      aria-controls={focusAnswerId}
                      onClick={() =>
                        setRevealedCardKey((previous) =>
                          previous === activeCardIdKey ? null : activeCardIdKey,
                        )
                      }
                    >
                      {isRevealed ? "Hide answer" : "Reveal answer"}
                    </button>
                    {isRevealed && (
                      <div id={focusAnswerId} className="review-focus-answer">
                        <MarkdownReader>{activeEntry.card.back}</MarkdownReader>
                        <div
                          className="card-rating"
                          role="group"
                          aria-label={`Rate your recall for card ${activeEntry.card.card_id}`}
                        >
                          <p className="muted">
                            After revealing the answer, rate your own recall to
                            schedule the next review. This is a self-assessment,
                            not a score.
                          </p>
                          <div className="actions">
                            {RATING_OPTIONS.map((item) => (
                              <button
                                key={item.value}
                                type="button"
                                title={item.hint}
                                aria-label={`${item.label}: ${item.hint}`}
                                disabled={ratingBusy}
                                onClick={() =>
                                  void handleRateCard(
                                    activeEntry.card,
                                    item.value,
                                  ).catch(() => {})
                                }
                              >
                                {item.label}{" "}
                                <kbd aria-hidden="true">{item.shortcut}</kbd>
                              </button>
                            ))}
                          </div>
                          {activeEntry.card.schedule && (
                            <p className="muted">
                              {describeSchedule(activeEntry.card.schedule)}
                            </p>
                          )}
                        </div>
                      </div>
                    )}
                    <p className="review-kbd-legend muted">
                      Shortcuts: <kbd>Space</kbd> reveal answer · <kbd>1</kbd>{" "}
                      Again · <kbd>2</kbd> Hard · <kbd>3</kbd> Good ·{" "}
                      <kbd>4</kbd> Easy
                    </p>
                  </article>
                ) : (
                  <ol aria-label="Active retrieval cards">
                    {activeEntries.map(({ card, bucket }) => {
                      const key = cardKey(card);
                      return (
                        <li className="review-card" key={key}>
                          <span className="eyebrow">
                            {resolveCourseTitle(card)} · {bucket}
                          </span>
                          <h3>{card.front}</h3>
                          <p className="muted">
                            From{" "}
                            <a
                              href={`#/course/${encodeURIComponent(card.course_id)}`}
                            >
                              {resolveCourseTitle(card)}
                            </a>{" "}
                            ·{" "}
                            <a
                              href={`#/course/${encodeURIComponent(card.course_id)}/lesson/${encodeURIComponent(card.lesson_id)}`}
                            >
                              {card.lesson_title}
                            </a>
                          </p>
                          <details
                            aria-label={`Answer for card ${card.card_id}`}
                          >
                            <summary>Reveal answer</summary>
                            <MarkdownReader>{card.back}</MarkdownReader>
                            <div
                              className="card-rating"
                              role="group"
                              aria-label={`Rate your recall for card ${card.card_id}`}
                            >
                              <div className="actions">
                                {RATING_OPTIONS.map((item) => (
                                  <button
                                    key={item.value}
                                    type="button"
                                    title={item.hint}
                                    aria-label={`${item.label}: ${item.hint}`}
                                    disabled={ratingBusy}
                                    onClick={() =>
                                      void handleRateCard(
                                        card,
                                        item.value,
                                      ).catch(() => {})
                                    }
                                  >
                                    {item.label}
                                  </button>
                                ))}
                              </div>
                            </div>
                          </details>
                        </li>
                      );
                    })}
                  </ol>
                )}

                {visibleUpcoming.length > 0 && (
                  <>
                    <h3>Scheduled later</h3>
                    <div
                      className="table-scroll"
                      role="region"
                      aria-label="Scrollable upcoming daily review schedule"
                      tabIndex={0}
                    >
                      <table>
                        <caption>
                          Upcoming reviews across courses, earliest first. Dates
                          are shown in your browser&apos;s time zone.
                        </caption>
                        <thead>
                          <tr>
                            <th scope="col">Card</th>
                            <th scope="col">Course</th>
                            <th scope="col">Lesson</th>
                            <th scope="col">Next review</th>
                            <th scope="col">Last rating</th>
                          </tr>
                        </thead>
                        <tbody>
                          {visibleUpcoming.map((card) => (
                            <tr key={cardKey(card)}>
                              <th scope="row">{card.front}</th>
                              <td>
                                <a
                                  href={`#/course/${encodeURIComponent(card.course_id)}`}
                                >
                                  {resolveCourseTitle(card)}
                                </a>
                              </td>
                              <td>
                                <a
                                  href={`#/course/${encodeURIComponent(card.course_id)}/lesson/${encodeURIComponent(card.lesson_id)}`}
                                >
                                  {card.lesson_title}
                                </a>
                              </td>
                              <td>
                                {card.schedule
                                  ? new Date(
                                      card.schedule.due_at,
                                    ).toLocaleString()
                                  : "—"}
                              </td>
                              <td>{card.schedule?.last_rating ?? "—"}</td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  </>
                )}
              </section>
            </>
          ) : null}
        </>
      )}
    </>
  );
}
