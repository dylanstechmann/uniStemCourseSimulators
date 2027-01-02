/**
 * Eager test and verification barrel for all study-tool curve generators.
 *
 * WARNING: MUST NOT be imported by production UI modules. Importing this barrel
 * eagerly bundles every curve generator into the initial chunk. Production code
 * must use `studyToolCatalog.ts` and load individual chunks lazily per chunk
 * via `loadStudyToolChunkForTool()` in `studyTools/categoryLoader.ts`.
 */
import type { StudyTool } from "./studyTools/shared";
import { buildAutonomousComputingCurve } from "./studyToolCurves/autonomousComputingCurves";
import { buildAutonomousRoboticsCurve } from "./studyToolCurves/autonomousRoboticsCurves";
import { buildFacilitiesCoreCurve } from "./studyToolCurves/facilitiesCoreCurves";
import { buildFacilitiesNuclearReactorCurve } from "./studyToolCurves/facilitiesNuclearReactorCurves";
import { buildFacilitiesRadiationEnergyCurve } from "./studyToolCurves/facilitiesRadiationEnergyCurves";
import { buildFoundationalChemAnalyticalCurve } from "./studyToolCurves/foundationalChemAnalyticalCurves";
import { buildFoundationalMathPhysicsCurve } from "./studyToolCurves/foundationalMathPhysicsCurves";
import { buildRegenerativeBioCurve } from "./studyToolCurves/regenerativeBioCurves";
import { buildRegenerativeDeliveryTissueCurve } from "./studyToolCurves/regenerativeDeliveryTissueCurves";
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
      return (
        buildFoundationalMathPhysicsCurve(tool, v) ??
        buildFoundationalChemAnalyticalCurve(tool, v, input)
      );
    case "regenerative":
      return (
        buildRegenerativeBioCurve(tool, v) ??
        buildRegenerativeDeliveryTissueCurve(tool, v)
      );
    case "autonomous-labs":
      return (
        buildAutonomousRoboticsCurve(tool, v, input) ??
        buildAutonomousComputingCurve(tool, v)
      );
    case "facilities-nuclear":
      return (
        buildFacilitiesCoreCurve(tool, v, input) ??
        buildFacilitiesNuclearReactorCurve(tool, v) ??
        buildFacilitiesRadiationEnergyCurve(tool, v)
      );
    default:
      return null;
  }
}
