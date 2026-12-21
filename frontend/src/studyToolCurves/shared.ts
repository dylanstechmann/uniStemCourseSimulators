import type { StudyTool } from "../studyTools";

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

export function fmt(n: number): string {
  if (!Number.isFinite(n)) return "—";
  if (Math.abs(n) < 1e-12) return "0";
  return Number(n.toPrecision(4)).toString();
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
