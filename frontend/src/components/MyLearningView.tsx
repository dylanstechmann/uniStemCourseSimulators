import { useEffect, useId, useMemo, useRef } from "react";
import {
  getTrackCourseIds,
  isAuthoredCurriculumNode,
  isPrerequisitesEnrolled,
} from "../curriculumGraph";
import type {
  CourseSummary,
  CurriculumMap,
  DegreeTrack,
  Enrollment,
  LearningCourseSummary,
} from "../types";
import {
  buildStudyPortfolioMarkdown,
  downloadStudyPortfolioMarkdown,
} from "../portfolioExport";
import { MaturityBadge } from "./MaturityBadge";
import {
  DownloadTrackPlanButton,
  TrackPinButton,
  useTransientStatus,
} from "./TrackActions";

const EMPTY_PINNED_TRACK_IDS: readonly string[] = [];

export function MyLearningView({
  courses,
  enrollments,
  learningSummary = {},
  summaryUnavailable = false,
  bookmarks,
  hasSession,
  needsVersionReview,
  curriculum,
  pinnedTrackIds = EMPTY_PINNED_TRACK_IDS,
  onTogglePinTrack,
}: {
  courses: CourseSummary[];
  enrollments: Enrollment[];
  learningSummary?: Record<string, LearningCourseSummary>;
  summaryUnavailable?: boolean;
  bookmarks: string[];
  hasSession: boolean;
  needsVersionReview: boolean;
  curriculum?: CurriculumMap | null;
  pinnedTrackIds?: readonly string[];
  onTogglePinTrack?: (trackId: string) => void;
}) {
  const idPrefix = useId();
  const { status: trackStatus, report: reportTrackStatus } =
    useTransientStatus<string>();
  const { status: portfolioStatus, report: reportPortfolioStatus } =
    useTransientStatus<"portfolio">();
  const cardRefs = useRef<Map<string, HTMLElement>>(new Map());
  const tracksHeadingRef = useRef<HTMLHeadingElement>(null);
  const emptyExploreLinkRef = useRef<HTMLAnchorElement>(null);
  const pendingUnpinFocusRef = useRef<{
    trackId: string;
    index: number;
  } | null>(null);

  const courseById = useMemo(
    () => new Map(courses.map((course) => [course.id, course])),
    [courses],
  );
  const nodesById = useMemo(
    () => new Map((curriculum?.nodes ?? []).map((node) => [node.id, node])),
    [curriculum?.nodes],
  );
  const degreeTracks = useMemo(
    () => curriculum?.degree_tracks ?? [],
    [curriculum?.degree_tracks],
  );
  const pinnedTrackIdSet = useMemo(
    () => new Set(pinnedTrackIds),
    [pinnedTrackIds],
  );
  const pinnedTracksCount = useMemo(
    () => degreeTracks.filter((track) => pinnedTrackIdSet.has(track.id)).length,
    [degreeTracks, pinnedTrackIdSet],
  );
  const enrolledEntries = useMemo(
    () =>
      enrollments
        .map((enrollment) => {
          const course = courseById.get(enrollment.course_id);
          if (!course) return null;
          return {
            course,
            enrollment,
            updateAvailable: enrollment.content_version !== course.version,
          };
        })
        .filter((entry): entry is NonNullable<typeof entry> => entry !== null),
    [enrollments, courseById],
  );
  const enrolledIds = useMemo(
    () => new Set(enrollments.map((enrollment) => enrollment.course_id)),
    [enrollments],
  );
  const bookmarkedForLater = useMemo(
    () =>
      courses.filter(
        (course) =>
          bookmarks.includes(course.id) && !enrolledIds.has(course.id),
      ),
    [courses, bookmarks, enrolledIds],
  );
  const outdatedCount = enrolledEntries.filter(
    (entry) => entry.updateAvailable,
  ).length;
  const showVersionAlert = needsVersionReview || outdatedCount > 0;
  const { totalDue, totalNew } = useMemo(() => {
    let due = 0;
    let fresh = 0;
    for (const { course } of enrolledEntries) {
      const summary = learningSummary[course.id];
      if (!summary) continue;
      due += summary.due_cards;
      fresh += summary.new_cards;
    }
    return { totalDue: due, totalNew: fresh };
  }, [enrolledEntries, learningSummary]);
  const activeTrackProgress = useMemo(() => {
    return degreeTracks
      .map((track) => {
        const allIds = getTrackCourseIds(track);
        const isPinned = pinnedTrackIdSet.has(track.id);
        const totalCount = allIds.length;
        const enrolledCount = allIds.filter((id) => enrolledIds.has(id)).length;
        const foundationEnrolled = track.foundation_course_ids.filter((id) =>
          enrolledIds.has(id),
        ).length;
        const coreEnrolled = track.core_course_ids.filter((id) =>
          enrolledIds.has(id),
        ).length;
        const advancedEnrolled = track.advanced_or_queued_course_ids.filter(
          (id) => enrolledIds.has(id),
        ).length;
        const completionRatio = totalCount > 0 ? enrolledCount / totalCount : 0;
        const completionPct = Math.round(completionRatio * 100);

        const unenrolledAuthored = allIds
          .filter((id) => !enrolledIds.has(id))
          .map((id) => {
            const node = nodesById.get(id);
            const courseSummary = courseById.get(id);
            if (!isAuthoredCurriculumNode(node, courseSummary)) return null;
            const ready = isPrerequisitesEnrolled(node, enrolledIds);
            return {
              id,
              packageId: node?.package_id ?? courseSummary?.id ?? id,
              title: courseSummary?.title ?? node?.title ?? id,
              ready,
            };
          })
          .filter((item): item is NonNullable<typeof item> => item !== null);

        const nextReadyCourses = unenrolledAuthored
          .filter((item) => item.ready)
          .slice(0, 3);

        return {
          track,
          isPinned,
          totalCount,
          enrolledCount,
          foundationEnrolled,
          foundationTotal: track.foundation_course_ids.length,
          coreEnrolled,
          coreTotal: track.core_course_ids.length,
          advancedEnrolled,
          advancedTotal: track.advanced_or_queued_course_ids.length,
          completionRatio,
          completionPct,
          hasUnenrolledAuthored: unenrolledAuthored.length > 0,
          nextReadyCourses,
        };
      })
      .filter((entry) => entry.enrolledCount >= 1 || entry.isPinned)
      .sort(
        (a, b) =>
          Number(b.isPinned) - Number(a.isPinned) ||
          b.completionRatio - a.completionRatio ||
          b.enrolledCount - a.enrolledCount ||
          a.track.title.localeCompare(b.track.title),
      );
  }, [degreeTracks, enrolledIds, nodesById, courseById, pinnedTrackIdSet]);

  useEffect(() => {
    const pending = pendingUnpinFocusRef.current;
    if (!pending) return;
    if (pinnedTrackIdSet.has(pending.trackId)) return;
    pendingUnpinFocusRef.current = null;
    if (
      activeTrackProgress.some((entry) => entry.track.id === pending.trackId)
    ) {
      return;
    }
    if (activeTrackProgress.length > 0) {
      const nextEntry =
        activeTrackProgress[
          Math.min(pending.index, activeTrackProgress.length - 1)
        ];
      const nextCard = cardRefs.current.get(nextEntry.track.id);
      const focusTarget =
        nextCard?.querySelector<HTMLElement>(".track-pin-button") ??
        nextCard?.querySelector<HTMLElement>("h3 a") ??
        tracksHeadingRef.current;
      focusTarget?.focus();
      return;
    }
    (emptyExploreLinkRef.current ?? tracksHeadingRef.current)?.focus();
  }, [activeTrackProgress, pinnedTrackIdSet]);

  function handleDownloadPortfolio() {
    const markdown = buildStudyPortfolioMarkdown({
      courses,
      enrollments,
      learningSummary,
      summaryUnavailable,
      bookmarks,
      pinnedTrackIds,
      degreeTracks,
    });
    const ok = downloadStudyPortfolioMarkdown(markdown);
    reportPortfolioStatus(
      ok ? "downloaded" : "failed",
      ok ? "Downloaded study portfolio as Markdown." : "Download failed",
      "portfolio",
    );
  }

  function handlePinToggle(
    track: DegreeTrack,
    isPinned: boolean,
    index: number,
  ) {
    reportTrackStatus(
      isPinned ? "unpinned" : "pinned",
      isPinned
        ? `Unpinned target track: ${track.title}`
        : `Pinned target track: ${track.title}`,
      track.id,
    );
    if (isPinned) {
      pendingUnpinFocusRef.current = { trackId: track.id, index };
    } else {
      pendingUnpinFocusRef.current = null;
    }
    onTogglePinTrack?.(track.id);
  }

  return (
    <>
      <span className="eyebrow">Your enrolled packages</span>
      <h1>My learning</h1>
      <div className="portfolio-toolbar">
        <button
          type="button"
          className="copy-button"
          onClick={handleDownloadPortfolio}
          data-downloaded={
            portfolioStatus.state === "downloaded" ? "" : undefined
          }
          data-failed={portfolioStatus.state === "failed" ? "" : undefined}
        >
          Download portfolio (.md)
        </button>
        <span
          className="copy-status portfolio-status"
          aria-live="polite"
          aria-atomic="true"
          data-state={portfolioStatus.state}
        >
          {portfolioStatus.message}
        </span>
      </div>
      {!hasSession && (
        <p className="notice">
          <a href="#/account">Start a guest session or sign in</a> to save
          enrollment, bookmarks, and practice evidence.
        </p>
      )}
      <dl className="learning-summary" aria-label="Learning summary">
        <div className="learning-stat">
          <dt>Enrolled courses</dt>
          <dd>{enrolledEntries.length}</dd>
        </div>
        <div className="learning-stat">
          <dt>Bookmarked courses</dt>
          <dd>{bookmarks.length}</dd>
        </div>
        {pinnedTracksCount > 0 && (
          <div className="learning-stat">
            <dt>Pinned tracks</dt>
            <dd>{pinnedTracksCount}</dd>
          </div>
        )}
      </dl>
      {showVersionAlert && (
        <aside
          className="notice learning-version-alert"
          role="status"
          aria-label="Course content updates"
        >
          <strong>Version update review needed.</strong>{" "}
          {outdatedCount > 0
            ? `${outdatedCount} enrolled ${outdatedCount === 1 ? "course has" : "courses have"} a newer content version available.`
            : "One or more enrolled courses have a newer content version available."}{" "}
          Open each updated course to review changes and update your enrollment.
        </aside>
      )}
      {degreeTracks.length > 0 && (
        <section
          className="learning-section"
          aria-labelledby="learning-tracks-heading"
        >
          <h2 id="learning-tracks-heading" ref={tracksHeadingRef} tabIndex={-1}>
            Degree track progress
          </h2>
          <p className="muted learning-track-storage-note">
            Pinned target tracks are stored only in this browser and are
            excluded from server-side learner exports.
          </p>
          <div
            className="copy-status learning-track-status"
            role="status"
            aria-atomic="true"
            data-state={trackStatus.state}
          >
            {trackStatus.message}
          </div>
          {activeTrackProgress.length > 0 ? (
            <div className="learning-track-grid">
              {activeTrackProgress.map((entry, index) => {
                const {
                  track,
                  isPinned,
                  totalCount,
                  enrolledCount,
                  foundationEnrolled,
                  foundationTotal,
                  coreEnrolled,
                  coreTotal,
                  advancedEnrolled,
                  advancedTotal,
                  completionPct,
                  hasUnenrolledAuthored,
                  nextReadyCourses,
                } = entry;
                const trackHref = `#/courses?track=${encodeURIComponent(track.id)}`;
                const toolsHref = `#/tools?track=${encodeURIComponent(track.id)}`;
                const benchHref = `#/bench?track=${encodeURIComponent(track.id)}`;
                const progressLabelId = `${idPrefix}-learning-track-progress-${track.id}`;
                const emptyNextNote =
                  enrolledCount >= totalCount
                    ? "All courses in this track are currently enrolled."
                    : !hasUnenrolledAuthored
                      ? "All currently authored courses in this track are enrolled; remaining topics are queued."
                      : "Enroll in earlier prerequisite courses to unlock the next authored courses in this track.";
                const isDownloadActive = trackStatus.meta === track.id;

                return (
                  <article
                    className="card learning-track-card"
                    key={track.id}
                    ref={(el) => {
                      if (el) {
                        cardRefs.current.set(track.id, el);
                      } else {
                        cardRefs.current.delete(track.id);
                      }
                    }}
                  >
                    <div className="learning-track-header">
                      <span className="eyebrow">
                        Self-study degree track · No credit
                      </span>
                      {isPinned && (
                        <span className="tag tag-pinned">Pinned target</span>
                      )}
                    </div>
                    <h3>
                      <a href={trackHref}>{track.title}</a>
                    </h3>
                    <div className="track-progress">
                      <div className="track-progress-header">
                        <span
                          id={progressLabelId}
                          className="track-progress-label"
                        >
                          {enrolledCount} of {totalCount} courses enrolled ·
                          Foundation {foundationEnrolled}/{foundationTotal} ·
                          Core {coreEnrolled}/{coreTotal} · Advanced{" "}
                          {advancedEnrolled}/{advancedTotal}
                        </span>
                        <span className="track-progress-pct" aria-hidden="true">
                          {completionPct}%
                        </span>
                      </div>
                      <progress
                        className="track-progress-bar"
                        value={enrolledCount}
                        max={Math.max(1, totalCount)}
                        aria-labelledby={progressLabelId}
                      />
                    </div>
                    <div className="learning-next-courses">
                      <h4>Next prerequisite-ready courses</h4>
                      {nextReadyCourses.length > 0 ? (
                        <ul className="learning-next-course-list">
                          {nextReadyCourses.map((nextCourse) => (
                            <li key={nextCourse.id}>
                              <a
                                className="learning-next-course-link"
                                href={`#/course/${encodeURIComponent(nextCourse.packageId)}`}
                              >
                                {nextCourse.title}
                              </a>
                            </li>
                          ))}
                        </ul>
                      ) : (
                        <p className="muted learning-next-empty">
                          {emptyNextNote}
                        </p>
                      )}
                    </div>
                    <div className="card-bottom learning-card-actions">
                      <a href={trackHref}>
                        Open track
                        <span className="sr-only">: {track.title}</span>
                      </a>
                      <a href={toolsHref}>
                        Track study tools{" "}
                        <span className="sr-only">for {track.title}</span>
                      </a>
                      <a href={benchHref}>
                        Track bench labs{" "}
                        <span className="sr-only">for {track.title}</span>
                      </a>
                      {onTogglePinTrack && (
                        <TrackPinButton
                          trackId={track.id}
                          trackTitle={track.title}
                          isPinned={isPinned}
                          onTogglePinTrack={() =>
                            handlePinToggle(track, isPinned, index)
                          }
                        />
                      )}
                      <DownloadTrackPlanButton
                        track={track}
                        nodesById={nodesById}
                        enrolledCourseIds={enrolledIds}
                        activeState={
                          isDownloadActive ? trackStatus.state : "idle"
                        }
                        onFeedback={(state) =>
                          reportTrackStatus(
                            state,
                            state === "downloaded"
                              ? `Downloaded study plan for ${track.title}`
                              : `Download failed for ${track.title}`,
                            track.id,
                          )
                        }
                      />
                    </div>
                  </article>
                );
              })}
            </div>
          ) : (
            <p className="empty">
              No active or pinned degree tracks yet.{" "}
              <a ref={emptyExploreLinkRef} href="#/courses">
                Explore self-study degree tracks
              </a>{" "}
              to pin a target track or enroll in its foundation courses.
            </p>
          )}
        </section>
      )}
      <section
        className="learning-section"
        aria-labelledby="enrolled-courses-heading"
      >
        <h2 id="enrolled-courses-heading">Enrolled courses</h2>
        {(totalDue > 0 || totalNew > 0) && (
          <div className="learning-review-cta">
            <a className="learning-review-cta-link" href="#/review">
              {totalDue > 0
                ? `Start daily review (${totalDue} due)`
                : "Open daily review"}
            </a>
            <span className="muted">
              {totalDue > 0 && totalNew > 0
                ? `${totalDue} due now · ${totalNew} not yet reviewed across enrolled courses.`
                : totalDue > 0
                  ? `${totalDue} ${totalDue === 1 ? "card" : "cards"} due across enrolled courses.`
                  : `${totalNew} new ${totalNew === 1 ? "card" : "cards"} ready across enrolled courses.`}
            </span>
          </div>
        )}
        {summaryUnavailable && enrolledEntries.length > 0 && (
          <p className="muted" role="status">
            Per-course reading and review counts are temporarily unavailable.
          </p>
        )}
        {enrolledEntries.length > 0 ? (
          <div className="course-grid">
            {enrolledEntries.map(({ course, enrollment, updateAvailable }) => {
              const courseHref = `#/course/${encodeURIComponent(course.id)}`;
              const courseSummary = learningSummary[course.id];
              const lessonPct =
                courseSummary && courseSummary.total_lessons > 0
                  ? Math.round(
                      (courseSummary.completed_lessons /
                        courseSummary.total_lessons) *
                        100,
                    )
                  : 0;
              return (
                <article
                  className="card course-card learning-course-card"
                  key={course.id}
                >
                  <div className="card-top">
                    <span className="eyebrow">
                      {course.domain} · {course.level}
                    </span>
                    <MaturityBadge maturity={course.maturity} />
                  </div>
                  <h3>
                    <a href={courseHref}>{course.title}</a>
                  </h3>
                  <p>{course.description}</p>
                  {courseSummary && (
                    <div className="learning-course-progress">
                      <div className="track-progress-header">
                        <span className="track-progress-label">
                          {courseSummary.completed_lessons} /{" "}
                          {courseSummary.total_lessons} lessons marked read
                        </span>
                        {courseSummary.total_lessons > 0 && (
                          <span
                            className="track-progress-pct"
                            aria-hidden="true"
                          >
                            {lessonPct}%
                          </span>
                        )}
                      </div>
                      <progress
                        className="track-progress-bar"
                        value={courseSummary.completed_lessons}
                        max={Math.max(courseSummary.total_lessons, 1)}
                        aria-label={`${course.title}: ${courseSummary.completed_lessons} / ${courseSummary.total_lessons} lessons marked read`}
                      />
                      {courseSummary.total_questions > 0 && (
                        <p className="muted learning-practice-progress">
                          {courseSummary.attempted_questions} /{" "}
                          {courseSummary.total_questions} practice items
                          attempted
                        </p>
                      )}
                      {(courseSummary.total_objectives ?? 0) > 0 && (
                        <p className="muted learning-objectives-meta">
                          {courseSummary.provisional_mastered_objectives ?? 0} /{" "}
                          {courseSummary.total_objectives} objective practice
                          indicators met (provisional)
                        </p>
                      )}
                      {courseSummary.next_lesson_id &&
                        courseSummary.next_lesson_title && (
                          <div className="learning-continue-row">
                            <a
                              className="learning-continue-link"
                              href={`${courseHref}/lesson/${encodeURIComponent(courseSummary.next_lesson_id)}`}
                            >
                              Continue reading:{" "}
                              {courseSummary.next_lesson_title}
                            </a>
                          </div>
                        )}
                      {courseSummary.total_cards > 0 &&
                        (() => {
                          const dueCards = courseSummary.due_cards;
                          const newCards = courseSummary.new_cards;
                          const badgeClass =
                            dueCards > 0
                              ? "is-due"
                              : newCards > 0
                                ? "is-new"
                                : "is-caught-up";
                          const badgeText =
                            dueCards > 0 && newCards > 0
                              ? `${dueCards} ${dueCards === 1 ? "card" : "cards"} due · ${newCards} new`
                              : dueCards > 0
                                ? `${dueCards} ${dueCards === 1 ? "card" : "cards"} due`
                                : newCards > 0
                                  ? `${newCards} new ${newCards === 1 ? "card" : "cards"}`
                                  : "All scheduled cards caught up";
                          return (
                            <div className="learning-due-row">
                              <span
                                className={`learning-due-badge ${badgeClass}`}
                              >
                                {badgeText}
                              </span>
                            </div>
                          );
                        })()}
                    </div>
                  )}
                  <div className="course-meta">
                    <span>{course.lesson_count} available lessons</span>
                    <span className="tag">v{enrollment.content_version}</span>
                    {updateAvailable && (
                      <span className="tag tag-update">
                        Update available (v{course.version})
                      </span>
                    )}
                    {bookmarks.includes(course.id) && (
                      <span className="tag">Bookmarked</span>
                    )}
                  </div>
                  <div className="card-bottom learning-card-actions">
                    <a href={courseHref}>Open course</a>
                    <a href={`${courseHref}/gradebook`}>Practice gradebook</a>
                    <a href={`${courseHref}/review`}>Review queue</a>
                    <a href={`${courseHref}/cases`}>Case studio</a>
                  </div>
                </article>
              );
            })}
          </div>
        ) : (
          <p className="empty">
            No enrollments yet.{" "}
            <a href="#/courses">Explore the course catalog.</a>
          </p>
        )}
      </section>
      {bookmarkedForLater.length > 0 ? (
        <section
          className="learning-section"
          aria-labelledby="bookmarked-courses-heading"
        >
          <h2 id="bookmarked-courses-heading">Bookmarked for later</h2>
          <div className="course-grid">
            {bookmarkedForLater.map((course) => {
              const courseHref = `#/course/${encodeURIComponent(course.id)}`;
              return (
                <article
                  className="card course-card learning-course-card"
                  key={course.id}
                >
                  <div className="card-top">
                    <span className="eyebrow">
                      {course.domain} · {course.level}
                    </span>
                    <MaturityBadge maturity={course.maturity} />
                  </div>
                  <h3>
                    <a href={courseHref}>{course.title}</a>
                  </h3>
                  <p>{course.description}</p>
                  <div className="course-meta">
                    <span>{course.lesson_count} available lessons</span>
                    <span className="muted">v{course.version}</span>
                  </div>
                  <div className="card-bottom learning-card-actions">
                    <a href={courseHref}>Open course to enroll</a>
                  </div>
                </article>
              );
            })}
          </div>
        </section>
      ) : hasSession ? (
        <p className="muted learning-bookmark-hint">
          Bookmark courses from the <a href="#/courses">course catalog</a> to
          keep a reading list here.
        </p>
      ) : null}
    </>
  );
}
