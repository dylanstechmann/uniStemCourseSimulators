import type { StudyTool } from "./studyTools";
import { buildAutonomousOrFacilitiesCurve } from "./studyToolCurves/autonomousAndFacilitiesCurves";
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
    case "facilities-nuclear":
      return buildAutonomousOrFacilitiesCurve(tool, v, input);
    default:
      return null;
  }
}
