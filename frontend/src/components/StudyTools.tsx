import {
  lazy,
  memo,
  Suspense,
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
} from "react";
import {
  calculateStudyTool,
  studyToolCategories,
  studyTools,
} from "../studyTools";
import type {
  StudyTool,
  StudyToolCategory,
  StudyToolResult,
} from "../studyTools";
import type { CourseSummary, DegreeTrack } from "../types";
import { StudyToolChart } from "./StudyToolChart";

const MathMarkdown = lazy(() => import("./MathMarkdown"));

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
          {feedback.message ? (
            <span role="status">{feedback.message}</span>
          ) : null}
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
      result: calculateStudyTool(tool, merged),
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
        {feedback.message ? (
          <span role="status">{feedback.message}</span>
        ) : null}
      </span>
    </span>
  );
}

export function StudyTools({
  toolId,
  initialQuery,
  courses,
  degreeTracks = [],
  initialTrackId,
}: {
  toolId?: string;
  initialQuery?: string;
  courses: CourseSummary[];
  degreeTracks?: DegreeTrack[];
  initialTrackId?: string;
}) {
  const initialMatchedTrack = initialTrackId
    ? degreeTracks.find((track) => track.id === initialTrackId)
    : undefined;
  const [category, setCategory] = useState<StudyToolCategory | "all">("all");
  const [query, setQuery] = useState("");
  const [selectedTrackId, setSelectedTrackId] = useState(
    () => initialMatchedTrack?.id ?? "all",
  );
  const lastAppliedInitialTrackRef = useRef<string | undefined>(
    initialMatchedTrack?.id,
  );
  const searchId = useId();
  const trackSelectId = useId();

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
          new Set([
            ...track.foundation_course_ids,
            ...track.core_course_ids,
            ...track.advanced_or_queued_course_ids,
          ]),
        ]),
      ),
    [degreeTracks],
  );
  const trackToolCounts = useMemo(
    () =>
      new Map(
        degreeTracks.map((track) => {
          const trackCourseIds = trackCourseSets.get(track.id) ?? new Set();
          const count = studyTools.filter((tool) =>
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
  const normalizedQuery = query.trim().toLowerCase();
  const visibleTools = useMemo(
    () =>
      studyTools.filter((tool) => {
        if (category !== "all" && tool.category !== category) {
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
          tool.equation,
          tool.id,
          ...tool.courseIds,
          ...tool.courseIds.map((id) => courseTitlesById.get(id) ?? ""),
        ]
          .join(" ")
          .toLowerCase();
        return haystack.includes(normalizedQuery);
      }),
    [category, selectedTrackCourseIds, normalizedQuery, courseTitlesById],
  );
  const selected =
    (toolId
      ? studyTools.find((tool) => tool.id === toolId)
      : visibleTools[0]) || studyTools[0];
  const activeCategoryLabel =
    category === "all"
      ? "All tracks"
      : (studyToolCategories.find((item) => item.id === category)?.label ??
        category);
  const selectedInVisible = visibleTools.some(
    (tool) => tool.id === selected.id,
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
          All tools ({studyTools.length})
        </button>
        {studyToolCategories.map((item) => {
          const count = studyTools.filter(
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
            <button type="button" onClick={() => setSelectedTrackId("all")}>
              Clear track filter
            </button>
          </div>
        </div>
      )}
      {visibleTools.length > 0 && (
        <nav
          className="tabs study-tool-navigation"
          aria-label="Scientific calculators"
        >
          {visibleTools.map((tool) => (
            <a
              key={tool.id}
              href={
                selectedTrack
                  ? `#/tools/${encodeURIComponent(tool.id)}?track=${encodeURIComponent(selectedTrack.id)}`
                  : `#/tools/${tool.id}`
              }
              aria-current={selected.id === tool.id ? "page" : undefined}
            >
              {tool.title}
            </a>
          ))}
        </nav>
      )}
      {visibleTools.length === 0 ? (
        <p className="muted" role="status">
          No study tools match{" "}
          {normalizedQuery ? `“${query.trim()}”` : "the current filter"}
          {selectedTrack ? ` in ${selectedTrack.title}` : ""}
          {category !== "all" ? ` in ${activeCategoryLabel}` : ""}. Clear the
          search or switch tracks to browse all {studyTools.length} calculators.
        </p>
      ) : !selectedInVisible ? (
        <p className="muted" role="status">
          Showing {visibleTools.length} calculator
          {visibleTools.length === 1 ? "" : "s"}
          {selectedTrack ? ` in ${selectedTrack.title}` : ""}
          {category !== "all" ? ` in ${activeCategoryLabel}` : ""}
          {normalizedQuery ? ` matching “${query.trim()}”` : ""}. Select a
          calculator above to switch from {selected.title}.
        </p>
      ) : null}
      <Calculator
        key={`${selected.id}:${initialQuery ?? ""}`}
        tool={selected}
        initialQuery={initialQuery}
      />
      <section className="card">
        <h2>Related courses</h2>
        <ul>
          {selected.courseIds.map((id) => {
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

function Calculator({
  tool,
  initialQuery,
}: {
  tool: StudyTool;
  initialQuery?: string;
}) {
  const [initialState] = useState(() =>
    resolveInitialToolState(tool, initialQuery),
  );
  const [input, setInput] = useState(initialState.input);
  const [result, setResult] = useState<StudyToolResult | null>(
    initialState.result,
  );
  const [error, setError] = useState(initialState.error);
  return (
    <section
      className="card study-calculator"
      aria-labelledby={`tool-${tool.id}`}
    >
      <h2 id={`tool-${tool.id}`}>{tool.title}</h2>
      <p>{tool.description}</p>
      <ToolEquation equation={tool.equation} equationTex={tool.equationTex} />
      <form
        noValidate
        onSubmit={(event) => {
          event.preventDefault();
          setError("");
          setResult(null);
          try {
            setResult(calculateStudyTool(tool, input));
          } catch (error) {
            setError(
              error instanceof Error ? error.message : "Check the inputs.",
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
          <button className="primary" type="submit">
            Calculate
          </button>
          <button
            type="button"
            onClick={() => {
              setInput(defaultToolInputs(tool));
              setResult(null);
              setError("");
            }}
          >
            Reset example
          </button>
          <CopyPresetLinkButton tool={tool} input={input} />
        </div>
        {error && (
          <p role="alert" className="error">
            {error}
          </p>
        )}
        <div role="status" aria-live="polite">
          {result && (
            <dl className="tool-results">
              {result.map((item) => (
                <div key={item.label}>
                  <dt>{item.label}</dt>
                  <dd>
                    {Number(item.value.toPrecision(6)).toString()}
                    {item.unit ? ` ${item.unit}` : ""}
                  </dd>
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
        {result && <StudyToolChart tool={tool} input={input} />}
      </form>
      <h3>Model assumptions</h3>
      <p>{tool.assumptions}</p>
      <p className="muted">
        Calculator scratch work is not submitted or graded.
      </p>
    </section>
  );
}
