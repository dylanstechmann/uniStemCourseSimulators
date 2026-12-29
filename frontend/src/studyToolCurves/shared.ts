import type { StudyTool } from "../studyTools/shared";

export type CurvePoint = { x: number; y: number };

export type CurveSeries = {
  label: string;
  tone: "primary" | "secondary" | "tertiary";
  style: "solid" | "dashed" | "dotted" | "points";
  points: CurvePoint[];
};

export type CurveMarker = {
  label: string;
  x: number;
  y?: number;
  tone?: "primary" | "secondary" | "tertiary" | "accent";
};

export type StudyToolCurve = {
  title: string;
  caption: string;
  xLabel: string;
  yLabel: string;
  xUnit?: string;
  yUnit?: string;
  xMin: number;
  xMax: number;
  yMin: number;
  yMax: number;
  zeroLineY?: boolean;
  series: CurveSeries[];
  markers: CurveMarker[];
  tableHeaders: string[];
  tableRows: string[][];
};

export function curvesShareAxes(a: StudyToolCurve, b: StudyToolCurve): boolean {
  return (
    a.xLabel === b.xLabel &&
    a.yLabel === b.yLabel &&
    a.xUnit === b.xUnit &&
    a.yUnit === b.yUnit
  );
}

const SUPERSCRIPT_DIGITS: Record<string, string> = {
  "-": "⁻",
  "0": "⁰",
  "1": "¹",
  "2": "²",
  "3": "³",
  "4": "⁴",
  "5": "⁵",
  "6": "⁶",
  "7": "⁷",
  "8": "⁸",
  "9": "⁹",
};

export function fmt(n: number): string {
  if (!Number.isFinite(n)) return "—";
  if (Math.abs(n) < 1e-12) return "0";
  return Number(n.toPrecision(4)).toString();
}

export function fmtSci(n: number): string {
  if (!Number.isFinite(n)) return "—";
  if (n === 0) return "0";
  const abs = Math.abs(n);
  if (abs >= 1e-4 && abs < 1e6) {
    return Number(n.toPrecision(4)).toString();
  }
  const [mantissaRaw, expRaw] = n.toExponential(3).split("e");
  const mantissa = Number(mantissaRaw).toString();
  const exp = Number(expRaw);
  const expStr = String(exp)
    .split("")
    .map((ch) => SUPERSCRIPT_DIGITS[ch] ?? ch)
    .join("");
  return `${mantissa}×10${expStr}`;
}

export function parseValues(
  tool: StudyTool,
  input: Record<string, string>,
): Record<string, number> | null {
  const values: Record<string, number> = {};
  for (const field of tool.fields) {
    const raw = input[field.id]?.trim();
    const value = Number(raw);
    if (!raw || !Number.isFinite(value)) return null;
    if (
      field.minimum !== undefined &&
      (field.exclusiveMinimum ? value <= field.minimum : value < field.minimum)
    ) {
      return null;
    }
    if (field.maximum !== undefined && value > field.maximum) {
      return null;
    }
    values[field.id] = value;
  }
  return values;
}

export function sampleIndices(length: number, count = 6): number[] {
  if (length <= count) return Array.from({ length }, (_, i) => i);
  return Array.from({ length: count }, (_, i) =>
    Math.round((i * (length - 1)) / (count - 1)),
  );
}

export function curveSeries(
  label: string,
  points: CurvePoint[],
  tone: CurveSeries["tone"] = "primary",
  style: CurveSeries["style"] = "solid",
): CurveSeries {
  return { label, tone, style, points };
}

export function curveMarker(
  label: string,
  x: number,
  y?: number,
  tone: CurveMarker["tone"] = "accent",
): CurveMarker {
  return y === undefined ? { label, x, tone } : { label, x, y, tone };
}
