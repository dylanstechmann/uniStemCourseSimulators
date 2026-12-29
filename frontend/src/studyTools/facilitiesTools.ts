/**
 * Eager aggregator for the facilities-nuclear category submodules.
 *
 * Production code loads only the single required submodule (`facilitiesCoreTools`
 * or `facilitiesEnergyNuclearTools`) on demand per selected tool via
 * `categoryLoader.ts` so each lazy chunk stays compact.
 * This aggregator is imported only by the eager test barrel `studyTools.ts`.
 */
import { mergeCategorySubmodules } from "./categoryMerge";
import { facilitiesCoreSubmodule } from "./facilitiesCoreTools";
import { facilitiesEnergyNuclearSubmodule } from "./facilitiesEnergyNuclearTools";

export const facilitiesCategoryModule = mergeCategorySubmodules(
  "facilities-nuclear",
  [facilitiesCoreSubmodule, facilitiesEnergyNuclearSubmodule],
);
