import {
  studyToolCategoryForId,
  type StudyToolCategory,
  type StudyToolId,
} from "../studyToolCatalog";
import {
  mergeFacilitiesSubmodules,
  StudyToolMergeError,
} from "./facilitiesMerge";
import type { StudyToolCategoryModule } from "./shared";

export type StudyToolChunkKey =
  | "foundational"
  | "regenerative"
  | "autonomous-labs"
  | "facilities-core"
  | "facilities-energy-nuclear";

const CHUNK_MODULE_NAMES: Record<StudyToolChunkKey, string> = {
  foundational: "foundationalTools",
  regenerative: "regenerativeTools",
  "autonomous-labs": "autonomousTools",
  "facilities-core": "facilitiesCoreTools",
  "facilities-energy-nuclear": "facilitiesEnergyNuclearTools",
};

const FACILITIES_CORE_TOOL_IDS: ReadonlySet<StudyToolId> = new Set<StudyToolId>(
  [
    "habitat-ledger",
    "habitat-outage",
    "water-storage-interval",
    "storage-vs-generation-dispatch",
    "pipe-reynolds-darcy",
    "beam-bending-deflection",
    "bolt-preload-shaft-torsion",
    "biosafety-ach-bigelow-clearance",
    "lumped-biot-heat-exchanger",
    "euler-buckling-column-capacity",
    "hvac-cleanroom-ach-psychrometrics",
    "water-ro-osmotic-uv-disinfection",
    "catalysis-thiele-effectiveness-breakthrough",
  ],
);

const FACILITIES_ENERGY_NUCLEAR_TOOL_IDS: ReadonlySet<StudyToolId> =
  new Set<StudyToolId>([
    "reactor-six-factor",
    "gamma-shielding-attenuation",
    "carnot-rankine-cycle",
    "bateman-decay-counting",
    "one-group-inhour-prompt-jump",
    "counting-statistics-mda",
    "dnbr-quality-margin",
    "natural-circulation-margin",
    "decay-heat-shutdown-budget",
    "activation-saturation-activity",
    "fuel-pin-radial-conduction",
    "multilayer-shield-transmission",
    "electrochem-nernst-butler-volmer",
    "plasma-lawson-vacuum-conductance",
  ]);

const chunkCache = new Map<StudyToolChunkKey, StudyToolCategoryModule>();
const pendingChunkLoads = new Map<
  StudyToolChunkKey,
  Promise<StudyToolCategoryModule>
>();
const categoryCache = new Map<StudyToolCategory, StudyToolCategoryModule>();
const pendingCategoryLoads = new Map<
  StudyToolCategory,
  Promise<StudyToolCategoryModule>
>();

export function studyToolChunkForTool(toolId: StudyToolId): StudyToolChunkKey {
  const category = studyToolCategoryForId(toolId);
  if (!category) {
    console.error(
      `Study tool "${toolId}" is not registered in studyToolCatalog.`,
    );
    throw new StudyToolMergeError(
      toolId,
      `Study tool "${toolId}" is not registered in studyToolCatalog.`,
    );
  }
  if (category !== "facilities-nuclear") {
    return category;
  }
  if (FACILITIES_CORE_TOOL_IDS.has(toolId)) {
    return "facilities-core";
  }
  if (FACILITIES_ENERGY_NUCLEAR_TOOL_IDS.has(toolId)) {
    return "facilities-energy-nuclear";
  }
  console.error(
    `Study tool "${toolId}" has no mapped facilities-nuclear chunk.`,
  );
  throw new StudyToolMergeError(
    toolId,
    `Study tool "${toolId}" has no mapped facilities-nuclear chunk.`,
  );
}

function loadChunk(
  chunkKey: StudyToolChunkKey,
): Promise<StudyToolCategoryModule> {
  const cached = chunkCache.get(chunkKey);
  if (cached) return Promise.resolve(cached);

  const pending = pendingChunkLoads.get(chunkKey);
  if (pending) return pending;

  const moduleName = CHUNK_MODULE_NAMES[chunkKey];
  const loadPromise = (async () => {
    let mod: StudyToolCategoryModule;
    switch (chunkKey) {
      case "foundational":
        mod = (await import("./foundationalTools")).foundationalCategoryModule;
        break;
      case "regenerative":
        mod = (await import("./regenerativeTools")).regenerativeCategoryModule;
        break;
      case "autonomous-labs":
        mod = (await import("./autonomousTools")).autonomousCategoryModule;
        break;
      case "facilities-core":
        mod = (await import("./facilitiesCoreTools")).facilitiesCoreSubmodule;
        break;
      case "facilities-energy-nuclear":
        mod = (await import("./facilitiesEnergyNuclearTools"))
          .facilitiesEnergyNuclearSubmodule;
        break;
    }
    chunkCache.set(chunkKey, mod);
    if (
      chunkKey === "foundational" ||
      chunkKey === "regenerative" ||
      chunkKey === "autonomous-labs"
    ) {
      categoryCache.set(chunkKey, mod);
    }
    return mod;
  })()
    .catch((error: unknown) => {
      console.warn(
        `Failed to load study tool chunk "${moduleName}"`,
        error instanceof Error ? error.name : "error",
      );
      throw error;
    })
    .finally(() => {
      pendingChunkLoads.delete(chunkKey);
    });

  pendingChunkLoads.set(chunkKey, loadPromise);
  return loadPromise;
}

export function getCachedStudyToolChunk(
  chunkKey: StudyToolChunkKey,
): StudyToolCategoryModule | null {
  return chunkCache.get(chunkKey) ?? null;
}

export function getCachedStudyToolChunkForTool(
  toolId: StudyToolId,
): StudyToolCategoryModule | null {
  const chunkKey = studyToolChunkForTool(toolId);
  return chunkCache.get(chunkKey) ?? null;
}

export async function loadStudyToolChunkForTool(
  toolId: StudyToolId,
): Promise<StudyToolCategoryModule> {
  const chunkKey = studyToolChunkForTool(toolId);
  const mod = await loadChunk(chunkKey);
  if (!mod.specs.some((spec) => spec.id === toolId)) {
    console.error(
      `Study tool "${toolId}" was not found in loaded chunk "${CHUNK_MODULE_NAMES[chunkKey]}".`,
    );
  }
  return mod;
}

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

  if (category !== "facilities-nuclear") {
    return loadChunk(category);
  }

  const pending = pendingCategoryLoads.get(category);
  if (pending) return pending;

  const loadPromise = (async () => {
    const [core, energyNuclear] = await Promise.all([
      loadChunk("facilities-core"),
      loadChunk("facilities-energy-nuclear"),
    ]);
    const mod = mergeFacilitiesSubmodules([core, energyNuclear]);
    categoryCache.set(category, mod);
    return mod;
  })()
    .catch((error: unknown) => {
      if (error instanceof StudyToolMergeError) {
        console.error(
          `Study tool merge integrity error for "${error.toolId}" in category "${category}".`,
        );
      }
      throw error;
    })
    .finally(() => {
      pendingCategoryLoads.delete(category);
    });

  pendingCategoryLoads.set(category, loadPromise);
  return loadPromise;
}

export function clearStudyToolCategoryCache(): void {
  chunkCache.clear();
  pendingChunkLoads.clear();
  categoryCache.clear();
  pendingCategoryLoads.clear();
}
