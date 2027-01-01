import { useEffect, useRef, useState } from "react";
import { api, errorMessage, isAbortError } from "../api";
import type { Appeal, Attempt, PracticeAssessment } from "../types";
import { Assessment } from "./Assessment";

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
  const headingRef = useRef<HTMLHeadingElement>(null);
  const handledFocusTokenRef = useRef(0);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setAssessment(null);
    setError("");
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
      {assessment?.questions.map((question, index) => {
        const previousAttempt = [...attempts]
          .reverse()
          .find(
            (attempt) =>
              attempt.question_id === question.id &&
              attempt.content_version === assessment.content_version &&
              (attempt.response.variant_id ?? null) ===
                (question.variant_id ?? null),
          );
        return (
          <div key={question.id} className="practice-set-item">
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
