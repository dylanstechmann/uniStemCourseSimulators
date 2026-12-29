import { useRef, useState, type FormEvent } from "react";
import { errorMessage } from "../api";
import {
  countLexicalSignificantFigures,
  isNumericUnitRequired,
  normalizeNumericInput,
} from "../questionValidation";
import type { Appeal, Attempt, Question } from "../types";
import { FeedbackView } from "./FeedbackView";
import {
  FileUploadInput,
  GraphResponse,
  SymbolicExpressionInput,
  fileAsBase64,
  normalizeObjectResponse,
} from "./QuestionInputShared";
import { SignificantFigureCounter } from "./SignificantFigureCounter";

// Mirrors NUMBER_WITH_UNIT_PATTERN in questionValidation.ts (including exponent
// in group 1 so overflow values like `1e400 µmol/min` are rejected as non-finite).
const NUMERIC_PREFIX_WITH_UNIT_PATTERN =
  /^([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*(?:(?:[A-Za-zμµΩω°%]|1\/[A-Za-z])[A-Za-z0-9μµΩω°%·/⁻¹²³^*(). _-]*)?$/;

function hasFiniteNumericValue(
  raw: string,
  allowTrailingUnit: boolean,
): boolean {
  const trimmed = raw.trim();
  if (!trimmed) return false;
  const normalized = normalizeNumericInput(trimmed);
  if (!allowTrailingUnit) {
    return Number.isFinite(Number(normalized));
  }
  const match = NUMERIC_PREFIX_WITH_UNIT_PATTERN.exec(normalized);
  return match !== null && Number.isFinite(Number(match[1]));
}

export function Assessment({
  question,
  enabled,
  disabledMessage,
  previousAttempt,
  onSubmit,
  onAppeal,
}: {
  question: Question;
  enabled: boolean;
  disabledMessage?: string;
  previousAttempt?: Attempt;
  onAppeal?: (attemptId: string, reason: string) => Promise<Appeal>;
  onSubmit: (
    response: string | number | number[] | Record<string, string>,
    unit?: string,
    variantToken?: string | null,
  ) => Promise<Attempt>;
}) {
  const [choice, setChoice] = useState<number | null>(null);
  const [selected, setSelected] = useState<number[]>([]);
  const [value, setValue] = useState("");
  const [unit, setUnit] = useState("");
  const [fieldResponses, setFieldResponses] = useState<Record<string, string>>(
    {},
  );
  const [graphResponses, setGraphResponses] = useState<Record<string, string>>(
    {},
  );
  const [uploadFile, setUploadFile] = useState<File | null>(null);
  const [uploadError, setUploadError] = useState("");
  const [attempt, setAttempt] = useState<Attempt | undefined>();
  const [busy, setBusy] = useState(false);
  const [appealReason, setAppealReason] = useState("");
  const [appealBusy, setAppealBusy] = useState(false);
  const [appealError, setAppealError] = useState("");
  const [error, setError] = useState("");
  const [symbolicSubmitted, setSymbolicSubmitted] = useState(false);
  const [graphSubmitted, setGraphSubmitted] = useState(false);
  const formRef = useRef<HTMLFormElement>(null);

  function focusInputById(elementId: string) {
    document.getElementById(elementId)?.focus();
  }

  function focusFirstControl() {
    formRef.current
      ?.querySelector<HTMLElement>("input, select, textarea")
      ?.focus();
  }

  const unitRequired = isNumericUnitRequired(question);

  const numericSigFigs =
    question.type === "numeric" && question.significant_figures
      ? countLexicalSignificantFigures(value, Boolean(question.unit))
      : null;
  const graphResponse = normalizeObjectResponse(graphResponses);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    if (question.type === "single_choice" && choice === null) {
      setError("Select an answer before submitting.");
      focusFirstControl();
      return;
    }
    if (question.type === "multiple_select" && selected.length === 0) {
      setError("Select at least one option before submitting.");
      focusFirstControl();
      return;
    }
    if (question.type === "symbolic") {
      setSymbolicSubmitted(true);
      if (!value.trim()) {
        setError("Enter an algebraic expression before submitting.");
        focusInputById(`${question.id}-value`);
        return;
      }
    }
    if (
      question.type === "numeric" &&
      !hasFiniteNumericValue(value, Boolean(question.unit))
    ) {
      setError("Enter a finite numerical value.");
      focusInputById(`${question.id}-value`);
      return;
    }
    if (question.type === "numeric" && unitRequired && !unit.trim()) {
      setError("Enter the unit for this quantity.");
      focusInputById(`${question.id}-unit`);
      return;
    }
    if (question.type === "file_upload") {
      if (uploadError) {
        focusInputById(`${question.id}-file`);
        return;
      }
      if (!uploadFile) {
        setUploadError("Choose a CSV file before submitting.");
        focusInputById(`${question.id}-file`);
        return;
      }
    }
    const structuredResponse = normalizeObjectResponse(fieldResponses);
    if (
      (question.type === "data_interpretation" ||
        question.type === "structured") &&
      Object.keys(structuredResponse).length === 0
    ) {
      setError("Enter or select at least one field before submitting.");
      focusFirstControl();
      return;
    }
    if (question.type === "graph") {
      setGraphSubmitted(true);
      if (Object.keys(graphResponse).length === 0) {
        setError("Enter at least one graph coordinate before submitting.");
        focusFirstControl();
        return;
      }
    }
    setBusy(true);
    try {
      let response: string | number | number[] | Record<string, string>;
      if (
        question.type === "data_interpretation" ||
        question.type === "structured"
      ) {
        response = structuredResponse;
      } else if (question.type === "graph") {
        response = graphResponse;
      } else if (question.type === "single_choice") {
        response = choice!;
      } else if (question.type === "multiple_select") {
        response = [...selected].sort((a, b) => a - b);
      } else if (question.type === "file_upload" && uploadFile) {
        response = { content_base64: await fileAsBase64(uploadFile) };
      } else {
        response = value.trim();
      }
      const normalizedUnit = unit.trim() || undefined;
      const pendingAttempt = question.variant_token
        ? onSubmit(response, normalizedUnit, question.variant_token)
        : onSubmit(response, normalizedUnit);
      setAttempt(await pendingAttempt);
    } catch (error) {
      setError(errorMessage(error));
    } finally {
      setBusy(false);
    }
  }
  async function requestReview(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const submitted = attempt || previousAttempt;
    if (!submitted || !onAppeal) return;
    setAppealError("");
    if (appealReason.trim().length < 20) {
      setAppealError(
        "Please explain what may have been missed in at least 20 characters.",
      );
      return;
    }
    setAppealBusy(true);
    try {
      const appeal = await onAppeal(submitted.id, appealReason.trim());
      setAttempt({
        ...submitted,
        appeal,
        effective_score: appeal.effective_score,
      });
      setAppealReason("");
    } catch (error) {
      setAppealError(errorMessage(error));
    } finally {
      setAppealBusy(false);
    }
  }
  const submittedAttempt = attempt || previousAttempt;
  const appeal = submittedAttempt?.appeal;
  return (
    <section
      className="assessment card"
      aria-label="Formative practice"
      data-question-id={question.id}
    >
      <span className="eyebrow">
        Formative practice · {question.points} points
      </span>
      <form ref={formRef} onSubmit={submit} noValidate>
        <fieldset disabled={!enabled || busy}>
          <legend>{question.prompt}</legend>
          {question.type === "single_choice" ? (
            <div className="choices">
              {question.options.map((option, index) => (
                <label key={index} className="choice">
                  <input
                    type="radio"
                    name={question.id}
                    value={index}
                    checked={choice === index}
                    onChange={() => setChoice(index)}
                    required
                  />
                  <span>{option}</span>
                </label>
              ))}
            </div>
          ) : question.type === "multiple_select" ? (
            <>
              <p className="muted">
                Select all that apply.{" "}
                {question.partial_credit_policy ===
                "correct-minus-incorrect-clamped-v1"
                  ? "Each correct selection earns equal credit; each incorrect selection subtracts one equal share, to a minimum of zero."
                  : "Credit requires selecting exactly the complete set."}
              </p>
              <div className="choices">
                {question.options.map((option, index) => (
                  <label key={index} className="choice">
                    <input
                      type="checkbox"
                      name={question.id}
                      value={index}
                      checked={selected.includes(index)}
                      onChange={() =>
                        setSelected((previous) =>
                          previous.includes(index)
                            ? previous.filter((item) => item !== index)
                            : [...previous, index],
                        )
                      }
                    />
                    <span>{option}</span>
                  </label>
                ))}
              </div>
            </>
          ) : question.type === "data_interpretation" ||
            question.type === "structured" ? (
            <div className="stack">
              <p className="muted">
                {question.type === "structured"
                  ? "Each analytic criterion is scored separately from its structured response. Unanswered criteria receive no credit; free-form prose is not scored."
                  : "Each field is scored independently. Unanswered fields receive no credit; open-ended reasoning is not graded."}
              </p>
              {(question.response_fields ?? []).map((field) => (
                <div key={field.id} className="input-grid">
                  {field.type === "numeric" ? (
                    <div>
                      <label htmlFor={`${question.id}-${field.id}`}>
                        {field.prompt} · {field.points} points
                      </label>
                      <input
                        id={`${question.id}-${field.id}`}
                        name={field.id}
                        type="text"
                        inputMode="text"
                        value={fieldResponses[field.id] ?? ""}
                        onChange={(event) =>
                          setFieldResponses((previous) => ({
                            ...previous,
                            [field.id]: event.target.value,
                          }))
                        }
                        maxLength={1000}
                        autoComplete="off"
                        spellCheck={false}
                        aria-describedby={`${question.id}-${field.id}-help`}
                      />
                      <small id={`${question.id}-${field.id}-help`}>
                        {field.significant_figures
                          ? `Report exactly ${field.significant_figures} significant figures. `
                          : null}
                        {field.unit
                          ? `Include a unit compatible with ${field.unit}.`
                          : "This field has no separate unit; enter the value only."}
                      </small>{" "}
                      <span className="muted">
                        ({(fieldResponses[field.id] ?? "").length}/1000)
                      </span>
                      {field.significant_figures ? (
                        <SignificantFigureCounter
                          count={countLexicalSignificantFigures(
                            fieldResponses[field.id] ?? "",
                            Boolean(field.unit),
                          )}
                        />
                      ) : null}
                    </div>
                  ) : (
                    <div>
                      <label htmlFor={`${question.id}-${field.id}`}>
                        {field.prompt} · {field.points} points
                      </label>
                      <select
                        id={`${question.id}-${field.id}`}
                        name={field.id}
                        value={fieldResponses[field.id] ?? ""}
                        onChange={(event) =>
                          setFieldResponses((previous) => ({
                            ...previous,
                            [field.id]: event.target.value,
                          }))
                        }
                      >
                        <option value="">Choose an answer</option>
                        {field.options.map((option, index) => (
                          <option key={index} value={index}>
                            {option}
                          </option>
                        ))}
                      </select>
                    </div>
                  )}
                </div>
              ))}
            </div>
          ) : question.type === "graph" ? (
            <GraphResponse
              question={question}
              idPrefix={question.id}
              values={graphResponses}
              showAllValidation={graphSubmitted}
              onChange={(pointId, coordinate, coordinateValue) =>
                setGraphResponses((previous) => ({
                  ...previous,
                  [`${pointId}_${coordinate}`]: coordinateValue,
                }))
              }
            />
          ) : question.type === "numeric" ? (
            <div className="input-grid">
              <div>
                <label htmlFor={`${question.id}-value`}>Numerical value</label>
                <input
                  id={`${question.id}-value`}
                  name="value"
                  inputMode="text"
                  spellCheck={false}
                  value={value}
                  onChange={(event) => setValue(event.target.value)}
                  required
                  maxLength={1000}
                  autoComplete="off"
                  aria-describedby={
                    question.significant_figures
                      ? `${question.id}-precision-help`
                      : undefined
                  }
                />{" "}
                <span className="muted">({value.length}/1000)</span>
                {numericSigFigs !== null ? (
                  <SignificantFigureCounter count={numericSigFigs} />
                ) : null}
                {question.significant_figures ? (
                  <small id={`${question.id}-precision-help`}>
                    Report exactly {question.significant_figures} significant
                    figures. Use a decimal point or scientific notation to make
                    trailing zeros explicit.
                  </small>
                ) : null}
              </div>
              {question.unit ? (
                <div>
                  <label htmlFor={`${question.id}-unit`}>
                    {unitRequired
                      ? "Unit"
                      : `Unit (optional — expected: ${question.unit})`}
                  </label>
                  <input
                    id={`${question.id}-unit`}
                    name="unit"
                    value={unit}
                    onChange={(event) => setUnit(event.target.value)}
                    required={unitRequired}
                    autoComplete="off"
                    aria-describedby={`${question.id}-unit-help`}
                  />
                  <small id={`${question.id}-unit-help`}>
                    {unitRequired
                      ? "Enter a unit explicitly. The grader checks the unit as well as the value."
                      : `Unit is optional for this item (expected: ${question.unit}). Leave blank to submit the numerical value alone, or include a compatible unit.`}
                  </small>
                </div>
              ) : (
                <p className="muted">This quantity is dimensionless.</p>
              )}
            </div>
          ) : question.type === "file_upload" ? (
            <FileUploadInput
              inputId={`${question.id}-file`}
              helpId={`${question.id}-upload-help`}
              errorId={`${question.id}-upload-error`}
              label="CSV file upload"
              name="csv-file"
              acceptedMediaTypes={question.accepted_media_types}
              maxUploadBytes={question.max_upload_bytes}
              error={uploadError}
              onFileChange={setUploadFile}
              onErrorChange={setUploadError}
            />
          ) : (
            <SymbolicExpressionInput
              inputId={`${question.id}-value`}
              helpId={`${question.id}-expression-help`}
              warningId={`${question.id}-expression-warning`}
              label="Algebraic expression"
              name="value"
              value={value}
              variables={question.symbolic_variables}
              required
              maxLength={256}
              showValidation={symbolicSubmitted}
              onChange={setValue}
            />
          )}
          <button className="primary" type="submit">
            {busy ? "Submitting…" : "Submit practice response"}
          </button>
        </fieldset>
        {!enabled && (
          <p className="muted">
            {disabledMessage ||
              "Enroll with a guest session or account to save attempts and receive feedback."}
          </p>
        )}
        {error && (
          <p role="alert" className="error">
            {error}
          </p>
        )}
      </form>
      {submittedAttempt && (
        <>
          <FeedbackView attempt={submittedAttempt} />
          {appeal ? (
            <section className="appeal-status" aria-label="Human review status">
              <h4>Human review · {appeal.status}</h4>
              {appeal.status === "open" ? (
                <p>
                  Your request is saved for an authorized instructor to review.
                </p>
              ) : (
                <>
                  <p>{appeal.review_note}</p>
                  {appeal.status === "adjusted" ? (
                    <p>
                      Practice score after review: {appeal.effective_score} /{" "}
                      {appeal.max_score}. The automatic score remains recorded
                      separately.
                    </p>
                  ) : null}
                </>
              )}
            </section>
          ) : onAppeal ? (
            <form className="appeal-form" onSubmit={requestReview} noValidate>
              <h4>Request human review</h4>
              <p className="muted">
                Explain the evidence or rubric issue. An instructor may adjust
                the practice score; the automatic result will remain in the
                audit history.
              </p>
              <label htmlFor={`${question.id}-appeal-reason`}>
                Reason for review
              </label>
              <textarea
                id={`${question.id}-appeal-reason`}
                value={appealReason}
                onChange={(event) => setAppealReason(event.target.value)}
                minLength={20}
                maxLength={4000}
                rows={4}
                required
              />
              <button type="submit" disabled={!enabled || appealBusy}>
                {appealBusy ? "Saving request…" : "Send for human review"}
              </button>
              {appealError ? (
                <p role="alert" className="error">
                  {appealError}
                </p>
              ) : null}
            </form>
          ) : null}
        </>
      )}
    </section>
  );
}
