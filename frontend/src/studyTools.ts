/**
 * Eager test and verification barrel for all study-tool category modules.
 *
 * WARNING: MUST NOT be imported by production UI modules. Importing this barrel
 * eagerly bundles all 87 study tool specifications and calculators into the
 * initial chunk. Production code must use `studyToolCatalog.ts` for lightweight
 * metadata and `studyTools/categoryLoader.ts` for lazy per-category loading.
 */
import { studyToolCatalog } from "./studyToolCatalog";
import type { StudyToolId } from "./studyToolCatalog";
import { autonomousComputingSubmodule } from "./studyTools/autonomousComputingTools";
import { autonomousRoboticsSubmodule } from "./studyTools/autonomousRoboticsTools";
import { mergeCategorySubmodules } from "./studyTools/categoryMerge";
import { facilitiesCategoryModule } from "./studyTools/facilitiesTools";
import { foundationalCategoryModule } from "./studyTools/foundationalTools";
import { regenerativeCategoryModule } from "./studyTools/regenerativeTools";
import type { StudyTool, StudyToolResult } from "./studyTools/shared";

const autonomousCategoryModule = mergeCategorySubmodules("autonomous-labs", [
  autonomousRoboticsSubmodule,
  autonomousComputingSubmodule,
]);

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

const hydratedById = new Map<StudyToolId, StudyTool>(
  [
    ...foundationalCategoryModule.specs,
    ...regenerativeCategoryModule.specs,
    ...autonomousCategoryModule.specs,
    ...facilitiesCategoryModule.specs,
  ].map((tool) => [tool.id, tool]),
);

export const studyTools: StudyTool[] = studyToolCatalog.map((meta) => {
  const hydrated = hydratedById.get(meta.id);
  if (!hydrated) {
    throw new Error(`Missing study tool specification for "${meta.id}".`);
  }
  return hydrated;
});

export function calculateStudyTool(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolResult {
  switch (tool.category) {
    case "foundational":
      return foundationalCategoryModule.calculate(tool, input);
    case "regenerative":
      return regenerativeCategoryModule.calculate(tool, input);
    case "autonomous-labs":
      return autonomousCategoryModule.calculate(tool, input);
    case "facilities-nuclear":
      return facilitiesCategoryModule.calculate(tool, input);
  }
}
