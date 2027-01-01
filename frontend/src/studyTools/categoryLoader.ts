import {
  studyToolCatalog,
  type StudyToolChunkKey,
  type StudyToolId,
} from "../studyToolCatalog";
import type { StudyToolCategoryModule } from "./shared";

export type { StudyToolChunkKey };

const CHUNK_MODULE_NAMES: Record<StudyToolChunkKey, string> = {
  "foundational-math-physics": "foundationalMathPhysicsTools",
  "foundational-chem-analytical": "foundationalChemAnalyticalTools",
  "regenerative-bio": "regenerativeBioTools",
  "regenerative-delivery-tissue": "regenerativeDeliveryTissueTools",
  "autonomous-robotics": "autonomousRoboticsTools",
  "autonomous-computing": "autonomousComputingTools",
  "facilities-core": "facilitiesCoreTools",
  "facilities-nuclear-reactor": "facilitiesNuclearReactorTools",
  "facilities-radiation-energy": "facilitiesRadiationEnergyTools",
};

const CHUNK_BY_TOOL_ID = new Map<StudyToolId, StudyToolChunkKey>(
  studyToolCatalog.map((meta) => [meta.id, meta.chunk]),
);

const chunkCache = new Map<StudyToolChunkKey, StudyToolCategoryModule>();
const pendingChunkLoads = new Map<
  StudyToolChunkKey,
  Promise<StudyToolCategoryModule>
>();

export function studyToolChunkModuleName(chunkKey: StudyToolChunkKey): string {
  return CHUNK_MODULE_NAMES[chunkKey];
}

export function studyToolChunkForTool(toolId: StudyToolId): StudyToolChunkKey {
  const chunkKey = CHUNK_BY_TOOL_ID.get(toolId);
  if (!chunkKey) {
    console.error(
      `Study tool "${toolId}" is not registered in studyToolCatalog.`,
    );
    throw new Error(
      `Study tool "${toolId}" is not registered in studyToolCatalog.`,
    );
  }
  return chunkKey;
}

function loadChunk(
  chunkKey: StudyToolChunkKey,
): Promise<StudyToolCategoryModule> {
  const cached = chunkCache.get(chunkKey);
  if (cached) return Promise.resolve(cached);

  const pending = pendingChunkLoads.get(chunkKey);
  if (pending) return pending;

  const moduleName = studyToolChunkModuleName(chunkKey);
  const loadPromise = (async () => {
    let mod: StudyToolCategoryModule;
    switch (chunkKey) {
      case "foundational-math-physics":
        mod = (await import("./foundationalMathPhysicsTools"))
          .foundationalMathPhysicsSubmodule;
        break;
      case "foundational-chem-analytical":
        mod = (await import("./foundationalChemAnalyticalTools"))
          .foundationalChemAnalyticalSubmodule;
        break;
      case "regenerative-bio":
        mod = (await import("./regenerativeBioTools")).regenerativeBioSubmodule;
        break;
      case "regenerative-delivery-tissue":
        mod = (await import("./regenerativeDeliveryTissueTools"))
          .regenerativeDeliveryTissueSubmodule;
        break;
      case "autonomous-robotics":
        mod = (await import("./autonomousRoboticsTools"))
          .autonomousRoboticsSubmodule;
        break;
      case "autonomous-computing":
        mod = (await import("./autonomousComputingTools"))
          .autonomousComputingSubmodule;
        break;
      case "facilities-core":
        mod = (await import("./facilitiesCoreTools")).facilitiesCoreSubmodule;
        break;
      case "facilities-nuclear-reactor":
        mod = (await import("./facilitiesNuclearReactorTools"))
          .facilitiesNuclearReactorSubmodule;
        break;
      case "facilities-radiation-energy":
        mod = (await import("./facilitiesRadiationEnergyTools"))
          .facilitiesRadiationEnergySubmodule;
        break;
    }
    chunkCache.set(chunkKey, mod);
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

export function getCachedStudyToolChunkForTool(
  toolId: StudyToolId,
): StudyToolCategoryModule | null {
  const chunkKey = studyToolChunkForTool(toolId);
  return chunkCache.get(chunkKey) ?? null;
}

export function loadStudyToolChunkForTool(
  toolId: StudyToolId,
): Promise<StudyToolCategoryModule> {
  const chunkKey = studyToolChunkForTool(toolId);
  return loadChunk(chunkKey);
}

export function clearStudyToolChunkCache(): void {
  chunkCache.clear();
  pendingChunkLoads.clear();
}
