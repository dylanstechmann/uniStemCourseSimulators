import {
  useCallback,
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
} from "react";
import { api, errorMessage, isAbortError } from "../api";
import { getTrackCourseIds } from "../curriculumGraph";
import {
  buildFlashcardExportLimitations,
  downloadFlashcardsJson,
  downloadFlashcardsTsv,
  type ExportableFlashcard,
} from "../flashcardExport";
import type {
  CardRating,
  CardReviewResult,
  CourseSummary,
  CurriculumMap,
  DailyReviewCard,
  DailyReviewQueue,
  Enrollment,
} from "../types";
import {
  CardRatingControls,
  describeSchedule,
  isShortcutBlockedTarget,
  RATING_SHORTCUTS,
} from "./CardRatingControls";
import { MarkdownReader } from "./MarkdownReader";

const EMPTY_TRACK_QUEUE: DailyReviewQueue = {
  policy_version: "retrieval-schedule-v1",
  policy: "",
  generated_at: "",
  counts: { due: 0, new: 0, upcoming: 0 },
  limit: 50,
  due: [],
  new: [],
  limitations:
    "Ratings schedule study timing and are not practice scores or mastery evidence.",
};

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
  const [statusState, setStatusState] = useState<
    "idle" | "saved" | "failed" | "cancelled"
  >("idle");
  const [focusRatingError, setFocusRatingError] = useState("");
  const [listRatingError, setListRatingError] = useState<{
    cardKey: string;
    message: string;
  } | null>(null);
  const [focusRestoreTick, setFocusRestoreTick] = useState(0);
  const [refreshCancelled, setRefreshCancelled] = useState(false);

  const lastStatusRef = useRef("");
  const queueEpochRef = useRef(0);
  const ratingInFlightRef = useRef(false);
  const ratingTokenRef = useRef(0);
  const queueAbortRef = useRef<AbortController | null>(null);
  const ratingAbortRef = useRef<AbortController | null>(null);
  const trackFilterRef = useRef<HTMLSelectElement>(null);
  const courseFilterRef = useRef<HTMLSelectElement>(null);
  const focusHeadingRef = useRef<HTMLHeadingElement>(null);
  const completionHeadingRef = useRef<HTMLHeadingElement>(null);
  const listHeadingRefs = useRef<Map<string, HTMLHeadingElement>>(new Map());
  const pendingFocusRef = useRef<number | null>(null);
  const pendingBatchFocusRef = useRef(false);

  const courseFilterId = useId();
  const trackFilterId = useId();
  const progressLabelId = useId();
  const focusHeadingId = useId();
  const focusAnswerId = useId();
  const exportScopeNoteId = useId();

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
  const currentEnrolledCourses = useMemo(
    () =>
      enrollments
        .map((enrollment) => {
          const course = courseById.get(enrollment.course_id);
          if (!course) return null;
          if (enrollment.content_version !== course.version) return null;
          return course;
        })
        .filter((course): course is CourseSummary => course !== null),
    [enrollments, courseById],
  );
  const enrolledCourses = useMemo(() => {
    if (!selectedTrackCourseIds) return currentEnrolledCourses;
    return currentEnrolledCourses.filter((course) =>
      selectedTrackCourseIds.has(course.id),
    );
  }, [currentEnrolledCourses, selectedTrackCourseIds]);

  const trackEnrolledCourseIds = useMemo(() => {
    if (!selectedTrackId) return null;
    if (!selectedTrackCourseIds) return [];
    return enrolledCourses.map((course) => course.id);
  }, [selectedTrackId, selectedTrackCourseIds, enrolledCourses]);

  const trackEnrolledCourseIdsKey = trackEnrolledCourseIds
    ? trackEnrolledCourseIds.join("\0")
    : null;

  useEffect(() => {
    if (
      selectedCourseId &&
      !enrolledCourses.some((course) => course.id === selectedCourseId)
    ) {
      setSelectedCourseId("");
    }
  }, [enrolledCourses, selectedCourseId]);

  useEffect(() => {
    function resetInFlightState() {
      queueEpochRef.current += 1;
      ratingTokenRef.current += 1;
      ratingAbortRef.current?.abort();
      ratingAbortRef.current = null;
      ratingInFlightRef.current = false;
      pendingFocusRef.current = null;
    }

    resetInFlightState();
    setRatingBusy(false);
    setRefreshCancelled(false);

    if (!hasSession) {
      pendingBatchFocusRef.current = false;
      setQueue(null);
      setLoading(false);
      setError("");
      setReviewedCount(0);
      setRevealedCardKey(null);
      setStatusMessage("");
      setStatusState("idle");
      setFocusRatingError("");
      setListRatingError(null);
      return;
    }

    setError("");
    setFocusRatingError("");
    setListRatingError(null);
    setRevealedCardKey(null);
    setReviewedCount(0);

    const isTrackOnly = !selectedCourseId && Boolean(selectedTrackId);
    const courseIdsForTrack =
      isTrackOnly && trackEnrolledCourseIdsKey
        ? trackEnrolledCourseIdsKey.split("\0")
        : [];

    if (isTrackOnly && courseIdsForTrack.length === 0) {
      pendingBatchFocusRef.current = false;
      setQueue(EMPTY_TRACK_QUEUE);
      setLoading(false);
      return () => {
        resetInFlightState();
      };
    }

    setQueue(null);
    const controller = new AbortController();
    queueAbortRef.current = controller;
    const requestEpoch = queueEpochRef.current;
    setLoading(true);

    const requestOptions = isTrackOnly
      ? { courseIds: courseIdsForTrack, signal: controller.signal }
      : { courseId: selectedCourseId || undefined, signal: controller.signal };

    api
      .dailyReviewQueue(requestOptions)
      .then((result) => {
        if (
          controller.signal.aborted ||
          queueEpochRef.current !== requestEpoch
        ) {
          return;
        }
        setQueue(result);
        setLoading(false);
        if (pendingBatchFocusRef.current) {
          pendingBatchFocusRef.current = false;
          pendingFocusRef.current = 0;
          setFocusRestoreTick((tick) => tick + 1);
        }
      })
      .catch((reason: unknown) => {
        if (
          controller.signal.aborted ||
          queueEpochRef.current !== requestEpoch ||
          isAbortError(reason)
        ) {
          return;
        }
        pendingBatchFocusRef.current = false;
        setError(errorMessage(reason));
        setLoading(false);
      });

    return () => {
      controller.abort();
      if (queueAbortRef.current === controller) {
        queueAbortRef.current = null;
      }
      resetInFlightState();
    };
  }, [
    hasSession,
    selectedCourseId,
    selectedTrackId,
    trackEnrolledCourseIdsKey,
    refreshKey,
  ]);

  const summaryCounts = queue?.counts ?? { due: 0, new: 0, upcoming: 0 };

  const activeEntries = useMemo(
    () => [
      ...(queue?.due ?? []).map((card) => ({
        card,
        bucket: "Due now" as const,
      })),
      ...(queue?.new ?? []).map((card) => ({
        card,
        bucket: "Not yet reviewed" as const,
      })),
    ],
    [queue?.due, queue?.new],
  );

  const activeEntry = activeEntries[0] ?? null;
  const activeCard = activeEntry?.card ?? null;
  const activeCardIdKey = activeCard ? cardKey(activeCard) : null;
  const showFocusView = focusMode && !loading && !error && activeCard !== null;
  const isRevealed =
    activeCardIdKey !== null && revealedCardKey === activeCardIdKey;
  const hasMatchingListErrorCard =
    !showFocusView &&
    listRatingError !== null &&
    activeEntries.some(
      (entry) => cardKey(entry.card) === listRatingError.cardKey,
    );
  const topLevelRatingError =
    focusRatingError ||
    (!hasMatchingListErrorCard && listRatingError
      ? listRatingError.message
      : "");

  const totalActive = summaryCounts.due + summaryCounts.new;
  const sessionTotal = reviewedCount + activeEntries.length;
  const sessionPercent =
    sessionTotal > 0 ? Math.round((reviewedCount / sessionTotal) * 100) : 0;
  const isCappedBatch = totalActive > activeEntries.length;

  useEffect(() => {
    const pendingIndex = pendingFocusRef.current;
    if (pendingIndex === null) return;
    pendingFocusRef.current = null;

    if (activeEntries.length === 0) {
      completionHeadingRef.current?.focus();
      return;
    }
    if (showFocusView) {
      focusHeadingRef.current?.focus();
      return;
    }
    const nextEntry =
      activeEntries[Math.min(pendingIndex, activeEntries.length - 1)];
    if (nextEntry) {
      listHeadingRefs.current.get(cardKey(nextEntry.card))?.focus();
    }
  }, [focusRestoreTick, activeEntries, showFocusView]);

  const announceStatus = useCallback((rawMessage: string) => {
    let next = rawMessage;
    if (next === lastStatusRef.current) {
      next += "\u00A0";
    }
    lastStatusRef.current = next;
    setStatusMessage(next);
  }, []);

  const cancelQueueRefresh = useCallback(() => {
    const controller = queueAbortRef.current;
    if (!controller || controller.signal.aborted) return;
    queueAbortRef.current = null;
    controller.abort();
    queueEpochRef.current += 1;
    ratingInFlightRef.current = false;
    setRatingBusy(false);
    setLoading(false);
    setQueue(null);
    setFocusRatingError("");
    setListRatingError(null);
    setRefreshCancelled(true);
    setStatusMessage("");
    setStatusState("idle");
  }, []);

  const cancelRating = useCallback(() => {
    ratingTokenRef.current += 1;
    const controller = ratingAbortRef.current;
    ratingAbortRef.current = null;
    controller?.abort();
    ratingInFlightRef.current = false;
    setRatingBusy(false);
    setStatusState("cancelled");
    setFocusRatingError("");
    setListRatingError(null);
    announceStatus("Rating cancelled. Nothing was saved.");
  }, [announceStatus]);

  const handleRateCard = useCallback(
    async (
      card: DailyReviewCard,
      rating: CardRating,
      cardIndex = 0,
      mode: "focus" | "list" = "focus",
    ): Promise<CardReviewResult | void> => {
      if (ratingInFlightRef.current) return;
      ratingInFlightRef.current = true;
      const rateEpoch = queueEpochRef.current;
      const rateToken = ++ratingTokenRef.current;
      const controller = new AbortController();
      ratingAbortRef.current = controller;
      setRatingBusy(true);
      setStatusMessage("");
      setStatusState("idle");
      setFocusRatingError("");
      setListRatingError(null);
      try {
        const result = await api.reviewCard(
          card.course_id,
          card.card_id,
          rating,
          { signal: controller.signal },
        );
        if (
          queueEpochRef.current !== rateEpoch ||
          ratingTokenRef.current !== rateToken
        ) {
          return;
        }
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
          if (result.schedule.due) {
            nextDue.push(updatedCard);
          }
          return {
            ...previous,
            counts: {
              ...previous.counts,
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
          };
        });
        setRevealedCardKey(null);
        setReviewedCount((previous) => previous + 1);
        pendingFocusRef.current = cardIndex;
        setFocusRestoreTick((tick) => tick + 1);
        setStatusState("saved");
        announceStatus(
          `Saved “${rating}”. ${describeSchedule(result.schedule)}`,
        );
        return result;
      } catch (reason) {
        if (ratingTokenRef.current !== rateToken) {
          return;
        }
        if (controller.signal.aborted || isAbortError(reason)) {
          ratingInFlightRef.current = false;
          setFocusRatingError("");
          setListRatingError(null);
          setStatusState("cancelled");
          announceStatus("Rating cancelled. Nothing was saved.");
          return;
        }
        if (queueEpochRef.current !== rateEpoch) {
          return;
        }
        setStatusMessage("");
        setStatusState("idle");
        const message = errorMessage(reason);
        if (mode === "list") {
          setListRatingError({ cardKey: cardKey(card), message });
        } else {
          setFocusRatingError(message);
        }
        return;
      } finally {
        if (ratingAbortRef.current === controller) {
          ratingAbortRef.current = null;
        }
        if (
          queueEpochRef.current === rateEpoch &&
          ratingTokenRef.current === rateToken
        ) {
          ratingInFlightRef.current = false;
          setRatingBusy(false);
        }
      }
    },
    [announceStatus],
  );

  useEffect(() => {
    if (!showFocusView || !activeCard || !activeCardIdKey) return;
    function handleKeyDown(event: KeyboardEvent) {
      if (event.isComposing || event.keyCode === 229) return;
      if (event.ctrlKey || event.metaKey || event.altKey) return;
      const isSpace = event.key === " " || event.code === "Space";
      if (isShortcutBlockedTarget(event.target, isSpace ? " " : event.key)) {
        return;
      }

      if (isSpace) {
        event.preventDefault();
        setRevealedCardKey((previous) =>
          previous === activeCardIdKey ? null : activeCardIdKey,
        );
        return;
      }

      const rating = RATING_SHORTCUTS[event.key];
      if (!rating) return;
      if (!isRevealed || ratingBusy || ratingInFlightRef.current) return;
      event.preventDefault();
      void handleRateCard(activeCard, rating, 0, "focus");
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

  useEffect(() => {
    if (!ratingBusy && !loading) return;
    function handleCancelKey(event: KeyboardEvent) {
      if (event.key !== "Escape" || event.isComposing) return;
      event.preventDefault();
      if (ratingBusy) {
        cancelRating();
      } else {
        cancelQueueRefresh();
      }
    }

    window.addEventListener("keydown", handleCancelKey);
    return () => window.removeEventListener("keydown", handleCancelKey);
  }, [ratingBusy, loading, cancelRating, cancelQueueRefresh]);

  const resolveCourseTitle = useCallback(
    (card: DailyReviewCard): string =>
      card.course_title ||
      courseById.get(card.course_id)?.title ||
      card.course_id,
    [courseById],
  );

  const exportableCards = useMemo<ExportableFlashcard[]>(
    () =>
      activeEntries.map(({ card, bucket }) => ({
        card_id: card.card_id,
        course_id: card.course_id,
        course_title: resolveCourseTitle(card),
        lesson_id: card.lesson_id,
        lesson_title: card.lesson_title,
        front: card.front,
        back: card.back,
        learning_objective_ids: card.learning_objective_ids,
        bucket: bucket === "Due now" ? "due" : "new",
        schedule: card.schedule,
      })),
    [activeEntries, resolveCourseTitle],
  );

  const exportScopeLabel = selectedCourseId
    ? `Daily review — ${courseById.get(selectedCourseId)?.title || selectedCourseId}`
    : selectedTrack
      ? `Daily review — ${selectedTrack.title}`
      : "Daily review (all enrolled courses)";

  const exportFilenameBase = selectedCourseId
    ? `daily-review-${selectedCourseId}`
    : selectedTrack
      ? `daily-review-${selectedTrack.id}`
      : "daily-review";

  const exportScopeNote =
    activeEntries.length > 0
      ? isCappedBatch
        ? `Export includes the ${activeEntries.length} active ${activeEntries.length === 1 ? "card" : "cards"} loaded in this batch (${totalActive} total active remaining). Scheduled-later cards can be exported from each course’s Review queue.`
        : `Export includes the ${activeEntries.length} active ${activeEntries.length === 1 ? "card" : "cards"} shown here (due and not yet reviewed). Scheduled-later cards can be exported from each course’s Review queue.`
      : totalActive > 0
        ? `Current batch is finished (${totalActive} more active ${totalActive === 1 ? "card remains" : "cards remain"}). Load the next batch to export remaining active cards.${summaryCounts.upcoming > 0 ? " Scheduled-later cards can be exported from each course’s Review queue." : ""}`
        : summaryCounts.upcoming > 0
          ? `Export is unavailable here because all active cards are caught up. Export ${summaryCounts.upcoming === 1 ? "1 scheduled-later card" : `${summaryCounts.upcoming} scheduled-later cards`} from each course’s Review queue.`
          : "";

  function handleExport(format: "tsv" | "json") {
    if (exportableCards.length === 0) return;
    setFocusRatingError("");
    setListRatingError(null);
    const metadata = {
      scope_label: isCappedBatch
        ? `${exportScopeLabel} — active batch (${exportableCards.length} of ${totalActive} active)`
        : exportScopeLabel,
      limitations: buildFlashcardExportLimitations(queue?.limitations),
    };
    const ok =
      format === "tsv"
        ? downloadFlashcardsTsv(exportFilenameBase, exportableCards, metadata)
        : downloadFlashcardsJson(exportFilenameBase, exportableCards, metadata);
    if (ok) {
      const count = exportableCards.length;
      const formatLabel = format === "tsv" ? "Anki TSV" : "JSON";
      setStatusState("saved");
      announceStatus(
        `Exported ${count} ${count === 1 ? "card" : "cards"} as ${formatLabel}.`,
      );
    } else {
      setStatusState("failed");
      announceStatus("Export failed.");
    }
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
                    ref={trackFilterRef}
                    value={selectedTrackId}
                    onChange={(event) => {
                      const nextTrackId = event.currentTarget.value;
                      pendingBatchFocusRef.current = false;
                      setSelectedTrackId(nextTrackId);
                      if (nextTrackId && selectedCourseId) {
                        const nextTrack = degreeTracks.find(
                          (track) => track.id === nextTrackId,
                        );
                        const nextTrackSet = nextTrack
                          ? new Set(getTrackCourseIds(nextTrack))
                          : null;
                        if (
                          nextTrackSet &&
                          !nextTrackSet.has(selectedCourseId)
                        ) {
                          setSelectedCourseId("");
                        }
                      }
                      setStatusMessage("");
                      setStatusState("idle");
                      setFocusRatingError("");
                      setListRatingError(null);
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
                  ref={courseFilterRef}
                  value={selectedCourseId}
                  onChange={(event) => {
                    pendingBatchFocusRef.current = false;
                    setSelectedCourseId(event.currentTarget.value);
                    setStatusMessage("");
                    setStatusState("idle");
                    setFocusRatingError("");
                    setListRatingError(null);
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
                      pendingBatchFocusRef.current = false;
                      setSelectedTrackId("");
                      setSelectedCourseId("");
                      setStatusMessage("");
                      setStatusState("idle");
                      setFocusRatingError("");
                      setListRatingError(null);
                      (
                        trackFilterRef.current ?? courseFilterRef.current
                      )?.focus();
                    }}
                  >
                    Clear filters
                  </button>
                </div>
              )}
            </div>
          </section>

          {loading ? (
            <div className="review-hub-loading">
              <p role="status">Loading your daily review queue…</p>
              <button
                type="button"
                className="review-cancel-button"
                onClick={cancelQueueRefresh}
              >
                Cancel loading
              </button>
            </div>
          ) : null}

          {refreshCancelled && !loading ? (
            <div className="notice review-hub-cancelled">
              <p role="status">
                Queue refresh cancelled. Your review queue was not changed.
              </p>
              <button
                type="button"
                onClick={() => {
                  setRefreshCancelled(false);
                  setRefreshKey((value) => value + 1);
                }}
              >
                Reload queue
              </button>
            </div>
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
                      {isCappedBatch
                        ? `Current batch: ${reviewedCount} of ${sessionTotal} loaded ${sessionTotal === 1 ? "card" : "cards"} reviewed (${totalActive} active remaining)`
                        : `Session progress: ${reviewedCount} of ${sessionTotal} active ${sessionTotal === 1 ? "card" : "cards"} reviewed`}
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

              <section className="card" aria-labelledby="daily-review-heading">
                <h2 id="daily-review-heading">Active review queue</h2>
                <p className="notice">{queue.limitations}</p>
                {queue.policy && (
                  <details>
                    <summary>How the schedule works</summary>
                    <p>{queue.policy}</p>
                  </details>
                )}

                <div className="review-focus-toolbar">
                  {activeEntries.length > 0 && (
                    <>
                      <button
                        type="button"
                        aria-pressed={focusMode}
                        onClick={() => {
                          setFocusMode((previous) => !previous);
                          setRevealedCardKey(null);
                          setStatusMessage("");
                          setStatusState("idle");
                          setFocusRatingError("");
                          setListRatingError(null);
                        }}
                      >
                        Focus mode
                      </button>
                      <span className="muted">
                        {focusMode
                          ? "Showing one active card at a time with keyboard shortcuts."
                          : "Showing the full list of active cards across courses."}
                      </span>
                    </>
                  )}
                  <button
                    type="button"
                    disabled={exportableCards.length === 0}
                    aria-describedby={
                      exportScopeNote ? exportScopeNoteId : undefined
                    }
                    onClick={() => handleExport("tsv")}
                  >
                    Export cards (.tsv)
                  </button>
                  <button
                    type="button"
                    disabled={exportableCards.length === 0}
                    aria-describedby={
                      exportScopeNote ? exportScopeNoteId : undefined
                    }
                    onClick={() => handleExport("json")}
                  >
                    Export queue (.json)
                  </button>
                  {ratingBusy && (
                    <button
                      type="button"
                      className="review-cancel-button"
                      onClick={cancelRating}
                    >
                      Cancel rating
                    </button>
                  )}
                </div>
                {exportScopeNote && (
                  <p id={exportScopeNoteId} className="muted">
                    {exportScopeNote}
                  </p>
                )}
                <p
                  className="copy-status review-hub-status"
                  aria-live="polite"
                  aria-atomic="true"
                  data-state={statusState}
                >
                  {statusMessage}
                </p>
                {topLevelRatingError && (
                  <p role="alert" className="error">
                    {topLevelRatingError}
                  </p>
                )}

                {activeEntries.length === 0 ? (
                  enrollments.length === 0 ? (
                    <p className="empty">
                      No enrollments yet.{" "}
                      <a href="#/courses">Explore the course catalog</a> to
                      enroll in a course and schedule retrieval cards.
                    </p>
                  ) : totalActive > 0 ? (
                    <div className="notice">
                      <h3 ref={completionHeadingRef} tabIndex={-1}>
                        Batch complete. {totalActive} more{" "}
                        {totalActive === 1 ? "card remains" : "cards remain"} in
                        your queue.
                      </h3>
                      <button
                        type="button"
                        className="primary"
                        onClick={() => {
                          pendingBatchFocusRef.current = true;
                          setRefreshKey((value) => value + 1);
                        }}
                      >
                        Load next batch
                      </button>
                    </div>
                  ) : summaryCounts.upcoming > 0 || reviewedCount > 0 ? (
                    <div className="notice">
                      <h3 ref={completionHeadingRef} tabIndex={-1}>
                        All active cards in this view are caught up.
                      </h3>
                      {summaryCounts.upcoming > 0 && (
                        <p>
                          {summaryCounts.upcoming}{" "}
                          {summaryCounts.upcoming === 1
                            ? "card is"
                            : "cards are"}{" "}
                          scheduled for later.
                        </p>
                      )}
                    </div>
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
                    <h3 id={focusHeadingId} ref={focusHeadingRef} tabIndex={-1}>
                      {activeEntry.card.front}
                    </h3>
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
                        <CardRatingControls
                          key={activeCardIdKey ?? activeEntry.card.card_id}
                          cardId={activeEntry.card.card_id}
                          schedule={activeEntry.card.schedule}
                          enabled={!ratingBusy}
                          showShortcuts
                          suppressFeedback
                          onRate={(rating) =>
                            handleRateCard(activeEntry.card, rating, 0, "focus")
                          }
                        />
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
                    {activeEntries.map(({ card, bucket }, index) => {
                      const key = cardKey(card);
                      return (
                        <li className="review-card" key={key}>
                          <span className="eyebrow">
                            {resolveCourseTitle(card)} · {bucket}
                          </span>
                          <h3
                            tabIndex={-1}
                            ref={(el) => {
                              if (el) {
                                listHeadingRefs.current.set(key, el);
                              } else {
                                listHeadingRefs.current.delete(key);
                              }
                            }}
                          >
                            {card.front}
                          </h3>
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
                            {card.content_changed_since_last_review &&
                              " · card text changed since your last review, so its schedule restarted"}
                          </p>
                          <details
                            aria-label={`Answer for card ${card.card_id}`}
                          >
                            <summary>Reveal answer</summary>
                            <MarkdownReader>{card.back}</MarkdownReader>
                            <CardRatingControls
                              cardId={card.card_id}
                              schedule={card.schedule}
                              enabled={!ratingBusy}
                              suppressFeedback
                              onRate={(rating) =>
                                handleRateCard(card, rating, index, "list")
                              }
                            />
                            {listRatingError?.cardKey === key && (
                              <p role="alert" className="error">
                                {listRatingError.message}
                              </p>
                            )}
                          </details>
                        </li>
                      );
                    })}
                  </ol>
                )}
              </section>
            </>
          ) : null}
        </>
      )}
    </>
  );
}
