import { Fragment, useEffect, useId, useMemo, useRef, useState } from "react";
import { benchCatalog } from "../benchCatalog";
import {
  getTrackCourseIds,
  getTrackGroup,
  getTrackStages,
  isAuthoredCurriculumNode,
} from "../curriculumGraph";
import { studyToolCatalog } from "../studyToolCatalog";
import type {
  CourseSummary,
  CurriculumNode,
  DegreeTrack,
  Source,
} from "../types";
import { MaturityBadge } from "./MaturityBadge";
import { TrackActions } from "./TrackActions";

type TrackGroup = "all" | "mission" | "discipline" | "pinned";

function prefersReducedMotion(): boolean {
  return (
    typeof window !== "undefined" &&
    typeof window.matchMedia === "function" &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches
  );
}

export interface DegreeTrackExplorerProps {
  tracks: DegreeTrack[];
  nodes: ReadonlyMap<string, CurriculumNode>;
  coursesById: ReadonlyMap<string, CourseSummary>;
  sourcesById: ReadonlyMap<string, Source>;
  enrolledCourseIds: ReadonlySet<string>;
  selectedTrackId: string;
  initialTrackId?: string;
  pinnedTrackIds: readonly string[];
  onFilterToTrack: (trackId: string) => void;
  onTogglePinTrack?: (trackId: string) => void;
}

export function DegreeTrackExplorer({
  tracks,
  nodes,
  coursesById,
  sourcesById,
  enrolledCourseIds,
  selectedTrackId,
  initialTrackId,
  pinnedTrackIds,
  onFilterToTrack,
  onTogglePinTrack,
}: DegreeTrackExplorerProps) {
  const pinnedTrackIdSet = useMemo(
    () => new Set(pinnedTrackIds),
    [pinnedTrackIds],
  );
  const initialMatchedTrack = initialTrackId
    ? tracks.find((track) => track.id === initialTrackId)
    : undefined;

  const [trackGroup, setTrackGroup] = useState<TrackGroup>("all");
  const [trackSearch, setTrackSearch] = useState("");
  const [openTracks, setOpenTracks] = useState<Record<string, boolean>>(() =>
    initialMatchedTrack ? { [initialMatchedTrack.id]: true } : {},
  );
  const [trackAnnouncement, setTrackAnnouncement] = useState("");

  const lastAppliedInitialTrackRef = useRef<string | undefined>(
    initialMatchedTrack?.id,
  );
  const lastFocusedTrackRef = useRef<string | undefined>(undefined);
  const trackSummaryRefs = useRef<Map<string, HTMLElement>>(new Map());
  const tracksHeadingRef = useRef<HTMLHeadingElement>(null);
  const allTracksButtonRef = useRef<HTMLButtonElement>(null);
  const trackSearchInputRef = useRef<HTMLInputElement>(null);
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
      lastAppliedInitialTrackRef.current = undefined;
      lastFocusedTrackRef.current = undefined;
      return;
    }
    const matched = tracks.find((track) => track.id === initialTrackId);
    if (!matched) return;
    if (lastAppliedInitialTrackRef.current !== matched.id) {
      lastAppliedInitialTrackRef.current = matched.id;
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
    if (!initialTrackId) return;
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
  }, [effectiveTrackGroup, initialTrackId, normalizedTrackSearch, tracks]);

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

  function handleClearTrackSearch() {
    setTrackSearch("");
    trackSearchInputRef.current?.focus();
  }

  function handleResetTrackFilters() {
    setTrackSearch("");
    setTrackGroup("all");
    trackSearchInputRef.current?.focus();
  }

  return (
    <section
      className="pathway-section track-section"
      aria-labelledby="degree-tracks-heading"
    >
      <div className="section-heading pathway-heading">
        <div>
          <h2 id="degree-tracks-heading" ref={tracksHeadingRef} tabIndex={-1}>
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
        aria-atomic="true"
      >
        {trackAnnouncement}
      </div>
      <p className="notice pathway-disclaimer">
        Goal-driven tracks organize courses and open-source hands-on projects
        for genuine self-study, practical execution, and cost-reducing lab or
        hardware building. They are not HR degree certificates, academic credit,
        or accredited credentials.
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
            const allTrackIds = stats?.allTrackIds ?? getTrackCourseIds(track);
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
                    {allTrackIds.length} topics · {authoredInTrack} authored ·{" "}
                    {queuedInTrack} queued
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
                        <span className="track-progress-pct" aria-hidden="true">
                          {allTrackIds.length > 0
                            ? Math.round(
                                (enrolledInTrack / allTrackIds.length) * 100,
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
                      isFilteredToTrack={selectedTrackId === track.id}
                      onFilterToTrack={onFilterToTrack}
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
                                  const isEnrolled = enrolledCourseIds.has(id);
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
                                              enrolledCourseIds.has(prereqId);
                                            return (
                                              <span
                                                key={`${id}-req-${prereqId}`}
                                                className={`track-prereq-chip ${
                                                  satisfied
                                                    ? "is-satisfied"
                                                    : "is-pending"
                                                }`}
                                                data-satisfied={
                                                  satisfied ? "true" : "false"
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
                                      <MaturityBadge maturity={node.maturity} />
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
                                          node.prerequisites.knowledge.length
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
                                        Open available {node.maturity} package:{" "}
                                        {node.title}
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
                      <h3>Open-Source &amp; Cost-Reducing Hands-On Projects</h3>
                      <ul className="track-project-list">
                        {track.hands_on_projects.map((project) => {
                          const projectSources = (project.source_ids ?? [])
                            .map((sourceId) => sourcesById.get(sourceId))
                            .filter((item): item is Source => Boolean(item));
                          return (
                            <li className="track-project-item" key={project.id}>
                              <h4>{project.title}</h4>
                              <p>{project.summary}</p>
                              <p className="track-sourcing">
                                <strong>Cost &amp; sourcing focus:</strong>{" "}
                                {project.cost_and_sourcing_focus}
                              </p>
                              <p className="track-project-courses">
                                <strong>Linked courses:</strong>{" "}
                                {project.course_ids.map((courseId, index) => {
                                  const node = nodes.get(courseId);
                                  const label = node?.title ?? courseId;
                                  const authored = isAuthoredCurriculumNode(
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
                                })}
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
                                          {source.institution}: {source.title}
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
  );
}
