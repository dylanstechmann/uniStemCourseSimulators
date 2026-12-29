/**
 * Eager test and verification barrel for all study-tool curve generators.
 *
 * WARNING: MUST NOT be imported by production UI modules. Importing this barrel
 * eagerly bundles every curve generator into the initial chunk. Production code
 * must use `studyToolCatalog.ts` + `studyTools/categoryLoader.ts` to load curve
 * builders lazily per category.
 */
import type { StudyTool } from "./studyTools/shared";
import { buildAutonomousComputingCurve } from "./studyToolCurves/autonomousComputingCurves";
import { buildAutonomousRoboticsCurve } from "./studyToolCurves/autonomousRoboticsCurves";
import { buildFacilitiesCurve } from "./studyToolCurves/facilitiesCurves";
import { buildFoundationalCurve } from "./studyToolCurves/foundationalCurves";
import { buildRegenerativeCurve } from "./studyToolCurves/regenerativeCurves";
import { parseValues, type StudyToolCurve } from "./studyToolCurves/shared";

export type {
  CurveMarker,
  CurvePoint,
  CurveSeries,
  StudyToolCurve,
} from "./studyToolCurves/shared";

export function buildStudyToolCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;

  switch (tool.category) {
    case "foundational":
      return buildFoundationalCurve(tool, v, input);
    case "regenerative":
      return buildRegenerativeCurve(tool, v);
    case "autonomous-labs":
      return (
        buildAutonomousRoboticsCurve(tool, v, input) ??
        buildAutonomousComputingCurve(tool, v)
      );
    case "facilities-nuclear":
      return buildFacilitiesCurve(tool, v, input);
    default:
      return null;
  }
}
