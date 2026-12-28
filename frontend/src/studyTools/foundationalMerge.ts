import { studyToolCatalog } from "../studyToolCatalog";
import type { StudyToolId } from "../studyToolCatalog";
import { StudyToolMergeError } from "./facilitiesMerge";
import type { StudyTool, StudyToolCategoryModule } from "./shared";

export { StudyToolMergeError };

export function mergeFoundationalSubmodules(
  submodules: readonly StudyToolCategoryModule[],
): StudyToolCategoryModule {
  const ownerById = new Map<StudyToolId, StudyToolCategoryModule>();
  const specById = new Map<StudyToolId, StudyTool>();

  for (const sub of submodules) {
    for (const spec of sub.specs) {
      if (ownerById.has(spec.id)) {
        throw new StudyToolMergeError(
          spec.id,
          `Duplicate foundational study tool specification for "${spec.id}".`,
        );
      }
      ownerById.set(spec.id, sub);
      specById.set(spec.id, spec);
    }
  }

  const orderedSpecs = studyToolCatalog
    .filter((meta) => meta.category === "foundational")
    .map((meta) => {
      const spec = specById.get(meta.id);
      if (!spec) {
        throw new StudyToolMergeError(
          meta.id,
          `Missing foundational study tool specification for "${meta.id}".`,
        );
      }
      return spec;
    });

  return {
    category: "foundational",
    specs: orderedSpecs,
    calculate(tool, input) {
      const owner = ownerById.get(tool.id);
      if (!owner) {
        throw new Error(`Unknown foundational study tool: ${tool.id}`);
      }
      return owner.calculate(tool, input);
    },
    buildCurve(tool, input) {
      const owner = ownerById.get(tool.id);
      return owner ? owner.buildCurve(tool, input) : null;
    },
  };
}
