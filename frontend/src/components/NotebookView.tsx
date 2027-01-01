import { useCallback, useEffect, useRef, useState } from "react";
import { api, errorMessage, isAbortError } from "../api";
import { downloadTextFile } from "../downloadFile";
import type { CourseSummary, NotebookNote, NotebookPage } from "../types";

const pageSize = 50;

function buildNotebookMarkdown(
  items: NotebookNote[],
  filterSummary: string | null,
): string {
  const lines: string[] = [
    "# uniStemCourseSimulators — Private Study Notes",
    "",
    "> Private study notes exported from your session. Notes are ungraded personal study records.",
    "",
  ];
  if (filterSummary) {
    lines.push(`- **Filter:** ${filterSummary}`);
  }
  lines.push(`- **Exported notes:** ${items.length}`, "");
  for (const note of items) {
    lines.push(
      `## ${note.course_title} — ${note.lesson_title}`,
      "",
      `- **Course ID:** \`${note.course_id}\``,
      `- **Lesson ID:** \`${note.lesson_id}\``,
      `- **Saved:** ${note.updated_at}`,
      "",
      note.body,
      "",
    );
  }
  return `${lines.join("\n").trimEnd()}\n`;
}

export function NotebookView({
  hasSession,
  courses,
  needsVersionReview,
}: {
  hasSession: boolean;
  courses: CourseSummary[];
  needsVersionReview: boolean;
}) {
  const [query, setQuery] = useState("");
  const [courseId, setCourseId] = useState("");
  const [offset, setOffset] = useState(0);
  const [page, setPage] = useState<NotebookPage | null>(null);
  const [error, setError] = useState("");
  const [errorCount, setErrorCount] = useState(0);
  const [loading, setLoading] = useState(false);
  const [retrying, setRetrying] = useState(false);
  const [exportFeedback, setExportFeedback] = useState<{
    state: "idle" | "downloaded" | "failed";
    message: string;
  }>({ state: "idle", message: "" });
  const lastExportMessageRef = useRef("");
  const queryInputRef = useRef<HTMLInputElement>(null);
  const resultsCountRef = useRef<HTMLParagraphElement>(null);
  const errorRetryButtonRef = useRef<HTMLButtonElement>(null);
  const abortRef = useRef<AbortController | null>(null);
  const timerRef = useRef<number | null>(null);
  const retryingRef = useRef(false);
  const pendingRetryFocusRef = useRef(false);
  const pendingPaginationFocusRef = useRef(false);
  const pendingPostLoadFocusRef = useRef<"results" | "retry" | null>(null);

  const cancelPendingRequest = useCallback(() => {
    if (timerRef.current !== null) {
      window.clearTimeout(timerRef.current);
      timerRef.current = null;
    }
    abortRef.current?.abort();
    abortRef.current = null;
  }, []);

  const executeFetch = useCallback(
    (
      targetQuery: string,
      targetCourseId: string,
      targetOffset: number,
      isRetry: boolean,
    ) => {
      const controller = new AbortController();
      abortRef.current = controller;
      api
        .notebook(targetQuery, targetCourseId || undefined, targetOffset, {
          signal: controller.signal,
        })
        .then((result) => {
          if (controller.signal.aborted) return;
          const active = document.activeElement;
          const shouldRestoreRetryFocus =
            isRetry &&
            pendingRetryFocusRef.current &&
            (!active ||
              active === document.body ||
              active === errorRetryButtonRef.current);
          if (targetOffset > 0 && result.items.length === 0) {
            // Notes may have changed since the learner opened the previous page.
            const lastPage = Math.max(
              0,
              Math.ceil(result.total / pageSize) - 1,
            );
            pendingRetryFocusRef.current = false;
            if (shouldRestoreRetryFocus) {
              pendingPaginationFocusRef.current = true;
            }
            retryingRef.current = false;
            setRetrying(false);
            setOffset(Math.min(lastPage * pageSize, targetOffset - pageSize));
            return;
          }
          pendingRetryFocusRef.current = false;
          if (
            shouldRestoreRetryFocus ||
            (pendingPaginationFocusRef.current &&
              (!active || active === document.body))
          ) {
            pendingPostLoadFocusRef.current = "results";
          }
          pendingPaginationFocusRef.current = false;
          retryingRef.current = false;
          setRetrying(false);
          setError("");
          setPage(result);
          setLoading(false);
        })
        .catch((requestError) => {
          if (controller.signal.aborted || isAbortError(requestError)) return;
          const active = document.activeElement;
          const shouldKeepRetryFocus =
            isRetry &&
            pendingRetryFocusRef.current &&
            (!active ||
              active === document.body ||
              active === errorRetryButtonRef.current);
          pendingRetryFocusRef.current = false;
          if (
            shouldKeepRetryFocus ||
            (pendingPaginationFocusRef.current &&
              (!active || active === document.body))
          ) {
            pendingPostLoadFocusRef.current = "retry";
          }
          pendingPaginationFocusRef.current = false;
          retryingRef.current = false;
          setRetrying(false);
          setError(errorMessage(requestError));
          setErrorCount((count) => count + 1);
          setLoading(false);
        });
    },
    [],
  );

  useEffect(() => {
    setExportFeedback({ state: "idle", message: "" });
    cancelPendingRequest();
    retryingRef.current = false;
    pendingRetryFocusRef.current = false;
    setRetrying(false);
    if (!hasSession) {
      pendingPaginationFocusRef.current = false;
      pendingPostLoadFocusRef.current = null;
      setPage(null);
      setError("");
      setLoading(false);
      return;
    }

    setLoading(true);
    setError("");
    timerRef.current = window.setTimeout(() => {
      timerRef.current = null;
      executeFetch(query, courseId, offset, false);
    }, 200);

    return () => {
      cancelPendingRequest();
      retryingRef.current = false;
      pendingRetryFocusRef.current = false;
    };
  }, [hasSession, query, courseId, offset, cancelPendingRequest, executeFetch]);

  useEffect(() => {
    if (loading || !pendingPostLoadFocusRef.current) return;
    const target = pendingPostLoadFocusRef.current;
    pendingPostLoadFocusRef.current = null;
    if (target === "retry" && error) {
      errorRetryButtonRef.current?.focus();
    } else if (target === "results" && !error) {
      resultsCountRef.current?.focus();
    }
  }, [loading, error, page, errorCount]);

  function handleRetry() {
    if (!hasSession || retrying || retryingRef.current) return;
    cancelPendingRequest();
    retryingRef.current = true;
    pendingRetryFocusRef.current = true;
    setRetrying(true);
    setLoading(true);
    executeFetch(query, courseId, offset, true);
  }

  function updateQuery(value: string) {
    pendingPaginationFocusRef.current = false;
    pendingRetryFocusRef.current = false;
    pendingPostLoadFocusRef.current = null;
    setQuery(value);
    setOffset(0);
  }

  function updateCourse(value: string) {
    pendingPaginationFocusRef.current = false;
    pendingRetryFocusRef.current = false;
    pendingPostLoadFocusRef.current = null;
    setCourseId(value);
    setOffset(0);
  }

  const hasFilters = Boolean(query.trim() || courseId);
  const items: NotebookNote[] = page?.items ?? [];
  const total = page?.total ?? 0;
  const displayedOffset = page?.offset ?? offset;
  const noteNoun = total === 1 ? "note" : "notes";
  const countLabel = hasFilters ? "matching" : "saved";
  const resultsCountText =
    total > items.length && items.length > 0
      ? `Showing ${displayedOffset + 1}–${Math.min(displayedOffset + items.length, total)} of ${total} ${countLabel} ${noteNoun}`
      : `${total} ${countLabel} ${noteNoun}`;
  const filterParts: string[] = [];
  if (query.trim()) {
    filterParts.push(`search “${query.trim()}”`);
  }
  if (courseId) {
    const selectedCourse = courses.find((course) => course.id === courseId);
    filterParts.push(`course “${selectedCourse?.title || courseId}”`);
  }
  const filterSummary = filterParts.length > 0 ? filterParts.join(", ") : null;

  function handleDownloadNotes() {
    const markdown = buildNotebookMarkdown(items, filterSummary);
    const ok = downloadTextFile(
      "uni-stem-study-notes.md",
      markdown,
      "text/markdown;charset=utf-8",
      "Study notes Markdown download failed",
    );
    const noun = items.length === 1 ? "note" : "notes";
    let message = ok
      ? `Downloaded ${items.length} ${noun} as Markdown.`
      : "Download failed";
    if (message === lastExportMessageRef.current) {
      message += "\u00A0";
    }
    lastExportMessageRef.current = message;
    setExportFeedback({
      state: ok ? "downloaded" : "failed",
      message,
    });
  }

  return (
    <>
      <span className="eyebrow">Your private study notes</span>
      <h1>My notes</h1>
      {!hasSession ? (
        <p className="notice">
          <a href="#/account">Start a guest session or sign in</a> to search
          your saved lesson notes.
        </p>
      ) : (
        <>
          <p className="lead notebook-intro">
            Search notes saved in your enrolled courses. Search checks note
            text; use the course filter to narrow the results. Notes stay
            private to your session.
          </p>
          {needsVersionReview ? (
            <p className="notice">
              Notes in courses that need an enrollment version review are
              temporarily hidden. Open that course from My learning to review
              the update.
            </p>
          ) : null}
          <section className="card notebook-search" aria-label="Search notes">
            <label htmlFor="notebook-query">Search saved note text</label>
            <input
              ref={queryInputRef}
              id="notebook-query"
              type="search"
              value={query}
              onChange={(event) => updateQuery(event.currentTarget.value)}
              maxLength={200}
              placeholder="Try a term, equation, or question"
            />
            <label htmlFor="notebook-course">Course</label>
            <select
              id="notebook-course"
              value={courseId}
              onChange={(event) => updateCourse(event.currentTarget.value)}
            >
              <option value="">All current courses</option>
              {courses.map((course) => (
                <option key={course.id} value={course.id}>
                  {course.title}
                </option>
              ))}
            </select>
            {hasFilters ? (
              <button
                type="button"
                onClick={() => {
                  pendingPaginationFocusRef.current = false;
                  pendingRetryFocusRef.current = false;
                  pendingPostLoadFocusRef.current = null;
                  setQuery("");
                  setCourseId("");
                  setOffset(0);
                  queryInputRef.current?.focus();
                }}
              >
                Clear filters
              </button>
            ) : null}
          </section>
          <div className="notebook-toolbar">
            <div role="status" aria-live="polite" aria-atomic="true">
              {loading ? (
                <p className="notebook-result-count">Searching notes…</p>
              ) : !error ? (
                <p
                  ref={resultsCountRef}
                  tabIndex={-1}
                  className="notebook-result-count"
                >
                  {resultsCountText}
                </p>
              ) : null}
            </div>
            {!loading && !error && items.length > 0 && (
              <div className="notebook-actions">
                <button type="button" onClick={handleDownloadNotes}>
                  {total > items.length
                    ? "Download visible notes (.md)"
                    : "Download notes (.md)"}
                </button>
                <span
                  className="copy-status"
                  aria-live="polite"
                  aria-atomic="true"
                  data-state={exportFeedback.state}
                >
                  {exportFeedback.message}
                </span>
              </div>
            )}
          </div>
          {error ? (
            <div className="error">
              <p key={errorCount} role="alert">
                {error}
              </p>
              <button
                ref={errorRetryButtonRef}
                type="button"
                aria-disabled={retrying}
                onClick={handleRetry}
              >
                {retrying ? "Retrying…" : "Try again"}
              </button>
            </div>
          ) : null}
          {!loading && !error ? (
            <>
              {items.length ? (
                <div className="notebook-results">
                  {items.map((note) => (
                    <article
                      className="card notebook-entry"
                      key={`${note.course_id}:${note.lesson_id}`}
                    >
                      <div className="section-heading">
                        <div>
                          <span className="eyebrow">{note.course_title}</span>
                          <h2>
                            <a
                              href={`#/course/${encodeURIComponent(note.course_id)}/lesson/${encodeURIComponent(note.lesson_id)}`}
                            >
                              {note.lesson_title}
                            </a>
                          </h2>
                        </div>
                        <time dateTime={note.updated_at}>
                          Saved {new Date(note.updated_at).toLocaleString()}
                        </time>
                      </div>
                      <p className="notebook-body">{note.body}</p>
                    </article>
                  ))}
                </div>
              ) : total === 0 ? (
                <p className="notice">
                  {hasFilters
                    ? "No notes match the current filters. Clear filters to view all saved notes."
                    : courses.length
                      ? "No saved lesson notes yet. Open a lesson in My learning and add a private note."
                      : "Enroll in a course to start saving lesson notes."}
                </p>
              ) : null}
              {total > pageSize ? (
                <nav className="notebook-pagination" aria-label="Note results">
                  <button
                    type="button"
                    onClick={() => {
                      pendingPaginationFocusRef.current = true;
                      setOffset(Math.max(0, offset - pageSize));
                    }}
                    disabled={offset === 0}
                  >
                    Previous notes
                  </button>
                  <span>
                    {offset + 1}–{Math.min(offset + items.length, total)} of{" "}
                    {total}
                  </span>
                  <button
                    type="button"
                    onClick={() => {
                      pendingPaginationFocusRef.current = true;
                      setOffset(offset + pageSize);
                    }}
                    disabled={offset + pageSize >= total}
                  >
                    More notes
                  </button>
                </nav>
              ) : null}
            </>
          ) : null}
        </>
      )}
    </>
  );
}
