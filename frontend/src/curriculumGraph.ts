import type { CurriculumMap, CurriculumNode, DegreeTrack } from "./types";

export type TrackGroupKind = "mission" | "discipline";
export type TrackStageName = "Foundation" | "Core" | "Advanced";

export const FALLBACK_MISSION_TRACK_IDS: ReadonlySet<string> = new Set([
  "track-foundational-stem-engineering-core",
  "track-regenerative-medicine-bioengineering",
  "track-autonomous-labs-robotics",
  "track-lab-facilities-energy-nuclear-materials",
]);

export const PINNED_TRACKS_STORAGE_KEY = "unistem.pinnedTracks.v1";

export function getTrackGroup(track: DegreeTrack): TrackGroupKind {
  if (track.track_group === "mission" || track.track_group === "discipline") {
    return track.track_group;
  }
  return FALLBACK_MISSION_TRACK_IDS.has(track.id) ? "mission" : "discipline";
}

export function getTrackStages(
  track: DegreeTrack,
): { stage: TrackStageName; ids: string[] }[] {
  return [
    { stage: "Foundation", ids: track.foundation_course_ids },
    { stage: "Core", ids: track.core_course_ids },
    { stage: "Advanced", ids: track.advanced_or_queued_course_ids },
  ];
}

export function getTrackCourseIds(track: DegreeTrack): string[] {
  const seen = new Set<string>();
  const ordered: string[] = [];
  for (const { ids } of getTrackStages(track)) {
    for (const id of ids) {
      if (!seen.has(id)) {
        seen.add(id);
        ordered.push(id);
      }
    }
  }
  return ordered;
}

export function getTracksForCourse(
  curriculum: CurriculumMap | null | undefined,
  courseId: string,
): { track: DegreeTrack; stage: TrackStageName }[] {
  const tracks = curriculum?.degree_tracks ?? [];
  const matches: { track: DegreeTrack; stage: TrackStageName }[] = [];
  for (const track of tracks) {
    const matchedStage = getTrackStages(track).find(({ ids }) =>
      ids.includes(courseId),
    );
    if (matchedStage) {
      matches.push({ track, stage: matchedStage.stage });
    }
  }
  return matches;
}

export function getDownstreamUnlocks(
  curriculum: CurriculumMap | null | undefined,
  courseId: string,
): { requiredBy: CurriculumNode[]; recommendedBy: CurriculumNode[] } {
  const nodes = curriculum?.nodes ?? [];
  const requiredBy: CurriculumNode[] = [];
  const recommendedBy: CurriculumNode[] = [];

  for (const node of nodes) {
    if (node.id === courseId) continue;
    const isAuthored =
      Boolean(node.package_id) || node.maturity !== "catalog-only";
    if (!isAuthored) continue;

    const requiredIds = node.prerequisites?.course_ids ?? [];
    const recommendedIds = node.prerequisites?.recommended_course_ids ?? [];
    if (requiredIds.includes(courseId)) {
      requiredBy.push(node);
    } else if (recommendedIds.includes(courseId)) {
      recommendedBy.push(node);
    }
  }

  const byTitle = (a: CurriculumNode, b: CurriculumNode) =>
    a.title.localeCompare(b.title) || a.id.localeCompare(b.id);
  requiredBy.sort(byTitle);
  recommendedBy.sort(byTitle);

  return { requiredBy, recommendedBy };
}

export function isPrerequisitesEnrolled(
  node: CurriculumNode | undefined,
  enrolledIds: ReadonlySet<string>,
): boolean {
  return (node?.prerequisites?.course_ids ?? []).every((id) =>
    enrolledIds.has(id),
  );
}

function normalizePinnedIds(values: readonly unknown[]): string[] {
  const seen = new Set<string>();
  const result: string[] = [];
  for (const value of values) {
    if (typeof value !== "string") continue;
    const trimmed = value.trim();
    if (!trimmed || seen.has(trimmed)) continue;
    seen.add(trimmed);
    result.push(trimmed);
  }
  return result;
}

export function parsePinnedTrackIds(raw: string | null | undefined): string[] {
  if (!raw) return [];
  try {
    const parsed: unknown = JSON.parse(raw);
    if (!Array.isArray(parsed)) return [];
    return normalizePinnedIds(parsed);
  } catch {
    return [];
  }
}

export function readPinnedTrackIds(): string[] {
  if (typeof window === "undefined") return [];
  try {
    return parsePinnedTrackIds(
      window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY),
    );
  } catch {
    return [];
  }
}

export function writePinnedTrackIds(ids: readonly string[]): boolean {
  if (typeof window === "undefined") return false;
  try {
    const normalized = normalizePinnedIds(ids);
    window.localStorage.setItem(
      PINNED_TRACKS_STORAGE_KEY,
      JSON.stringify(normalized),
    );
    return true;
  } catch {
    return false;
  }
}

export function togglePinnedTrackId(
  currentIds: readonly string[],
  trackId: string,
): string[] {
  const normalized = normalizePinnedIds(currentIds);
  const trimmed = trackId.trim();
  if (!trimmed) return normalized;
  if (normalized.includes(trimmed)) {
    return normalized.filter((id) => id !== trimmed);
  }
  return [...normalized, trimmed];
}

export function subscribePinnedTrackChanges(
  onChange: (ids: string[]) => void,
): () => void {
  if (typeof window === "undefined") {
    return () => {};
  }
  const handleStorage = (event: StorageEvent) => {
    if (event.key !== PINNED_TRACKS_STORAGE_KEY && event.key !== null) return;
    const next =
      event.key === PINNED_TRACKS_STORAGE_KEY
        ? parsePinnedTrackIds(event.newValue)
        : readPinnedTrackIds();
    onChange(next);
  };
  window.addEventListener("storage", handleStorage);
  return () => {
    window.removeEventListener("storage", handleStorage);
  };
}
