import { useId, useMemo } from "react";
import type { CourseSummary, CurriculumMap, Enrollment } from "../types";
import { MaturityBadge } from "./MaturityBadge";

export function MyLearningView({
  courses,
  enrollments,
  bookmarks,
  hasSession,
  needsVersionReview,
  curriculum,
}: {
  courses: CourseSummary[];
  enrollments: Enrollment[];
  bookmarks: string[];
  hasSession: boolean;
  needsVersionReview: boolean;
  curriculum?: CurriculumMap | null;
}) {
  const idPrefix = useId();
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
  const activeTrackProgress = useMemo(() => {
    return degreeTracks
      .map((track) => {
        const allIds = [
          ...new Set([
            ...track.foundation_course_ids,
            ...track.core_course_ids,
            ...track.advanced_or_queued_course_ids,
          ]),
        ];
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
            const isAuthored = node
              ? Boolean(node.package_id)
              : Boolean(
                  courseSummary && courseSummary.maturity !== "catalog-only",
                );
            if (!isAuthored) return null;
            const prereqIds = node?.prerequisites.course_ids ?? [];
            const ready = prereqIds.every((prereqId) =>
              enrolledIds.has(prereqId),
            );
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
      .filter((entry) => entry.enrolledCount >= 1)
      .sort(
        (a, b) =>
          b.completionRatio - a.completionRatio ||
          b.enrolledCount - a.enrolledCount ||
          a.track.title.localeCompare(b.track.title),
      );
  }, [degreeTracks, enrolledIds, nodesById, courseById]);

  return (
    <>
      <span className="eyebrow">Your enrolled packages</span>
      <h1>My learning</h1>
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
          <h2 id="learning-tracks-heading">Degree track progress</h2>
          {activeTrackProgress.length > 0 ? (
            <div className="learning-track-grid">
              {activeTrackProgress.map((entry) => {
                const {
                  track,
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

                return (
                  <article className="card learning-track-card" key={track.id}>
                    <span className="eyebrow">
                      Self-study degree track · No credit
                    </span>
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
                    </div>
                  </article>
                );
              })}
            </div>
          ) : (
            <p className="empty">
              No active degree tracks yet.{" "}
              <a href="#/courses">Explore self-study degree tracks</a> to pick a
              track and enroll in its foundation courses.
            </p>
          )}
        </section>
      )}
      <section
        className="learning-section"
        aria-labelledby="enrolled-courses-heading"
      >
        <h2 id="enrolled-courses-heading">Enrolled courses</h2>
        {enrolledEntries.length > 0 ? (
          <div className="course-grid">
            {enrolledEntries.map(({ course, enrollment, updateAvailable }) => {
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
