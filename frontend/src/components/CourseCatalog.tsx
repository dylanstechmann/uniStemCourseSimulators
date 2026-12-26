import { Fragment, useEffect, useId, useMemo, useRef, useState } from "react";
import { benchCatalog, benchProtocolsForCourse } from "../benchCatalog";
import {
  getTrackCourseIds,
  getTrackGroup,
  getTrackStages,
  isAuthoredCurriculumNode,
  isPrerequisitesEnrolled,
} from "../curriculumGraph";
import { studyToolCatalog, studyToolsForCourse } from "../studyToolCatalog";
import type {
  CourseSummary,
  CurriculumMap,
  DegreeTrack,
  Enrollment,
  Source,
} from "../types";
import { MaturityBadge } from "./MaturityBadge";
import { TrackActions } from "./TrackActions";

type TrackGroup = "all" | "mission" | "discipline" | "pinned";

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
  const pinnedTrackIdSet = useMemo(
    () => new Set(pinnedTrackIds),
    [pinnedTrackIds],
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
  const [trackGroup, setTrackGroup] = useState<TrackGroup>("all");
  const [trackSearch, setTrackSearch] = useState("");
  const [onlyBenchPractice, setOnlyBenchPractice] = useState(false);
  const [onlyPrereqsMet, setOnlyPrereqsMet] = useState(false);
  const [onlyEnrolled, setOnlyEnrolled] = useState(false);
  const [onlyBookmarked, setOnlyBookmarked] = useState(false);
  const [sortBy, setSortBy] = useState<"curriculum" | "title" | "lessons">(
    "curriculum",
  );
  const [openTracks, setOpenTracks] = useState<Record<string, boolean>>(() =>
    initialMatchedTrack ? { [initialMatchedTrack.id]: true } : {},
  );
  const [openPathways, setOpenPathways] = useState<Record<string, boolean>>({});
  const [trackAnnouncement, setTrackAnnouncement] = useState("");
  const lastAppliedInitialTrackRef = useRef<string | undefined>(
    initialMatchedTrack?.id,
  );
  const lastFocusedTrackRef = useRef<string | undefined>(undefined);
  const trackSummaryRefs = useRef<Map<string, HTMLElement>>(new Map());
  const tracksHeadingRef = useRef<HTMLHeadingElement>(null);
  const allTracksButtonRef = useRef<HTMLButtonElement>(null);
  const trackSearchInputRef = useRef<HTMLInputElement>(null);
  const catalogHeadingRef = useRef<HTMLHeadingElement>(null);
  const lastTrackAnnouncementRef = useRef("");
  const pendingPinnedUnpinRef = useRef<{
    trackId: string;
    index: number;
  } | null>(null);
  const idPrefix = useId();

  function announceTrackAction(rawMessage: string) {
    let message = rawMessage;
    if (message === lastTrackAnnouncementRef.current) {
      message += "\u00A0";
    }
    lastTrackAnnouncementRef.current = message;
    setTrackAnnouncement(message);
  }

  useEffect(() => {
    if (!initialTrackId) {
      if (lastAppliedInitialTrackRef.current !== undefined) {
        lastAppliedInitialTrackRef.current = undefined;
        setTrackId("all");
      }
      lastFocusedTrackRef.current = undefined;
      return;
    }
    const matched = tracks.find((track) => track.id === initialTrackId);
    if (!matched) return;
    if (lastAppliedInitialTrackRef.current !== matched.id) {
      lastAppliedInitialTrackRef.current = matched.id;
      setTrackId(matched.id);
      setTrackSearch("");
      setOpenTracks((previous) =>
        previous[matched.id] ? previous : { ...previous, [matched.id]: true },
      );
      setTrackGroup((previous) => {
        if (previous === "all") return previous;
        if (previous === "pinned") {
          return pinnedTrackIdSet.has(matched.id) ? previous : "all";
        }
        return getTrackGroup(matched) === previous ? previous : "all";
      });
    }
  }, [initialTrackId, tracks, pinnedTrackIdSet]);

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
  const missionTrackCount = useMemo(
    () => tracks.filter((track) => getTrackGroup(track) === "mission").length,
    [tracks],
  );
  const disciplineTrackCount = tracks.length - missionTrackCount;
  const pinnedTracksCount = useMemo(
    () => tracks.filter((track) => pinnedTrackIdSet.has(track.id)).length,
    [tracks, pinnedTrackIdSet],
  );
  const hasBothTrackGroups = missionTrackCount > 0 && disciplineTrackCount > 0;
  const showTrackGroupFilters = hasBothTrackGroups || pinnedTracksCount > 0;
  const effectiveTrackGroup: TrackGroup =
    trackGroup === "pinned"
      ? pinnedTracksCount > 0
        ? "pinned"
        : "all"
      : trackGroup === "mission" || trackGroup === "discipline"
        ? hasBothTrackGroups
          ? trackGroup
          : "all"
        : "all";
  useEffect(() => {
    if (trackGroup === "pinned" && pinnedTracksCount === 0) {
      setTrackGroup("all");
      if (!pendingPinnedUnpinRef.current) {
        announceTrackAction(
          `Pinned target tracks cleared. Showing all ${tracks.length} tracks.`,
        );
        if (
          typeof document !== "undefined" &&
          (!document.activeElement || document.activeElement === document.body)
        ) {
          (allTracksButtonRef.current ?? tracksHeadingRef.current)?.focus();
        }
      }
    }
  }, [trackGroup, pinnedTracksCount, tracks.length]);
  const normalizedTrackSearch = trackSearch.trim().toLowerCase();
  const trackSearchInputId = `${idPrefix}-track-search`;
  useEffect(() => {
    if (compact || !initialTrackId) return;
    const matched = tracks.find((track) => track.id === initialTrackId);
    if (!matched || lastFocusedTrackRef.current === matched.id) return;
    const summary = trackSummaryRefs.current.get(matched.id);
    if (!summary) return;
    lastFocusedTrackRef.current = matched.id;
    if (typeof summary.scrollIntoView === "function") {
      summary.scrollIntoView({
        behavior: prefersReducedMotion() ? "auto" : "smooth",
        block: "nearest",
      });
    }
    summary.focus({ preventScroll: true });
  }, [
    compact,
    effectiveTrackGroup,
    initialTrackId,
    normalizedTrackSearch,
    tracks,
  ]);
  const nodes = useMemo(
    () => new Map((curriculum?.nodes ?? []).map((node) => [node.id, node])),
    [curriculum?.nodes],
  );
  const trackHaystacksById = useMemo(
    () =>
      new Map(
        tracks.map((track) => {
          const allIds = getTrackCourseIds(track);
          const haystack = [
            track.title,
            track.id,
            track.goal,
            track.non_credential_disclaimer,
            ...track.hands_on_projects.flatMap((project) => [
              project.title,
              project.summary,
              project.cost_and_sourcing_focus,
            ]),
            ...allIds,
            ...allIds.map(
              (id) => nodes.get(id)?.title ?? coursesById.get(id)?.title ?? "",
            ),
          ]
            .join(" ")
            .toLowerCase();
          return [track.id, haystack];
        }),
      ),
    [tracks, nodes, coursesById],
  );
  const searchFilteredTracks = useMemo(() => {
    if (!normalizedTrackSearch) return tracks;
    return tracks.filter((track) =>
      (trackHaystacksById.get(track.id) ?? "").includes(normalizedTrackSearch),
    );
  }, [tracks, normalizedTrackSearch, trackHaystacksById]);
  const displayedTrackCount = searchFilteredTracks.length;
  const displayedMissionTrackCount = useMemo(
    () =>
      searchFilteredTracks.filter((track) => getTrackGroup(track) === "mission")
        .length,
    [searchFilteredTracks],
  );
  const displayedDisciplineTrackCount =
    displayedTrackCount - displayedMissionTrackCount;
  const displayedPinnedTracksCount = useMemo(
    () =>
      searchFilteredTracks.filter((track) => pinnedTrackIdSet.has(track.id))
        .length,
    [searchFilteredTracks, pinnedTrackIdSet],
  );
  const visibleTracks = useMemo(() => {
    if (effectiveTrackGroup === "all") return searchFilteredTracks;
    if (effectiveTrackGroup === "pinned") {
      return searchFilteredTracks.filter((track) =>
        pinnedTrackIdSet.has(track.id),
      );
    }
    return searchFilteredTracks.filter(
      (track) => getTrackGroup(track) === effectiveTrackGroup,
    );
  }, [searchFilteredTracks, effectiveTrackGroup, pinnedTrackIdSet]);
  useEffect(() => {
    const pending = pendingPinnedUnpinRef.current;
    if (!pending) return;
    if (pinnedTrackIdSet.has(pending.trackId)) return;
    pendingPinnedUnpinRef.current = null;
    if (effectiveTrackGroup === "pinned" && visibleTracks.length > 0) {
      const nextTrack =
        visibleTracks[Math.min(pending.index, visibleTracks.length - 1)];
      const summary = trackSummaryRefs.current.get(nextTrack.id);
      (
        summary ??
        allTracksButtonRef.current ??
        tracksHeadingRef.current
      )?.focus();
      return;
    }
    (allTracksButtonRef.current ?? tracksHeadingRef.current)?.focus();
  }, [visibleTracks, effectiveTrackGroup, pinnedTrackIdSet]);
  const allVisibleTracksOpen =
    visibleTracks.length > 0 &&
    visibleTracks.every((track) => Boolean(openTracks[track.id]));
  const trackStatsById = useMemo(
    () =>
      new Map(
        tracks.map((track) => {
          const allTrackIds = getTrackCourseIds(track);
          const trackCourseIdSet = new Set(allTrackIds);
          const authoredInTrack = allTrackIds.filter((id) =>
            isAuthoredCurriculumNode(nodes.get(id), coursesById.get(id)),
          ).length;
          const queuedInTrack = allTrackIds.length - authoredInTrack;
          const enrolledInTrack = allTrackIds.filter((id) =>
            enrolledCourseIds.has(id),
          ).length;
          const studyToolCount = studyToolCatalog.filter((tool) =>
            tool.courseIds.some((id) => trackCourseIdSet.has(id)),
          ).length;
          const benchProtocolCount = benchCatalog.filter((protocol) =>
            protocol.courseIds.some((id) => trackCourseIdSet.has(id)),
          ).length;
          return [
            track.id,
            {
              allTrackIds,
              authoredInTrack,
              queuedInTrack,
              enrolledInTrack,
              studyToolCount,
              benchProtocolCount,
            },
          ];
        }),
      ),
    [tracks, nodes, coursesById, enrolledCourseIds],
  );
  function handleToggleAllVisibleTracks() {
    const nextOpen = !allVisibleTracksOpen;
    setOpenTracks((previous) => {
      const next = { ...previous };
      for (const track of visibleTracks) {
        next[track.id] = nextOpen;
      }
      return next;
    });
  }
  function handleCatalogTogglePinTrack(targetTrackId: string) {
    const targetTrack = tracks.find((track) => track.id === targetTrackId);
    if (targetTrack) {
      const wasPinned = pinnedTrackIdSet.has(targetTrackId);
      if (wasPinned && effectiveTrackGroup === "pinned") {
        const index = visibleTracks.findIndex(
          (track) => track.id === targetTrackId,
        );
        if (index !== -1) {
          pendingPinnedUnpinRef.current = { trackId: targetTrackId, index };
        }
        announceTrackAction(
          pinnedTracksCount <= 1
            ? `Unpinned target track: ${targetTrack.title}. Showing all ${tracks.length} tracks.`
            : `Unpinned target track: ${targetTrack.title}.`,
        );
      } else {
        announceTrackAction(
          wasPinned
            ? `Unpinned target track: ${targetTrack.title}.`
            : `Pinned target track: ${targetTrack.title}.`,
        );
      }
    }
    onTogglePinTrack?.(targetTrackId);
  }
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
  function handleClearTrackSearch() {
    setTrackSearch("");
    trackSearchInputRef.current?.focus();
  }
  function handleResetTrackFilters() {
    setTrackSearch("");
    setTrackGroup("all");
    trackSearchInputRef.current?.focus();
  }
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
        <section
          className="pathway-section track-section"
          aria-labelledby="degree-tracks-heading"
        >
          <div className="section-heading pathway-heading">
            <div>
              <h2
                id="degree-tracks-heading"
                ref={tracksHeadingRef}
                tabIndex={-1}
              >
                Goal-Driven Degree Tracks
              </h2>
              <p>
                {hasBothTrackGroups
                  ? `${tracks.length} self-study tracks (${missionTrackCount} interdisciplinary missions · ${disciplineTrackCount} discipline degrees) · courses, prerequisites, and open-source hands-on builds`
                  : `${tracks.length} interdisciplinary self-study tracks · courses, prerequisites, and open-source hands-on builds`}
              </p>
            </div>
          </div>
          <div
            className="sr-only track-action-status"
            role="status"
            aria-live="polite"
            aria-atomic="true"
          >
            {trackAnnouncement}
          </div>
          <p className="notice pathway-disclaimer">
            Goal-driven tracks organize courses and open-source hands-on
            projects for genuine self-study, practical execution, and
            cost-reducing lab or hardware building. They are not HR degree
            certificates, academic credit, or accredited credentials.
          </p>
          <search className="track-search" aria-label="Filter degree tracks">
            <div className="track-search-row">
              <div className="filter-field">
                <label htmlFor={trackSearchInputId}>Filter degree tracks</label>
                <input
                  ref={trackSearchInputRef}
                  id={trackSearchInputId}
                  type="search"
                  value={trackSearch}
                  onChange={(event) => setTrackSearch(event.target.value)}
                  placeholder="e.g. nuclear, biofabrication, robotics, or syringe pump"
                />
              </div>
              <div className="track-search-meta">
                <span className="muted" aria-live="polite">
                  Showing {visibleTracks.length} of {tracks.length} degree{" "}
                  {tracks.length === 1 ? "track" : "tracks"}
                </span>
                {normalizedTrackSearch !== "" && (
                  <button
                    type="button"
                    className="track-clear-search"
                    onClick={handleClearTrackSearch}
                  >
                    Clear track search
                  </button>
                )}
              </div>
            </div>
          </search>
          <div className="track-toolbar">
            {showTrackGroupFilters && (
              <div
                className="track-group-filters"
                role="group"
                aria-label="Filter degree tracks by type"
              >
                <button
                  ref={allTracksButtonRef}
                  type="button"
                  aria-pressed={effectiveTrackGroup === "all"}
                  onClick={() => setTrackGroup("all")}
                >
                  All tracks ({displayedTrackCount})
                </button>
                {hasBothTrackGroups && (
                  <>
                    <button
                      type="button"
                      aria-pressed={effectiveTrackGroup === "mission"}
                      onClick={() => setTrackGroup("mission")}
                    >
                      Interdisciplinary missions ({displayedMissionTrackCount})
                    </button>
                    <button
                      type="button"
                      aria-pressed={effectiveTrackGroup === "discipline"}
                      onClick={() => setTrackGroup("discipline")}
                    >
                      Discipline degrees ({displayedDisciplineTrackCount})
                    </button>
                  </>
                )}
                {pinnedTracksCount > 0 && (
                  <button
                    type="button"
                    aria-pressed={effectiveTrackGroup === "pinned"}
                    onClick={() => setTrackGroup("pinned")}
                  >
                    Pinned targets ({displayedPinnedTracksCount})
                  </button>
                )}
              </div>
            )}
            <button
              type="button"
              className="track-expand-toggle"
              aria-expanded={allVisibleTracksOpen}
              disabled={visibleTracks.length === 0}
              onClick={handleToggleAllVisibleTracks}
            >
              {allVisibleTracksOpen ? "Collapse all" : "Expand all"}
            </button>
          </div>
          {visibleTracks.length === 0 ? (
            <div className="empty">
              <p>
                No degree tracks match “{trackSearch.trim()}”
                {effectiveTrackGroup !== "all"
                  ? " in the selected track group"
                  : ""}
                .
              </p>
              <button type="button" onClick={handleResetTrackFilters}>
                Reset track filters
              </button>
            </div>
          ) : (
            <div className="pathway-grid">
              {visibleTracks.map((track) => {
                const stats = trackStatsById.get(track.id);
                const allTrackIds =
                  stats?.allTrackIds ?? getTrackCourseIds(track);
                const isPinned = pinnedTrackIdSet.has(track.id);
                const authoredInTrack = stats?.authoredInTrack ?? 0;
                const queuedInTrack = stats?.queuedInTrack ?? 0;
                const enrolledInTrack = stats?.enrolledInTrack ?? 0;
                const linkedToolCount = stats?.studyToolCount ?? 0;
                const linkedBenchCount = stats?.benchProtocolCount ?? 0;
                const progressLabelId = `${idPrefix}-track-progress-${track.id}`;
                const isTrackOpen = Boolean(openTracks[track.id]);
                const stages = getTrackStages(track);
                return (
                  <details
                    className="card track-card"
                    key={track.id}
                    open={isTrackOpen}
                    onToggle={(event) => {
                      const nextOpen = event.currentTarget.open;
                      setOpenTracks((previous) =>
                        previous[track.id] === nextOpen
                          ? previous
                          : { ...previous, [track.id]: nextOpen },
                      );
                    }}
                  >
                    <summary
                      ref={(el) => {
                        if (el) {
                          trackSummaryRefs.current.set(track.id, el);
                        } else {
                          trackSummaryRefs.current.delete(track.id);
                        }
                      }}
                    >
                      <span className="track-summary-heading">
                        <span className="pathway-title">{track.title}</span>
                        {isPinned && (
                          <span className="tag tag-pinned">Pinned target</span>
                        )}
                      </span>
                      <span className="pathway-count">
                        {allTrackIds.length} topics · {authoredInTrack} authored
                        · {queuedInTrack} queued
                      </span>
                    </summary>
                    {isTrackOpen && (
                      <>
                        <p className="track-goal">{track.goal}</p>
                        <div className="track-progress">
                          <div className="track-progress-header">
                            <span
                              id={progressLabelId}
                              className="track-progress-label"
                            >
                              Track progress: {enrolledInTrack} of{" "}
                              {allTrackIds.length} courses enrolled (
                              {authoredInTrack} authored)
                            </span>
                            <span
                              className="track-progress-pct"
                              aria-hidden="true"
                            >
                              {allTrackIds.length > 0
                                ? Math.round(
                                    (enrolledInTrack / allTrackIds.length) *
                                      100,
                                  )
                                : 0}
                              %
                            </span>
                          </div>
                          <progress
                            className="track-progress-bar"
                            value={enrolledInTrack}
                            max={Math.max(1, allTrackIds.length)}
                            aria-labelledby={progressLabelId}
                          />
                        </div>
                        <div className="track-resources">
                          <div className="track-resource-pills">
                            <span className="tag">
                              {linkedToolCount} linked study{" "}
                              {linkedToolCount === 1 ? "tool" : "tools"}
                            </span>
                            <span className="tag">
                              {linkedBenchCount} linked bench{" "}
                              {linkedBenchCount === 1 ? "lab" : "labs"}
                            </span>
                          </div>
                          <div className="track-resource-links">
                            <a
                              className="track-resource-link"
                              href={`#/tools?track=${encodeURIComponent(track.id)}`}
                            >
                              Open track study tools{" "}
                              <span className="sr-only">for {track.title}</span>
                            </a>
                            <a
                              className="track-resource-link"
                              href={`#/bench?track=${encodeURIComponent(track.id)}`}
                            >
                              Open track bench labs{" "}
                              <span className="sr-only">for {track.title}</span>
                            </a>
                          </div>
                        </div>
                        <p className="notice track-disclaimer">
                          {track.non_credential_disclaimer}
                        </p>
                        <TrackActions
                          track={track}
                          isFilteredToTrack={trackId === track.id}
                          onFilterToTrack={handleFilterToTrack}
                          isPinned={isPinned}
                          onTogglePinTrack={
                            onTogglePinTrack
                              ? handleCatalogTogglePinTrack
                              : undefined
                          }
                          nodesById={nodes}
                          enrolledCourseIds={enrolledCourseIds}
                        />
                        <details className="track-prereq-map">
                          <summary>
                            Prerequisite dependency map ({stages.length} stages)
                          </summary>
                          <div className="track-prereq-grid">
                            {stages.map((stage, stageIndex) => {
                              const stageKey = stage.stage.toLowerCase();
                              return (
                                <div
                                  className="track-prereq-stage"
                                  key={`${track.id}-prereq-stage-${stageKey}`}
                                >
                                  <p className="track-prereq-stage-title">
                                    <span>{stage.stage}</span>
                                    {stageIndex < stages.length - 1 && (
                                      <span
                                        className="track-prereq-arrow"
                                        aria-hidden="true"
                                      >
                                        →
                                      </span>
                                    )}
                                  </p>
                                  <ul className="track-prereq-nodes">
                                    {stage.ids.map((id) => {
                                      const node = nodes.get(id);
                                      if (!node) return null;
                                      const isEnrolled =
                                        enrolledCourseIds.has(id);
                                      const isAuthored =
                                        isAuthoredCurriculumNode(node);
                                      const statusKind = isEnrolled
                                        ? "enrolled"
                                        : isAuthored
                                          ? "available"
                                          : "queued";
                                      const statusLabel = isEnrolled
                                        ? "Enrolled"
                                        : isAuthored
                                          ? "Available"
                                          : "Queued";
                                      const directPrereqs =
                                        node.prerequisites.course_ids;
                                      return (
                                        <li
                                          className="track-prereq-node"
                                          data-status={statusKind}
                                          key={`${track.id}-map-${stageKey}-${id}`}
                                        >
                                          <div className="track-prereq-node-head">
                                            {node.package_id ? (
                                              <a
                                                className="track-prereq-node-link"
                                                href={`#/course/${encodeURIComponent(node.package_id)}`}
                                              >
                                                {node.title}
                                              </a>
                                            ) : (
                                              <span className="track-prereq-node-name">
                                                {node.title}
                                              </span>
                                            )}
                                            <span
                                              className={`track-status-badge track-status-${statusKind}`}
                                            >
                                              {statusLabel}
                                            </span>
                                          </div>
                                          {directPrereqs.length > 0 && (
                                            <div className="track-prereq-chips">
                                              {directPrereqs.map((prereqId) => {
                                                const prereqTitle =
                                                  nodes.get(prereqId)?.title ??
                                                  prereqId;
                                                const satisfied =
                                                  enrolledCourseIds.has(
                                                    prereqId,
                                                  );
                                                return (
                                                  <span
                                                    key={`${id}-req-${prereqId}`}
                                                    className={`track-prereq-chip ${
                                                      satisfied
                                                        ? "is-satisfied"
                                                        : "is-pending"
                                                    }`}
                                                    data-satisfied={
                                                      satisfied
                                                        ? "true"
                                                        : "false"
                                                    }
                                                  >
                                                    <span aria-hidden="true">
                                                      {satisfied ? "✓" : "○"}
                                                    </span>{" "}
                                                    Requires: {prereqTitle} (
                                                    {satisfied
                                                      ? "enrolled"
                                                      : "pending"}
                                                    )
                                                  </span>
                                                );
                                              })}
                                            </div>
                                          )}
                                        </li>
                                      );
                                    })}
                                  </ul>
                                </div>
                              );
                            })}
                          </div>
                        </details>
                        {stages.map((stage) => {
                          const stageKey = stage.stage.toLowerCase();
                          return (
                            <div
                              className="track-stage"
                              key={`${track.id}-${stageKey}`}
                            >
                              <h3>{stage.stage}</h3>
                              <ol className="pathway-steps">
                                {stage.ids.map((id, index) => {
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
                                      key={`${track.id}-${stageKey}-${id}`}
                                    >
                                      <span
                                        className="pathway-number"
                                        aria-hidden="true"
                                      >
                                        {index + 1}
                                      </span>
                                      <div className="pathway-step-content">
                                        <div className="pathway-step-heading">
                                          <h4>{node.title}</h4>
                                          <MaturityBadge
                                            maturity={node.maturity}
                                          />
                                        </div>
                                        <p className="pathway-domain">
                                          {node.domain} · {node.level}
                                        </p>
                                        {(prerequisites.length > 0 ||
                                          recommended.length > 0 ||
                                          concurrent.length > 0 ||
                                          node.prerequisites.knowledge.length >
                                            0) && (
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
                                              node.prerequisites.knowledge
                                                .length
                                                ? `Knowledge: ${node.prerequisites.knowledge.join(", ")}`
                                                : "",
                                            ]
                                              .filter(Boolean)
                                              .join(" · ")}
                                          </p>
                                        )}
                                        {node.package_id ? (
                                          <a
                                            href={`#/course/${encodeURIComponent(node.package_id)}`}
                                          >
                                            Open available {node.maturity}{" "}
                                            package: {node.title}
                                          </a>
                                        ) : (
                                          <div className="related-packages">
                                            <p className="catalog-only-note">
                                              Queued for full course package
                                              authoring (catalog-only planning
                                              node).
                                            </p>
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
                                      </div>
                                    </li>
                                  );
                                })}
                              </ol>
                            </div>
                          );
                        })}
                        <div className="track-projects">
                          <h3>
                            Open-Source &amp; Cost-Reducing Hands-On Projects
                          </h3>
                          <ul className="track-project-list">
                            {track.hands_on_projects.map((project) => {
                              const projectSources = (project.source_ids ?? [])
                                .map((sourceId) => sourcesById.get(sourceId))
                                .filter((item): item is Source =>
                                  Boolean(item),
                                );
                              return (
                                <li
                                  className="track-project-item"
                                  key={project.id}
                                >
                                  <h4>{project.title}</h4>
                                  <p>{project.summary}</p>
                                  <p className="track-sourcing">
                                    <strong>Cost &amp; sourcing focus:</strong>{" "}
                                    {project.cost_and_sourcing_focus}
                                  </p>
                                  <p className="track-project-courses">
                                    <strong>Linked courses:</strong>{" "}
                                    {project.course_ids.map(
                                      (courseId, index) => {
                                        const node = nodes.get(courseId);
                                        const label = node?.title ?? courseId;
                                        const authored =
                                          isAuthoredCurriculumNode(
                                            node,
                                            coursesById.get(courseId),
                                          );
                                        return (
                                          <Fragment key={courseId}>
                                            {index > 0 ? ", " : ""}
                                            {authored ? (
                                              <a
                                                href={`#/course/${encodeURIComponent(courseId)}`}
                                              >
                                                {label}
                                              </a>
                                            ) : (
                                              <span>{label} (queued)</span>
                                            )}
                                          </Fragment>
                                        );
                                      },
                                    )}
                                  </p>
                                  {projectSources.length > 0 && (
                                    <div className="pathway-sources">
                                      <strong>
                                        Open-source &amp; reference links
                                      </strong>
                                      <ul>
                                        {projectSources.map((source) => (
                                          <li key={source.id}>
                                            <a
                                              href={source.url}
                                              target="_blank"
                                              rel="noreferrer"
                                            >
                                              {source.institution}:{" "}
                                              {source.title}
                                              <span className="sr-only">
                                                {" "}
                                                (opens in a new tab)
                                              </span>
                                            </a>
                                          </li>
                                        ))}
                                      </ul>
                                    </div>
                                  )}
                                </li>
                              );
                            })}
                          </ul>
                        </div>
                      </>
                    )}
                  </details>
                );
              })}
            </div>
          )}
        </section>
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
