/**
 * Eager aggregator for regenerative curve builders.
 * Imported only by the eager test barrel `studyToolCurves.ts`.
 */
import type { StudyTool } from "../studyTools/shared";
import { buildRegenerativeBioCurve } from "./regenerativeBioCurves";
import { buildRegenerativeDeliveryTissueCurve } from "./regenerativeDeliveryTissueCurves";
import type { StudyToolCurve } from "./shared";

export function buildRegenerativeCurve(
  tool: StudyTool,
  v: Record<string, number>,
): StudyToolCurve | null {
  return (
    buildRegenerativeBioCurve(tool, v) ??
    buildRegenerativeDeliveryTissueCurve(tool, v)
  );
}
