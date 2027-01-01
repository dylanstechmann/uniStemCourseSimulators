import { useEffect, useRef, useState, type FormEvent } from "react";
import { api, errorMessage, isAbortError } from "../api";
import {
  countLexicalSignificantFigures,
  isNumericUnitRequired,
} from "../questionValidation";
import type {
  AssessmentAnswer,
  GradedAssessment as GradedAssessmentData,
  GradedSubmissionAppeal,
  GradedSubmission,
  Question,
} from "../types";
import {
  FileUploadInput,
  GraphResponse,
  SymbolicExpressionInput,
  fileAsBase64,
  normalizeObjectResponse,
} from "./QuestionInputShared";
import { SignificantFigureCounter } from "./SignificantFigureCounter";

function textValue(answer: AssessmentAnswer | undefined) {
  return typeof answer?.response === "string" ? answer.response : "";
}

function objectValue(answer: AssessmentAnswer | undefined) {
  return answer?.response &&
    typeof answer.response === "object" &&
    !Array.isArray(answer.response)
    ? answer.response
    : {};
}

function normalizeGradedAnswer(
  question: Question,
  answer: AssessmentAnswer | undefined,
): AssessmentAnswer | null {
  const response = answer?.response;
  if (response === undefined || response === "") return null;
  if (typeof response === "string") {
    const trimmed = response.trim();
    if (!trimmed) return null;
    if (question.type === "numeric") {
      return {
        response: trimmed,
        unit: answer?.unit?.trim() || undefined,
      };
    }
    return { response: trimmed };
  }
  if (Array.isArray(response)) {
    return response.length > 0 ? { response } : null;
  }
  if (typeof response === "object") {
    const cleaned = normalizeObjectResponse(response);
    return Object.keys(cleaned).length > 0 ? { response: cleaned } : null;
  }
  return { response };
}

function focusQuestionControl(
  question: Question,
  target: "default" | "unit" = "default",
) {
  if (target === "unit") {
    document.getElementById(`graded-${question.id}-unit`)?.focus();
    return;
  }
  if (question.type === "numeric" || question.type === "symbolic") {
    document.getElementById(`graded-${question.id}-answer`)?.focus();
    return;
  }
  if (question.type === "file_upload") {
    document.getElementById(`graded-${question.id}-file`)?.focus();
    return;
  }
  if (
    (question.type === "structured" ||
      question.type === "data_interpretation") &&
    question.response_fields?.length
  ) {
    document
      .getElementById(`graded-${question.id}-${question.response_fields[0].id}`)
      ?.focus();
    return;
  }
  if (question.type === "graph" && question.graph_spec?.points.length) {
    document
      .getElementById(
        `graded-${question.id}-${question.graph_spec.points[0].id}-x`,
      )
      ?.focus();
    return;
  }
  document
    .getElementById(`graded-question-${question.id}`)
    ?.querySelector<HTMLElement>("input, select, textarea")
    ?.focus();
}

function GradedQuestion({
  question,
  questionNumber,
  answer,
  fileError,
  showAllValidation,
  disabled,
  onChange,
  onFileChange,
  onFileErrorChange,
}: {
  question: Question;
  questionNumber: number;
  answer?: AssessmentAnswer;
  fileError: string;
  showAllValidation: boolean;
  disabled: boolean;
  onChange: (value: AssessmentAnswer) => void;
  onFileChange: (file: File | null) => void;
  onFileErrorChange: (message: string) => void;
}) {
  const response = answer?.response;
  const checked = Array.isArray(response) ? response : [];
  const fields = objectValue(answer);
  const rawText = textValue(answer);

  const numericSigFigs =
    question.type === "numeric" && question.significant_figures
      ? countLexicalSignificantFigures(rawText, Boolean(question.unit))
      : null;
  const unitRequired = isNumericUnitRequired(question);
  const showNumericAnswerError =
    question.type === "numeric" && showAllValidation && !rawText.trim();
  const showUnitError =
    question.type === "numeric" &&
    unitRequired &&
    showAllValidation &&
    !(answer?.unit ?? "").trim();

  return (
    <fieldset
      id={`graded-question-${question.id}`}
      className="assessment card"
      disabled={disabled}
    >
      <legend>
        <span className="muted">Question {questionNumber} · </span>
        {question.prompt}{" "}
        <span className="muted">· {question.points} points</span>
      </legend>
      {question.type === "single_choice" ? (
        <div className="choices">
          {question.options.map((option, index) => (
            <label className="choice" key={index}>
              <input
                type="radio"
                name={`graded-${question.id}`}
                checked={response === index}
                onChange={() => onChange({ response: index })}
              />
              <span>{option}</span>
            </label>
          ))}
        </div>
      ) : question.type === "multiple_select" ? (
        <>
          <p className="muted">
            Select all that apply. The stated scoring policy is applied to this
            saved attempt.
          </p>
          <div className="choices">
            {question.options.map((option, index) => (
              <label className="choice" key={index}>
                <input
                  type="checkbox"
                  checked={checked.includes(index)}
                  onChange={() =>
                    onChange({
                      response: checked.includes(index)
                        ? checked.filter((item) => item !== index)
                        : [...checked, index].sort((a, b) => a - b),
                    })
                  }
                />
                <span>{option}</span>
              </label>
            ))}
          </div>
        </>
      ) : question.type === "numeric" ? (
        <div className="input-grid">
          <div>
            <label htmlFor={`graded-${question.id}-answer`}>
              Numerical answer
            </label>
            <input
              id={`graded-${question.id}-answer`}
              name={`graded-${question.id}-answer`}
              value={rawText}
              onChange={(event) =>
                onChange({ response: event.target.value, unit: answer?.unit })
              }
              maxLength={1000}
              autoComplete="off"
              inputMode="text"
              spellCheck={false}
              aria-invalid={showNumericAnswerError ? "true" : "false"}
              aria-describedby={
                question.significant_figures
                  ? `graded-${question.id}-precision-help`
                  : undefined
              }
            />
            {numericSigFigs !== null ? (
              <SignificantFigureCounter count={numericSigFigs} />
            ) : null}
            {question.significant_figures ? (
              <small id={`graded-${question.id}-precision-help`}>
                Report exactly {question.significant_figures} significant
                figures.{" "}
                {question.unit
                  ? unitRequired
                    ? "Include the unit requested for this quantity."
                    : `Unit is optional (expected: ${question.unit}).`
                  : "Enter the value only."}
              </small>
            ) : null}
          </div>
          {question.unit && (
            <div>
              <label htmlFor={`graded-${question.id}-unit`}>
                {unitRequired
                  ? "Unit"
                  : `Unit (optional — expected: ${question.unit})`}
              </label>
              <input
                id={`graded-${question.id}-unit`}
                name={`graded-${question.id}-unit`}
                value={answer?.unit ?? ""}
                onChange={(event) =>
                  onChange({
                    response: rawText,
                    unit: event.target.value,
                  })
                }
                required={unitRequired}
                maxLength={100}
                autoComplete="off"
                placeholder={question.unit}
                aria-invalid={showUnitError ? "true" : "false"}
                aria-describedby={`graded-${question.id}-unit-help`}
              />
              <small id={`graded-${question.id}-unit-help`}>
                {unitRequired
                  ? "Enter a unit explicitly. The grader checks the unit as well as the value."
                  : `Unit is optional for this item (expected: ${question.unit}). Leave blank to submit the numerical value alone, or include a compatible unit.`}
              </small>
            </div>
          )}
        </div>
      ) : question.type === "symbolic" ? (
        <div className="input-grid">
          <SymbolicExpressionInput
            inputId={`graded-${question.id}-answer`}
            helpId={`graded-${question.id}-expression-help`}
            warningId={`graded-${question.id}-expression-warning`}
            label="Expression"
            name={`graded-${question.id}-answer`}
            value={rawText}
            variables={question.symbolic_variables}
            maxLength={1000}
            showValidation={showAllValidation}
            onChange={(nextValue) =>
              onChange({ response: nextValue, unit: answer?.unit })
            }
          />
        </div>
      ) : question.type === "structured" ||
        question.type === "data_interpretation" ? (
        <div className="stack">
          <p className="muted">
            Each field is scored independently by its published deterministic
            rubric.
          </p>
          {(question.response_fields ?? []).map((field) => (
            <div className="input-grid" key={field.id}>
              {field.type === "numeric" ? (
                <div>
                  <label htmlFor={`graded-${question.id}-${field.id}`}>
                    {field.prompt} · {field.points} points
                  </label>
                  <input
                    id={`graded-${question.id}-${field.id}`}
                    name={`graded-${question.id}-${field.id}`}
                    value={fields[field.id] ?? ""}
                    onChange={(event) =>
                      onChange({
                        response: {
                          ...fields,
                          [field.id]: event.target.value,
                        },
                      })
                    }
                    maxLength={1000}
                    inputMode="text"
                    spellCheck={false}
                    aria-describedby={`graded-${question.id}-${field.id}-help`}
                    placeholder={
                      field.unit
                        ? isNumericUnitRequired(field)
                          ? `Value with unit · ${field.unit}`
                          : `Value (unit optional · ${field.unit})`
                        : "Value"
                    }
                  />
                  <small id={`graded-${question.id}-${field.id}-help`}>
                    {field.significant_figures
                      ? `Report exactly ${field.significant_figures} significant figures. `
                      : null}
                    {field.unit
                      ? isNumericUnitRequired(field)
                        ? `Include a unit compatible with ${field.unit}.`
                        : `Unit optional (${field.unit}); enter a bare number or include a compatible unit.`
                      : "This field has no separate unit; enter the value only."}
                  </small>
                  {field.significant_figures ? (
                    <SignificantFigureCounter
                      count={countLexicalSignificantFigures(
                        fields[field.id] ?? "",
                        Boolean(field.unit),
                      )}
                    />
                  ) : null}
                </div>
              ) : (
                <div>
                  <label htmlFor={`graded-${question.id}-${field.id}`}>
                    {field.prompt} · {field.points} points
                  </label>
                  <select
                    id={`graded-${question.id}-${field.id}`}
                    name={`graded-${question.id}-${field.id}`}
                    value={fields[field.id] ?? ""}
                    onChange={(event) =>
                      onChange({
                        response: {
                          ...fields,
                          [field.id]: event.target.value,
                        },
                      })
                    }
                  >
                    <option value="">Choose an answer</option>
                    {field.options.map((option, index) => (
                      <option value={index} key={index}>
                        {option}
                      </option>
                    ))}
                  </select>
                </div>
              )}
            </div>
          ))}
        </div>
      ) : question.type === "graph" && question.graph_spec ? (
        <GraphResponse
          question={question}
          idPrefix={`graded-${question.id}`}
          values={fields}
          showAllValidation={showAllValidation}
          onChange={(pointId, coordinate, coordinateValue) =>
            onChange({
              response: {
                ...fields,
                [`${pointId}_${coordinate}`]: coordinateValue,
              },
            })
          }
        />
      ) : question.type === "file_upload" ? (
        <FileUploadInput
          inputId={`graded-${question.id}-file`}
          helpId={`graded-${question.id}-upload-help`}
          errorId={`graded-${question.id}-upload-error`}
          label="Upload CSV analysis"
          name={`graded-${question.id}-file`}
          acceptedMediaTypes={question.accepted_media_types}
          maxUploadBytes={question.max_upload_bytes}
          error={fileError}
          onFileChange={onFileChange}
          onErrorChange={onFileErrorChange}
        />
      ) : (
        <p role="alert">
          This question type does not have a supported response form.
        </p>
      )}
    </fieldset>
  );
}

function SubmissionFeedback({
  submission,
  questionLabels,
  focusHeading = false,
  onAppeal,
}: {
  submission: GradedSubmission;
  questionLabels?: ReadonlyMap<string, string>;
  focusHeading?: boolean;
  onAppeal: (
    submissionId: string,
    reason: string,
  ) => Promise<GradedSubmissionAppeal>;
}) {
  const [reason, setReason] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const headingRef = useRef<HTMLHeadingElement>(null);

  useEffect(() => {
    if (focusHeading) {
      headingRef.current?.focus();
    }
  }, [focusHeading]);

  async function requestReview(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (reason.trim().length < 20) {
      setError("Explain what may need review in at least 20 characters.");
      return;
    }
    setBusy(true);
    setError("");
    try {
      await onAppeal(submission.id, reason.trim());
      setReason("");
    } catch (problem) {
      setError(errorMessage(problem));
    } finally {
      setBusy(false);
    }
  }
  return (
    <section
      className="notice"
      aria-label={`Attempt ${submission.attempt_number} results`}
    >
      <h3 ref={headingRef} tabIndex={-1}>
        Attempt {submission.attempt_number}: {submission.effective_score} /{" "}
        {submission.max_score} points
      </h3>
      <p>
        {submission.effective_score_percent}% after review. Automatic score:{" "}
        {submission.score} / {submission.max_score}. Deterministic criteria set
        the original score; instructor adjustments are recorded separately.
      </p>
      <ul>
        {submission.results.map((result) => (
          <li key={result.question_id}>
            <strong>
              {questionLabels?.get(result.question_id) ?? result.question_id}
            </strong>
            : {result.score} / {result.max_score} ·{" "}
            {result.feedback.diagnosis.replaceAll("_", " ")}.
            {result.feedback.hint && <span> Hint: {result.feedback.hint}</span>}
            <div>{result.feedback.next_step}</div>
          </li>
        ))}
      </ul>
      {submission.appeal ? (
        <div className="appeal-status" aria-label="Assignment review status">
          <h4>Human review · {submission.appeal.status}</h4>
          <p>{submission.appeal.reason}</p>
          {submission.appeal.review_note && (
            <p>{submission.appeal.review_note}</p>
          )}
          {submission.appeal.status === "open" ? (
            <p>Your request is saved for an authorized instructor to review.</p>
          ) : submission.appeal.status === "adjusted" ? (
            <p>
              The reviewed score is {submission.appeal.effective_score} /{" "}
              {submission.appeal.max_score}. The automatic score remains saved
              as {submission.appeal.original_score}.
            </p>
          ) : (
            <p>
              The automatic score remains {submission.appeal.original_score}.
            </p>
          )}
        </div>
      ) : (
        <form className="appeal-form" onSubmit={requestReview} noValidate>
          <label htmlFor={`graded-${submission.id}-appeal-reason`}>
            Request human review
          </label>
          <textarea
            id={`graded-${submission.id}-appeal-reason`}
            value={reason}
            onChange={(event) => {
              setReason(event.target.value);
              if (error) setError("");
            }}
            minLength={20}
            maxLength={4000}
            rows={3}
            required
            aria-invalid={error ? "true" : "false"}
            aria-describedby={`graded-${submission.id}-appeal-help${error ? ` graded-${submission.id}-appeal-error` : ""}`}
            placeholder="Explain what the grader or rubric may have missed."
          />
          <small id={`graded-${submission.id}-appeal-help`}>
            Enter at least 20 characters explaining what should be reviewed.
          </small>
          <button type="submit" disabled={busy}>
            {busy ? "Saving request…" : "Send for human review"}
          </button>
          {error && (
            <p
              id={`graded-${submission.id}-appeal-error`}
              role="alert"
              className="error"
            >
              {error}
            </p>
          )}
        </form>
      )}
    </section>
  );
}

export function GradedAssessment({
  courseId,
  assessmentId,
  enabled,
  history,
  focusHeadingToken = 0,
  onSubmit,
  onAppeal,
}: {
  courseId: string;
  assessmentId: string;
  enabled: boolean;
  history: GradedSubmission[];
  focusHeadingToken?: number;
  onSubmit: (
    courseId: string,
    assessmentId: string,
    answers: Record<string, AssessmentAnswer>,
    assignmentToken?: string | null,
  ) => Promise<GradedSubmission>;
  onAppeal: (
    submissionId: string,
    reason: string,
  ) => Promise<GradedSubmissionAppeal>;
}) {
  const [assessment, setAssessment] = useState<GradedAssessmentData | null>(
    null,
  );
  const [answers, setAnswers] = useState<Record<string, AssessmentAnswer>>({});
  const [uploadFiles, setUploadFiles] = useState<Record<string, File | null>>(
    {},
  );
  const [fileErrors, setFileErrors] = useState<Record<string, string>>({});
  const [showAllValidation, setShowAllValidation] = useState(false);
  const [attemptResetKey, setAttemptResetKey] = useState(0);
  const [localSubmissions, setLocalSubmissions] = useState<GradedSubmission[]>(
    [],
  );
  const [lastSubmittedId, setLastSubmittedId] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [submittedAssignmentToken, setSubmittedAssignmentToken] = useState<
    string | null
  >(null);
  const headingRef = useRef<HTMLHeadingElement>(null);
  const handledFocusTokenRef = useRef(0);
  const loadSessionRef = useRef(0);
  const busyRef = useRef(false);
  const nextAttemptAbortRef = useRef<AbortController | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    const session = ++loadSessionRef.current;
    nextAttemptAbortRef.current?.abort();
    nextAttemptAbortRef.current = null;
    busyRef.current = false;
    setLoading(true);
    setBusy(false);
    setError("");
    setAssessment(null);
    setAnswers({});
    setUploadFiles({});
    setFileErrors({});
    setShowAllValidation(false);
    setAttemptResetKey((value) => value + 1);
    setLocalSubmissions([]);
    setLastSubmittedId(null);
    setSubmittedAssignmentToken(null);
    api
      .gradedAssessment(courseId, assessmentId, { signal: controller.signal })
      .then((data) => {
        if (!controller.signal.aborted && loadSessionRef.current === session) {
          setAssessment(data);
        }
      })
      .catch((loadError) => {
        if (
          !controller.signal.aborted &&
          !isAbortError(loadError) &&
          loadSessionRef.current === session
        ) {
          setError(errorMessage(loadError));
        }
      })
      .finally(() => {
        if (!controller.signal.aborted && loadSessionRef.current === session) {
          setLoading(false);
        }
      });
    return () => {
      loadSessionRef.current += 1;
      controller.abort();
      nextAttemptAbortRef.current?.abort();
      nextAttemptAbortRef.current = null;
      busyRef.current = false;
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

  const assessmentHistory = [...history, ...localSubmissions]
    .filter((item) => item.assessment_id === assessmentId)
    .filter(
      (item, index, all) =>
        all.findIndex((candidate) => candidate.id === item.id) === index,
    )
    .sort((left, right) => left.attempt_number - right.attempt_number);
  const limitReached = Boolean(
    assessment?.attempt_limit !== null &&
    assessment?.attempt_limit !== undefined &&
    assessment.attempts_used >= assessment.attempt_limit,
  );

  function setAnswer(question: Question, answer: AssessmentAnswer) {
    setAnswers((previous) => ({ ...previous, [question.id]: answer }));
  }

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (
      !assessment ||
      !enabled ||
      assessment.schedule_status !== "open" ||
      busy ||
      busyRef.current
    ) {
      return;
    }
    setError("");
    setShowAllValidation(true);

    const normalizedAnswers: Record<string, AssessmentAnswer> = {};
    for (let index = 0; index < assessment.questions.length; index += 1) {
      const question = assessment.questions[index];
      const questionLabel = `Question ${index + 1}`;
      if (question.type === "file_upload") {
        if (fileErrors[question.id]) {
          focusQuestionControl(question);
          return;
        }
        if (!uploadFiles[question.id]) {
          setFileErrors((previous) => ({
            ...previous,
            [question.id]: `Choose a CSV file for ${questionLabel} before submitting.`,
          }));
          focusQuestionControl(question);
          return;
        }
        continue;
      }
      const normalized = normalizeGradedAnswer(question, answers[question.id]);
      if (!normalized) {
        setError(`Enter a response for ${questionLabel} before submitting.`);
        focusQuestionControl(question);
        return;
      }
      if (
        question.type === "numeric" &&
        isNumericUnitRequired(question) &&
        !(answers[question.id]?.unit ?? "").trim()
      ) {
        setError(`Enter the unit for ${questionLabel} before submitting.`);
        focusQuestionControl(question, "unit");
        return;
      }
      normalizedAnswers[question.id] = normalized;
    }

    const session = loadSessionRef.current;
    busyRef.current = true;
    setBusy(true);
    try {
      for (const question of assessment.questions) {
        if (question.type === "file_upload") {
          const file = uploadFiles[question.id];
          if (!file) continue;
          normalizedAnswers[question.id] = {
            response: { content_base64: await fileAsBase64(file) },
          };
        }
      }
      if (loadSessionRef.current !== session) return;
      const submission = await onSubmit(
        courseId,
        assessmentId,
        normalizedAnswers,
        assessment.assignment_token,
      );
      if (loadSessionRef.current !== session) return;
      setAnswers({});
      setUploadFiles({});
      setFileErrors({});
      setShowAllValidation(false);
      setAttemptResetKey((value) => value + 1);
      if (assessment.assignment_token) {
        setSubmittedAssignmentToken(assessment.assignment_token);
      }
      setLocalSubmissions((previous) => [...previous, submission]);
      setLastSubmittedId(submission.id);
      // Count the saved attempt so the header and the attempt limit match the server.
      setAssessment((current) =>
        current
          ? {
              ...current,
              attempts_used: Math.max(
                current.attempts_used,
                submission.attempt_number,
              ),
            }
          : current,
      );
    } catch (submitError) {
      if (loadSessionRef.current !== session) return;
      setError(errorMessage(submitError));
    } finally {
      if (loadSessionRef.current === session) {
        busyRef.current = false;
        setBusy(false);
      }
    }
  }

  async function loadNextAttempt() {
    if (!enabled || busy || busyRef.current) return;
    busyRef.current = true;
    nextAttemptAbortRef.current?.abort();
    const controller = new AbortController();
    nextAttemptAbortRef.current = controller;
    const session = loadSessionRef.current;
    setBusy(true);
    setError("");
    try {
      const next = await api.gradedAssessment(courseId, assessmentId, {
        signal: controller.signal,
      });
      if (controller.signal.aborted || loadSessionRef.current !== session) {
        return;
      }
      setAssessment(next);
      setAnswers({});
      setUploadFiles({});
      setFileErrors({});
      setShowAllValidation(false);
      setAttemptResetKey((value) => value + 1);
      setSubmittedAssignmentToken(null);
    } catch (loadError) {
      if (
        controller.signal.aborted ||
        isAbortError(loadError) ||
        loadSessionRef.current !== session
      ) {
        return;
      }
      setError(errorMessage(loadError));
    } finally {
      if (nextAttemptAbortRef.current === controller) {
        nextAttemptAbortRef.current = null;
        if (loadSessionRef.current === session) {
          busyRef.current = false;
          setBusy(false);
        }
      }
    }
  }

  const questionLabels = new Map(
    (assessment?.questions ?? []).map(
      (question, index) => [question.id, `Question ${index + 1}`] as const,
    ),
  );

  return (
    <section className="card stack" aria-label="Graded assignment">
      <h2 ref={headingRef} tabIndex={-1}>
        {assessment?.title ?? "Graded assignment"}
      </h2>
      {loading ? (
        <p role="status">Loading protected assignment content…</p>
      ) : error && !assessment ? (
        <p role="alert" className="error">
          {error}
        </p>
      ) : assessment ? (
        <>
          <p>
            {assessment.points} total points · content v
            {assessment.content_version} · attempts used:{" "}
            {assessment.attempts_used}
            {assessment.attempt_limit ? ` of ${assessment.attempt_limit}` : ""}.
          </p>
          {assessment.schedule_status === "closed" && (
            <p className="notice">
              {assessmentHistory.length > 0
                ? "The deadline has passed. Saved results remain available below."
                : "The deadline has passed. No attempts were submitted for this assignment."}
            </p>
          )}
          {assessmentHistory.map((submission) => (
            <SubmissionFeedback
              key={submission.id}
              submission={submission}
              questionLabels={questionLabels}
              focusHeading={submission.id === lastSubmittedId}
              onAppeal={onAppeal}
            />
          ))}
          {assessment.assignment_token &&
            submittedAssignmentToken === assessment.assignment_token &&
            !limitReached &&
            assessment.schedule_status === "open" && (
              <button
                type="button"
                onClick={loadNextAttempt}
                disabled={!enabled || busy}
              >
                {busy ? "Loading next attempt…" : "Load next attempt"}
              </button>
            )}
          {assessment.assignment_token &&
            submittedAssignmentToken === assessment.assignment_token &&
            limitReached && (
              <p className="notice">
                The configured attempt limit has been reached.
              </p>
            )}
          {assessment.assignment_token &&
            submittedAssignmentToken === assessment.assignment_token &&
            error && (
              <p role="alert" className="error">
                {error}
              </p>
            )}
          {assessment.schedule_status === "open" &&
            (!assessment.assignment_token ||
              submittedAssignmentToken !== assessment.assignment_token) && (
              <form onSubmit={submit} className="stack" noValidate>
                <fieldset
                  disabled={!enabled || busy || limitReached}
                  className="stack"
                >
                  <legend>Submit answers</legend>
                  {assessment.questions.map((question, index) => (
                    <GradedQuestion
                      key={`${question.id}-${attemptResetKey}`}
                      question={question}
                      questionNumber={index + 1}
                      answer={answers[question.id]}
                      fileError={fileErrors[question.id] ?? ""}
                      showAllValidation={showAllValidation}
                      disabled={!enabled || busy || limitReached}
                      onChange={(answer) => setAnswer(question, answer)}
                      onFileChange={(file) =>
                        setUploadFiles((previous) => ({
                          ...previous,
                          [question.id]: file,
                        }))
                      }
                      onFileErrorChange={(message) =>
                        setFileErrors((previous) => ({
                          ...previous,
                          [question.id]: message,
                        }))
                      }
                    />
                  ))}
                  {error && (
                    <p role="alert" className="error">
                      {error}
                    </p>
                  )}
                  {limitReached ? (
                    <p className="notice">
                      The configured attempt limit has been reached.
                    </p>
                  ) : (
                    <button
                      className="primary"
                      type="submit"
                      disabled={!enabled || busy}
                    >
                      {busy ? "Saving and grading…" : "Submit assignment"}
                    </button>
                  )}
                </fieldset>
              </form>
            )}
          <p className="muted">
            Original scores are deterministic. A learner may request one human
            review per saved attempt; adjustments remain separate and auditable.
          </p>
        </>
      ) : null}
    </section>
  );
}
