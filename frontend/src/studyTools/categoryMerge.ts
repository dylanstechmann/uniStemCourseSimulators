import { studyToolCatalog } from "../studyToolCatalog";
import type { StudyToolCategory, StudyToolId } from "../studyToolCatalog";
import type { StudyTool, StudyToolCategoryModule } from "./shared";

export class StudyToolMergeError extends Error {
  readonly toolId: StudyToolId | null;

  constructor(toolId: StudyToolId | null, message: string) {
    super(message);
    this.name = "StudyToolMergeError";
    this.toolId = toolId;
  }
}

export function mergeCategorySubmodules(
  category: StudyToolCategory,
  submodules: readonly StudyToolCategoryModule[],
): StudyToolCategoryModule {
  const ownerById = new Map<StudyToolId, StudyToolCategoryModule>();
  const specById = new Map<StudyToolId, StudyTool>();

  for (const sub of submodules) {
    if (sub.category !== category) {
      throw new StudyToolMergeError(
        sub.specs[0]?.id ?? null,
        `Submodule category "${sub.category}" does not match target category "${category}".`,
      );
    }
    for (const spec of sub.specs) {
      if (spec.category !== category) {
        throw new StudyToolMergeError(
          spec.id,
          `Study tool "${spec.id}" belongs to category "${spec.category}", expected "${category}".`,
        );
      }
      if (ownerById.has(spec.id)) {
        throw new StudyToolMergeError(
          spec.id,
          `Duplicate ${category} study tool specification for "${spec.id}".`,
        );
      }
      ownerById.set(spec.id, sub);
      specById.set(spec.id, spec);
    }
  }

  const orderedSpecs = studyToolCatalog
    .filter((meta) => meta.category === category)
    .map((meta) => {
      const spec = specById.get(meta.id);
      if (!spec) {
        throw new StudyToolMergeError(
          meta.id,
          `Missing ${category} study tool specification for "${meta.id}".`,
        );
      }
      return spec;
    });

  return {
    category,
    specs: orderedSpecs,
    calculate(tool, input) {
      const owner = ownerById.get(tool.id);
      if (!owner) {
        throw new Error(`Unknown ${category} study tool: ${tool.id}`);
      }
      return owner.calculate(tool, input);
    },
    buildCurve(tool, input) {
      const owner = ownerById.get(tool.id);
      return owner ? owner.buildCurve(tool, input) : null;
    },
  };
}
