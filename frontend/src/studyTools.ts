/**
 * Eager test and verification barrel for all study-tool chunk modules.
 *
 * WARNING: MUST NOT be imported by production UI modules. Importing this barrel
 * eagerly bundles all 91 study tool specifications and calculators into the
 * initial chunk. Production code must use `studyToolCatalog.ts` for lightweight
 * metadata and load individual chunks lazily per chunk via
 * `loadStudyToolChunkForTool()` in `studyTools/categoryLoader.ts`.
 */
import { studyToolCatalog } from "./studyToolCatalog";
import type { StudyToolId } from "./studyToolCatalog";
import { autonomousComputingSubmodule } from "./studyTools/autonomousComputingTools";
import { autonomousRoboticsSubmodule } from "./studyTools/autonomousRoboticsTools";
import { facilitiesCoreSubmodule } from "./studyTools/facilitiesCoreTools";
import { facilitiesNuclearReactorSubmodule } from "./studyTools/facilitiesNuclearReactorTools";
import { facilitiesRadiationEnergySubmodule } from "./studyTools/facilitiesRadiationEnergyTools";
import { foundationalChemAnalyticalSubmodule } from "./studyTools/foundationalChemAnalyticalTools";
import { foundationalMathPhysicsSubmodule } from "./studyTools/foundationalMathPhysicsTools";
import { regenerativeBioSubmodule } from "./studyTools/regenerativeBioTools";
import { regenerativeDeliveryTissueSubmodule } from "./studyTools/regenerativeDeliveryTissueTools";
import type {
  StudyTool,
  StudyToolCategoryModule,
  StudyToolResult,
} from "./studyTools/shared";

const studyToolSubmodules: readonly StudyToolCategoryModule[] = [
  foundationalMathPhysicsSubmodule,
  foundationalChemAnalyticalSubmodule,
  regenerativeBioSubmodule,
  regenerativeDeliveryTissueSubmodule,
  autonomousRoboticsSubmodule,
  autonomousComputingSubmodule,
  facilitiesCoreSubmodule,
  facilitiesNuclearReactorSubmodule,
  facilitiesRadiationEnergySubmodule,
];

export {
  studyToolCategories,
  studyToolCategoryForId,
  studyToolsForCourse,
} from "./studyToolCatalog";
export type {
  StudyToolCategory,
  StudyToolId,
  StudyToolMeta,
} from "./studyToolCatalog";
export type {
  StudyTool,
  StudyToolCategoryModule,
  StudyToolControl,
  StudyToolField,
  StudyToolResult,
  StudyToolSpec,
} from "./studyTools/shared";

type HydratedStudyToolEntry = {
  tool: StudyTool;
  calculate: StudyToolCategoryModule["calculate"];
};

const hydratedById = new Map<StudyToolId, HydratedStudyToolEntry>();
for (const submodule of studyToolSubmodules) {
  for (const tool of submodule.specs) {
    if (tool.category !== submodule.category) {
      throw new Error(
        `Study tool "${tool.id}" belongs to category "${tool.category}", expected "${submodule.category}".`,
      );
    }
    if (hydratedById.has(tool.id)) {
      throw new Error(`Duplicate study tool specification for "${tool.id}".`);
    }
    hydratedById.set(tool.id, { tool, calculate: submodule.calculate });
  }
}

const catalogIds = new Set<StudyToolId>();
export const studyTools: StudyTool[] = studyToolCatalog.map((meta) => {
  if (catalogIds.has(meta.id)) {
    throw new Error(`Duplicate studyToolCatalog entry for "${meta.id}".`);
  }
  catalogIds.add(meta.id);
  const entry = hydratedById.get(meta.id);
  if (!entry) {
    throw new Error(`Missing study tool specification for "${meta.id}".`);
  }
  return entry.tool;
});

for (const id of hydratedById.keys()) {
  if (!catalogIds.has(id)) {
    throw new Error(
      `Study tool specification "${id}" is not registered in studyToolCatalog.`,
    );
  }
}

export function calculateStudyTool(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolResult {
  const entry = hydratedById.get(tool.id);
  if (!entry) {
    throw new Error(`Unknown study tool: ${tool.id}`);
  }
  return entry.calculate(tool, input);
}
