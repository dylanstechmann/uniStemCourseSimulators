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

export function parseFirstNumber(text: string | undefined): number | null {
  if (!text) return null;
  const match = text.match(/-?\d+(?:\.\d+)?/);
  return match ? Number(match[0]) : null;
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
