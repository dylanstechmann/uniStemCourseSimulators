import { studyToolCatalog } from "./studyToolCatalog";
import type { StudyToolId } from "./studyToolCatalog";
import { autonomousCategoryModule } from "./studyTools/autonomousTools";
import { facilitiesCategoryModule } from "./studyTools/facilitiesTools";
import { foundationalCategoryModule } from "./studyTools/foundationalTools";
import { regenerativeCategoryModule } from "./studyTools/regenerativeTools";
import type { StudyTool, StudyToolResult } from "./studyTools/shared";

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
