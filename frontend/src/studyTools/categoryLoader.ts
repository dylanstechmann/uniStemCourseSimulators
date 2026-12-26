import type { StudyToolCategory } from "../studyToolCatalog";
import { mergeFacilitiesSubmodules } from "./facilitiesMerge";
import type { StudyToolCategoryModule } from "./shared";

const categoryCache = new Map<StudyToolCategory, StudyToolCategoryModule>();
const pendingLoads = new Map<
  StudyToolCategory,
  Promise<StudyToolCategoryModule>
>();

export function getCachedStudyToolCategory(
  category: StudyToolCategory,
): StudyToolCategoryModule | null {
  return categoryCache.get(category) ?? null;
}

export function loadStudyToolCategory(
  category: StudyToolCategory,
): Promise<StudyToolCategoryModule> {
  const cached = categoryCache.get(category);
  if (cached) return Promise.resolve(cached);

  const pending = pendingLoads.get(category);
  if (pending) return pending;

  const loadPromise = (async () => {
    let mod: StudyToolCategoryModule;
    switch (category) {
      case "foundational":
        mod = (await import("./foundationalTools")).foundationalCategoryModule;
        break;
      case "regenerative":
        mod = (await import("./regenerativeTools")).regenerativeCategoryModule;
        break;
      case "autonomous-labs":
        mod = (await import("./autonomousTools")).autonomousCategoryModule;
        break;
      case "facilities-nuclear": {
        const [core, energyNuclear] = await Promise.all([
          import("./facilitiesCoreTools"),
          import("./facilitiesEnergyNuclearTools"),
        ]);
        mod = mergeFacilitiesSubmodules([
          core.facilitiesCoreSubmodule,
          energyNuclear.facilitiesEnergyNuclearSubmodule,
        ]);
        break;
      }
    }
    categoryCache.set(category, mod);
    return mod;
  })()
    .catch((error: unknown) => {
      console.warn(
        `Failed to load study tool category "${category}"`,
        error instanceof Error ? error.name : "error",
      );
      pendingLoads.delete(category);
      throw error;
    })
    .finally(() => {
      pendingLoads.delete(category);
    });

  pendingLoads.set(category, loadPromise);
  return loadPromise;
}

export function clearStudyToolCategoryCache(): void {
  categoryCache.clear();
  pendingLoads.clear();
}
