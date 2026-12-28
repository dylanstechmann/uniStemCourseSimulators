import { useEffect, useId, useMemo, useRef, useState } from "react";
import { benchProtocolsForCourse } from "../benchCatalog";
import {
  getTrackCourseIds,
  isAuthoredCurriculumNode,
  isPrerequisitesEnrolled,
} from "../curriculumGraph";
import { studyToolsForCourse } from "../studyToolCatalog";
import type {
  CourseSummary,
  CurriculumMap,
  DegreeTrack,
  Enrollment,
  Source,
} from "../types";
import { DegreeTrackExplorer } from "./DegreeTrackExplorer";
import { MaturityBadge } from "./MaturityBadge";

const EMPTY_PINNED_TRACK_IDS: readonly string[] = [];

function prefersReducedMotion(): boolean {
  return (
    typeof window !== "undefined" &&
    typeof window.matchMedia === "function" &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches
  );
}

export function CourseCatalog({
  courses,
  enrollments,
  bookmarks,
  hasSession = false,
  curriculum,
  sources = [],
  compact = false,
  initialTrackId,
  pinnedTrackIds = EMPTY_PINNED_TRACK_IDS,
  onTogglePinTrack,
}: {
  courses: CourseSummary[];
  enrollments: Enrollment[];
  bookmarks: string[];
  hasSession?: boolean;
  curriculum?: CurriculumMap | null;
  sources?: Source[];
  compact?: boolean;
  initialTrackId?: string;
  pinnedTrackIds?: readonly string[];
  onTogglePinTrack?: (trackId: string) => void;
}) {
  const tracks = useMemo(
    () => curriculum?.degree_tracks ?? [],
    [curriculum?.degree_tracks],
  );
  const initialMatchedTrack = initialTrackId
    ? tracks.find((track) => track.id === initialTrackId)
    : undefined;
  const [search, setSearch] = useState("");
  const [domain, setDomain] = useState("all");
  const [level, setLevel] = useState("all");
  const [trackId, setTrackId] = useState(
    () => initialMatchedTrack?.id ?? "all",
  );
  const [onlyBenchPractice, setOnlyBenchPractice] = useState(false);
  const [onlyPrereqsMet, setOnlyPrereqsMet] = useState(false);
  const [onlyEnrolled, setOnlyEnrolled] = useState(false);
  const [onlyBookmarked, setOnlyBookmarked] = useState(false);
  const [sortBy, setSortBy] = useState<"curriculum" | "title" | "lessons">(
    "curriculum",
  );
  const [openPathways, setOpenPathways] = useState<Record<string, boolean>>({});
  const lastAppliedInitialTrackRef = useRef<string | undefined>(
    initialMatchedTrack?.id,
  );
  const catalogHeadingRef = useRef<HTMLHeadingElement>(null);
  const idPrefix = useId();

  useEffect(() => {
    if (!initialTrackId) {
      if (lastAppliedInitialTrackRef.current !== undefined) {
        lastAppliedInitialTrackRef.current = undefined;
        setTrackId("all");
      }
      return;
    }
    const matched = tracks.find((track) => track.id === initialTrackId);
    if (!matched) return;
    if (lastAppliedInitialTrackRef.current !== matched.id) {
      lastAppliedInitialTrackRef.current = matched.id;
      setTrackId(matched.id);
    }
  }, [initialTrackId, tracks]);

  const coursesById = useMemo(
    () => new Map(courses.map((course) => [course.id, course])),
    [courses],
  );
  const sourcesById = useMemo(
    () => new Map(sources.map((source) => [source.id, source])),
    [sources],
  );
  const enrolledCourseIds = useMemo(
    () => new Set(enrollments.map((item) => item.course_id)),
    [enrollments],
  );
  const bookmarkedCourseIds = useMemo(() => new Set(bookmarks), [bookmarks]);
  const effectiveOnlyEnrolled = onlyEnrolled && enrollments.length > 0;
  const effectiveOnlyBookmarked = onlyBookmarked && bookmarks.length > 0;
  const hasCurriculumNodes = (curriculum?.nodes?.length ?? 0) > 0;
  const effectiveOnlyPrereqsMet = onlyPrereqsMet && hasCurriculumNodes;
  const prereqsMetInputId = `${idPrefix}-prereqs-met`;
  const prereqsMetHintId = `${idPrefix}-prereqs-met-hint`;
  const prereqsMetHint =
    !hasSession || enrollments.length === 0
      ? "Shows entry courses with no required prerequisites."
      : "Shows courses whose required prerequisites are enrolled.";
  const courseExtras = useMemo(
    () =>
      new Map(
        courses.map((course) => {
          const tools = studyToolsForCourse(course.id);
          const benches = benchProtocolsForCourse(course.id);
          const searchHaystack = [
            course.title,
            course.description,
            course.domain,
            course.id,
            ...tools.map((tool) => tool.title),
            ...benches.map((protocol) => protocol.title),
          ]
            .join(" ")
            .toLowerCase();
          return [
            course.id,
            {
              toolCount: tools.length,
              benchCount: benches.length,
              searchHaystack,
            },
          ];
        }),
      ),
    [courses],
  );
  const domains = useMemo(
    () => [...new Set(courses.map((course) => course.domain))].sort(),
    [courses],
  );
  const levels = useMemo(
    () => [...new Set(courses.map((course) => course.level))].sort(),
    [courses],
  );
  const nodes = useMemo(
    () => new Map((curriculum?.nodes ?? []).map((node) => [node.id, node])),
    [curriculum?.nodes],
  );
  const selectedTrack: DegreeTrack | null = useMemo(
    () => tracks.find((track) => track.id === trackId) ?? null,
    [tracks, trackId],
  );
  const selectedTrackCourseIds = useMemo(() => {
    if (!selectedTrack) return null;
    return new Set(getTrackCourseIds(selectedTrack));
  }, [selectedTrack]);
  const selectedTrackAuthoredCount = useMemo(() => {
    if (!selectedTrackCourseIds) return 0;
    return courses.filter((course) => selectedTrackCourseIds.has(course.id))
      .length;
  }, [courses, selectedTrackCourseIds]);
  const selectedTrackQueuedCount = useMemo(() => {
    if (!selectedTrackCourseIds) return 0;
    return [...selectedTrackCourseIds].filter(
      (id) => !isAuthoredCurriculumNode(nodes.get(id), coursesById.get(id)),
    ).length;
  }, [selectedTrackCourseIds, nodes, coursesById]);
  const normalizedSearch = search.trim().toLowerCase();
  const filtered = useMemo(() => {
    const matches = courses.filter((course) => {
      const extras = courseExtras.get(course.id);
      const prereqsMet = isPrerequisitesEnrolled(
        nodes.get(course.id),
        enrolledCourseIds,
      );
      return (
        (domain === "all" || course.domain === domain) &&
        (level === "all" || course.level === level) &&
        (!selectedTrackCourseIds || selectedTrackCourseIds.has(course.id)) &&
        (!onlyBenchPractice || (extras?.benchCount ?? 0) > 0) &&
        (!effectiveOnlyPrereqsMet || prereqsMet) &&
        (!effectiveOnlyEnrolled || enrolledCourseIds.has(course.id)) &&
        (!effectiveOnlyBookmarked || bookmarkedCourseIds.has(course.id)) &&
        (!normalizedSearch ||
          (extras?.searchHaystack.includes(normalizedSearch) ?? false))
      );
    });
    if (sortBy === "title") {
      return [...matches].sort((a, b) => a.title.localeCompare(b.title));
    }
    if (sortBy === "lessons") {
      return [...matches].sort(
        (a, b) =>
          b.lesson_count - a.lesson_count || a.title.localeCompare(b.title),
      );
    }
    return matches;
  }, [
    courses,
    courseExtras,
    nodes,
    normalizedSearch,
    domain,
    level,
    selectedTrackCourseIds,
    onlyBenchPractice,
    effectiveOnlyPrereqsMet,
    effectiveOnlyEnrolled,
    effectiveOnlyBookmarked,
    enrolledCourseIds,
    bookmarkedCourseIds,
    sortBy,
  ]);
  function handleFilterToTrack(nextTrackId: string) {
    setTrackId(nextTrackId);
    const heading = catalogHeadingRef.current;
    if (heading) {
      if (typeof heading.scrollIntoView === "function") {
        heading.scrollIntoView({
          behavior: prefersReducedMotion() ? "auto" : "smooth",
          block: "start",
        });
      }
      heading.focus({ preventScroll: true });
    }
  }
  const activeCatalogFilterCount = [
    normalizedSearch !== "",
    domain !== "all",
    level !== "all",
    trackId !== "all",
    onlyBenchPractice,
    effectiveOnlyPrereqsMet,
    effectiveOnlyEnrolled,
    effectiveOnlyBookmarked,
  ].filter(Boolean).length;
  const hasActiveCatalogFilters = activeCatalogFilterCount > 0;
  function handleClearFilters() {
    setSearch("");
    setDomain("all");
    setLevel("all");
    setTrackId("all");
    setOnlyBenchPractice(false);
    setOnlyPrereqsMet(false);
    setOnlyEnrolled(false);
    setOnlyBookmarked(false);
    catalogHeadingRef.current?.focus();
  }
  return (
    <>
      {!compact && (
        <div className="hero">
          <span className="eyebrow">A course platform in development</span>
          <h1>
            Learn through models,
            <br />
            evidence, and practice.
          </h1>
          <p className="lead">
            Interactive, source-grounded courses across science, mathematics,
            engineering, computing, and biomedicine.
          </p>
        </div>
      )}
      <aside className="notice" aria-label="Content maturity">
        <strong>Honest course depth.</strong> Current packages contain short
        prototype material with uneven depth. They do not constitute semester
        courses. No course currently satisfies the project’s complete-course
        standard.
      </aside>
      {!compact && tracks.length > 0 && (
        <DegreeTrackExplorer
          tracks={tracks}
          nodes={nodes}
          coursesById={coursesById}
          sourcesById={sourcesById}
          enrolledCourseIds={enrolledCourseIds}
          selectedTrackId={trackId}
          initialTrackId={initialTrackId}
          pinnedTrackIds={pinnedTrackIds}
          onFilterToTrack={handleFilterToTrack}
          onTogglePinTrack={onTogglePinTrack}
        />
      )}
      {!compact && curriculum && (
        <section className="pathway-section" aria-labelledby="pathways-heading">
          <div className="section-heading pathway-heading">
            <div>
              <h2 id="pathways-heading">Curriculum pathways</h2>
              <p>
                {curriculum.pathways.length} study maps · prerequisite edges
                shown for planning
              </p>
            </div>
          </div>
          <p className="notice pathway-disclaimer">
            {curriculum.description} Pathway order and prerequisites are project
            planning guidance. They do not establish university equivalency,
            admission eligibility, transfer credit, or affiliation.
          </p>
          <div className="pathway-grid">
            {curriculum.pathways.map((pathway) => {
              const isPathwayOpen = Boolean(openPathways[pathway.id]);
              return (
                <details
                  className="card pathway-card"
                  key={pathway.id}
                  open={isPathwayOpen}
                  onToggle={(event) => {
                    const nextOpen = event.currentTarget.open;
                    setOpenPathways((previous) =>
                      previous[pathway.id] === nextOpen
                        ? previous
                        : { ...previous, [pathway.id]: nextOpen },
                    );
                  }}
                >
                  <summary>
                    <span className="pathway-title">{pathway.title}</span>
                    <span className="pathway-count">
                      {pathway.course_ids.length} topics ·{" "}
                      {
                        pathway.course_ids.filter(
                          (id) => nodes.get(id)?.maturity === "catalog-only",
                        ).length
                      }{" "}
                      catalog-only
                    </span>
                  </summary>
                  {isPathwayOpen && (
                    <>
                      <p>{pathway.description}</p>
                      <p className="muted">{pathway.sequence_note}</p>
                      <ol className="pathway-steps">
                        {pathway.course_ids.map((id, index) => {
                          const node = nodes.get(id);
                          if (!node) return null;
                          const prerequisites =
                            node.prerequisites.course_ids.map(
                              (ref) => nodes.get(ref)?.title ?? ref,
                            );
                          const recommended =
                            node.prerequisites.recommended_course_ids.map(
                              (ref) => nodes.get(ref)?.title ?? ref,
                            );
                          const concurrent =
                            node.prerequisites.concurrent_course_ids.map(
                              (ref) => nodes.get(ref)?.title ?? ref,
                            );
                          return (
                            <li
                              className="pathway-step"
                              key={`${pathway.id}-${id}`}
                            >
                              <span
                                className="pathway-number"
                                aria-hidden="true"
                              >
                                {index + 1}
                              </span>
                              <div className="pathway-step-content">
                                <div className="pathway-step-heading">
                                  <h3>{node.title}</h3>
                                  <MaturityBadge maturity={node.maturity} />
                                </div>
                                <p className="pathway-domain">
                                  {node.domain} · {node.level}
                                </p>
                                <p>{node.description}</p>
                                {(prerequisites.length > 0 ||
                                  recommended.length > 0 ||
                                  concurrent.length > 0 ||
                                  node.prerequisites.knowledge.length > 0) && (
                                  <p className="pathway-prereqs">
                                    <strong>Preparation:</strong>{" "}
                                    {[
                                      prerequisites.length
                                        ? `Prerequisites: ${prerequisites.join(", ")}`
                                        : "",
                                      recommended.length
                                        ? `Recommended: ${recommended.join(", ")}`
                                        : "",
                                      concurrent.length
                                        ? `Concurrent: ${concurrent.join(", ")}`
                                        : "",
                                      node.prerequisites.knowledge.length
                                        ? `Knowledge: ${node.prerequisites.knowledge.join(", ")}`
                                        : "",
                                    ]
                                      .filter(Boolean)
                                      .join(" · ")}
                                  </p>
                                )}
                                {node.package_id && (
                                  <a
                                    href={`#/course/${encodeURIComponent(node.package_id)}`}
                                  >
                                    Open available {node.maturity} package:{" "}
                                    {node.title}
                                  </a>
                                )}
                                {!node.package_id &&
                                  node.related_package_ids.length > 0 && (
                                    <div className="related-packages">
                                      <p>{node.relation_note}</p>
                                      {node.related_package_ids.map(
                                        (packageId) => {
                                          const related =
                                            coursesById.get(packageId);
                                          if (!related) return null;
                                          return (
                                            <a
                                              key={packageId}
                                              href={`#/course/${encodeURIComponent(packageId)}`}
                                            >
                                              Related {related.maturity}{" "}
                                              package: {related.title}
                                            </a>
                                          );
                                        },
                                      )}
                                    </div>
                                  )}
                                {!node.package_id &&
                                  node.related_package_ids.length === 0 && (
                                    <p className="catalog-only-note">
                                      Catalog entry only. Original lessons and
                                      assessments have not been authored.
                                    </p>
                                  )}
                              </div>
                            </li>
                          );
                        })}
                      </ol>
                      {pathway.source_ids.length > 0 && (
                        <div className="pathway-sources">
                          <strong>Curriculum references</strong>
                          <ul>
                            {pathway.source_ids.map((id) => {
                              const source = sourcesById.get(id);
                              return source ? (
                                <li key={id}>
                                  <a
                                    href={source.url}
                                    target="_blank"
                                    rel="noreferrer"
                                  >
                                    {source.institution}: {source.title}
                                    <span className="sr-only">
                                      {" "}
                                      (opens in a new tab)
                                    </span>
                                  </a>
                                </li>
                              ) : null;
                            })}
                          </ul>
                        </div>
                      )}
                    </>
                  )}
                </details>
              );
            })}
          </div>
        </section>
      )}
      <div className="section-heading">
        <div>
          <h2 ref={catalogHeadingRef} tabIndex={-1}>
            Course catalog
          </h2>
          <p>{courses.length} packages with explicit maturity labels</p>
        </div>
        <search className="filters" aria-label="Filter courses">
          <label>
            Search courses
            <input
              type="search"
              value={search}
              onChange={(event) => setSearch(event.target.value)}
              placeholder="e.g. cell biology, circuits, or HPLC"
            />
          </label>
          <label>
            Domain
            <select
              value={domain}
              onChange={(event) => setDomain(event.target.value)}
            >
              <option value="all">All domains</option>
              {domains.map((value) => (
                <option key={value}>{value}</option>
              ))}
            </select>
          </label>
          {levels.length > 1 && (
            <label>
              Level
              <select
                value={level}
                onChange={(event) => setLevel(event.target.value)}
              >
                <option value="all">All levels</option>
                {levels.map((value) => (
                  <option key={value}>{value}</option>
                ))}
              </select>
            </label>
          )}
          {tracks.length > 0 && (
            <label>
              Track
              <select
                value={trackId}
                onChange={(event) => setTrackId(event.target.value)}
              >
                <option value="all">All tracks</option>
                {tracks.map((track) => (
                  <option key={track.id} value={track.id}>
                    {track.title}
                  </option>
                ))}
              </select>
            </label>
          )}
          <label>
            Sort by
            <select
              value={sortBy}
              onChange={(event) =>
                setSortBy(
                  event.target.value as "curriculum" | "title" | "lessons",
                )
              }
            >
              <option value="curriculum">Curriculum order</option>
              <option value="title">Title (A–Z)</option>
              <option value="lessons">Most lessons</option>
            </select>
          </label>
          <label className="catalog-filter-toggle">
            <input
              type="checkbox"
              checked={onlyBenchPractice}
              onChange={(event) => setOnlyBenchPractice(event.target.checked)}
            />
            <span>Has bench practice</span>
          </label>
          {hasCurriculumNodes && (
            <div className="catalog-filter-with-hint">
              <label
                htmlFor={prereqsMetInputId}
                className="catalog-filter-toggle"
              >
                <input
                  id={prereqsMetInputId}
                  type="checkbox"
                  checked={onlyPrereqsMet}
                  aria-describedby={prereqsMetHintId}
                  onChange={(event) => setOnlyPrereqsMet(event.target.checked)}
                />
                <span>Prerequisites met</span>
              </label>
              <span id={prereqsMetHintId} className="muted catalog-filter-hint">
                {prereqsMetHint}
              </span>
            </div>
          )}
          {enrollments.length > 0 && (
            <button
              type="button"
              className="catalog-toggle-button"
              aria-pressed={effectiveOnlyEnrolled}
              onClick={() => setOnlyEnrolled((previous) => !previous)}
            >
              Enrolled only
            </button>
          )}
          {bookmarks.length > 0 && (
            <button
              type="button"
              className="catalog-toggle-button"
              aria-pressed={effectiveOnlyBookmarked}
              onClick={() => setOnlyBookmarked((previous) => !previous)}
            >
              Bookmarked only
            </button>
          )}
        </search>
      </div>
      <p className="sr-only" aria-live="polite">
        {filtered.length} courses shown
      </p>
      {hasActiveCatalogFilters && (
        <div className="catalog-active-filters">
          <span>
            Showing <strong>{filtered.length}</strong> of{" "}
            <strong>{courses.length}</strong>{" "}
            {courses.length === 1 ? "course" : "courses"} (
            {activeCatalogFilterCount}{" "}
            {activeCatalogFilterCount === 1 ? "filter" : "filters"} active)
          </span>
          <button
            type="button"
            className="catalog-clear-filters"
            onClick={handleClearFilters}
          >
            Clear filters
          </button>
        </div>
      )}
      {selectedTrack && (
        <div className="notice track-filter-status" role="status">
          <p>
            Showing <strong>{filtered.length}</strong> of{" "}
            <strong>{selectedTrackAuthoredCount}</strong> authored course
            package(s) in <strong>{selectedTrack.title}</strong>.{" "}
            {selectedTrackQueuedCount > 0 ? (
              <>
                {selectedTrackQueuedCount} queued <code>catalog-only</code>{" "}
                topic(s) in this track appear in the track outline above and are
                not yet authored course packages in this grid.
              </>
            ) : (
              <>
                All topics in this track currently have authored partial
                packages.
              </>
            )}
          </p>
          <button
            type="button"
            onClick={() => {
              setTrackId("all");
              catalogHeadingRef.current?.focus();
            }}
          >
            Show all tracks
          </button>
        </div>
      )}
      <div className="course-grid">
        {filtered.map((course) => {
          const extras = courseExtras.get(course.id);
          const toolCount = extras?.toolCount ?? 0;
          const benchCount = extras?.benchCount ?? 0;
          return (
            <article className="card course-card" key={course.id}>
              <div className="card-top">
                <span className="eyebrow">{course.domain}</span>
                <MaturityBadge maturity={course.maturity} />
              </div>
              <h3>
                <a href={`#/course/${encodeURIComponent(course.id)}`}>
                  {course.title}
                </a>
              </h3>
              <p>{course.description}</p>
              <div className="course-meta">
                <span>{course.level}</span>
                <span>{course.lesson_count} available lessons</span>
              </div>
              <div className="card-bottom">
                <span className="muted">v{course.version}</span>
                {toolCount > 0 && (
                  <span className="tag">
                    {toolCount} study {toolCount === 1 ? "tool" : "tools"}
                  </span>
                )}
                {benchCount > 0 && (
                  <span className="tag">
                    {benchCount} bench {benchCount === 1 ? "sim" : "sims"}
                  </span>
                )}
                {enrolledCourseIds.has(course.id) && (
                  <span className="tag">Enrolled</span>
                )}
                {bookmarkedCourseIds.has(course.id) && (
                  <span className="tag">Bookmarked</span>
                )}
              </div>
            </article>
          );
        })}
      </div>
      {filtered.length === 0 && (
        <div className="empty">
          <p>
            {hasActiveCatalogFilters
              ? "No courses match these filters."
              : "No courses are currently available."}
          </p>
        </div>
      )}
    </>
  );
}
