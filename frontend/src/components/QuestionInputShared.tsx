import { useEffect, useRef, useState } from "react";
import { checkSymbolicExpressionSyntax } from "../questionValidation";
import type { Question } from "../types";

export const DEFAULT_MAX_UPLOAD_BYTES = 32768;

export function fileAsBase64(file: File): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => {
      if (typeof reader.result !== "string") {
        reject(new Error("The selected file could not be read."));
        return;
      }
      const separator = reader.result.indexOf(",");
      if (separator < 0) {
        reject(new Error("The selected file could not be encoded."));
        return;
      }
      resolve(reader.result.slice(separator + 1));
    };
    reader.onerror = () =>
      reject(reader.error ?? new Error("The selected file could not be read."));
    reader.readAsDataURL(file);
  });
}

export function normalizeObjectResponse(
  values: Record<string, string>,
): Record<string, string> {
  return Object.fromEntries(
    Object.entries(values)
      .map(([key, value]) => [key, value.trim()] as const)
      .filter(([, value]) => value !== ""),
  );
}

export function GraphResponse({
  question,
  idPrefix,
  values,
  showAllValidation,
  onChange,
}: {
  question: Question;
  idPrefix: string;
  values: Record<string, string>;
  showAllValidation: boolean;
  onChange: (pointId: string, coordinate: "x" | "y", value: string) => void;
}) {
  const [touched, setTouched] = useState<Record<string, boolean>>({});
  const graph = question.graph_spec;
  if (!graph) return null;
  const width = 640;
  const height = 360;
  const left = 76;
  const right = 22;
  const top = 22;
  const bottom = 58;
  const plotWidth = width - left - right;
  const plotHeight = height - top - bottom;
  const { x_axis: xAxis, y_axis: yAxis } = graph;
  const xPosition = (value: number) =>
    left +
    ((value - xAxis.minimum) / (xAxis.maximum - xAxis.minimum)) * plotWidth;
  const yPosition = (value: number) =>
    top +
    ((yAxis.maximum - value) / (yAxis.maximum - yAxis.minimum)) * plotHeight;
  const xTicks = Array.from(
    { length: 5 },
    (_, index) => xAxis.minimum + ((xAxis.maximum - xAxis.minimum) * index) / 4,
  );
  const yTicks = Array.from(
    { length: 5 },
    (_, index) => yAxis.minimum + ((yAxis.maximum - yAxis.minimum) * index) / 4,
  );
  const formatted = (value: number) => Number(value.toPrecision(4)).toString();
  const plotted = graph.points.flatMap((point) => {
    const rawX = values[`${point.id}_x`] ?? "";
    const rawY = values[`${point.id}_y`] ?? "";
    if (!rawX.trim() || !rawY.trim()) return [];
    const x = Number(rawX);
    const y = Number(rawY);
    if (
      !Number.isFinite(x) ||
      !Number.isFinite(y) ||
      x < xAxis.minimum ||
      x > xAxis.maximum ||
      y < yAxis.minimum ||
      y > yAxis.maximum
    ) {
      return [];
    }
    return [{ id: point.id, label: point.label, x, y }];
  });
  const plotDescription = graph.points
    .map((point) => {
      const rawX = values[`${point.id}_x`] ?? "";
      const rawY = values[`${point.id}_y`] ?? "";
      if (!rawX.trim() || !rawY.trim()) return `${point.label}: not plotted`;
      const x = Number(rawX);
      const y = Number(rawY);
      if (!Number.isFinite(x) || !Number.isFinite(y)) {
        return `${point.label}: enter finite coordinates`;
      }
      if (
        x < xAxis.minimum ||
        x > xAxis.maximum ||
        y < yAxis.minimum ||
        y > yAxis.maximum
      ) {
        return `${point.label}: coordinate is outside the displayed axes`;
      }
      return `${point.label}: x ${formatted(x)}, y ${formatted(y)}`;
    })
    .join("; ");

  return (
    <div className="graph-activity stack">
      <p className="muted">
        Calculate the mean for each row, then enter its x and mean-y coordinates
        using the units shown on the axes. The plot updates as you type; each
        coordinate receives separate credit.
      </p>
      <table className="graph-data-table">
        <caption>Replicate measurements supplied for this graph</caption>
        <thead>
          <tr>
            <th scope="col">Group</th>
            <th scope="col">{xAxis.label}</th>
            <th scope="col">Replicate values · {yAxis.label}</th>
          </tr>
        </thead>
        <tbody>
          {graph.observations.map((observation) => (
            <tr key={observation.id}>
              <th scope="row">
                {graph.points.find((point) => point.id === observation.id)
                  ?.label ?? observation.id}
              </th>
              <td>{formatted(observation.x)}</td>
              <td>{observation.values.map(formatted).join(", ")}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <figure className="graph-figure">
        <svg
          viewBox={`0 0 ${width} ${height}`}
          role="img"
          aria-label={`Graph preview. Horizontal axis: ${xAxis.label}, from ${formatted(xAxis.minimum)} to ${formatted(xAxis.maximum)}. Vertical axis: ${yAxis.label}, from ${formatted(yAxis.minimum)} to ${formatted(yAxis.maximum)}. ${plotDescription}.`}
        >
          <rect
            x={left}
            y={top}
            width={plotWidth}
            height={plotHeight}
            className="graph-plot-background"
          />
          {xTicks.map((tick) => (
            <g key={`x-${tick}`}>
              <line
                x1={xPosition(tick)}
                y1={top}
                x2={xPosition(tick)}
                y2={top + plotHeight}
                className="graph-grid-line"
              />
              <text
                x={xPosition(tick)}
                y={top + plotHeight + 20}
                className="graph-tick-label"
                textAnchor="middle"
              >
                {formatted(tick)}
              </text>
            </g>
          ))}
          {yTicks.map((tick) => (
            <g key={`y-${tick}`}>
              <line
                x1={left}
                y1={yPosition(tick)}
                x2={left + plotWidth}
                y2={yPosition(tick)}
                className="graph-grid-line"
              />
              <text
                x={left - 10}
                y={yPosition(tick) + 4}
                className="graph-tick-label"
                textAnchor="end"
              >
                {formatted(tick)}
              </text>
            </g>
          ))}
          <line
            x1={left}
            y1={top + plotHeight}
            x2={left + plotWidth}
            y2={top + plotHeight}
            className="graph-axis-line"
          />
          <line
            x1={left}
            y1={top}
            x2={left}
            y2={top + plotHeight}
            className="graph-axis-line"
          />
          <text
            x={left + plotWidth / 2}
            y={height - 9}
            className="graph-axis-label"
            textAnchor="middle"
          >
            {xAxis.label}
          </text>
          <text
            x={16}
            y={top + plotHeight / 2}
            className="graph-axis-label"
            textAnchor="middle"
            transform={`rotate(-90 16 ${top + plotHeight / 2})`}
          >
            {yAxis.label}
          </text>
          {plotted.map((point) => (
            <g key={point.id}>
              <circle
                cx={xPosition(point.x)}
                cy={yPosition(point.y)}
                r={7}
                className="graph-point-marker"
              />
              <text
                x={xPosition(point.x) + 9}
                y={yPosition(point.y) - 8}
                className="graph-point-label"
              >
                {point.label}
              </text>
            </g>
          ))}
        </svg>
        <figcaption>
          Point preview. Axis limits are supplied by the exercise; this check
          does not assess axis selection or scientific interpretation.
        </figcaption>
      </figure>
      <div className="graph-point-entries">
        {graph.points.map((point) => (
          <fieldset className="graph-point-entry" key={point.id}>
            <legend>{point.label}</legend>
            <div className="input-grid">
              {(["x", "y"] as const).map((coordinate) => {
                const axis = coordinate === "x" ? xAxis : yAxis;
                const fieldKey = `${point.id}_${coordinate}`;
                const inputId = `${idPrefix}-${point.id}-${coordinate}`;
                const errorId = `${inputId}-bounds-error`;
                const rawCoordinate = values[fieldKey] ?? "";
                const trimmedCoordinate = rawCoordinate.trim();
                let boundsError: string | null = null;
                if (trimmedCoordinate !== "") {
                  const parsed = Number(trimmedCoordinate);
                  if (!Number.isFinite(parsed)) {
                    boundsError = `Enter a finite coordinate between ${formatted(axis.minimum)} and ${formatted(axis.maximum)}.`;
                  } else if (parsed < axis.minimum || parsed > axis.maximum) {
                    boundsError = `Value ${formatted(parsed)} is outside the ${axis.label} axis bounds (${formatted(axis.minimum)} to ${formatted(axis.maximum)}).`;
                  }
                }
                const showBoundsError =
                  Boolean(boundsError) &&
                  (showAllValidation || Boolean(touched[fieldKey]));
                return (
                  <div key={coordinate}>
                    <label htmlFor={inputId}>{axis.label} coordinate</label>
                    <input
                      id={inputId}
                      name={fieldKey}
                      type="number"
                      inputMode="decimal"
                      step="any"
                      value={rawCoordinate}
                      onChange={(event) =>
                        onChange(point.id, coordinate, event.target.value)
                      }
                      onBlur={() =>
                        setTouched((previous) =>
                          previous[fieldKey]
                            ? previous
                            : { ...previous, [fieldKey]: true },
                        )
                      }
                      aria-invalid={showBoundsError ? "true" : "false"}
                      aria-describedby={showBoundsError ? errorId : undefined}
                      autoComplete="off"
                    />
                    {showBoundsError && boundsError ? (
                      <small id={errorId} className="field-error">
                        Error: {boundsError}
                      </small>
                    ) : null}
                  </div>
                );
              })}
            </div>
          </fieldset>
        ))}
      </div>
    </div>
  );
}

export function SymbolicExpressionInput({
  inputId,
  helpId,
  warningId,
  label,
  name,
  value,
  variables,
  required,
  maxLength = 1000,
  showValidation = false,
  onChange,
}: {
  inputId: string;
  helpId: string;
  warningId: string;
  label: string;
  name?: string;
  value: string;
  variables?: string[];
  required?: boolean;
  maxLength?: number;
  showValidation?: boolean;
  onChange: (nextValue: string) => void;
}) {
  const [interacted, setInteracted] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);
  const chipsGroupRef = useRef<HTMLDivElement | null>(null);
  const pendingCaretRef = useRef<number | null>(null);

  useEffect(() => {
    if (pendingCaretRef.current === null) return;
    const caret = pendingCaretRef.current;
    pendingCaretRef.current = null;
    const input = inputRef.current;
    if (input) {
      input.focus();
      try {
        input.setSelectionRange(caret, caret);
      } catch {
        // Ignore selection range errors on unsupported inputs.
      }
    }
  }, [value]);

  function insertSymbolicVariable(variable: string) {
    const input = inputRef.current;
    const start = input?.selectionStart ?? value.length;
    const end = input?.selectionEnd ?? value.length;
    const nextValue = `${value.slice(0, start)}${variable}${value.slice(end)}`;
    const nextCaret = start + variable.length;
    if (nextValue === value) {
      input?.focus();
      try {
        input?.setSelectionRange(nextCaret, nextCaret);
      } catch {
        // Ignore selection range errors on unsupported inputs.
      }
      return;
    }
    pendingCaretRef.current = nextCaret;
    onChange(nextValue);
    input?.focus();
  }

  const symbolicWarning =
    interacted || showValidation
      ? checkSymbolicExpressionSyntax(value, variables)
      : null;

  return (
    <div>
      <label htmlFor={inputId}>{label}</label>
      {variables && variables.length > 0 ? (
        <div
          ref={chipsGroupRef}
          className="variable-chips"
          role="group"
          aria-label="Insert declared variables"
        >
          <span className="muted variable-chips-label">
            Declared variables (click to insert):
          </span>
          {variables.map((variable) => (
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
        ref={inputRef}
        id={inputId}
        name={name}
        type="text"
        inputMode="text"
        value={value}
        onChange={(event) => onChange(event.target.value)}
        onBlur={(event) => {
          if (
            event.relatedTarget instanceof Node &&
            chipsGroupRef.current?.contains(event.relatedTarget)
          ) {
            return;
          }
          if (value.trim() !== "") {
            setInteracted(true);
          }
        }}
        required={required}
        maxLength={maxLength}
        autoComplete="off"
        autoCapitalize="off"
        spellCheck={false}
        aria-invalid={symbolicWarning ? "true" : "false"}
        aria-describedby={symbolicWarning ? `${helpId} ${warningId}` : helpId}
      />
      {symbolicWarning ? (
        <p id={warningId} className="field-warning">
          Warning: {symbolicWarning}
        </p>
      ) : null}
      <small id={helpId}>
        Use explicit multiplication (2*x) and ^ or ** for powers. Arithmetic
        expressions only; function calls are not supported.
      </small>
    </div>
  );
}

export function FileUploadInput({
  inputId,
  helpId,
  errorId,
  label,
  name,
  acceptedMediaTypes,
  maxUploadBytes,
  error,
  onFileChange,
  onErrorChange,
}: {
  inputId: string;
  helpId: string;
  errorId: string;
  label: string;
  name?: string;
  acceptedMediaTypes?: string[];
  maxUploadBytes?: number | null;
  error: string;
  onFileChange: (file: File | null) => void;
  onErrorChange: (message: string) => void;
}) {
  const limit = maxUploadBytes ?? DEFAULT_MAX_UPLOAD_BYTES;
  const accept = acceptedMediaTypes?.length
    ? acceptedMediaTypes.join(",")
    : ".csv,text/csv";

  return (
    <div>
      <label htmlFor={inputId}>{label}</label>
      <input
        id={inputId}
        name={name}
        type="file"
        accept={accept}
        onChange={(event) => {
          const file = event.currentTarget.files?.[0] ?? null;
          if (!file) {
            onErrorChange("");
            onFileChange(null);
            return;
          }
          if (file.size > limit) {
            event.currentTarget.value = "";
            onFileChange(null);
            onErrorChange(`The selected file is larger than ${limit} bytes.`);
            return;
          }
          onErrorChange("");
          onFileChange(file);
        }}
        aria-required="true"
        aria-invalid={error ? "true" : "false"}
        aria-describedby={error ? `${helpId} ${errorId}` : helpId}
      />
      <small id={helpId}>
        Upload UTF-8 CSV. Maximum size: {limit} bytes. The file is parsed as
        data; uploaded content is never executed.
      </small>
      {error ? (
        <p id={errorId} role="alert" className="field-error">
          {error}
        </p>
      ) : null}
    </div>
  );
}
