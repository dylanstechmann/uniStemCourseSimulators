import { studyToolCatalog } from "../studyToolCatalog";
import type { StudyToolId } from "../studyToolCatalog";
import type { StudyToolCurve } from "../studyToolCurves/shared";
import type {
  StudyTool,
  StudyToolCategoryModule,
  StudyToolResult,
} from "./shared";

export type FacilitiesSubmodule = {
  specs: StudyTool[];
  calculate: (
    tool: StudyTool,
    input: Record<string, string>,
  ) => StudyToolResult;
  buildCurve: (
    tool: StudyTool,
    input: Record<string, string>,
  ) => StudyToolCurve | null;
};

export function mergeFacilitiesSubmodules(
  submodules: readonly FacilitiesSubmodule[],
): StudyToolCategoryModule {
  const ownerById = new Map<StudyToolId, FacilitiesSubmodule>();
  const specById = new Map<StudyToolId, StudyTool>();

  for (const sub of submodules) {
    for (const spec of sub.specs) {
      ownerById.set(spec.id, sub);
      specById.set(spec.id, spec);
    }
  }

  const orderedSpecs = studyToolCatalog
    .filter((meta) => meta.category === "facilities-nuclear")
    .map((meta) => {
      const spec = specById.get(meta.id);
      if (!spec) {
        throw new Error(
          `Missing facilities-nuclear study tool specification for "${meta.id}".`,
        );
      }
      return spec;
    });

  return {
    category: "facilities-nuclear",
    specs: orderedSpecs,
    calculate(tool, input) {
      const owner = ownerById.get(tool.id);
      if (!owner) {
        throw new Error(`Unknown facilities-nuclear study tool: ${tool.id}`);
      }
      return owner.calculate(tool, input);
    },
    buildCurve(tool, input) {
      const owner = ownerById.get(tool.id);
      return owner ? owner.buildCurve(tool, input) : null;
    },
  };
}
