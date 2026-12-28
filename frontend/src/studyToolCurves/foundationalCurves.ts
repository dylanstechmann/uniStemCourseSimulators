/**
 * Eager aggregator for foundational curve builders.
 * Imported only by the eager test barrel `studyToolCurves.ts`.
 */
import type { StudyTool } from "../studyTools/shared";
import { buildFoundationalChemAnalyticalCurve } from "./foundationalChemAnalyticalCurves";
import { buildFoundationalMathPhysicsCurve } from "./foundationalMathPhysicsCurves";
import type { StudyToolCurve } from "./shared";

export function buildFoundationalCurve(
  tool: StudyTool,
  v: Record<string, number>,
  input: Record<string, string>,
): StudyToolCurve | null {
  return (
    buildFoundationalMathPhysicsCurve(tool, v) ??
    buildFoundationalChemAnalyticalCurve(tool, v, input)
  );
}
