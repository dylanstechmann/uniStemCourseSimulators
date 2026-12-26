/**
 * Eager aggregator for facilities-nuclear curve builders.
 * Imported only by the eager test barrel `studyToolCurves.ts`.
 */
import type { StudyTool } from "../studyTools/shared";
import { buildFacilitiesCoreCurve } from "./facilitiesCoreCurves";
import { buildFacilitiesEnergyNuclearCurve } from "./facilitiesEnergyNuclearCurves";
import type { StudyToolCurve } from "./shared";

export function buildFacilitiesCurve(
  tool: StudyTool,
  v: Record<string, number>,
  input: Record<string, string>,
): StudyToolCurve | null {
  return (
    buildFacilitiesCoreCurve(tool, v, input) ??
    buildFacilitiesEnergyNuclearCurve(tool, v)
  );
}
