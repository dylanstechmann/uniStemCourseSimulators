import { useEffect, useId, useMemo, useRef, useState } from "react";
import { api, errorMessage, isAbortError } from "../api";
import type { Appeal, Attempt, PracticeAssessment, Question } from "../types";
import { Assessment } from "./Assessment";

type QuestionTypeFilter = "all" | Question["type"];

const QUESTION_TYPES: readonly Question["type"][] = [
  "single_choice",
  "multiple_select",
  "numeric",
  "symbolic",
  "structured",
  "data_interpretation",
  "graph",
  "file_upload",
];

const QUESTION_TYPE_LABELS: Record<Question["type"], string> = {
  single_choice: "Single choice",
  multiple_select: "Multiple select",
  numeric: "Numeric",
  symbolic: "Symbolic expression",
  structured: "Structured response",
  data_interpretation: "Data interpretation",
  graph: "Graph",
  file_upload: "File upload",
};

export function questionTypeLabel(type: Question["type"]): string {
  return QUESTION_TYPE_LABELS[type] ?? type.replaceAll("_", " ");
}

function matchesAttempt(
  attempt: Attempt,
  question: Question,
  contentVersion: string,
): boolean {
  return (
    attempt.question_id === question.id &&
    attempt.content_version === contentVersion &&
    (attempt.response.variant_id ?? null) === (question.variant_id ?? null)
  );
}

export function PracticeAssessmentView({
  courseId,
  assessmentId,
  enabled,
  attempts,
  focusHeadingToken = 0,
  onSubmit,
  onAppeal,
  onClose,
}: {
  courseId: string;
  assessmentId: string;
  enabled: boolean;
  attempts: Attempt[];
  focusHeadingToken?: number;
  onSubmit: (
    questionId: string,
    response: string | number | number[] | Record<string, string>,
    unit?: string,
    variantToken?: string | null,
  ) => Promise<Attempt>;
  onAppeal: (attemptId: string, reason: string) => Promise<Appeal>;
  onClose: () => void;
}) {
  const [assessment, setAssessment] = useState<PracticeAssessment | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  const [typeFilter, setTypeFilter] = useState<QuestionTypeFilter>("all");
  const [unattemptedOnly, setUnattemptedOnly] = useState(false);
  const headingRef = useRef<HTMLHeadingElement>(null);
  const queryInputRef = useRef<HTMLInputElement>(null);
  const handledFocusTokenRef = useRef(0);
  const queryId = useId();
  const typeFilterId = useId();

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setAssessment(null);
    setError("");
    setQuery("");
    setTypeFilter("all");
    setUnattemptedOnly(false);
    api
      .practiceAssessment(courseId, assessmentId, {
        signal: controller.signal,
      })
      .then((data) => {
        if (!controller.signal.aborted) setAssessment(data);
      })
      .catch((reason) => {
        if (!controller.signal.aborted && !isAbortError(reason)) {
          setError(errorMessage(reason));
        }
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false);
      });
    return () => {
      controller.abort();
    };
  }, [courseId, assessmentId]);

  useEffect(() => {
    if (
      focusHeadingToken > 0 &&
      focusHeadingToken !== handledFocusTokenRef.current &&
      !loading
    ) {
      handledFocusTokenRef.current = focusHeadingToken;
      headingRef.current?.focus();
    }
  }, [focusHeadingToken, loading]);

  const questions = useMemo(
    () => assessment?.questions ?? [],
    [assessment?.questions],
  );
  const presentTypes = useMemo(() => {
    const present = new Set(questions.map((question) => question.type));
    return QUESTION_TYPES.filter((type) => present.has(type));
  }, [questions]);
  const attemptedQuestionIds = useMemo(() => {
    const ids = new Set<string>();
    if (!assessment) return ids;
    for (const question of questions) {
      if (
        attempts.some((attempt) =>
          matchesAttempt(attempt, question, assessment.content_version),
        )
      ) {
        ids.add(question.id);
      }
    }
    return ids;
  }, [assessment, questions, attempts]);
  const normalizedQuery = query.trim().toLowerCase();
  const visibleQuestionIds = useMemo(() => {
    const ids = new Set<string>();
    for (const question of questions) {
      if (typeFilter !== "all" && question.type !== typeFilter) continue;
      if (unattemptedOnly && attemptedQuestionIds.has(question.id)) continue;
      if (normalizedQuery) {
        const inPrompt = question.prompt
          .toLowerCase()
          .includes(normalizedQuery);
        const inObjective = question.learning_objective_ids.some((id) =>
          id.toLowerCase().includes(normalizedQuery),
        );
        if (!inPrompt && !inObjective) continue;
      }
      ids.add(question.id);
    }
    return ids;
  }, [
    questions,
    typeFilter,
    unattemptedOnly,
    attemptedQuestionIds,
    normalizedQuery,
  ]);
  const hasFilters =
    normalizedQuery !== "" || typeFilter !== "all" || unattemptedOnly;
  const totalCount = questions.length;
  const visibleCount = visibleQuestionIds.size;

  function clearFilters() {
    setQuery("");
    setTypeFilter("all");
    setUnattemptedOnly(false);
    queryInputRef.current?.focus();
  }

  return (
    <section
      className="card practice-assessment-set"
      aria-labelledby="practice-set-title"
    >
      <div className="section-heading">
        <div>
          <span className="eyebrow">Ungraded cumulative practice</span>
          <h2 id="practice-set-title" ref={headingRef} tabIndex={-1}>
            {assessment?.title ??
              (loading ? "Loading practice set…" : "Practice set")}
          </h2>
        </div>
        <button type="button" onClick={onClose}>
          Close practice set
        </button>
      </div>
      <p className="notice">
        This is a self-paced review of publicly answer-bearing practice items.
        It is not a midterm or other summative exam. Each response is graded as
        formative practice and may show feedback immediately.
      </p>
      {assessment && (
        <p className="muted">
          {assessment.questions.length} questions · {assessment.points} practice
          points · course content v{assessment.content_version}
        </p>
      )}
      {error && (
        <p role="alert" className="error">
          {error}
        </p>
      )}
      {assessment && totalCount > 0 && (
        <section
          className="practice-filters"
          aria-label="Filter practice questions"
        >
          <div className="practice-filter-field">
            <label htmlFor={queryId}>Search practice questions</label>
            <input
              ref={queryInputRef}
              id={queryId}
              type="search"
              value={query}
              maxLength={200}
              placeholder="Try a prompt or objective ID"
              onChange={(event) => setQuery(event.currentTarget.value)}
            />
          </div>
          <div className="practice-filter-field">
            <label htmlFor={typeFilterId}>Question type</label>
            <select
              id={typeFilterId}
              value={typeFilter}
              onChange={(event) =>
                setTypeFilter(event.currentTarget.value as QuestionTypeFilter)
              }
            >
              <option value="all">All question types</option>
              {presentTypes.map((type) => (
                <option key={type} value={type}>
                  {questionTypeLabel(type)}
                </option>
              ))}
            </select>
          </div>
          <div className="practice-filter-actions">
            <button
              type="button"
              aria-pressed={unattemptedOnly}
              onClick={() => setUnattemptedOnly((previous) => !previous)}
            >
              Unattempted only
            </button>
            {hasFilters && (
              <button type="button" onClick={clearFilters}>
                Clear filters
              </button>
            )}
          </div>
          <p
            className="muted practice-filter-count"
            role="status"
            aria-live="polite"
            aria-atomic="true"
          >
            {hasFilters
              ? `Showing ${visibleCount} of ${totalCount} questions`
              : `Showing all ${totalCount} ${totalCount === 1 ? "question" : "questions"}`}
          </p>
        </section>
      )}
      {assessment && totalCount > 0 && visibleCount === 0 && (
        <p className="notice practice-filter-empty">
          No practice questions match the current filters. Clear filters to
          review all {totalCount} questions.
        </p>
      )}
      {assessment?.questions.map((question, index) => {
        const previousAttempt = [...attempts]
          .reverse()
          .find((attempt) =>
            matchesAttempt(attempt, question, assessment.content_version),
          );
        return (
          <div
            key={question.id}
            className="practice-set-item"
            hidden={!visibleQuestionIds.has(question.id)}
          >
            <h3>
              Question {index + 1} of {assessment.questions.length}
            </h3>
            <Assessment
              question={question}
              enabled={enabled}
              previousAttempt={previousAttempt}
              onSubmit={(response, unit, variantToken) =>
                onSubmit(question.id, response, unit, variantToken)
              }
              onAppeal={onAppeal}
            />
          </div>
        );
      })}
    </section>
  );
}
