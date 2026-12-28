/**
 * Eager aggregator for the foundational category submodules.
 *
 * Production code loads only the single required submodule
 * (`foundationalMathPhysicsTools` or `foundationalChemAnalyticalTools`) on
 * demand per selected tool via `categoryLoader.ts` so each lazy chunk stays
 * compact. This aggregator is imported only by the eager test barrel
 * `studyTools.ts`.
 */
import { foundationalChemAnalyticalSubmodule } from "./foundationalChemAnalyticalTools";
import { foundationalMathPhysicsSubmodule } from "./foundationalMathPhysicsTools";
import { mergeFoundationalSubmodules } from "./foundationalMerge";

export const foundationalCategoryModule = mergeFoundationalSubmodules([
  foundationalMathPhysicsSubmodule,
  foundationalChemAnalyticalSubmodule,
]);
