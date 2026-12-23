import { useMemo } from "react";
import type { CourseSummary, Enrollment } from "../types";
import { MaturityBadge } from "./MaturityBadge";

export function MyLearningView({
  courses,
  enrollments,
  bookmarks,
  hasSession,
  needsVersionReview,
}: {
  courses: CourseSummary[];
  enrollments: Enrollment[];
  bookmarks: string[];
  hasSession: boolean;
  needsVersionReview: boolean;
}) {
  const courseById = useMemo(
    () => new Map(courses.map((course) => [course.id, course])),
    [courses],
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
