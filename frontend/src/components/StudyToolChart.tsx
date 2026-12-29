import { memo, useEffect, useId, useMemo, useRef, useState } from "react";
import { downloadTextFile } from "../downloadFile";
import { sanitizeSpreadsheetCell } from "../spreadsheetSanitize";
import {
  curvesShareAxes,
  type CurveSeries,
  type StudyToolCurve,
} from "../studyToolCurves/shared";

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

const BASELINE_DASH_PATTERNS = [
  "3 3",
  "9 3 2 3",
  "1.5 3.5",
  "12 3 2 3 2 3",
] as const;

const BASELINE_STYLE_LABELS = [
  "short-dashed",
  "dash-dotted",
  "fine-dotted",
  "long-dash double-dotted",
] as const;

type BaselineMarkerShape = "circle" | "square" | "diamond" | "triangle";

const BASELINE_MARKER_SHAPES: readonly BaselineMarkerShape[] = [
  "circle",
  "square",
  "diamond",
  "triangle",
];

function baselineDashFor(index: number): string {
  return BASELINE_DASH_PATTERNS[index % BASELINE_DASH_PATTERNS.length];
}

function baselineMarkerShapeFor(index: number): BaselineMarkerShape {
  return BASELINE_MARKER_SHAPES[index % BASELINE_MARKER_SHAPES.length];
}

function baselineMarkerIndices(length: number): number[] {
  if (length <= 0) return [];
  if (length <= 4) return Array.from({ length }, (_, i) => i);
  return [1, 2, 3, 4].map((step) => Math.round((step * (length - 1)) / 5));
}

function renderBaselineMarker(
  shape: BaselineMarkerShape,
  cx: number,
  cy: number,
  key: string,
  size = 3.2,
) {
  const common = {
    fill: "var(--graph-bg)",
    stroke: "var(--graph-baseline)",
    strokeWidth: "1.5",
    "data-series": "baseline-marker",
    "data-baseline-shape": shape,
  } as const;
  if (shape === "square") {
    return (
      <rect
        key={key}
        x={cx - size}
        y={cy - size}
        width={size * 2}
        height={size * 2}
        {...common}
      />
    );
  }
  if (shape === "diamond") {
    const d = size + 0.8;
    return (
      <polygon
        key={key}
        points={`${cx},${cy - d} ${cx + d},${cy} ${cx},${cy + d} ${cx - d},${cy}`}
        {...common}
      />
    );
  }
  if (shape === "triangle") {
    const h = size + 0.8;
    return (
      <polygon
        key={key}
        points={`${cx},${cy - h} ${cx + h},${cy + size} ${cx - h},${cy + size}`}
        {...common}
      />
    );
  }
  return <circle key={key} cx={cx} cy={cy} r={size} {...common} />;
}

export function serializeCurveCsv(
  curve: Pick<StudyToolCurve, "tableHeaders" | "tableRows">,
): string {
  const formatCell = (value: string): string => {
    const safe = sanitizeSpreadsheetCell(value, {
      allowSignedNumber: true,
      allowSignedKatex: false,
    });
    if (/[",\r\n]/.test(safe)) {
      return `"${safe.replace(/"/g, '""')}"`;
    }
    return safe;
  };
  const rows = [curve.tableHeaders, ...curve.tableRows];
  return `${rows.map((row) => row.map(formatCell).join(",")).join("\r\n")}\r\n`;
}

export function downloadCurveCsv(toolId: string, csv: string): boolean {
  const safeId =
    toolId.replace(/[^a-zA-Z0-9._-]+/g, "-").replace(/^-+|-+$/g, "") ||
    "study-tool";
  return downloadTextFile(`${safeId}-curve.csv`, csv, "text/csv;charset=utf-8");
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

export const StudyToolChart = memo(function StudyToolChart({
  toolId,
  curve,
  baselineCurve = null,
}: {
  toolId: string;
  curve: StudyToolCurve | null;
  baselineCurve?: StudyToolCurve | null;
}) {
  if (!curve) return null;
  return (
    <CurveFigure toolId={toolId} curve={curve} baselineCurve={baselineCurve} />
  );
});

function CurveFigure({
  toolId,
  curve,
  baselineCurve,
}: {
  toolId: string;
  curve: StudyToolCurve;
  baselineCurve: StudyToolCurve | null;
}) {
  const [feedback, setFeedback] = useState<{
    state: "idle" | "downloaded" | "failed";
    message: string;
  }>({ state: "idle", message: "" });
  const timerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const lastMessageRef = useRef("");

  useEffect(() => {
    setFeedback({ state: "idle", message: "" });
    lastMessageRef.current = "";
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
    if (ok) {
      timerRef.current = setTimeout(() => {
        setFeedback({ state: "idle", message: "" });
        timerRef.current = null;
      }, 2000);
    }
  }

  const activeBaseline =
    baselineCurve && curvesShareAxes(curve, baselineCurve)
      ? baselineCurve
      : null;

  const { xMin, xMax, yMin, yMax } = useMemo(() => {
    let nextXMin = curve.xMin;
    let nextXMax = curve.xMax;
    let nextYMin = curve.yMin;
    let nextYMax = curve.yMax;
    if (activeBaseline) {
      nextXMin = Math.min(nextXMin, activeBaseline.xMin);
      nextXMax = Math.max(nextXMax, activeBaseline.xMax);
      nextYMin = Math.min(nextYMin, activeBaseline.yMin);
      nextYMax = Math.max(nextYMax, activeBaseline.yMax);
      for (const series of [...curve.series, ...activeBaseline.series]) {
        for (const point of series.points) {
          if (Number.isFinite(point.x)) {
            if (point.x < nextXMin) nextXMin = point.x;
            if (point.x > nextXMax) nextXMax = point.x;
          }
          if (Number.isFinite(point.y)) {
            if (point.y < nextYMin) nextYMin = point.y;
            if (point.y > nextYMax) nextYMax = point.y;
          }
        }
      }
    }
    return { xMin: nextXMin, xMax: nextXMax, yMin: nextYMin, yMax: nextYMax };
  }, [curve, activeBaseline]);

  const xSpan = Math.max(xMax - xMin, 1e-12);
  const ySpan = Math.max(yMax - yMin, 1e-12);
  const mapX = (x: number) => PAD.left + ((x - xMin) / xSpan) * PLOT_W;
  const mapY = (y: number) => PAD.top + PLOT_H - ((y - yMin) / ySpan) * PLOT_H;

  const xTicks = [0, 0.25, 0.5, 0.75, 1].map((f) => xMin + f * (xMax - xMin));
  const yTicks = [0, 0.25, 0.5, 0.75, 1].map((f) => yMin + f * (yMax - yMin));

  const instanceId = useId();
  const titleId = `chart-title-${toolId}-${instanceId}`;
  const descId = `chart-desc-${toolId}-${instanceId}`;
  const tableCaptionId = `chart-table-${toolId}-${instanceId}`;
  const multiSeriesBaseline = (activeBaseline?.series.length ?? 0) > 1;
  const currentSeriesSummary = curve.series
    .map((s) => `${s.label} (${s.style ?? "solid"})`)
    .join(", ");
  const baselineSeriesSummary = activeBaseline
    ? activeBaseline.series
        .map((s, idx) => {
          const styleWord =
            BASELINE_STYLE_LABELS[idx % BASELINE_STYLE_LABELS.length];
          const markerNote = multiSeriesBaseline
            ? ` with hollow ${baselineMarkerShapeFor(idx)} markers`
            : "";
          return `${s.label} (${styleWord}${markerNote})`;
        })
        .join(", ")
    : "";
  const svgDescription = activeBaseline
    ? `${curve.caption} Compares current series (${currentSeriesSummary}) against pinned baseline (${baselineSeriesSummary}) over shared axes ${curve.xLabel} from ${fmtTick(xMin)} to ${fmtTick(xMax)} and ${curve.yLabel} from ${fmtTick(yMin)} to ${fmtTick(yMax)}.`
    : `${curve.caption} Plots ${curve.yLabel} versus ${curve.xLabel} from ${fmtTick(xMin)} to ${fmtTick(xMax)} for series: ${currentSeriesSummary}.`;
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
              {activeBaseline ? `Current (${series.label})` : series.label}
            </li>
          ))}
          {activeBaseline?.series.map((series, idx) => {
            const dashPattern = baselineDashFor(idx);
            const markerShape = baselineMarkerShapeFor(idx);
            return (
              <li key={`pinned-baseline-${series.label}-${idx}`}>
                <svg
                  className="legend-swatch legend-baseline legend-dashed"
                  width="28"
                  height="12"
                  viewBox="0 0 28 12"
                  aria-hidden="true"
                  focusable="false"
                >
                  <line
                    x1="0"
                    y1="6"
                    x2="28"
                    y2="6"
                    stroke="var(--graph-baseline)"
                    strokeWidth="2.2"
                    strokeDasharray={dashPattern}
                  />
                  {multiSeriesBaseline &&
                    renderBaselineMarker(
                      markerShape,
                      14,
                      6,
                      `legend-marker-${idx}`,
                      2.6,
                    )}
                </svg>
                {multiSeriesBaseline
                  ? `Pinned baseline: ${series.label}`
                  : `Pinned baseline (${series.label})`}
              </li>
            );
          })}
        </ul>
      </div>
      <svg
        className="study-tool-svg"
        width={WIDTH}
        height={HEIGHT}
        viewBox={`0 0 ${WIDTH} ${HEIGHT}`}
        role="img"
        aria-labelledby={titleId}
        aria-describedby={descId}
      >
        <title>{curve.title}</title>
        <desc id={descId}>{svgDescription}</desc>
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
        {curve.zeroLineY && yMin < 0 && yMax > 0 && (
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
          if (marker.x < xMin || marker.x > xMax) return null;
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
        {activeBaseline?.series.map((series, idx) => {
          const dashPattern = baselineDashFor(idx);
          const markerShape = baselineMarkerShapeFor(idx);
          const sampleIdxs = multiSeriesBaseline
            ? baselineMarkerIndices(series.points.length)
            : [];
          return (
            <g
              key={`baseline-${series.label}-${idx}`}
              data-baseline-index={idx}
            >
              <polyline
                data-series="baseline"
                data-baseline-index={idx}
                fill="none"
                stroke="var(--graph-baseline)"
                strokeWidth="2.2"
                strokeDasharray={dashPattern}
                points={series.points
                  .map((p) => `${mapX(p.x).toFixed(1)},${mapY(p.y).toFixed(1)}`)
                  .join(" ")}
              />
              {sampleIdxs.map((ptIdx) => {
                const pt = series.points[ptIdx];
                return renderBaselineMarker(
                  markerShape,
                  mapX(pt.x),
                  mapY(pt.y),
                  `bm-${idx}-${ptIdx}`,
                );
              })}
            </g>
          );
        })}
        {curve.series.map((series) => {
          const color = TONE_COLOR[series.tone];
          if (series.style === "points") {
            return (
              <g key={series.label}>
                <polyline
                  data-series="current"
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
              data-series="current"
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
            {feedback.message}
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
