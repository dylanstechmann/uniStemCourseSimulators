import type { StudyTool } from "./studyTools/shared";
import { buildAutonomousCurve } from "./studyToolCurves/autonomousCurves";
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
      return buildAutonomousCurve(tool, v, input);
    case "facilities-nuclear":
      return buildFacilitiesCurve(tool, v, input);
    default:
      return null;
  }
}
