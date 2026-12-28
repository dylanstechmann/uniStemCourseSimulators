/**
 * Eager aggregator for the regenerative category submodules.
 *
 * Production code loads only the single required submodule (`regenerativeBioTools`
 * or `regenerativeDeliveryTissueTools`) on demand per selected tool via
 * `categoryLoader.ts` so each lazy chunk stays compact.
 * This aggregator is imported only by the eager test barrel `studyTools.ts`.
 */
import { regenerativeBioSubmodule } from "./regenerativeBioTools";
import { regenerativeDeliveryTissueSubmodule } from "./regenerativeDeliveryTissueTools";
import { mergeRegenerativeSubmodules } from "./regenerativeMerge";

export const regenerativeCategoryModule = mergeRegenerativeSubmodules([
  regenerativeBioSubmodule,
  regenerativeDeliveryTissueSubmodule,
]);
