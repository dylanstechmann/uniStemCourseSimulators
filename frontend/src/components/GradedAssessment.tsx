import { useEffect, useRef, useState, type FormEvent } from "react";
import { api, errorMessage } from "../api";
import {
  checkSymbolicExpressionSyntax,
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
import { SignificantFigureCounter } from "./SignificantFigureCounter";

async function fileAsBase64(file: File): Promise<string> {
  const bytes = new Uint8Array(await file.arrayBuffer());
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary);
}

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

function GradedQuestion({
  question,
  answer,
  disabled,
  onChange,
}: {
  question: Question;
  answer?: AssessmentAnswer;
  disabled: boolean;
  onChange: (value: AssessmentAnswer) => void;
}) {
  const [symbolicInteracted, setSymbolicInteracted] = useState(false);
  const symbolicInputRef = useRef<HTMLInputElement>(null);
  const chipsGroupRef = useRef<HTMLDivElement | null>(null);
  const pendingCaretRef = useRef<number | null>(null);
  const response = answer?.response;
  const checked = Array.isArray(response) ? response : [];
  const fields = objectValue(answer);
  const rawText = textValue(answer);

  useEffect(() => {
    if (pendingCaretRef.current === null) return;
    const caret = pendingCaretRef.current;
    pendingCaretRef.current = null;
    const input = symbolicInputRef.current;
    if (input) {
      input.focus();
      try {
        input.setSelectionRange(caret, caret);
      } catch {
        // Ignore selection range errors on unsupported inputs.
      }
    }
  }, [rawText]);

  function insertSymbolicVariable(variable: string) {
    const input = symbolicInputRef.current;
    const start = input?.selectionStart ?? rawText.length;
    const end = input?.selectionEnd ?? rawText.length;
    const nextValue = `${rawText.slice(0, start)}${variable}${rawText.slice(end)}`;
    const nextCaret = start + variable.length;
    if (nextValue === rawText) {
      input?.focus();
      try {
        input?.setSelectionRange(nextCaret, nextCaret);
      } catch {
        // Ignore selection range errors on unsupported inputs.
      }
      return;
    }
    pendingCaretRef.current = nextCaret;
    onChange({ response: nextValue, unit: answer?.unit });
    input?.focus();
  }

  const symbolicWarning =
    question.type === "symbolic" && symbolicInteracted
      ? checkSymbolicExpressionSyntax(rawText, question.symbolic_variables)
      : null;
  const numericSigFigs =
    question.type === "numeric" && question.significant_figures
      ? countLexicalSignificantFigures(rawText, Boolean(question.unit))
      : null;
  const unitRequired = isNumericUnitRequired(question);
  return (
    <fieldset className="assessment card" disabled={disabled}>
      <legend>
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
      ) : question.type === "numeric" || question.type === "symbolic" ? (
        <div className="input-grid">
          <div>
            <label htmlFor={`graded-${question.id}-answer`}>
              {question.type === "numeric" ? "Numerical answer" : "Expression"}
            </label>
            {question.type === "symbolic" &&
            question.symbolic_variables &&
            question.symbolic_variables.length > 0 ? (
              <div
                ref={chipsGroupRef}
                className="variable-chips"
                role="group"
                aria-label="Insert declared variables"
              >
                <span className="muted variable-chips-label">
                  Declared variables (click to insert):
                </span>
                {question.symbolic_variables.map((variable) => (
                  <button
                    key={variable}
                    type="button"
                    className="variable-chip"
                    title={`Insert ${variable}`}
                    onMouseDown={(event) => event.preventDefault()}
                    onClick={() => insertSymbolicVariable(variable)}
                  >
                    {variable}
                  </button>
                ))}
              </div>
            ) : null}
            <input
              ref={question.type === "symbolic" ? symbolicInputRef : undefined}
              id={`graded-${question.id}-answer`}
              value={rawText}
              onChange={(event) =>
                onChange({ response: event.target.value, unit: answer?.unit })
              }
              onBlur={
                question.type === "symbolic"
                  ? (event) => {
                      if (
                        event.relatedTarget instanceof Node &&
                        chipsGroupRef.current?.contains(event.relatedTarget)
                      ) {
                        return;
                      }
                      if (rawText.trim() !== "") {
                        setSymbolicInteracted(true);
                      }
                    }
                  : undefined
              }
              maxLength={1000}
              autoComplete="off"
              autoCapitalize={question.type === "symbolic" ? "off" : undefined}
              inputMode="text"
              spellCheck={false}
              aria-invalid={
                question.type === "symbolic"
                  ? symbolicWarning
                    ? "true"
                    : "false"
                  : undefined
              }
              aria-describedby={
                question.type === "numeric" && question.significant_figures
                  ? `graded-${question.id}-precision-help`
                  : question.type === "symbolic"
                    ? symbolicWarning
                      ? `graded-${question.id}-expression-help graded-${question.id}-expression-warning`
                      : `graded-${question.id}-expression-help`
                    : undefined
              }
            />
            {numericSigFigs !== null ? (
              <SignificantFigureCounter count={numericSigFigs} />
            ) : null}
            {symbolicWarning ? (
              <p
                id={`graded-${question.id}-expression-warning`}
                className="field-warning"
              >
                Warning: {symbolicWarning}
              </p>
            ) : null}
            {question.type === "symbolic" ? (
              <small id={`graded-${question.id}-expression-help`}>
                Use explicit multiplication (2*x) and ^ or ** for powers.
                Arithmetic expressions only; function calls are not supported.
              </small>
            ) : null}
            {question.type === "numeric" && question.significant_figures ? (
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
          {question.type === "numeric" && question.unit && (
            <div>
              <label htmlFor={`graded-${question.id}-unit`}>
                {unitRequired
                  ? "Unit"
                  : `Unit (optional — expected: ${question.unit})`}
              </label>
              <input
                id={`graded-${question.id}-unit`}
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
              />
            </div>
          )}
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
                      field.unit ? `Value with unit · ${field.unit}` : "Value"
                    }
                  />
                  <small id={`graded-${question.id}-${field.id}-help`}>
                    {field.significant_figures
                      ? `Report exactly ${field.significant_figures} significant figures. `
                      : null}
                    {field.unit
                      ? `Include a unit compatible with ${field.unit}.`
                      : "This field has no separate unit; enter the value only."}
                  </small>
                  {field.significant_figures ? (
                    <SignificantFigureCounter
                      count={countLexicalSignificantFigures(
                        fields[field.id] ?? "",
                        true,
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
        <div className="stack">
          <p className="muted">
            Enter the requested coordinates. Axes:{" "}
            {question.graph_spec.x_axis.label};{" "}
            {question.graph_spec.y_axis.label}.
          </p>
          <table>
            <caption>Replicate measurements for the graph</caption>
            <thead>
              <tr>
                <th scope="col">Group</th>
                <th scope="col">{question.graph_spec.x_axis.label}</th>
                <th scope="col">
                  Replicate values · {question.graph_spec.y_axis.label}
                </th>
              </tr>
            </thead>
            <tbody>
              {question.graph_spec.observations.map((observation) => (
                <tr key={observation.id}>
                  <th scope="row">
                    {question.graph_spec?.points.find(
                      (item) => item.id === observation.id,
                    )?.label ?? observation.id}
                  </th>
                  <td>{observation.x}</td>
                  <td>{observation.values.join(", ")}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <div className="input-grid">
            {question.graph_spec.points.map((point) => (
              <fieldset key={point.id}>
                <legend>{point.label}</legend>
                {(["x", "y"] as const).map((coordinate) => {
                  const key = `${point.id}_${coordinate}`;
                  const axis =
                    coordinate === "x"
                      ? question.graph_spec!.x_axis
                      : question.graph_spec!.y_axis;
                  return (
                    <div key={coordinate}>
                      <label htmlFor={`graded-${question.id}-${key}`}>
                        {axis.label}
                      </label>
                      <input
                        id={`graded-${question.id}-${key}`}
                        inputMode="decimal"
                        value={fields[key] ?? ""}
                        onChange={(event) =>
                          onChange({
                            response: { ...fields, [key]: event.target.value },
                          })
                        }
                      />
                    </div>
                  );
                })}
              </fieldset>
            ))}
          </div>
        </div>
      ) : question.type === "file_upload" ? (
        <div>
          <label htmlFor={`graded-${question.id}-file`}>
            Upload CSV analysis
          </label>
          <input
            id={`graded-${question.id}-file`}
            type="file"
            accept={question.accepted_media_types?.join(",") || ".csv,text/csv"}
            onChange={async (event) => {
              const file = event.currentTarget.files?.[0];
              if (!file) return;
              if (file.size > (question.max_upload_bytes ?? 32768)) {
                onChange({ response: "" });
                return;
              }
              onChange({
                response: { content_base64: await fileAsBase64(file) },
              });
            }}
          />
          {question.max_upload_bytes && (
            <small>Maximum size: {question.max_upload_bytes} bytes.</small>
          )}
        </div>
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
  onAppeal,
}: {
  submission: GradedSubmission;
  onAppeal: (
    submissionId: string,
    reason: string,
  ) => Promise<GradedSubmissionAppeal>;
}) {
  const [reason, setReason] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  async function requestReview(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (reason.trim().length < 20) return;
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
      <h3>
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
            <strong>{result.question_id}</strong>: {result.score} /{" "}
            {result.max_score} ·{" "}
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
        <form className="appeal-form" onSubmit={requestReview}>
          <label htmlFor={`graded-${submission.id}-appeal-reason`}>
            Request human review
          </label>
          <textarea
            id={`graded-${submission.id}-appeal-reason`}
            value={reason}
            onChange={(event) => setReason(event.target.value)}
            minLength={20}
            maxLength={4000}
            rows={3}
            required
            placeholder="Explain what the grader or rubric may have missed."
          />
          <button type="submit" disabled={busy || reason.trim().length < 20}>
            {busy ? "Saving request…" : "Send for human review"}
          </button>
          {error && (
            <p role="alert" className="error">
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
  onSubmitted,
  onAppeal,
}: {
  courseId: string;
  assessmentId: string;
  enabled: boolean;
  history: GradedSubmission[];
  onSubmitted: (submission: GradedSubmission) => Promise<void>;
  onAppeal: (
    submissionId: string,
    reason: string,
  ) => Promise<GradedSubmissionAppeal>;
}) {
  const [assessment, setAssessment] = useState<GradedAssessmentData | null>(
    null,
  );
  const [answers, setAnswers] = useState<Record<string, AssessmentAnswer>>({});
  const [localSubmissions, setLocalSubmissions] = useState<GradedSubmission[]>(
    [],
  );
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [submittedAssignmentToken, setSubmittedAssignmentToken] = useState<
    string | null
  >(null);

  useEffect(() => {
    let active = true;
    setLoading(true);
    setError("");
    setAssessment(null);
    setAnswers({});
    setLocalSubmissions([]);
    setSubmittedAssignmentToken(null);
    api
      .gradedAssessment(courseId, assessmentId)
      .then((data) => {
        if (active) setAssessment(data);
      })
      .catch((loadError) => {
        if (active) setError(errorMessage(loadError));
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [courseId, assessmentId]);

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
    if (!assessment || !enabled || assessment.schedule_status !== "open")
      return;
    setError("");
    const missing = assessment.questions.find((question) => {
      const response = answers[question.id]?.response;
      if (response === undefined || response === "") return true;
      if (typeof response === "string" && !response.trim()) return true;
      if (Array.isArray(response)) return response.length === 0;
      if (typeof response === "object")
        return Object.keys(response).length === 0;
      return false;
    });
    if (missing) {
      setError(`Enter a response for ${missing.id} before submitting.`);
      return;
    }
    const missingUnit = assessment.questions.find(
      (question) =>
        question.type === "numeric" &&
        isNumericUnitRequired(question) &&
        !(answers[question.id]?.unit ?? "").trim(),
    );
    if (missingUnit) {
      setError(`Enter the unit for ${missingUnit.id} before submitting.`);
      return;
    }
    setBusy(true);
    try {
      const normalizedAnswers: Record<string, AssessmentAnswer> = {};
      for (const question of assessment.questions) {
        const current = answers[question.id];
        if (!current) continue;
        if (question.type === "numeric") {
          normalizedAnswers[question.id] = {
            ...current,
            unit: current.unit?.trim() || undefined,
          };
        } else {
          normalizedAnswers[question.id] = current;
        }
      }
      const submission = await api.submitGradedAssessment(
        courseId,
        assessmentId,
        normalizedAnswers,
        assessment.assignment_token,
      );
      setAnswers({});
      if (assessment.assignment_token) {
        setSubmittedAssignmentToken(assessment.assignment_token);
      }
      setLocalSubmissions((previous) => [...previous, submission]);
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
      await onSubmitted(submission);
    } catch (submitError) {
      setError(errorMessage(submitError));
    } finally {
      setBusy(false);
    }
  }

  async function loadNextAttempt() {
    setBusy(true);
    setError("");
    try {
      const next = await api.gradedAssessment(courseId, assessmentId);
      setAssessment(next);
      setAnswers({});
      setSubmittedAssignmentToken(null);
    } catch (loadError) {
      setError(errorMessage(loadError));
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="card stack" aria-label="Graded assignment">
      <h2>{assessment?.title ?? "Graded assignment"}</h2>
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
              The deadline has passed. Saved results remain available below.
            </p>
          )}
          {assessmentHistory.map((submission) => (
            <SubmissionFeedback
              key={submission.id}
              submission={submission}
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
              <form onSubmit={submit} className="stack">
                <fieldset
                  disabled={!enabled || busy || limitReached}
                  className="stack"
                >
                  <legend>Submit answers</legend>
                  {assessment.questions.map((question) => (
                    <GradedQuestion
                      key={question.id}
                      question={question}
                      answer={answers[question.id]}
                      disabled={!enabled || busy || limitReached}
                      onChange={(answer) => setAnswer(question, answer)}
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
