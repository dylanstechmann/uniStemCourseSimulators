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
import type { CourseSummary } from "../types";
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

export function StudyTools({
  toolId,
  courses,
}: {
  toolId?: string;
  courses: CourseSummary[];
}) {
  const [category, setCategory] = useState<StudyToolCategory | "all">("all");
  const [query, setQuery] = useState("");
  const searchId = useId();
  const courseTitlesById = useMemo(
    () => new Map(courses.map((course) => [course.id, course.title])),
    [courses],
  );
  const selected =
    studyTools.find((tool) => tool.id === toolId) || studyTools[0];
  const normalizedQuery = query.trim().toLowerCase();
  const visibleTools = useMemo(
    () =>
      studyTools.filter((tool) => {
        if (category !== "all" && tool.category !== category) {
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
    [category, normalizedQuery, courseTitlesById],
  );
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
      <search className="tool-search" aria-label="Search study tools">
        <label htmlFor={searchId}>Search study tools</label>
        <input
          id={searchId}
          type="search"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="e.g. Beer–Lambert, pH, WLC, or biophysics"
        />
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
      {visibleTools.length > 0 && (
        <nav
          className="tabs study-tool-navigation"
          aria-label="Scientific calculators"
        >
          {visibleTools.map((tool) => (
            <a
              key={tool.id}
              href={`#/tools/${tool.id}`}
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
          {category !== "all" ? ` in ${activeCategoryLabel}` : ""}. Clear the
          search or switch tracks to browse all {studyTools.length} calculators.
        </p>
      ) : !selectedInVisible ? (
        <p className="muted" role="status">
          Showing {visibleTools.length} calculator
          {visibleTools.length === 1 ? "" : "s"}
          {category !== "all" ? ` in ${activeCategoryLabel}` : ""}
          {normalizedQuery ? ` matching “${query.trim()}”` : ""}. Select a
          calculator above to switch from {selected.title}.
        </p>
      ) : null}
      <Calculator key={selected.id} tool={selected} />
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

function Calculator({ tool }: { tool: StudyTool }) {
  const defaults = () =>
    Object.fromEntries(
      [...tool.fields, ...(tool.controls ?? [])].map((field) => [
        field.id,
        field.initial,
      ]),
    );
  const [input, setInput] = useState(defaults);
  const [result, setResult] = useState<StudyToolResult | null>(null);
  const [error, setError] = useState("");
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
              setInput(defaults());
              setResult(null);
              setError("");
            }}
          >
            Reset example
          </button>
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
