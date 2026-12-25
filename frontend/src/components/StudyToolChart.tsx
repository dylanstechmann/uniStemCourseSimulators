import { useEffect, useId, useRef, useState } from "react";
import type { CurveSeries, StudyToolCurve } from "../studyToolCurves/shared";

const WIDTH = 640;
const HEIGHT = 260;
const PAD = { top: 22, right: 24, bottom: 44, left: 66 };
const PLOT_W = WIDTH - PAD.left - PAD.right;
const PLOT_H = HEIGHT - PAD.top - PAD.bottom;

const TONE_COLOR: Record<string, string> = {
  primary: "var(--pine)",
  secondary: "var(--legend-secondary)",
  tertiary: "var(--legend-tertiary)",
  accent: "var(--warn-ink)",
};

const PLAIN_NUMERIC_CELL = /^-?(?:\d+\.?\d*|\.\d+)$/;

function sanitizeCsvFormulaCell(raw: string): string {
  const trimmedStart = raw.replace(/^[ \t\r\n]+/, "");
  const first = raw[0];
  const trimmedFirst = trimmedStart[0];
  const startsWithUnsafeControl = first === "\t" || first === "\r";
  const startsWithFormulaTrigger =
    first === "=" ||
    first === "+" ||
    first === "@" ||
    (first === "-" && !PLAIN_NUMERIC_CELL.test(raw)) ||
    trimmedFirst === "=" ||
    trimmedFirst === "+" ||
    trimmedFirst === "@" ||
    (trimmedFirst === "-" && !PLAIN_NUMERIC_CELL.test(trimmedStart));
  if (startsWithUnsafeControl || startsWithFormulaTrigger) {
    return `'${raw}`;
  }
  return raw;
}

export function serializeCurveCsv(
  curve: Pick<StudyToolCurve, "tableHeaders" | "tableRows">,
): string {
  const formatCell = (value: string): string => {
    const safe = sanitizeCsvFormulaCell(value);
    if (/[",\r\n]/.test(safe)) {
      return `"${safe.replace(/"/g, '""')}"`;
    }
    return safe;
  };
  const rows = [curve.tableHeaders, ...curve.tableRows];
  return `${rows.map((row) => row.map(formatCell).join(",")).join("\r\n")}\r\n`;
}

export function downloadCurveCsv(toolId: string, csv: string): boolean {
  if (
    typeof document === "undefined" ||
    typeof Blob === "undefined" ||
    typeof URL === "undefined" ||
    typeof URL.createObjectURL !== "function"
  ) {
    return false;
  }

  let link: HTMLAnchorElement | null = null;
  let objectUrl = "";
  let succeeded = false;
  try {
    const blob = new Blob([csv], {
      type: "text/csv;charset=utf-8",
    });
    objectUrl = URL.createObjectURL(blob);
    link = document.createElement("a");
    link.href = objectUrl;
    const safeId =
      toolId.replace(/[^a-zA-Z0-9._-]+/g, "-").replace(/^-+|-+$/g, "") ||
      "study-tool";
    link.download = `${safeId}-curve.csv`;
    document.body.append(link);
    link.click();
    succeeded = true;
    return true;
  } catch {
    if (objectUrl && typeof URL.revokeObjectURL === "function") {
      try {
        URL.revokeObjectURL(objectUrl);
      } catch {
        // Ignore teardown error from synthetic URL implementations.
      }
    }
    return false;
  } finally {
    link?.remove();
    if (succeeded && objectUrl && typeof URL.revokeObjectURL === "function") {
      const urlToRevoke = objectUrl;
      const revoke = () => {
        try {
          URL.revokeObjectURL(urlToRevoke);
        } catch {
          // Ignore teardown error from synthetic URL implementations.
        }
      };
      if (typeof setTimeout === "function") {
        setTimeout(revoke, 10_000);
      } else {
        revoke();
      }
    }
  }
}

function dashFor(style: CurveSeries["style"]): string | undefined {
  if (style === "dashed") return "7 5";
  if (style === "dotted") return "2 4";
  return undefined;
}

function fmtTick(n: number): string {
  if (Math.abs(n) < 1e-12) return "0";
  return Number(n.toPrecision(3)).toString();
}

export function StudyToolChart({
  toolId,
  curve,
}: {
  toolId: string;
  curve: StudyToolCurve | null;
}) {
  if (!curve) return null;
  return <CurveFigure toolId={toolId} curve={curve} />;
}

function CurveFigure({
  toolId,
  curve,
}: {
  toolId: string;
  curve: StudyToolCurve;
}) {
  const [feedback, setFeedback] = useState<{
    state: "idle" | "downloaded" | "failed";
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
  }, [toolId, curve]);

  useEffect(() => {
    return () => {
      if (timerRef.current !== null) {
        clearTimeout(timerRef.current);
      }
    };
  }, []);

  function handleDownloadCsv() {
    if (timerRef.current !== null) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
    const csv = serializeCurveCsv(curve);
    const ok = downloadCurveCsv(toolId, csv);
    let message = ok ? "Downloaded curve CSV" : "Download failed";
    if (message === lastMessageRef.current) {
      message += "\u00A0";
    }
    lastMessageRef.current = message;
    setFeedback({ state: ok ? "downloaded" : "failed", message });
    timerRef.current = setTimeout(() => {
      setFeedback({ state: "idle", message: "" });
      timerRef.current = null;
    }, 2000);
  }

  const xSpan = Math.max(curve.xMax - curve.xMin, 1e-12);
  const ySpan = Math.max(curve.yMax - curve.yMin, 1e-12);
  const mapX = (x: number) => PAD.left + ((x - curve.xMin) / xSpan) * PLOT_W;
  const mapY = (y: number) =>
    PAD.top + PLOT_H - ((y - curve.yMin) / ySpan) * PLOT_H;

  const xTicks = [0, 0.25, 0.5, 0.75, 1].map(
    (f) => curve.xMin + f * (curve.xMax - curve.xMin),
  );
  const yTicks = [0, 0.25, 0.5, 0.75, 1].map(
    (f) => curve.yMin + f * (curve.yMax - curve.yMin),
  );

  const instanceId = useId();
  const titleId = `chart-title-${toolId}-${instanceId}`;
  const tableCaptionId = `chart-table-${toolId}-${instanceId}`;
  return (
    <figure className="study-tool-chart">
      <div className="chart-header">
        <strong id={titleId}>{curve.title}</strong>
        <ul className="chart-legend" role="list" aria-label="Plot series">
          {curve.series.map((series) => (
            <li key={series.label}>
              <span
                className={`legend-swatch legend-${series.tone} legend-${series.style}`}
                aria-hidden="true"
              />
              {series.label}
            </li>
          ))}
        </ul>
      </div>
      <svg
        className="study-tool-svg"
        width={WIDTH}
        height={HEIGHT}
        viewBox={`0 0 ${WIDTH} ${HEIGHT}`}
        role="img"
        aria-labelledby={titleId}
      >
        <title>{curve.title}</title>
        <rect
          x={PAD.left}
          y={PAD.top}
          width={PLOT_W}
          height={PLOT_H}
          fill="var(--graph-bg)"
          stroke="var(--graph-border)"
        />
        {yTicks.map((tick, idx) => {
          const py = mapY(tick);
          return (
            <g key={`yt-${idx}`}>
              <line
                x1={PAD.left}
                y1={py}
                x2={PAD.left + PLOT_W}
                y2={py}
                stroke="var(--graph-grid)"
              />
              <text
                x={PAD.left - 8}
                y={py + 4}
                textAnchor="end"
                fontSize="11"
                fill="var(--muted)"
              >
                {fmtTick(tick)}
              </text>
            </g>
          );
        })}
        {xTicks.map((tick, idx) => {
          const px = mapX(tick);
          return (
            <g key={`xt-${idx}`}>
              <line
                x1={px}
                y1={PAD.top}
                x2={px}
                y2={PAD.top + PLOT_H}
                stroke="var(--graph-grid)"
              />
              <text
                x={px}
                y={PAD.top + PLOT_H + 16}
                textAnchor="middle"
                fontSize="11"
                fill="var(--muted)"
              >
                {fmtTick(tick)}
              </text>
            </g>
          );
        })}
        {curve.zeroLineY && curve.yMin < 0 && curve.yMax > 0 && (
          <line
            x1={PAD.left}
            y1={mapY(0)}
            x2={PAD.left + PLOT_W}
            y2={mapY(0)}
            stroke="var(--graph-axis)"
            strokeWidth="1.2"
          />
        )}
        {curve.markers.map((marker) => {
          if (marker.x < curve.xMin || marker.x > curve.xMax) return null;
          const mx = mapX(marker.x);
          const color = TONE_COLOR[marker.tone ?? "accent"];
          return (
            <g key={`m-${marker.label}`}>
              <line
                x1={mx}
                y1={PAD.top}
                x2={mx}
                y2={PAD.top + PLOT_H}
                stroke={color}
                strokeWidth="1.2"
                strokeDasharray="3 3"
                opacity="0.7"
              />
              {marker.y !== undefined && (
                <circle
                  cx={mx}
                  cy={mapY(marker.y)}
                  r="4.5"
                  fill={color}
                  stroke="var(--graph-bg)"
                  strokeWidth="1.5"
                />
              )}
            </g>
          );
        })}
        {curve.series.map((series) => {
          const color = TONE_COLOR[series.tone];
          if (series.style === "points") {
            return (
              <g key={series.label}>
                <polyline
                  fill="none"
                  stroke={color}
                  strokeWidth="1.4"
                  strokeDasharray="2 3"
                  points={series.points
                    .map(
                      (p) => `${mapX(p.x).toFixed(1)},${mapY(p.y).toFixed(1)}`,
                    )
                    .join(" ")}
                />
                {series.points.map((p, idx) => (
                  <circle
                    key={idx}
                    cx={mapX(p.x)}
                    cy={mapY(p.y)}
                    r="3.2"
                    fill={color}
                  />
                ))}
              </g>
            );
          }
          return (
            <polyline
              key={series.label}
              fill="none"
              stroke={color}
              strokeWidth="2.4"
              strokeDasharray={dashFor(series.style)}
              points={series.points
                .map((p) => `${mapX(p.x).toFixed(1)},${mapY(p.y).toFixed(1)}`)
                .join(" ")}
            />
          );
        })}
        <text
          x={PAD.left + PLOT_W / 2}
          y={HEIGHT - 8}
          textAnchor="middle"
          fontSize="12"
          fontWeight="600"
          fill="var(--graph-text)"
        >
          {curve.xLabel}
        </text>
        <text
          x={16}
          y={PAD.top + PLOT_H / 2}
          textAnchor="middle"
          fontSize="12"
          fontWeight="600"
          fill="var(--graph-text)"
          transform={`rotate(-90 16 ${PAD.top + PLOT_H / 2})`}
        >
          {curve.yLabel}
        </text>
      </svg>
      {curve.markers.length > 0 && (
        <ul
          className="chart-markers"
          role="list"
          aria-label="Reference markers"
        >
          {curve.markers.map((marker) => (
            <li key={marker.label}>{marker.label}</li>
          ))}
        </ul>
      )}
      <figcaption className="muted">{curve.caption}</figcaption>
      <div className="actions">
        <span className="copy-control">
          <button
            type="button"
            className="copy-button"
            onClick={handleDownloadCsv}
            data-downloaded={feedback.state === "downloaded" ? "" : undefined}
            data-failed={feedback.state === "failed" ? "" : undefined}
          >
            Download curve (.csv)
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
      <details className="chart-table-disclosure">
        <summary>View sampled curve values</summary>
        <div
          className="table-scroll"
          tabIndex={0}
          role="region"
          aria-labelledby={tableCaptionId}
        >
          <table>
            <caption id={tableCaptionId}>
              Sampled numerical values for {curve.title}
            </caption>
            <thead>
              <tr>
                {curve.tableHeaders.map((head) => (
                  <th key={head} scope="col">
                    {head}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {curve.tableRows.map((row, rIdx) => (
                <tr key={rIdx}>
                  {row.map((cell, cIdx) => (
                    <td key={cIdx}>{cell}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </details>
    </figure>
  );
}
