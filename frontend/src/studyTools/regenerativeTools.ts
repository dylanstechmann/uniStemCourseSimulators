/**
 * Eager aggregator for the regenerative category submodules.
 *
 * Production code loads only the single required submodule (`regenerativeBioTools`
 * or `regenerativeDeliveryTissueTools`) on demand per selected tool via
 * `categoryLoader.ts` so each lazy chunk stays compact.
 * This aggregator is imported only by the eager test barrel `studyTools.ts`.
 */
import { mergeCategorySubmodules } from "./categoryMerge";
import { regenerativeBioSubmodule } from "./regenerativeBioTools";
import { regenerativeDeliveryTissueSubmodule } from "./regenerativeDeliveryTissueTools";

export const regenerativeCategoryModule = mergeCategorySubmodules(
  "regenerative",
  [regenerativeBioSubmodule, regenerativeDeliveryTissueSubmodule],
);
