import {
  memo,
  Suspense,
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
  type RefObject,
} from "react";
import { getTrackCourseIds } from "../curriculumGraph";
import {
  removeHashQueryParam,
  resolveValidCourseFilter,
  stripFilterQueryParams,
} from "../filterQuery";
import {
  studyToolCatalog,
  studyToolCategories,
  studyToolsForCourse,
} from "../studyToolCatalog";
import type {
  StudyToolCategory,
  StudyToolChunkKey,
  StudyToolId,
} from "../studyToolCatalog";
import { STUDY_TOOL_EQUATIONS } from "../studyToolSearchIndex";
import {
  getCachedStudyToolChunkForTool,
  loadStudyToolChunkForTool,
  studyToolChunkForTool,
  studyToolChunkModuleName,
} from "../studyTools/categoryLoader";
import type {
  StudyTool,
  StudyToolCategoryModule,
  StudyToolResult,
} from "../studyTools/shared";
import {
  curvesShareAxes,
  type StudyToolCurve,
} from "../studyToolCurves/shared";
import type { CourseSummary, DegreeTrack } from "../types";
import { LazyMathMarkdown as MathMarkdown } from "./LazyMathMarkdown";
import { StudyToolChart } from "./StudyToolChart";

type PinnedBaseline = {
  toolId: StudyToolId;
  curve: StudyToolCurve | null;
  outputs: StudyToolResult;
  summary: string;
};

function formatToolOutputValue(value: number, unit: string): string {
  return `${Number(value.toPrecision(6)).toString()}${unit ? ` ${unit}` : ""}`;
}

function summarizeToolInputs(
  tool: StudyTool,
  input: Record<string, string>,
): string {
  const parts: string[] = [];
  for (const field of tool.fields) {
    const value = input[field.id]?.trim();
    if (value) {
      parts.push(`${field.label}: ${value}`);
    }
  }
  for (const control of tool.controls ?? []) {
    const option = control.options.find(
      (item) => item.value === input[control.id],
    );
    if (option) {
      parts.push(`${control.label}: ${option.label}`);
    }
  }
  return parts.join("; ");
}

function resultsDiffer(
  baselineOutputs: StudyToolResult,
  currentOutputs: StudyToolResult,
): boolean {
  if (baselineOutputs.length !== currentOutputs.length) return true;
  return baselineOutputs.some((item, index) => {
    const current = currentOutputs[index];
    return (
      item.label !== current.label ||
      item.unit !== current.unit ||
      formatToolOutputValue(item.value, item.unit) !==
        formatToolOutputValue(current.value, current.unit)
    );
  });
}

function buildComparisonRows(
  baselineOutputs: StudyToolResult,
  currentOutputs: StudyToolResult,
): { label: string; baselineValue: string; currentValue: string }[] {
  const baselineByLabel = new Map(
    baselineOutputs.map((item) => [
      item.label,
      formatToolOutputValue(item.value, item.unit),
    ]),
  );
  const currentByLabel = new Map(
    currentOutputs.map((item) => [
      item.label,
      formatToolOutputValue(item.value, item.unit),
    ]),
  );
  const orderedLabels: string[] = [];
  for (const item of baselineOutputs) {
    if (!orderedLabels.includes(item.label)) orderedLabels.push(item.label);
  }
  for (const item of currentOutputs) {
    if (!orderedLabels.includes(item.label)) orderedLabels.push(item.label);
  }
  return orderedLabels.map((label) => ({
    label,
    baselineValue: baselineByLabel.get(label) ?? "—",
    currentValue: currentByLabel.get(label) ?? "—",
  }));
}

const ToolEquation = memo(function ToolEquation({
  equation,
  equationTex,
}: {
  equation: string;
  equationTex: string;
}) {
  const [feedback, setFeedback] = useState<{
    state: "idle" | "copied" | "failed";
    message: string;
  }>({ state: "idle", message: "" });
  const timerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const lastMessageRef = useRef("");

  useEffect(() => {
    setFeedback({ state: "idle", message: "" });
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
  }, [equationTex]);

  useEffect(() => {
    return () => {
      if (timerRef.current !== null) {
        clearTimeout(timerRef.current);
      }
    };
  }, []);

  async function handleCopy() {
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
    let ok = false;
    try {
      if (typeof navigator.clipboard?.writeText === "function") {
        await navigator.clipboard.writeText(equationTex);
        ok = true;
      }
    } catch {
      // Clipboard access denied or unavailable; fall through with ok = false.
    }
    let message = ok ? "Copied LaTeX" : "Copy failed";
    if (message === lastMessageRef.current) {
      message += "\u00A0";
    }
    lastMessageRef.current = message;
    setFeedback({ state: ok ? "copied" : "failed", message });
    timerRef.current = setTimeout(() => {
      setFeedback({ state: "idle", message: "" });
      timerRef.current = null;
    }, 2000);
  }

  return (
    <div className="tool-equation">
      <div className="tool-equation-math">
        <Suspense fallback={<code>{equation}</code>}>
          <MathMarkdown>{`$$\n${equationTex}\n$$`}</MathMarkdown>
        </Suspense>
      </div>
      <span className="copy-control tool-equation-copy">
        <button
          type="button"
          className="copy-button"
          onClick={() => void handleCopy()}
          data-copied={feedback.state === "copied" ? "" : undefined}
          data-failed={feedback.state === "failed" ? "" : undefined}
        >
          Copy LaTeX
        </button>
        <span
          className="copy-status"
          aria-live="polite"
          aria-atomic="true"
          data-state={feedback.state}
        >
          {feedback.message}
        </span>
      </span>
    </div>
  );
});

function defaultToolInputs(tool: StudyTool): Record<string, string> {
  return Object.fromEntries(
    [...tool.fields, ...(tool.controls ?? [])].map((field) => [
      field.id,
      field.initial,
    ]),
  );
}

function resolveInitialToolState(
  tool: StudyTool,
  calculateTool: StudyToolCategoryModule["calculate"],
  initialQuery?: string,
): {
  input: Record<string, string>;
  result: StudyToolResult | null;
  error: string;
} {
  const merged = defaultToolInputs(tool);
  if (!initialQuery) {
    return { input: merged, result: null, error: "" };
  }
  const params = new URLSearchParams(initialQuery);
  let applied = 0;

  for (const field of tool.fields) {
    const raw = params.get(field.id);
    if (raw === null) continue;
    const trimmed = raw.trim();
    if (!trimmed) continue;
    const value = Number(trimmed);
    if (!Number.isFinite(value)) continue;
    if (field.minimum !== undefined) {
      if (
        field.exclusiveMinimum ? value <= field.minimum : value < field.minimum
      ) {
        continue;
      }
    }
    if (field.maximum !== undefined && value > field.maximum) {
      continue;
    }
    merged[field.id] = trimmed;
    applied += 1;
  }

  for (const control of tool.controls ?? []) {
    const raw = params.get(control.id);
    if (raw === null) continue;
    if (control.options.some((option) => option.value === raw)) {
      merged[control.id] = raw;
      applied += 1;
    }
  }

  if (applied === 0) {
    return { input: merged, result: null, error: "" };
  }

  try {
    return {
      input: merged,
      result: calculateTool(tool, merged),
      error: "",
    };
  } catch (reason) {
    return {
      input: merged,
      result: null,
      error: reason instanceof Error ? reason.message : "Check the inputs.",
    };
  }
}

function CopyPresetLinkButton({
  tool,
  input,
}: {
  tool: StudyTool;
  input: Record<string, string>;
}) {
  const [feedback, setFeedback] = useState<{
    state: "idle" | "copied" | "failed";
    message: string;
  }>({ state: "idle", message: "" });
  const timerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const lastMessageRef = useRef("");

  useEffect(() => {
    return () => {
      if (timerRef.current !== null) {
        clearTimeout(timerRef.current);
      }
    };
  }, []);

  async function handleCopy() {
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
    const params = new URLSearchParams();
    for (const field of tool.fields) {
      const value = input[field.id]?.trim();
      if (value !== undefined && value !== "") {
        params.set(field.id, value);
      }
    }
    for (const control of tool.controls ?? []) {
      const value = input[control.id];
      if (value !== undefined && value !== "") {
        params.set(control.id, value);
      }
    }
    const qs = params.toString();
    const presetUrl = `${window.location.origin}${window.location.pathname}#/tools/${encodeURIComponent(tool.id)}${qs ? `?${qs}` : ""}`;
    let ok = false;
    try {
      if (typeof navigator.clipboard?.writeText === "function") {
        await navigator.clipboard.writeText(presetUrl);
        ok = true;
      }
    } catch {
      // Clipboard access denied or unavailable; fall through with ok = false.
    }
    let message = ok ? "Copied preset link" : "Copy failed";
    if (message === lastMessageRef.current) {
      message += "\u00A0";
    }
    lastMessageRef.current = message;
    setFeedback({ state: ok ? "copied" : "failed", message });
    timerRef.current = setTimeout(() => {
      setFeedback({ state: "idle", message: "" });
      timerRef.current = null;
    }, 2000);
  }

  return (
    <span className="copy-control">
      <button
        type="button"
        className="copy-button"
        onClick={() => void handleCopy()}
        data-copied={feedback.state === "copied" ? "" : undefined}
        data-failed={feedback.state === "failed" ? "" : undefined}
      >
        Copy preset link
      </button>
      <span
        className="copy-status"
        aria-live="polite"
        aria-atomic="true"
        data-state={feedback.state}
      >
        {feedback.message}
      </span>
    </span>
  );
}

const CHUNK_LOAD_ERROR_MESSAGE =
  "Could not load the calculator bundle for this category. Check your connection or reload the page.";

function hasLinkedStudyTools(courseId: string): boolean {
  return studyToolsForCourse(courseId).length > 0;
}

export function StudyTools({
  toolId,
  initialQuery,
  courses,
  degreeTracks = [],
  initialTrackId,
  courseFilter,
}: {
  toolId?: string;
  initialQuery?: string;
  courses: CourseSummary[];
  degreeTracks?: DegreeTrack[];
  initialTrackId?: string;
  courseFilter?: string | null;
}) {
  const initialMatchedTrack = initialTrackId
    ? degreeTracks.find((track) => track.id === initialTrackId)
    : undefined;
  const validCourseFilterProp = useMemo(
    () => resolveValidCourseFilter(courseFilter, courses, hasLinkedStudyTools),
    [courseFilter, courses],
  );
  const [category, setCategory] = useState<StudyToolCategory | "all">("all");
  const [query, setQuery] = useState("");
  const [selectedTrackId, setSelectedTrackId] = useState(
    () => initialMatchedTrack?.id ?? "all",
  );
  const [activeCourseFilter, setActiveCourseFilter] = useState<string | null>(
    () => validCourseFilterProp,
  );
  const lastAppliedCourseFilterRef = useRef<string | null>(
    validCourseFilterProp,
  );
  const lastAppliedInitialTrackRef = useRef<string | undefined>(
    initialMatchedTrack?.id,
  );
  const searchId = useId();
  const trackSelectId = useId();
  const searchInputRef = useRef<HTMLInputElement>(null);
  const trackSelectRef = useRef<HTMLSelectElement>(null);
  const statusHeadingRef = useRef<HTMLHeadingElement>(null);
  const activeHeadingRef = useRef<HTMLHeadingElement>(null);

  useEffect(() => {
    if (lastAppliedCourseFilterRef.current === validCourseFilterProp) {
      return;
    }
    lastAppliedCourseFilterRef.current = validCourseFilterProp;
    setActiveCourseFilter(validCourseFilterProp);
  }, [validCourseFilterProp]);

  useEffect(() => {
    if (!initialTrackId) {
      if (lastAppliedInitialTrackRef.current !== undefined) {
        lastAppliedInitialTrackRef.current = undefined;
        setSelectedTrackId("all");
      }
      return;
    }
    const matched = degreeTracks.find((track) => track.id === initialTrackId);
    if (!matched) return;
    if (lastAppliedInitialTrackRef.current === matched.id) return;
    lastAppliedInitialTrackRef.current = matched.id;
    setSelectedTrackId(matched.id);
  }, [initialTrackId, degreeTracks]);

  const courseTitlesById = useMemo(
    () => new Map(courses.map((course) => [course.id, course.title])),
    [courses],
  );
  const trackCourseSets = useMemo(
    () =>
      new Map(
        degreeTracks.map((track) => [
          track.id,
          new Set(getTrackCourseIds(track)),
        ]),
      ),
    [degreeTracks],
  );
  const trackToolCounts = useMemo(
    () =>
      new Map(
        degreeTracks.map((track) => {
          const trackCourseIds = trackCourseSets.get(track.id) ?? new Set();
          const count = studyToolCatalog.filter((tool) =>
            tool.courseIds.some((cid) => trackCourseIds.has(cid)),
          ).length;
          return [track.id, count];
        }),
      ),
    [degreeTracks, trackCourseSets],
  );
  const selectedTrack = useMemo(
    () => degreeTracks.find((track) => track.id === selectedTrackId) ?? null,
    [degreeTracks, selectedTrackId],
  );
  const selectedTrackCourseIds = selectedTrack
    ? (trackCourseSets.get(selectedTrack.id) ?? null)
    : null;
  const selectedTrackToolCount = selectedTrack
    ? (trackToolCounts.get(selectedTrack.id) ?? 0)
    : 0;
  const courseFilteredTools = useMemo(
    () => (activeCourseFilter ? studyToolsForCourse(activeCourseFilter) : null),
    [activeCourseFilter],
  );
  const courseToolIdSet = useMemo(
    () =>
      courseFilteredTools
        ? new Set(courseFilteredTools.map((tool) => tool.id))
        : null,
    [courseFilteredTools],
  );
  const activeCourseTitle = activeCourseFilter
    ? (courseTitlesById.get(activeCourseFilter) ?? activeCourseFilter)
    : null;
  const normalizedQuery = query.trim().toLowerCase();
  const visibleTools = useMemo(
    () =>
      studyToolCatalog.filter((tool) => {
        if (category !== "all" && tool.category !== category) {
          return false;
        }
        if (courseToolIdSet && !courseToolIdSet.has(tool.id)) {
          return false;
        }
        if (
          selectedTrackCourseIds &&
          !tool.courseIds.some((cid) => selectedTrackCourseIds.has(cid))
        ) {
          return false;
        }
        if (!normalizedQuery) return true;
        const haystack = [
          tool.title,
          tool.description,
          STUDY_TOOL_EQUATIONS[tool.id],
          tool.id,
          ...tool.courseIds,
          ...tool.courseIds.map((id) => courseTitlesById.get(id) ?? ""),
        ]
          .join(" ")
          .toLowerCase();
        return haystack.includes(normalizedQuery);
      }),
    [
      category,
      courseToolIdSet,
      selectedTrackCourseIds,
      normalizedQuery,
      courseTitlesById,
    ],
  );
  const scopedTools = useMemo(
    () =>
      studyToolCatalog.filter((tool) => {
        if (courseToolIdSet && !courseToolIdSet.has(tool.id)) {
          return false;
        }
        if (
          selectedTrackCourseIds &&
          !tool.courseIds.some((cid) => selectedTrackCourseIds.has(cid))
        ) {
          return false;
        }
        return true;
      }),
    [courseToolIdSet, selectedTrackCourseIds],
  );
  const scopedToolIdSet = useMemo(
    () => new Set(scopedTools.map((tool) => tool.id)),
    [scopedTools],
  );
  const requestedMeta = toolId
    ? studyToolCatalog.find((tool) => tool.id === toolId)
    : undefined;
  const [selectedToolId, setSelectedToolId] = useState<StudyToolId>(() => {
    if (
      (activeCourseFilter || selectedTrackCourseIds) &&
      scopedTools.length > 0 &&
      (!requestedMeta || !scopedToolIdSet.has(requestedMeta.id))
    ) {
      return scopedTools[0].id;
    }
    return requestedMeta?.id ?? studyToolCatalog[0].id;
  });
  const lastToolIdPropRef = useRef<string | undefined>(toolId);
  const selectedToolIdRef = useRef<StudyToolId>(selectedToolId);
  selectedToolIdRef.current = selectedToolId;
  const [pendingFocusToolId, setPendingFocusToolId] =
    useState<StudyToolId | null>(null);

  useEffect(() => {
    if (lastToolIdPropRef.current === toolId) return;
    lastToolIdPropRef.current = toolId;
    if (requestedMeta) {
      if (selectedToolIdRef.current !== requestedMeta.id) {
        setPendingFocusToolId(requestedMeta.id);
      }
      setSelectedToolId(requestedMeta.id);
    }
  }, [toolId, requestedMeta]);

  useEffect(() => {
    if (!activeCourseFilter && !selectedTrackCourseIds) return;
    if (scopedTools.length === 0) return;
    setSelectedToolId((current) =>
      scopedToolIdSet.has(current) ? current : scopedTools[0].id,
    );
  }, [
    activeCourseFilter,
    selectedTrackCourseIds,
    scopedTools,
    scopedToolIdSet,
  ]);

  const selectedMeta =
    studyToolCatalog.find((tool) => tool.id === selectedToolId) ??
    scopedTools[0] ??
    studyToolCatalog[0];
  const selectedChunkKey = studyToolChunkForTool(selectedMeta.id);
  const cachedChunkModule = getCachedStudyToolChunkForTool(selectedMeta.id);
  const [loadedModules, setLoadedModules] = useState<
    Partial<Record<StudyToolChunkKey, StudyToolCategoryModule>>
  >(() => (cachedChunkModule ? { [selectedChunkKey]: cachedChunkModule } : {}));
  const [loadErrorState, setLoadErrorState] = useState<{
    chunkKey: StudyToolChunkKey;
    message: string;
  } | null>(null);
  const [retryingChunk, setRetryingChunk] = useState<StudyToolChunkKey | null>(
    null,
  );
  const [retryNonce, setRetryNonce] = useState(0);

  const activeChunkModule =
    cachedChunkModule ?? loadedModules[selectedChunkKey] ?? null;
  const activeLoadError =
    loadErrorState?.chunkKey === selectedChunkKey ? loadErrorState.message : "";
  const isRetrying = retryingChunk === selectedChunkKey;

  useEffect(() => {
    if (activeChunkModule) return;
    let cancelled = false;
    loadStudyToolChunkForTool(selectedMeta.id)
      .then((mod) => {
        if (cancelled) return;
        setRetryingChunk((prev) => (prev === selectedChunkKey ? null : prev));
        setLoadErrorState((prev) =>
          prev?.chunkKey === selectedChunkKey ? null : prev,
        );
        setLoadedModules((prev) =>
          prev[selectedChunkKey] === mod
            ? prev
            : { ...prev, [selectedChunkKey]: mod },
        );
      })
      .catch(() => {
        if (cancelled) return;
        setRetryingChunk((prev) => (prev === selectedChunkKey ? null : prev));
        setLoadErrorState({
          chunkKey: selectedChunkKey,
          message: CHUNK_LOAD_ERROR_MESSAGE,
        });
      });
    return () => {
      cancelled = true;
    };
  }, [selectedMeta.id, selectedChunkKey, activeChunkModule, retryNonce]);

  const selectedTool = useMemo(
    () =>
      activeChunkModule?.specs.find((tool) => tool.id === selectedMeta.id) ??
      null,
    [activeChunkModule, selectedMeta.id],
  );
  const missingSelectedTool = Boolean(activeChunkModule && !selectedTool);
  const calculatorQuery = useMemo(
    () => stripFilterQueryParams(initialQuery),
    [initialQuery],
  );

  useEffect(() => {
    if (missingSelectedTool) {
      console.error(
        `Study tool "${selectedMeta.id}" was not found in loaded chunk "${studyToolChunkModuleName(selectedChunkKey)}".`,
      );
    }
  }, [missingSelectedTool, selectedMeta.id, selectedChunkKey]);

  useEffect(() => {
    if (pendingFocusToolId !== selectedMeta.id) return;
    const heading = activeHeadingRef.current ?? statusHeadingRef.current;
    if (heading) {
      heading.focus();
    }
    if (selectedTool || activeLoadError || missingSelectedTool) {
      setPendingFocusToolId(null);
    }
  }, [
    pendingFocusToolId,
    selectedMeta.id,
    selectedTool,
    activeLoadError,
    missingSelectedTool,
  ]);

  function focusActiveToolHeading() {
    const heading = activeHeadingRef.current ?? statusHeadingRef.current;
    if (heading) {
      heading.focus();
      heading.scrollIntoView?.();
    }
  }

  function handleClearFilters() {
    setQuery("");
    setCategory("all");
    if (activeCourseFilter) {
      setActiveCourseFilter(null);
      removeHashQueryParam("course", "/tools", selectedMeta.id);
    }
    if (selectedTrack) {
      setSelectedTrackId("all");
      removeHashQueryParam("track", "/tools", selectedMeta.id);
    }
    searchInputRef.current?.focus();
  }

  const activeCategoryLabel =
    category === "all"
      ? "All tracks"
      : (studyToolCategories.find((item) => item.id === category)?.label ??
        category);
  const selectedInVisible = visibleTools.some(
    (tool) => tool.id === selectedMeta.id,
  );
  return (
    <>
      <span className="eyebrow">Explore · calculate · compare</span>
      <h1>Study tools</h1>
      <p className="lead">
        Explore the equations behind course examples. Check the units and
        assumptions, then change an input to see how the result responds.
      </p>
      <search
        className={`tool-search${degreeTracks.length > 0 ? " has-track-filter" : ""}`}
        aria-label="Search study tools"
      >
        <div className="filter-field">
          <label htmlFor={searchId}>Search study tools</label>
          <input
            ref={searchInputRef}
            id={searchId}
            type="search"
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            placeholder="e.g. Beer–Lambert, pH, WLC, or biophysics"
          />
        </div>
        {degreeTracks.length > 0 && (
          <div className="track-select-filter">
            <label htmlFor={trackSelectId}>Degree track</label>
            <select
              ref={trackSelectRef}
              id={trackSelectId}
              value={selectedTrackId}
              onChange={(event) => setSelectedTrackId(event.target.value)}
            >
              <option value="all">All degree tracks</option>
              {degreeTracks.map((track) => {
                const count = trackToolCounts.get(track.id) ?? 0;
                return (
                  <option key={track.id} value={track.id}>
                    {track.title} ({count} {count === 1 ? "tool" : "tools"})
                  </option>
                );
              })}
            </select>
          </div>
        )}
      </search>
      <div
        className="tool-category-filters"
        role="group"
        aria-label="Filter calculators by track"
      >
        <button
          type="button"
          aria-pressed={category === "all"}
          onClick={() => setCategory("all")}
        >
          All tools ({studyToolCatalog.length})
        </button>
        {studyToolCategories.map((item) => {
          const count = studyToolCatalog.filter(
            (tool) => tool.category === item.id,
          ).length;
          return (
            <button
              key={item.id}
              type="button"
              aria-pressed={category === item.id}
              onClick={() => setCategory(item.id)}
            >
              {item.label} ({count})
            </button>
          );
        })}
      </div>
      {activeCourseFilter && (
        <div
          className="notice track-filter-banner course-filter-banner"
          role="status"
        >
          <p>
            Filtered to course: <strong>{activeCourseTitle}</strong> (
            {courseFilteredTools?.length ?? 0}{" "}
            {(courseFilteredTools?.length ?? 0) === 1 ? "tool" : "tools"})
          </p>
          <div className="track-filter-banner-actions">
            <a href={`#/course/${encodeURIComponent(activeCourseFilter)}`}>
              Back to course
            </a>
            <button
              type="button"
              onClick={() => {
                setActiveCourseFilter(null);
                removeHashQueryParam("course", "/tools", selectedMeta.id);
                searchInputRef.current?.focus();
              }}
            >
              Show all study tools
            </button>
          </div>
        </div>
      )}
      {selectedTrack && (
        <div className="notice track-filter-banner" role="status">
          <p>
            Filtered to degree track: <strong>{selectedTrack.title}</strong> (
            {selectedTrackToolCount}{" "}
            {selectedTrackToolCount === 1 ? "tool" : "tools"})
          </p>
          <div className="track-filter-banner-actions">
            <a href={`#/courses?track=${encodeURIComponent(selectedTrack.id)}`}>
              View track in catalog
            </a>
            <button
              type="button"
              onClick={() => {
                setSelectedTrackId("all");
                removeHashQueryParam("track", "/tools", selectedMeta.id);
                (trackSelectRef.current ?? searchInputRef.current)?.focus();
              }}
            >
              Clear track filter
            </button>
          </div>
        </div>
      )}
      {visibleTools.length > 0 && (
        <>
          <a
            className="skip-inline-link"
            href="#active-study-tool"
            onClick={(event) => {
              event.preventDefault();
              focusActiveToolHeading();
            }}
          >
            Skip to active calculator
          </a>
          <nav
            className="tabs study-tool-navigation"
            aria-label="Scientific calculators"
          >
            {visibleTools.map((tool) => {
              const linkParams = new URLSearchParams();
              if (activeCourseFilter) {
                linkParams.set("course", activeCourseFilter);
              }
              if (selectedTrack) {
                linkParams.set("track", selectedTrack.id);
              }
              const linkQuery = linkParams.toString();
              return (
                <a
                  key={tool.id}
                  href={`#/tools/${encodeURIComponent(tool.id)}${linkQuery ? `?${linkQuery}` : ""}`}
                  aria-current={
                    selectedMeta.id === tool.id ? "page" : undefined
                  }
                >
                  {tool.title}
                </a>
              );
            })}
          </nav>
        </>
      )}
      {visibleTools.length === 0 ? (
        <div className="empty-filter-state">
          <p className="muted" role="status">
            No study tools match{" "}
            {normalizedQuery ? `“${query.trim()}”` : "the current filter"}
            {activeCourseTitle ? ` in ${activeCourseTitle}` : ""}
            {selectedTrack ? ` in ${selectedTrack.title}` : ""}
            {category !== "all" ? ` in ${activeCategoryLabel}` : ""}. Clear the
            search or switch tracks to browse all {studyToolCatalog.length}{" "}
            calculators.
          </p>
          <button
            type="button"
            className="catalog-clear-filters"
            onClick={handleClearFilters}
          >
            Clear filters
          </button>
        </div>
      ) : !selectedInVisible ? (
        <p className="muted" role="status">
          Showing {visibleTools.length} calculator
          {visibleTools.length === 1 ? "" : "s"}
          {activeCourseTitle ? ` in ${activeCourseTitle}` : ""}
          {selectedTrack ? ` in ${selectedTrack.title}` : ""}
          {category !== "all" ? ` in ${activeCategoryLabel}` : ""}
          {normalizedQuery ? ` matching “${query.trim()}”` : ""}. Select a
          calculator above to switch from {selectedMeta.title}.
        </p>
      ) : null}
      {selectedTool && activeChunkModule ? (
        <Calculator
          key={`${selectedTool.id}:${calculatorQuery}`}
          tool={selectedTool}
          categoryModule={activeChunkModule}
          initialQuery={calculatorQuery}
          headingRef={activeHeadingRef}
        />
      ) : missingSelectedTool ? (
        <section
          className="card study-calculator"
          aria-labelledby="active-study-tool"
        >
          <h2 id="active-study-tool" ref={statusHeadingRef} tabIndex={-1}>
            {selectedMeta.title}
          </h2>
          <p role="alert" className="error">
            This calculator definition is currently unavailable. Try another
            calculator or reload the page.
          </p>
          <div className="actions">
            <button type="button" onClick={() => window.location.reload()}>
              Reload page
            </button>
          </div>
        </section>
      ) : activeLoadError ? (
        <section
          className="card study-calculator"
          aria-labelledby="active-study-tool"
          aria-busy={isRetrying ? "true" : undefined}
        >
          <h2 id="active-study-tool" ref={statusHeadingRef} tabIndex={-1}>
            {selectedMeta.title}
          </h2>
          <p role="alert" className="error">
            {activeLoadError}
          </p>
          {isRetrying && (
            <p className="muted" role="status">
              Loading {selectedMeta.title} calculator…
            </p>
          )}
          <div className="actions">
            <button
              type="button"
              disabled={isRetrying}
              onClick={() => {
                setRetryingChunk(selectedChunkKey);
                setRetryNonce((count) => count + 1);
                statusHeadingRef.current?.focus();
              }}
            >
              {isRetrying ? "Retrying…" : "Retry"}
            </button>
            <button type="button" onClick={() => window.location.reload()}>
              Reload page
            </button>
          </div>
        </section>
      ) : (
        <section
          className="card study-calculator"
          aria-busy="true"
          aria-labelledby="active-study-tool"
        >
          <h2 id="active-study-tool" ref={statusHeadingRef} tabIndex={-1}>
            {selectedMeta.title}
          </h2>
          <p className="muted" role="status">
            Loading {selectedMeta.title} calculator…
          </p>
        </section>
      )}
      <section className="card">
        <h2>Related courses</h2>
        <ul>
          {selectedMeta.courseIds.map((id) => {
            const course = courses.find((item) => item.id === id);
            return course ? (
              <li key={id}>
                <a href={`#/course/${encodeURIComponent(id)}`}>
                  {course.title}
                </a>
              </li>
            ) : null;
          })}
        </ul>
      </section>
    </>
  );
}

const Calculator = memo(function Calculator({
  tool,
  categoryModule,
  initialQuery,
  headingRef,
}: {
  tool: StudyTool;
  categoryModule: StudyToolCategoryModule;
  initialQuery?: string;
  headingRef?: RefObject<HTMLHeadingElement | null>;
}) {
  const [initialState] = useState(() =>
    resolveInitialToolState(tool, categoryModule.calculate, initialQuery),
  );
  const [input, setInput] = useState(initialState.input);
  const [result, setResult] = useState<StudyToolResult | null>(
    initialState.result,
  );
  const [error, setError] = useState(initialState.error);
  const [baseline, setBaseline] = useState<PinnedBaseline | null>(null);
  const [baselineNotice, setBaselineNotice] = useState("");
  const [baselineNoticeVisible, setBaselineNoticeVisible] = useState(false);
  const lastBaselineNoticeRef = useRef("");
  const pinButtonRef = useRef<HTMLButtonElement>(null);
  const calculateButtonRef = useRef<HTMLButtonElement>(null);
  const pendingClearFocusRef = useRef(false);
  const compareCaptionId = useId();
  const curve = useMemo(
    () => (result ? categoryModule.buildCurve(tool, input) : null),
    [result, categoryModule, tool, input],
  );
  const activeBaseline = useMemo(() => {
    if (!baseline || baseline.toolId !== tool.id) return null;
    if (baseline.curve && curve && !curvesShareAxes(baseline.curve, curve)) {
      return null;
    }
    return baseline;
  }, [baseline, tool.id, curve]);

  function announceBaseline(message: string) {
    let next = message;
    if (next && next === lastBaselineNoticeRef.current) {
      next += "\u00A0";
    }
    lastBaselineNoticeRef.current = next;
    setBaselineNotice(next);
  }

  useEffect(() => {
    if (baseline && !activeBaseline) {
      const axisChanged = baseline.toolId === tool.id;
      setBaseline(null);
      if (axisChanged) {
        setBaselineNoticeVisible(true);
        announceBaseline("Pinned baseline cleared because plot axes changed.");
      }
    }
  }, [baseline, activeBaseline, tool.id]);

  useEffect(() => {
    if (!pendingClearFocusRef.current || activeBaseline) return;
    pendingClearFocusRef.current = false;
    (pinButtonRef.current ?? calculateButtonRef.current)?.focus();
  }, [activeBaseline]);

  const comparisonRows = useMemo(
    () =>
      result && activeBaseline && resultsDiffer(activeBaseline.outputs, result)
        ? buildComparisonRows(activeBaseline.outputs, result)
        : null,
    [result, activeBaseline],
  );

  function handlePinBaseline() {
    if (!result) return;
    const isUpdate = activeBaseline !== null;
    setBaseline({
      toolId: tool.id,
      curve,
      outputs: result.map((item) => ({ ...item })),
      summary: summarizeToolInputs(tool, input),
    });
    setBaselineNoticeVisible(false);
    announceBaseline(isUpdate ? "Baseline updated." : "Baseline pinned.");
  }

  function handleClearBaseline() {
    pendingClearFocusRef.current = true;
    setBaseline(null);
    setBaselineNoticeVisible(false);
    announceBaseline("Pinned baseline cleared.");
  }

  return (
    <section
      className="card study-calculator"
      aria-labelledby="active-study-tool"
    >
      <h2 id="active-study-tool" ref={headingRef} tabIndex={-1}>
        {tool.title}
      </h2>
      <p>{tool.description}</p>
      <ToolEquation equation={tool.equation} equationTex={tool.equationTex} />
      <form
        noValidate
        onSubmit={(event) => {
          event.preventDefault();
          setError("");
          setResult(null);
          try {
            setResult(categoryModule.calculate(tool, input));
          } catch (reason) {
            setError(
              reason instanceof Error ? reason.message : "Check the inputs.",
            );
          }
        }}
      >
        <div className="input-grid">
          {tool.fields.map((field) => (
            <label key={field.id} htmlFor={`${tool.id}-${field.id}`}>
              {field.label}
              <input
                id={`${tool.id}-${field.id}`}
                type="number"
                step="any"
                min={field.minimum}
                max={field.maximum}
                required
                value={input[field.id]}
                onChange={(event) => {
                  setInput((previous) => ({
                    ...previous,
                    [field.id]: event.target.value,
                  }));
                  setResult(null);
                  setError("");
                  if (baselineNoticeVisible) {
                    setBaselineNoticeVisible(false);
                    setBaselineNotice("");
                    lastBaselineNoticeRef.current = "";
                  }
                }}
              />
            </label>
          ))}
          {tool.controls?.map((control) => (
            <label key={control.id} htmlFor={`${tool.id}-${control.id}`}>
              {control.label}
              <select
                id={`${tool.id}-${control.id}`}
                value={input[control.id]}
                onChange={(event) => {
                  setInput((previous) => ({
                    ...previous,
                    [control.id]: event.target.value,
                  }));
                  setResult(null);
                  setError("");
                  if (baselineNoticeVisible) {
                    setBaselineNoticeVisible(false);
                    setBaselineNotice("");
                    lastBaselineNoticeRef.current = "";
                  }
                }}
              >
                {control.options.map((option) => (
                  <option key={option.value} value={option.value}>
                    {option.label}
                  </option>
                ))}
              </select>
            </label>
          ))}
        </div>
        <div className="actions">
          <button ref={calculateButtonRef} className="primary" type="submit">
            Calculate
          </button>
          <button
            type="button"
            onClick={() => {
              const hadBaseline = baseline !== null;
              setInput(defaultToolInputs(tool));
              setResult(null);
              setError("");
              setBaseline(null);
              setBaselineNoticeVisible(false);
              if (hadBaseline) {
                announceBaseline("Pinned baseline cleared.");
              } else if (baselineNoticeVisible) {
                setBaselineNotice("");
                lastBaselineNoticeRef.current = "";
              }
            }}
          >
            Reset example
          </button>
          {result && (
            <button
              ref={pinButtonRef}
              type="button"
              onClick={handlePinBaseline}
            >
              {activeBaseline ? "Update baseline" : "Pin baseline"}
            </button>
          )}
          {activeBaseline && (
            <button type="button" onClick={handleClearBaseline}>
              Clear baseline
            </button>
          )}
          <CopyPresetLinkButton tool={tool} input={input} />
        </div>
        {error && (
          <p role="alert" className="error">
            {error}
          </p>
        )}
        <div role="status">
          {result && (
            <dl className="tool-results">
              {result.map((item) => (
                <div key={item.label}>
                  <dt>{item.label}</dt>
                  <dd>{formatToolOutputValue(item.value, item.unit)}</dd>
                </div>
              ))}
            </dl>
          )}
          {result &&
            tool.controls?.map((control) => {
              const option = control.options.find(
                (item) => item.value === input[control.id],
              );
              return option ? (
                <p key={control.id}>{option.resultNote}</p>
              ) : null;
            })}
        </div>
        <p
          className={
            baselineNoticeVisible
              ? "muted baseline-pinned-note baseline-status"
              : "sr-only baseline-status"
          }
          aria-live="polite"
          aria-atomic="true"
        >
          {baselineNotice}
        </p>
        {activeBaseline && !comparisonRows && (
          <p className="muted baseline-pinned-note">
            Baseline pinned
            {activeBaseline.summary ? ` (${activeBaseline.summary})` : ""}.
            Change an input and select Calculate to compare.
          </p>
        )}
        {comparisonRows && activeBaseline && (
          <div
            className="table-scroll baseline-compare"
            tabIndex={0}
            role="region"
            aria-labelledby={compareCaptionId}
          >
            <table className="baseline-compare-table">
              <caption id={compareCaptionId}>
                Comparison against pinned baseline
                {activeBaseline.summary ? ` (${activeBaseline.summary})` : ""}
              </caption>
              <thead>
                <tr>
                  <th scope="col">Metric</th>
                  <th scope="col">Pinned baseline</th>
                  <th scope="col">Current</th>
                </tr>
              </thead>
              <tbody>
                {comparisonRows.map((row) => (
                  <tr key={row.label}>
                    <th scope="row">{row.label}</th>
                    <td>{row.baselineValue}</td>
                    <td>{row.currentValue}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        {result && (
          <StudyToolChart
            toolId={tool.id}
            curve={curve}
            baselineCurve={activeBaseline?.curve ?? null}
          />
        )}
      </form>
      <h3>Model assumptions</h3>
      <p>{tool.assumptions}</p>
      <p className="muted">
        Calculator scratch work is not submitted or graded.
      </p>
    </section>
  );
});
