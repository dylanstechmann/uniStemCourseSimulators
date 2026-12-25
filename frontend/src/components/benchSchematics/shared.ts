import type { ReactNode } from "react";
import type { BenchRun } from "../../types";

export type BenchLogEntry = BenchRun["log"][number];

export type BadgeState = "neutral" | "ok" | "warn" | "alert";

export type StatusBadge = {
  label: string;
  state: BadgeState;
};

export type SchematicView = {
  heading: string;
  caption: string;
  badges: StatusBadge[];
  svg: ReactNode;
};

export function panelMap(
  run: BenchRun,
  titleMatch: string,
): Map<string, string> {
  const panel = run.panels.find((item) => item.title.includes(titleMatch));
  const map = new Map<string, string>();
  if (!panel) return map;
  for (const [k, v] of panel.rows) {
    map.set(k, v);
  }
  return map;
}

export function panelRows(
  run: BenchRun,
  titleMatch: string,
): [string, string][] {
  return run.panels.find((item) => item.title.includes(titleMatch))?.rows ?? [];
}

export function latestActionEntry(
  log: BenchLogEntry[],
  actionName: string,
): BenchLogEntry | undefined {
  for (let i = log.length - 1; i >= 0; i -= 1) {
    if (log[i].name === actionName) return log[i];
  }
  return undefined;
}

export function readoutData(
  log: BenchLogEntry[],
  actionName: string,
): Record<string, unknown> | undefined {
  return latestActionEntry(log, actionName)?.events.find(
    (e) => e.kind === "readout",
  )?.data;
}

export function finiteNumber(value: unknown): number | null {
  return typeof value === "number" && Number.isFinite(value) ? value : null;
}

export function parseFirstNumber(text: string | undefined): number | null {
  if (!text) return null;
  const match = text.match(/-?\d+(?:\.\d+)?/);
  return match ? Number(match[0]) : null;
}

export function themeFill(state: BadgeState): string {
  if (state === "ok") return "var(--ok-bg)";
  if (state === "warn") return "var(--warn-bg)";
  if (state === "alert") return "var(--alert-bg)";
  return "var(--wash)";
}

export function themeStroke(state: BadgeState): string {
  if (state === "ok") return "var(--pine)";
  if (state === "warn") return "var(--warn-border)";
  if (state === "alert") return "var(--red)";
  return "var(--graph-border)";
}

export function adaptiveThemeStroke(state: BadgeState): string {
  return state === "alert" ? "var(--legend-secondary)" : themeStroke(state);
}

export function themeInk(state: BadgeState): string {
  if (state === "ok") return "var(--ok-ink)";
  if (state === "warn") return "var(--warn-ink)";
  if (state === "alert") return "var(--alert-ink)";
  return "var(--muted)";
}

export function strokeFor(state: BadgeState): string {
  if (state === "ok") return "#174b3a";
  if (state === "warn") return "#7a4d0b";
  if (state === "alert") return "#9a3029";
  return "#59685f";
}

export function fillFor(state: BadgeState): string {
  if (state === "ok") return "#e5f0e8";
  if (state === "warn") return "#fdf2e3";
  if (state === "alert") return "#fbeae9";
  return "#f1f5f0";
}
